"""Check a change of the vector search: same passages from one launch to the next, no served question lost, time added.

Every question already in eval/ goes through the real compliance_copilot.index.search, in the default configuration of
each mode: local (vectors and lexicon) and remote (plus the rewriting terms and the reranker). No call to Groq: the
rewriting terms are those recorded in eval/runs/answers_v9a_remote.jsonl. The question vectors are computed again at
each launch; the reranker scores are kept in data/search_cache/ (ignored by Git), because they take about 30 s a question.

Usage, from the repository root (needs Ollama, and torch for the remote mode), each launch in its own process:
    .venv\\Scripts\\python scripts\\check_exact_search.py --save data\\search_cache\\launch_1.json
    .venv\\Scripts\\python scripts\\check_exact_search.py --save data\\search_cache\\launch_2.json
    .venv\\Scripts\\python scripts\\check_exact_search.py --compare data\\search_cache\\before.json data\\search_cache\\launch_1.json data\\search_cache\\launch_2.json
"""

import argparse
import json
import statistics
import sys
import time
from pathlib import Path

from compliance_copilot.cli import run
from compliance_copilot.config import EVAL_DIR, INDEX_DIR, load_settings
from compliance_copilot.embeddings import make_embedder
from compliance_copilot.evaluation import article_level, first_hit_rank, load_questions
from compliance_copilot.index import search
from compliance_copilot.rerank import CrossEncoderReranker

sys.path.insert(0, str(Path(__file__).resolve().parent))
from measure_search_variants import CACHE_DIR, RECORDS, SETS, DiskCache  # noqa: E402  (same questions, same cache)

MODES = ("local", "remote")
SEARCH = {"k": 5, "lexicon": "all", "max_per_article": 2, "first_paragraph": True}  # the defaults of both modes


class Timed:
    """The embedder or the reranker, with the time spent in it: what remains is the time of the search itself."""

    def __init__(self, inner):
        self.inner, self.model, self.seconds = inner, inner.model, 0.0

    def _time(self, call, *args):
        start = time.perf_counter()
        try:
            return call(*args)
        finally:
            self.seconds += time.perf_counter() - start

    def embed(self, texts):
        return self._time(self.inner.embed, texts)

    def score(self, question, texts):
        return self._time(self.inner.score, question, texts)


class CachedReranker:
    """The real reranker; a pair already scored is read from the cache of measure_search_variants.py."""

    def __init__(self, reranker: CrossEncoderReranker, cache: DiskCache):
        self.reranker, self.cache, self.model = reranker, cache, reranker.model

    def score(self, question: str, texts: list[str]) -> list[float]:
        ordered = sorted(texts, key=len)  # similar lengths together: less padding
        keys = [DiskCache.key(self.model, str(self.reranker.max_length), question, text) for text in ordered]
        scores = dict(zip(ordered, self.cache.get(keys, ordered, lambda batch: self.reranker.score(question, batch))))
        return [scores[text] for text in texts]


def questions() -> list[tuple[str, object]]:
    """(set, question) for every question with a recorded rewriting."""
    recorded = {json.loads(line)["id"] for line in RECORDS.read_text(encoding="utf-8").splitlines()}
    names = [*SETS, "questions_offtopic_v0"]
    return [(name, q) for name in names for q in load_questions(EVAL_DIR / f"{name}.jsonl") if q.id in recorded]


def launch(modes: list[str]) -> dict:
    """{mode: {question id: passages, expected articles, seconds of the search itself}}"""
    settings = load_settings()
    embedder = Timed(make_embedder(settings, settings.query_embedding_device))
    embedder.embed(["échauffement"])  # the loading of the model is not counted
    terms = {(entry := json.loads(line))["id"]: entry["rewrite_terms"] for line in RECORDS.read_text(encoding="utf-8").splitlines()}
    cache = DiskCache(CACHE_DIR / "rerank_scores.jsonl")
    reranker = Timed(CachedReranker(CrossEncoderReranker(settings.reranker_model), cache))
    result: dict = {}
    for mode in modes:
        extra = {"reranker": reranker} if mode == "remote" else {}
        result[mode] = {}
        for number, (name, question) in enumerate(questions(), start=1):
            embedder.seconds = reranker.seconds = 0.0
            start = time.perf_counter()
            found = search(question.question, INDEX_DIR, embedder, **SEARCH, **extra,
                           extra_terms=terms[question.id] if mode == "remote" else None)
            own = time.perf_counter() - start - embedder.seconds - reranker.seconds
            result[mode][question.id] = {"set": name, "passages": [r.id for r in found], "scores": [r.score for r in found],
                                         "expected": article_level(question.expected), "seconds": own,
                                         "embedding_seconds": embedder.seconds}
            if number % 20 == 0:
                print(f"… {mode} : {number}", file=sys.stderr, flush=True)
    return result


def served(entry: dict) -> bool:
    return first_hit_rank(entry["passages"], entry["expected"]) is not None


def compare(before: dict, first: dict, second: dict) -> list[str]:
    """The lines of the report, one block per mode."""
    lines = []
    for mode in [mode for mode in first if mode in second and mode in before]:
        a, b, old = first[mode], second[mode], before[mode]
        with_expected = [i for i in a if a[i]["expected"]]
        unstable = [i for i in a if a[i]["passages"] != b[i]["passages"]]
        changed = [i for i in a if a[i]["passages"] != old[i]["passages"]]
        lost = [i for i in with_expected if served(old[i]) and not served(a[i])]
        won = [i for i in with_expected if served(a[i]) and not served(old[i])]
        times = {name: [entry["seconds"] * 1000 for entry in run.values()] for name, run in (("avant", old), ("après", a))}
        lines += [
            f"## Mode {mode} : {len(a)} questions, dont {len(with_expected)} avec un article attendu",
            f"- passages différents entre les deux lancements : {len(unstable)} ({', '.join(unstable) or 'aucune'})",
            f"- passages différents d'avant le changement : {len(changed)} ({', '.join(changed) or 'aucune'})",
            f"- questions servies : {sum(served(old[i]) for i in with_expected)} avant, {sum(served(a[i]) for i in with_expected)} après ; "
            f"perdues : {', '.join(lost) or 'aucune'} ; gagnées : {', '.join(won) or 'aucune'}",
            "- temps de la recherche seule, sans le vecteur de la question ni le reranker : "
            + ", ".join(f"{name} {statistics.median(t):.1f} ms (1re question {t[0]:.0f} ms, max {max(t):.0f} ms)" for name, t in times.items()),
        ]
    return lines


def main() -> int:
    parser = argparse.ArgumentParser(description="Contrôle un changement de la recherche par vecteurs.")
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--save", type=Path, metavar="FICHIER", help="lancer toutes les questions et enregistrer les passages")
    action.add_argument("--compare", type=Path, nargs=3, metavar=("AVANT", "LANCEMENT_1", "LANCEMENT_2"))
    parser.add_argument("--modes", default=",".join(MODES), help="local, remote ou les deux (par défaut)")
    args = parser.parse_args()
    if args.save:
        modes = args.modes.split(",")
        if set(modes) - set(MODES):
            parser.error(f"mode inconnu (attendus : {', '.join(MODES)})")
        result = launch(modes)
        args.save.parent.mkdir(parents=True, exist_ok=True)
        args.save.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"Enregistré : {args.save}")
        return 0
    print("\n".join(compare(*(json.loads(path.read_text(encoding="utf-8")) for path in args.compare))))
    return 0


if __name__ == "__main__":
    sys.exit(run(main))
