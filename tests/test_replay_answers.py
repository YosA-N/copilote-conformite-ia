"""Offline tests for the replay of recorded generations (answer_questions.py --record, scripts/replay_answers.py)."""

import importlib.util
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from compliance_copilot.evaluation import load_questions
from compliance_copilot.llm import Generation

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))  # replay_answers imports answer_questions from its own folder
spec = importlib.util.spec_from_file_location("replay_answers", SCRIPTS / "replay_answers.py")
replay_answers = importlib.util.module_from_spec(spec)
spec.loader.exec_module(replay_answers)
aq = replay_answers.aq

SENTENCE = ("Le responsable du traitement et le sous-traitant désignent en tout état de cause un délégué à la protection des "
            "données lorsque les activités de base du responsable du traitement exigent un suivi régulier et systématique")
CHUNK = {
    "id": "gdpr:art_37", "regulation": "RGPD", "regulation_ref": "règlement (UE) 2016/679", "celex": "02016R0679-20160504",
    "unit_type": "article", "number": "37", "title": "Désignation du délégué à la protection des données", "chapter": None,
    "source_url": "https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_37", "version_date": "2016-05-04",
    "text": f"RGPD — règlement (UE) 2016/679 — Article 37 : Désignation du délégué à la protection des données\n\n1. {SENTENCE}.",
}
WRITTEN = f"EXTRAITS :\n- [1] « {SENTENCE} »\n\nRÉPONSE :\nVous devez désigner un délégué à la protection des données [1]."
SETTINGS = SimpleNamespace(generation_model="qwen/qwen3.8-27b", llm_num_ctx=8192, llm_max_tokens=2000, remote=True)


def recorded_entry(judgment=False) -> dict:
    generation = Generation(WRITTEN, prompt_tokens=3000, completion_tokens=120, seconds=2.0, tokens_per_second=60.0, truncated=False)
    return {
        "id": "q01", "question": "Dois-je désigner un DPO ?", "rewrite_terms": ["délégué à la protection des données"],
        "rewrite_seconds": 0.4, "search_seconds": 25.0, "found": 1,
        "passages": [{"id": "gdpr:art_37", "rank": 1, "score": 0.71, "rerank_score": 0.9, "digest": aq.text_digest(CHUNK["text"])}],
        "generation": generation.__dict__, "generation_seconds": 2.0, "judgment": judgment, "judge_seconds": 0.3, "wait_seconds": 12.0,
    }


class Judge:
    """The real model during a replay with a judge: it only ever answers the judge."""

    provider = "Groq"

    def __init__(self, reply: str):
        self.reply, self.calls = reply, 0

    def generate(self, messages, on_text=None, should_stop=None, max_tokens=None):
        self.calls += 1
        return Generation(self.reply, prompt_tokens=200, completion_tokens=1, seconds=0.2, tokens_per_second=5.0, truncated=False)


def test_without_judge_the_recorded_answer_is_shown_and_nothing_is_sent():
    answer = replay_answers.replay_one(recorded_entry(judgment=False), {CHUNK["id"]: CHUNK}, "off", Judge("NON"), SETTINGS)

    assert not answer.abstained and not answer.refused  # the recorded run had abstained: the judge said NON
    assert answer.text == "Vous devez désigner un délégué à la protection des données [1]."
    assert [extract.verified for extract in answer.extracts] == [True]
    assert (answer.search_seconds, answer.generation_seconds, answer.judge_seconds) == (25.0, 2.0, 0.0)
    assert answer.rewrite_terms == ["délégué à la protection des données"] and answer.wait_seconds == 12.0


def test_with_the_judge_only_the_judge_is_asked_again():
    judge = Judge("NON")
    answer = replay_answers.replay_one(recorded_entry(judgment=True), {CHUNK["id"]: CHUNK}, "on", judge, SETTINGS)

    assert judge.calls == 1 and answer.abstained and answer.judgment is False
    assert answer.raw_text == WRITTEN  # the generation itself is the recorded one


def test_a_replay_without_judge_refuses_to_call_a_model():
    chat_model = replay_answers.ReplayChatModel(Generation("x", 1, 1, 0.1, 1.0, False), None, SETTINGS)
    chat_model.generate([])

    with pytest.raises(replay_answers.ReplayError, match="sans juge"):
        chat_model.generate([])


