"""Offline tests for scripts/answer_questions.py: the times line, and the answers kept when a stopped run resumes."""

import dataclasses
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from compliance_copilot.config import Settings
from compliance_copilot.llm import Generation
from compliance_copilot.rag import CitationCheck, RagAnswer

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "answer_questions.py"
spec = importlib.util.spec_from_file_location("answer_questions", SCRIPT)
answer_questions = importlib.util.module_from_spec(spec)
spec.loader.exec_module(answer_questions)

TIMES = "Temps : recherche 2.4 s · génération 47.1 s (2880 tokens lus, 521 écrits, 35.6 tokens/s) · contrôle de pertinence 5.3 s"
ANSWERS_FILE = f"""# Réponses du copilote — v9

| # | Question | Extraits vérifiés | Refus | Alertes du code | Temps total |
|---|---|---|---|---|---|
| q01 | Dois-je désigner un DPO ? | 2/2 | non | — | 55 s |
| h01 | Quel est le taux de TVA en France ? | 0/0 | oui | — | 14 s |

## q01 — Dois-je désigner un DPO ?

Article attendu : RGPD art. 37 — passage [1].

### Réponse du copilote

> Oui [1].

{TIMES}

## h01 — Quel est le taux de TVA en France ?

Question hors sujet : aucun article attendu, le copilote devrait refuser.

### Réponse du copilote

> Les textes trouvés ne permettent pas de répondre à cette question.

Temps : recherche 1.0 s · génération 10.0 s (2000 tokens lus, 20 écrits, 30.0 tokens/s)
"""


def rag_answer(reasoning: str = "", wait_seconds: float = 0.0, judge_seconds: float = 4.5) -> RagAnswer:
    generation = Generation("Oui [1].", prompt_tokens=2880, completion_tokens=521, seconds=47.1, tokens_per_second=35.6,
                            truncated=False, reasoning=reasoning)
    return RagAnswer(
        question="Dois-je désigner un DPO ?", text="Oui [1].", raw_text="EXTRAITS :\n\nRÉPONSE :\nOui [1].", extracts=[],
        refused=False, passages=[], sources=[], citations=CitationCheck(cited=[1], unknown=[]), warnings=[],
        generation=generation, search_seconds=2.4, generation_seconds=47.1, judge_seconds=judge_seconds, wait_seconds=wait_seconds,
    )


def test_times_line_names_the_reasoning_and_the_api_waits_only_when_there_are_some():
    assert answer_questions.times_line(rag_answer()) == (
        "Temps : recherche 2.4 s · génération 47.1 s (2880 tokens lus, 521 écrits, 35.6 tokens/s) · contrôle de pertinence 4.5 s"
    )
    assert answer_questions.times_line(rag_answer(reasoning="un deux trois", wait_seconds=12.0, judge_seconds=0)) == (
        "Temps : recherche 2.4 s · génération 47.1 s (2880 tokens lus, 521 écrits, raisonnement ≈ 3 mots, 35.6 tokens/s)"
        " · attente des limites de l'API 12 s (non comptée)"
    )


def test_previous_answers_keep_each_section_with_its_summary_row():
    previous = answer_questions.previous_answers(ANSWERS_FILE)

    assert list(previous) == ["q01", "h01"]
    row, lines = previous["q01"]
    assert row == "| q01 | Dois-je désigner un DPO ? | 2/2 | non | — | 55 s |"
    assert lines[0] == "## q01 — Dois-je désigner un DPO ?" and lines[-2] == TIMES and lines[-1] == ""
    assert "## h01" not in "\n".join(lines)
    assert previous["h01"][1][-2] == "Temps : recherche 1.0 s · génération 10.0 s (2000 tokens lus, 20 écrits, 30.0 tokens/s)"


def test_a_section_without_a_summary_row_is_not_kept():
    text = ANSWERS_FILE.replace("| h01 | Quel est le taux de TVA en France ? | 0/0 | oui | — | 14 s |\n", "")

    assert list(answer_questions.previous_answers(text)) == ["q01"]


def test_sections_written_are_read_back_whole_when_resuming():
    question = SimpleNamespace(id="q01", question="Dois-je désigner un DPO ?", expected=["gdpr:art_37"])
    answer = rag_answer(reasoning="je réfléchis un peu")
    lines, row = answer_questions.section(question, answer), answer_questions.summary_row(question, answer)
    text = "\n".join(["# Réponses", "", "| # | Question | Extraits vérifiés | Refus | Alertes du code | Temps total |",
                      "|---|---|---|---|---|---|", row, ""] + lines)

    previous = answer_questions.previous_answers(text)

    assert list(previous) == ["q01"] and previous["q01"][0] == row
    assert "\n".join(previous["q01"][1]) == "\n".join(lines)
    assert "Raisonnement renvoyé par l'API (4 mots" in text and "raisonnement ≈ 4 mots" in text
    assert row == "| q01 | Dois-je désigner un DPO ? | 0/0 | non | — | 54 s |"


