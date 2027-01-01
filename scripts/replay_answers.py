"""Replay recorded generations with another relevance check (judge), without asking the model to answer again.

answer_questions.py --record saves, for every question, the passages given to the model and the text it wrote
(eval/runs/answers_<version>.jsonl). This script gives that same text back to the code that follows the generation
(extract verification, judge, checks), so that two relevance checks are compared on exactly the same passages and the
same generations: only the judge changes. With --judge off, nothing is sent to any model. With a judge, only the judge
itself is asked, with the model of the backend of the recorded run (--backend, required). The answers are written to eval/answers_<version>.md, in the
format of answer_questions.py, so that compare_answers.py and review_summary.py read them; --resume keeps the answers
already written (for example after a stop on the quota of an API).

Usage, from the repository root (the question files of the recorded run):
    .venv\\Scripts\\python scripts\\replay_answers.py --from v9a_remote --judge off --backend openai --version v9b_remote --questions eval\\questions_v0.jsonl eval\\questions_offtopic_v0.jsonl
"""

import argparse
import dataclasses
import sys
from pathlib import Path

import answer_questions as aq  # same folder: the writer of the answers files

from compliance_copilot.cli import run
from compliance_copilot.config import EVAL_DIR, LLM_BACKENDS, PROCESSED_DIR, load_settings
from compliance_copilot.evaluation import load_questions
from compliance_copilot.index import SearchResult, _metadata
from compliance_copilot.index import load_chunks as read_chunks
from compliance_copilot.llm import Generation, LLMError, make_chat_model
from compliance_copilot.rag import RagAnswer, answer_from_passages

JUDGES = {
    "off": "aucun contrôle de pertinence (juge désactivé) ; la vérification mot pour mot et les autres contrôles du code restent actifs",
    "on": "contrôle de pertinence de la série d'origine (le juge dit OUI ou NON pour l'ensemble des extraits)",
    "extracts": "contrôle de pertinence par extrait (version 2 : un OUI ou NON par extrait vérifié ; aucun utile → abstention ; "
                "certains seulement → réponse réécrite avec les extraits utiles)",
}


class ReplayError(RuntimeError):
    """The recorded run cannot be replayed as it was (missing generation, passage text changed…)."""


class ReplayChatModel:
    """Gives back the recorded generation at the first call (the answer), then asks the real model (the judge).

    With real=None, any call after the first one is refused: a replay without judge must not send anything."""

    def __init__(self, recorded: Generation, real, settings):
        self._recorded, self._real, self._used = recorded, real, False
        self.model = settings.generation_model
        self.num_ctx, self.max_tokens = settings.llm_num_ctx, settings.llm_max_tokens
        self.remote = settings.remote
        self.provider = getattr(real, "provider", "rejeu")

    @property
    def waited_seconds(self) -> float:
        return getattr(self._real, "waited_seconds", 0.0)

    def generate(self, messages, on_text=None, should_stop=None, max_tokens=None) -> Generation:
        if not self._used:
            self._used = True
            return self._recorded
        if self._real is None:
            raise ReplayError("le rejeu sans juge a tenté d'appeler un modèle")
        return self._real.generate(messages, on_text=on_text, should_stop=should_stop, max_tokens=max_tokens)


def load_chunks(path: Path) -> dict[str, dict]:
    return {chunk["id"]: chunk for chunk in read_chunks(path)}


def rebuild_passages(entry: dict, chunks: dict[str, dict]) -> list[SearchResult]:
    """The passages given to the model in the recorded run, with their text read back from the corpus and checked."""
    passages = []
    for item in entry["passages"]:
        chunk = chunks.get(item["id"])
        if chunk is None or aq.text_digest(chunk["text"]) != item["digest"]:
            raise ReplayError(f"{entry['id']} : le passage {item['id']} n'est plus le même dans le corpus (rejeu impossible)")
        passages.append(SearchResult(rank=item["rank"], score=item["score"], id=item["id"], text=chunk["text"],
                                     metadata=_metadata(chunk), rerank_score=item["rerank_score"]))
    return passages


def replay_one(entry: dict, chunks: dict[str, dict], judge: str, real, settings) -> RagAnswer:
    """The answer the copilot would have shown with this judge, from the recorded passages and generation."""
    recorded = Generation(**entry["generation"])
    chat_model = ReplayChatModel(recorded, real if judge != "off" else None, settings)
    answer = answer_from_passages(entry["question"], rebuild_passages(entry, chunks), chat_model,
                                  search_seconds=entry["search_seconds"], found=entry["found"], judge=judge)
    answer.generation_seconds = entry["generation_seconds"]  # the time of the recorded generation, not of its replay
    answer.rewrite_terms, answer.rewrite_seconds = entry["rewrite_terms"], entry["rewrite_seconds"]
    answer.wait_seconds += entry["wait_seconds"]  # waits of the recorded run (all its calls), plus those of the new judge
    return answer