def test_a_passage_changed_in_the_corpus_stops_the_replay():
    changed = dict(CHUNK, text=CHUNK["text"] + " Texte modifié.")

    with pytest.raises(replay_answers.ReplayError, match="n'est plus le même"):
        replay_answers.replay_one(recorded_entry(), {CHUNK["id"]: changed}, "off", None, SETTINGS)


def test_a_recorded_entry_round_trips_through_the_records_file(tmp_path):
    answer = replay_answers.replay_one(recorded_entry(), {CHUNK["id"]: CHUNK}, "off", None, SETTINGS)
    question = SimpleNamespace(id="q01", question="Dois-je désigner un DPO ?")
    entry = aq.record_entry(question, answer)
    path = tmp_path / "runs" / "answers_v9.jsonl"

    aq.write_records(path, {"q01": entry}, ["q01"])

    loaded = aq.load_records(path)["q01"]
    assert loaded == json.loads(json.dumps(entry)) and loaded["found"] == 1
    assert loaded["passages"][0]["digest"] == aq.text_digest(CHUNK["text"]) and "text" not in loaded["passages"][0]
    assert loaded["generation"]["text"] == WRITTEN


def test_replay_writes_an_answers_file_read_by_compare_answers(tmp_path, monkeypatch):
    questions = tmp_path / "questions.jsonl"
    questions.write_text(json.dumps({"id": "q01", "question": "Dois-je désigner un DPO ?", "expected": ["gdpr:art_37"],
                                     "coverage": "complet"}, ensure_ascii=False) + "\n", encoding="utf-8")
    chunks = tmp_path / "chunks.jsonl"
    chunks.write_text(json.dumps(CHUNK, ensure_ascii=False) + "\n", encoding="utf-8")
    runs = tmp_path / "runs"
    aq.write_records(runs / "answers_v9a.jsonl", {"q01": recorded_entry()}, ["q01"])
    monkeypatch.setattr(aq, "RUNS_DIR", runs)
    monkeypatch.setattr(replay_answers, "EVAL_DIR", tmp_path)
    monkeypatch.setattr(sys, "argv", ["replay_answers.py", "--from", "v9a", "--judge", "off", "--backend", "openai", "--version", "v9b",
                                      "--questions", str(questions), "--chunks", str(chunks)])
    assert load_questions(questions)[0].expected == ["gdpr:art_37"]

    assert replay_answers.main() == 0

    text = (tmp_path / "answers_v9b.md").read_text(encoding="utf-8")
    assert "**Rejeu** des générations de `eval/answers_v9a.md`" in text and "`scripts/replay_answers.py`" in text
    assert "| q01 | Dois-je désigner un DPO ? | 1/1 | non |" in text
    assert "Article attendu : RGPD art. 37 — passage [1]." in text
    assert "API compatible OpenAI" in text and "Ollama" not in text  # the header names the model of the recorded run


def test_the_backend_of_the_recorded_run_must_be_given(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["replay_answers.py", "--from", "v9a", "--judge", "off", "--version", "v9b", "--questions", "q.jsonl"])

    with pytest.raises(SystemExit):
        replay_answers.main()

    assert "--backend" in capsys.readouterr().err


def test_a_blank_line_in_the_corpus_is_ignored(tmp_path):
    path = tmp_path / "chunks.jsonl"
    path.write_text(json.dumps(CHUNK, ensure_ascii=False) + "\n\n", encoding="utf-8")

    assert list(replay_answers.load_chunks(path)) == [CHUNK["id"]]


def test_a_replay_never_replaces_an_existing_answers_file(tmp_path, monkeypatch, capsys):
    (tmp_path / "answers_v9b.md").write_text("answers already reviewed", encoding="utf-8")
    monkeypatch.setattr(replay_answers, "EVAL_DIR", tmp_path)
    monkeypatch.setattr(sys, "argv", ["replay_answers.py", "--from", "v9a", "--judge", "off", "--backend", "openai", "--version", "v9b",
                                      "--questions", "q.jsonl"])

    assert replay_answers.main() == 1
    assert "--force" in capsys.readouterr().out
    assert (tmp_path / "answers_v9b.md").read_text(encoding="utf-8") == "answers already reviewed"
