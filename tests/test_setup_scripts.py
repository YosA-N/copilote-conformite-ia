"""The scripts of the installation, one after the other, as a new user runs them: download, corpus, index, search, measure.

Everything happens in a temporary folder, with the small EUR-Lex excerpts of tests/fixtures/ in place of the real texts,
the fake embedding model in place of Ollama, and a fake urlopen in place of the network."""

import importlib.util
import io
import json
import sys
from pathlib import Path

import pytest

from compliance_copilot.config import Settings
from compliance_copilot.health import OllamaCheck

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = Path(__file__).parent / "fixtures"
SETTINGS = Settings(ollama_base_url="http://localhost:11434", llm_model="qwen3:4b-instruct", embedding_model="fake-embedder",
                    search_lexicon="off", search_rewrite_mode="off", search_rerank_mode="off")


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Response(io.BytesIO):
    status = 200


@pytest.fixture
def folders(tmp_path, monkeypatch, fake_embedder):
    """run(script, *arguments) → exit code, with data/ in a temporary folder."""
    raw, processed, index = tmp_path / "data" / "raw", tmp_path / "data" / "processed", tmp_path / "data" / "index"
    fake_embedder.device = "cpu"
    replaced = {
        "RAW_DIR": raw, "PROCESSED_DIR": processed, "INDEX_DIR": index, "MANIFEST_PATH": raw / "sources.json",
        "OUTPUT_PATH": processed / "chunks.jsonl", "load_settings": lambda: SETTINGS, "make_embedder": lambda settings, device: fake_embedder,
    }

    def run(name: str, *arguments: str, **more) -> int:
        module = load(name)
        for attribute, value in {**replaced, **more}.items():
            if hasattr(module, attribute):
                monkeypatch.setattr(module, attribute, value)
        monkeypatch.setattr(sys, "argv", [f"{name}.py", *arguments])
        return module.main()

    run.raw, run.processed, run.index, run.embedder = raw, processed, index, fake_embedder
    return run


@pytest.fixture
def publications_office(monkeypatch):
    """The addresses asked; each answer is the excerpt of the regulation asked."""
    asked = []

    def fake_urlopen(request, timeout):
        asked.append(request.full_url)
        name = "gdpr_sample.xhtml" if "2016R0679" in request.full_url else "ai_act_sample.xhtml"
        text = (FIXTURES / name).read_text(encoding="utf-8")
        celex = request.full_url.rsplit("/", 1)[1].split("-")[0]
        return Response(f"<!-- TEXTE consolidé {celex} -->{text}".encode("utf-8"))

    monkeypatch.setattr("urllib.request.urlopen", fake_urlopen)
    return asked


def test_a_new_user_goes_from_nothing_to_a_search(folders, publications_office, capsys):
    assert folders("download_sources") == 0
    assert publications_office == [
        "https://publications.europa.eu/resource/celex/02016R0679-20160504",
        "https://publications.europa.eu/resource/celex/02024R1689-20260727",
    ]
    capsys.readouterr()

    folders("build_corpus")  # the excerpts do not hold every article: the script must say so, and still write the chunks
    shown = capsys.readouterr().out
    assert "texte perdu au découpage : 0 ligne(s)" in shown and "Les nombres ne correspondent pas" in shown
    chunks = [json.loads(line) for line in (folders.processed / "chunks.jsonl").read_text(encoding="utf-8").splitlines()]
    assert "gdpr:art_37" in {chunk["id"] for chunk in chunks}

    assert folders("build_index") == 0
    assert f"{len(chunks)} chunks indexés" in capsys.readouterr().out

    assert folders("search", "désignation", "délégué", "-k", "2") == 0
    shown = capsys.readouterr().out
    assert "1. score" in shown and "RGPD, article 37" in shown and "3. score" not in shown
    assert "https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:02016R0679-20160504#art_37" in shown


def test_nothing_is_downloaded_nor_computed_twice(folders, publications_office, capsys):
    for name in ("download_sources", "build_corpus", "build_index"):
        folders(name)
    asked, computed = len(publications_office), folders.embedder.calls

    folders("download_sources")
    folders("build_index")

    assert (len(publications_office), folders.embedder.calls) == (asked, computed)
    shown = capsys.readouterr().out
    assert "déjà présent" in shown and "rien à recalculer" in shown


def test_an_anti_robot_page_is_refused_with_the_manual_steps(folders, monkeypatch, capsys):
    monkeypatch.setattr("urllib.request.urlopen", lambda request, timeout: Response("<html>Êtes-vous un robot ?</html>".encode("utf-8")))
    assert folders("download_sources") == 1
    shown = capsys.readouterr().out
    assert "n'est pas le texte consolidé" in shown and "Marche à suivre manuelle" in shown
    assert list(folders.raw.glob("*.xhtml")) == []  # the wrong page is not kept


@pytest.mark.parametrize(
    ("script", "arguments", "advice"),
    [("build_corpus", [], "download_sources.py"), ("build_index", [], "build_corpus.py"), ("search", ["une question"], "build_index.py")],
)
def test_a_forgotten_step_is_named(folders, capsys, script, arguments, advice):
    assert folders(script, *arguments) == 1
    shown = capsys.readouterr().out
    assert "[ERREUR]" in shown and advice in shown


def test_the_search_is_measured_on_a_file_of_questions(folders, publications_office, capsys, tmp_path):
    for name in ("download_sources", "build_corpus", "build_index"):
        folders(name)
    questions = tmp_path / "questions.jsonl"
    rows = [
        {"id": "t01", "question": "Quand la désignation du délégué est-elle obligatoire ?", "expected": ["gdpr:art_37"]},
        {"id": "t02", "question": "Quelle est la recette des crêpes ?", "expected": []},
    ]
    questions.write_text("\n".join(json.dumps(row, ensure_ascii=False) for row in rows), encoding="utf-8")
    capsys.readouterr()

    assert folders("evaluate_retrieval", "--questions", str(questions)) == 0
    shown = capsys.readouterr().out
    assert "hit@5 : 1/1" in shown and "non comptées : t02" in shown

    rows[0]["expected"] = ["gdpr:art_999"]
    questions.write_text(json.dumps(rows[0]), encoding="utf-8")
    assert folders("evaluate_retrieval", "--questions", str(questions)) == 1  # a wrong reference would make the measure meaningless
    assert "Références absentes du corpus : gdpr:art_999" in capsys.readouterr().out


def test_the_environment_check_says_what_to_do_when_ollama_is_stopped(folders, capsys):
    assert folders("check_env", check_ollama=lambda url: OllamaCheck(ok=True, version="0.40.18", models=["bge-m3:latest"])) == 0
    assert "bge-m3" in capsys.readouterr().out
    assert folders("check_env", check_ollama=lambda url: OllamaCheck(ok=False, error="connexion refusée")) == 1
    assert "Lancez l'application Ollama" in capsys.readouterr().out


def test_every_review_of_the_repository_covers_the_questions_answered(folders, capsys):
    """The real files of eval/: a review with a missing question or an unknown verdict would falsify the figures shown."""
    assert folders("review_summary", "--check") == 0
    assert "cohérente(s)" in capsys.readouterr().out