def main() -> int:
    parser = argparse.ArgumentParser(description="Rejoue des générations enregistrées avec un autre contrôle de pertinence.")
    parser.add_argument("--from", dest="source", required=True, help="version enregistrée avec answer_questions.py --record (ex. v9a_remote)")
    parser.add_argument("--judge", choices=sorted(JUDGES), required=True, help="contrôle de pertinence appliqué au rejeu")
    parser.add_argument("--version", required=True, help="suffixe du fichier écrit : eval/answers_<version>.md")
    parser.add_argument("--questions", type=Path, nargs="+", required=True, help="fichiers de questions de la série enregistrée")
    parser.add_argument("--backend", choices=LLM_BACKENDS, required=True,  # never guessed: it names the model in the header of the file
                        help="moteur de la série d'origine (openai en mode distant, ollama en local) : modèle du juge et de l'en-tête")
    parser.add_argument("--chunks", type=Path, default=PROCESSED_DIR / "chunks.jsonl", help=argparse.SUPPRESS)
    parser.add_argument("--resume", action="store_true", help="garder les réponses déjà dans le fichier")
    parser.add_argument("--force", action="store_true", help="remplacer le fichier de réponses s'il existe déjà")
    args = parser.parse_args()
    output = EVAL_DIR / f"answers_{args.version}.md"
    problem = aq.refused_overwrite([output], args.resume, args.force)
    if problem:
        print(f"[ERREUR] {problem}")
        return 1
    record_path = aq.RUNS_DIR / f"answers_{args.source}.jsonl"

    settings = load_settings()
    settings = dataclasses.replace(settings, llm_backend=args.backend)
    entries = aq.load_records(record_path)
    question_sets = [(path, load_questions(path)) for path in args.questions]
    questions = [question for _, loaded in question_sets for question in loaded]
    missing = [question.id for question in questions if question.id not in entries]
    if not entries or missing:
        print(f"[ERREUR] Générations absentes de eval\\runs\\{record_path.name} : {', '.join(missing) or 'toutes'}")
        return 1
    real = make_chat_model(settings) if args.judge != "off" else None
    if real is not None and settings.remote:
        print(f"[API] Juge distant {settings.generation_model} : questions de test seulement, aucune donnée personnelle.", flush=True)
    chunks = load_chunks(args.chunks)

    previous = aq.previous_answers(output.read_text(encoding="utf-8")) if args.resume and output.exists() else {}
    problem = aq.dropped_answers(previous, questions)
    if problem:
        print(f"[ERREUR] {problem}")
        return 1
    kept = {question.id: previous[question.id] for question in questions if question.id in previous}
    rows = {id_: row for id_, (row, _) in kept.items()}
    sections = {id_: lines for id_, (_, lines) in kept.items()}
    shown = dataclasses.replace(settings, answer_judge_mode=args.judge)  # the judge line of the header
    extra = [
        f"- **Rejeu** des générations de `eval/answers_{args.source}.md` (`eval/runs/{record_path.name}`) : mêmes passages et même "
        f"texte écrit par le modèle ; seul le contrôle qui suit la génération change : {JUDGES[args.judge]}. Temps de recherche et de "
        "génération : ceux de la série d'origine",
    ]

    def write() -> None:
        summary = [rows[question.id] for question in questions if question.id in rows]
        body = [line for question in questions if question.id in sections for line in sections[question.id]]
        lines = aq.header(shown, args.version, question_sets, summary, len(kept), extra=extra, script="scripts/replay_answers.py")
        output.write_text("\n".join(lines + body), encoding="utf-8")

    for question in questions:
        if question.id in kept:
            continue
        try:
            answer = replay_one(entries[question.id], chunks, args.judge, real, settings)
        except (LLMError, ReplayError) as error:
            print(f"[ERREUR] {error}")
            if rows:
                print(f"[INFO] {len(rows)} réponse(s) déjà écrite(s) dans eval\\{output.name} : relancez avec --resume pour continuer.")
            return 1
        sections[question.id], rows[question.id] = aq.section(question, answer), aq.summary_row(question, answer)
        write()
        print(f"{question.id} : refus {aq.refusal_label(answer)}", flush=True)

    write()
    print(f"\n[OK] {len(rows)} réponses rejouées dans eval\\{output.name}")
    return 0


if __name__ == "__main__":
    sys.exit(run(main))
