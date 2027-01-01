"""Offline tests for scripts/compare_models.py and scripts/compare_retrieval.py: the figures they print."""

import importlib.util
import json
from pathlib import Path

from conftest import FakeChatModel

from compliance_copilot.config import Settings
from compliance_copilot.rag import ABSTENTION

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_an_abstention_is_not_counted_as_an_answer_and_the_judge_is_the_local_one(tmp_path, monkeypatch, capsys, index_dir, fake_embedder):
    """The models compared are local, even when .env asks for the remote mode (whose judge works otherwise)."""
    compare_models = load("compare_models")
    extract = "Le responsable du traitement et le sous-traitant désignent en tout état de cause un délégué à la protection des données lorsque"
    calls = []

    class Model(FakeChatModel):
        def generate(self, messages, on_text=None, **options):
            calls.append(messages[0]["content"])
            self.reply = f"EXTRAITS :\n- [1] « {extract} »\n\nRÉPONSE :\nOui [1]." if len(calls) % 2 else "NON"
            return super().generate(messages, on_text)

    questions = tmp_path / "questions.jsonl"
    questions.write_text(json.dumps({"id": "q01", "question": "Faut-il un délégué à la protection des données ?", "expected": ["gdpr:art_37"],
                                     "coverage": "complet"}, ensure_ascii=False) + "\n", encoding="utf-8")
    replaced = {
        "EVAL_DIR": tmp_path, "QUESTION_FILES": ["questions.jsonl"], "INDEX_DIR": index_dir, "make_embedder": lambda *args: fake_embedder,
        "load_settings": lambda: Settings(ollama_base_url="http://localhost:11434", llm_model="m", embedding_model="e", llm_backend="openai"),
        "OllamaChatModel": lambda *args, **options: Model(),
    }
    for name, value in replaced.items():
        monkeypatch.setattr(compare_models, name, value)
    output = tmp_path / "comparison.json"
    monkeypatch.setattr("sys.argv", ["compare_models.py", "fake-llm", "--output", str(output)])

    assert compare_models.main() == 0

    record = json.loads(output.read_text(encoding="utf-8"))[0]
    assert record["abstained"] and record["answer"] == ABSTENTION and len(calls) == 2
    row = next(line for line in capsys.readouterr().out.splitlines() if line.startswith("| `fake-llm` | 0 / "))
    assert row.startswith("| `fake-llm` | 0 / 0 |")  # no answer given: nothing to divide by


def test_an_article_not_found_is_the_worst_rank():
    spread = load("compare_retrieval").spread

    assert spread([12, "—"]) == "12 ou —" and spread(["—", 3, 12]) == "3–12 ou —"
    assert spread([11, 12, 11]) == "11–12" and spread([7, 7]) == "7" and spread(["—", "—"]) == "—"