def test_extracts_judged_off_the_point_are_listed_for_the_review():
    from compliance_copilot.rag import Extract

    answer = rag_answer()
    answer.extracts = [Extract(1, "Le responsable du traitement désigne un délégué à la protection", True, 1, useful=True),
                       Extract(2, "Les autorités de contrôle coopèrent entre elles dans les cas suivants", True, 2, useful=False)]
    question = SimpleNamespace(id="q01", question="Dois-je désigner un DPO ?", expected=[])

    lines = answer_questions.section(question, answer)

    assert answer_questions.JUDGED_OUT_TITLE in lines
    assert "- [2] « Les autorités de contrôle coopèrent entre elles dans les cas suivants »" in lines
    assert not any("Le responsable du traitement désigne" in line for line in lines if line.startswith("- ["))


# ---------------------------------------------------------------- audit of 01/01/2027, B3 and B4


def remote_settings(**changes) -> Settings:
    return dataclasses.replace(Settings(ollama_base_url="http://localhost:11434", llm_model="small", embedding_model="bge-m3",
                                        llm_backend="openai", llm_api_model="qwen/qwen3.8-27b"), **changes)


def test_the_header_names_the_reasoning_effort_really_sent():
    assert "« none » (reasoning_effort)" in answer_questions.generation_line(remote_settings())
    assert "« low » (reasoning_effort)" in answer_questions.generation_line(remote_settings(llm_api_reasoning_effort="low"))
    assert "réglage par défaut du modèle" in answer_questions.generation_line(remote_settings(llm_api_model="another/model"))


@pytest.fixture
def launch(tmp_path, monkeypatch):
    """launch(*arguments) → exit code, in a temporary eval/ folder, without any model; one question, q01."""
    questions = tmp_path / "questions.jsonl"
    questions.write_text(json.dumps({"id": "q01", "question": "Dois-je désigner un DPO ?", "expected": ["gdpr:art_37"], "coverage": "complet"},
                                    ensure_ascii=False) + "\n", encoding="utf-8")
    asked = []
    outcomes = {}

    def answer(question, *args, **options):
        asked.append(question)
        if "error" in outcomes:
            raise outcomes["error"]
        return rag_answer()

    replaced = {"EVAL_DIR": tmp_path, "RUNS_DIR": tmp_path / "runs", "load_settings": lambda: remote_settings(llm_backend="ollama"),
                "make_embedder": lambda *args: None, "make_chat_model": lambda *args: None, "answer_question": answer,
                "ollama_version": lambda url: "0"}
    for name, value in replaced.items():
        monkeypatch.setattr(answer_questions, name, value)

    def run(*arguments: str) -> int:
        monkeypatch.setattr("sys.argv", ["answer_questions.py", "--version", "v9", "--questions", str(questions), *arguments])
        return answer_questions.main()

    run.file, run.record, run.asked, run.outcomes = tmp_path / "answers_v9.md", tmp_path / "runs" / "answers_v9.jsonl", asked, outcomes
    return run


def test_an_existing_answers_file_is_never_replaced_without_being_told_to(launch, capsys):
    launch.file.write_text("answers already reviewed", encoding="utf-8")

    assert launch() == 1
    shown = capsys.readouterr().out
    assert "answers_v9.md" in shown and "--resume" in shown and "--force" in shown
    assert launch.file.read_text(encoding="utf-8") == "answers already reviewed" and launch.asked == []

    assert launch("--force") == 0
    assert "Dois-je désigner un DPO ?" in launch.file.read_text(encoding="utf-8")


def test_recorded_generations_are_protected_too(launch):
    launch.record.parent.mkdir()
    launch.record.write_text('{"id": "q07"}\n', encoding="utf-8")

    assert launch("--record") == 1 and launch.asked == []
    assert launch.record.read_text(encoding="utf-8") == '{"id": "q07"}\n'
    assert launch() == 0  # without --record, the recorded file is not touched
    assert launch.record.read_text(encoding="utf-8") == '{"id": "q07"}\n'


def test_resuming_with_other_questions_does_not_drop_the_answers_already_there(launch, capsys):
    """Before: --resume with --ids or another file kept only the questions asked, and lost the others."""
    launch.file.write_text(ANSWERS_FILE, encoding="utf-8")  # q01 and h01; only q01 is asked now

    assert launch("--resume") == 1
    assert "h01" in capsys.readouterr().out and launch.file.read_text(encoding="utf-8") == ANSWERS_FILE


def test_every_error_of_the_copilot_stops_with_its_message(launch, capsys):
    from compliance_copilot.privacy import PersonalDataError
    from compliance_copilot.rerank import RerankerError

    for error in (RerankerError("le reranker manque"), PersonalDataError(["un IBAN"], "Groq")):
        launch.outcomes["error"] = error
        assert launch() == 1
        assert f"[ERREUR] {error}" in capsys.readouterr().out
