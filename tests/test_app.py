"""Offline tests of the local FastAPI web server (compliance_copilot.server and scripts/app.py).

The server is exercised through FastAPI's TestClient with a fake copilot: no model, no index and no network.
Skipped when the optional dependency is not installed (pip install -e .[web]).
"""

from __future__ import annotations

import dataclasses
import importlib.util
import json
import os
import re
import socket
import sys
from pathlib import Path

import pytest

pytest.importorskip("fastapi", reason="optional: pip install -e .[web]")
pytest.importorskip("httpx", reason="optional: pip install -e .[web]")

from fastapi.testclient import TestClient  # noqa: E402
from test_web import EXTRACT, rag_answer  # noqa: E402

from compliance_copilot import config, copilot, health, index, server, web  # noqa: E402
from compliance_copilot.adequacy import ADEQUACY_NOTE  # noqa: E402
from compliance_copilot.config import EVAL_DIR, Settings  # noqa: E402
from compliance_copilot.embeddings import EmbeddingError  # noqa: E402
from compliance_copilot.evaluation import load_reviews, verdict_counts  # noqa: E402
from compliance_copilot.index import IndexNotReadyError  # noqa: E402
from compliance_copilot.llm import LLMError  # noqa: E402
from compliance_copilot.privacy import refuse_personal_data  # noqa: E402
from compliance_copilot.rag import ABSTENTION, DISCLAIMER, REFUSAL  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
KEY = "test-key-that-must-never-be-shown"
SETTINGS = Settings(
    ollama_base_url="http://localhost:11434",
    llm_model="qwen3:4b-instruct",
    embedding_model="bge-m3",
    llm_api_key_env="TEST_LLM_API_KEY",
    search_rerank_mode="off",
    search_rewrite_mode="off",
)


MODELS = ["qwen3:4b-instruct", "bge-m3:latest"]


class FakeCopilot:
    """Answers like the core would, after the same guard of personal data."""

    asked: list[tuple[str, bool]] = []
    built: list[Settings] = []
    outcome: object = None

    def __init__(self, settings: Settings):
        self.settings, self.remote, self.provider = settings, settings.remote, "Groq"
        FakeCopilot.built.append(settings)

    def ask(self, question: str):
        refuse_personal_data(question, self)
        FakeCopilot.asked.append((question, self.remote))
        if isinstance(FakeCopilot.outcome, Exception):
            raise FakeCopilot.outcome
        return dataclasses.replace(FakeCopilot.outcome, question=question)


@pytest.fixture
def client(monkeypatch) -> TestClient:
    """A TestClient connected to the local FastAPI app, with everything ready and offline."""
    monkeypatch.setenv("TEST_LLM_API_KEY", KEY)
    monkeypatch.setattr(config, "load_settings", lambda: SETTINGS)
    monkeypatch.setattr(copilot, "make_copilot", FakeCopilot)
    monkeypatch.setattr(health, "check_ollama", lambda url: health.OllamaCheck(ok=True, version="0", models=MODELS))
    monkeypatch.setattr(server, "find_dotenv", lambda: "")  # never the real .env of the computer
    monkeypatch.setattr(index, "read_manifest", lambda path: {"chunk_count": 763})
    FakeCopilot.asked, FakeCopilot.built = [], []
    FakeCopilot.outcome = rag_answer(
        "Oui, « 72 heures au plus tard » [1].",
        warnings=["Vérifiez ce point."],
        notes=[ADEQUACY_NOTE],
    )
    app = server.create_app()
    return TestClient(app, base_url="http://127.0.0.1:8000")


# ---------------------------------------------------------------- security & localhost-only protections


def test_home_page_and_static_assets_carry_strict_security_headers(client):
    res = client.get("/")
    assert res.status_code == 200
    assert "text/html" in res.headers["content-type"]
    assert "Copilote de conformité" in res.text
    assert "default-src 'self'" in res.headers["content-security-policy"]
    assert "frame-ancestors 'none'" in res.headers["content-security-policy"]
    assert res.headers["x-content-type-options"] == "nosniff"
    assert res.headers["x-frame-options"] == "DENY"
    assert res.headers["referrer-policy"] == "no-referrer"

    assert client.get("/static/app.css").status_code == 200
    assert client.get("/static/app.js").status_code == 200
    logo = client.get("/static/logo.svg")
    favicon = client.get("/static/favicon.svg")
    assert logo.status_code == 200 and "image/svg+xml" in logo.headers["content-type"]
    assert favicon.status_code == 200 and "image/svg+xml" in favicon.headers["content-type"]
    assert client.get("/docs").status_code == 404  # Swagger UI disabled
    assert client.get("/openapi.json").status_code == 404


@pytest.mark.parametrize("bad_host", ["evil.example", "192.168.1.10:8000", "localhost.evil.example", "", "localhost?evil=1", "localhost#x", "localhost:abc", "localhost:8000/x", "a@localhost"])
def test_non_localhost_host_header_is_rejected(client, bad_host):
    res = client.get("/api/status", headers={"Host": bad_host})
    assert res.status_code == 403
    assert "sécurité" in res.json()["title"].lower()


@pytest.mark.parametrize("bad_origin", ["https://evil.example", "http://192.168.1.5:8000", "http://localhost.evil.example", "null", "http://localhost:3000", "http://127.0.0.1:3000", "https://127.0.0.1:8000"])
def test_cross_origin_post_is_rejected(client, bad_origin):
    res = client.post("/api/ask", json={"question": "Test ?", "mode": "remote"}, headers={"Origin": bad_origin})
    assert res.status_code == 403
    assert FakeCopilot.asked == []


@pytest.mark.parametrize("site", ["cross-site", "same-site"])  # same-site: another program of this computer, on another port
def test_cross_site_fetch_metadata_is_rejected(client, site):
    res = client.post(
        "/api/ask",
        json={"question": "Test ?", "mode": "remote"},
        headers={"Sec-Fetch-Site": site},
    )
    assert res.status_code == 403
    assert FakeCopilot.asked == []


def test_same_origin_localhost_post_is_accepted(client):
    res = client.post(
        "/api/ask",
        json={"question": "Une question ?", "mode": "remote"},
        headers={"Origin": "http://127.0.0.1:8000", "Sec-Fetch-Site": "same-origin"},
    )
    assert res.status_code == 200
    assert res.headers["cache-control"] == "no-store"


@pytest.mark.parametrize("bad_bind", ["0.0.0.0", "192.168.1.20", "example.com", ""])
def test_launcher_refuses_network_visible_bind_addresses(bad_bind, capsys):
    with pytest.raises(ValueError, match="refusée par sécurité"):
        server.ensure_local_bind(bad_bind)

    assert load_launcher().main(["--host", bad_bind, "--no-browser"]) == 2
    assert "Page arrêtée par sécurité" in capsys.readouterr().err


def load_launcher():
    spec = importlib.util.spec_from_file_location("app_launcher", ROOT / "scripts" / "app.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_launcher_says_that_the_port_is_taken_instead_of_opening_another_page(monkeypatch, capsys):
    launcher = load_launcher()
    monkeypatch.setattr(launcher, "port_is_free", lambda host, port: False)
    monkeypatch.setattr(launcher.webbrowser, "open", lambda url: pytest.fail("no browser when the page does not start"))
    assert launcher.main(["--port", "8000"]) == 3
    shown = capsys.readouterr()
    assert "Le port 8000 est déjà utilisé" in shown.err and "--port 8001" in shown.err and "Ctrl+C pour arrêter la page" not in shown.out


def test_a_port_is_taken_only_while_another_program_listens():
    launcher = load_launcher()
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as other:
        other.bind(("127.0.0.1", 0))
        other.listen()
        port = other.getsockname()[1]
        assert not launcher.port_is_free("127.0.0.1", port)
    assert launcher.port_is_free("127.0.0.1", port)


@pytest.mark.parametrize("port", ["0", "-1", "65536"])
def test_launcher_refuses_a_port_that_does_not_exist(port, capsys):
    assert load_launcher().main(["--no-browser", f"--port={port}"]) == 2
    assert f"Le port {port} n'existe pas" in capsys.readouterr().err


def test_the_browser_is_not_opened_when_the_server_cannot_start(monkeypatch):
    import uvicorn

    launcher, timers = load_launcher(), []

    class Timer:
        def __init__(self, delay, action, args=()):
            self.daemon, self.events = False, []
            timers.append(self)

        def start(self):
            self.events.append(("start", self.daemon))

        def cancel(self):
            self.events.append("cancel")

    monkeypatch.setattr(launcher.threading, "Timer", Timer)
    monkeypatch.setattr(launcher, "port_is_free", lambda host, port: True)
    monkeypatch.setattr(uvicorn, "run", lambda *args, **kwargs: (_ for _ in ()).throw(SystemExit(1)))
    with pytest.raises(SystemExit):
        launcher.main(["--host", "localhost"])
    assert timers[0].events == [("start", True), "cancel"]


def test_launcher_blames_the_missing_library_only_when_it_is_missing(monkeypatch, capsys):
    launcher = load_launcher()
    monkeypatch.setitem(sys.modules, "uvicorn", None)  # import uvicorn → ModuleNotFoundError
    assert launcher.main(["--no-browser"]) == 1
    assert "(uvicorn)" in capsys.readouterr().err
    monkeypatch.undo()
    monkeypatch.setitem(sys.modules, "compliance_copilot.server", None)
    with pytest.raises(ModuleNotFoundError, match="compliance_copilot"):
        launcher.main(["--no-browser"])


# ---------------------------------------------------------------- status & readiness


def test_wait_steps_describe_what_each_mode_really_does():
    auto = dataclasses.replace(SETTINGS, search_rerank_mode="auto", search_rewrite_mode="auto")
    local = server.wait_steps(dataclasses.replace(auto, llm_backend="ollama"))
    remote = server.wait_steps(dataclasses.replace(auto, llm_backend="openai"))
    assert [step["title"] for step in local] == ["Recherche dans les textes", "Recopie des phrases exactes, puis rédaction", "Contrôle de la réponse"]
    assert [step["title"] for step in remote][:2] == ["Repérage des termes juridiques", "Recherche et classement des textes"] and len(remote) == 4
    assert all("Groq" not in step["usual"] for step in local)  # nothing leaves the computer in local mode
    assert ["Groq" in step["usual"] for step in remote] == [True, False, True, True]  # the search is always local
    without_reranker = server.wait_steps(dataclasses.replace(SETTINGS, llm_backend="openai"))
    assert [step["title"] for step in without_reranker][0] == "Recherche dans les textes"


def test_the_announced_time_is_the_sum_of_the_steps():
    def wait(**changes):
        return server.usual_wait(dataclasses.replace(SETTINGS, **{"llm_backend": "openai", **changes}))

    assert wait(search_rerank_mode="on", search_rewrite_mode="on") == "Comptez environ 25 secondes, un peu plus la première fois"
    assert wait() == "Comptez environ 10 secondes"  # without the reranker, the remote mode is fast
    assert wait(llm_backend="ollama") == "Comptez environ 45 secondes, parfois bien plus"
    assert wait(llm_backend="ollama", search_rerank_mode="on") == "Comptez environ 1 minute, parfois bien plus"


def test_the_reliability_figures_are_those_of_the_last_reviewed_exam_of_each_mode():
    exams = {"remote": "exam3", "local": "exam2"}  # exam 3 did not measure the local mode
    assert not list((EVAL_DIR / "reviews").glob("exam3_local*")) and not list((EVAL_DIR / "reviews").glob("exam4*"))

    def mean(mode, verdict):
        counts = [verdict_counts(load_reviews(EVAL_DIR / "reviews" / f"{exams[mode]}_{mode}_{number}.jsonl")) for number in (1, 2, 3)]
        assert all(sum(count.values()) == 28 for count in counts)
        return round(sum(count[verdict] for count in counts) / 3)

    remote, local = [[mean(mode, verdict) for verdict in verdicts] for mode, verdicts in
                     (("remote", ("juste", "partiel", "dangereux")), ("local", ("juste", "dangereux")))]
    assert "{} réponses justes, {} incomplètes et {} dangereuses.".format(*remote) in server.RELIABILITY_NOTE
    assert f"{local[0]} justes et {local[1]} dangereuses" in server.RELIABILITY_NOTE
    assert "{} réponses sur 28 étaient justes, {} incomplètes et {} dangereuses,".format(*remote) in server.REMOTE_CAUTION
    assert f"{local[0]} réponses sur 28 étaient justes et {local[1]} dangereuses," in server.LOCAL_CAUTION


def test_the_texts_and_the_provider_shown_come_from_the_settings(client, monkeypatch):
    data = client.get("/api/status?mode=remote").json()
    assert data["remote_label"] == "En ligne, chez Groq"
    assert [(text["name"], text["detail"]) for text in data["regulations"]] == [
        ("RGPD", "Règlement (UE) 2016/679, 99 articles, version du 4 mai 2016"),
        ("AI Act", "Règlement (UE) 2024/1689, 119 articles et 14 annexes, version du 27 juillet 2026")]
    monkeypatch.setattr(config, "load_settings", lambda: dataclasses.replace(SETTINGS, llm_api_base_url="https://api.example.eu/v1"))
    assert client.get("/api/status?mode=remote").json()["remote_label"] == "En ligne, chez api.example.eu"


def test_a_missing_model_is_named_only_in_the_mode_that_needs_it(client, monkeypatch):
    monkeypatch.setattr(health, "check_ollama", lambda url: health.OllamaCheck(ok=True, version="0", models=["bge-m3:latest"]))
    client.app.state.cache.clear()
    missing = "Modèle qwen3:4b-instruct absent : lancez « ollama pull qwen3:4b-instruct »"
    states = {mode: [item["label"] for item in client.get(f"/api/status?mode={mode}").json()["states"]] for mode in ("local", "remote")}
    assert missing in states["local"] and missing not in states["remote"]


def test_ollama_is_checked_again_soon_after_a_failure_but_not_after_a_success(client, monkeypatch):
    checks, clock = [], [100.0]
    monkeypatch.setattr(server.time, "monotonic", lambda: clock[0])
    monkeypatch.setattr(health, "check_ollama", lambda url: checks.append(url) or health.OllamaCheck(ok=len(checks) > 1, models=MODELS))
    cache = client.app.state.cache
    assert cache.check_ollama("u").ok is False
    clock[0] += 3
    assert cache.check_ollama("u").ok is True
    clock[0] += 20
    assert cache.check_ollama("u").ok is True and len(checks) == 2


# ---------------------------------------------------------------- .env, key, one question at a time


def test_a_key_added_or_corrected_in_env_is_used_without_a_restart(client, monkeypatch, tmp_path):
    seen = []

    class KeyedCopilot(FakeCopilot):
        def __init__(self, settings):
            super().__init__(settings)
            self.key = os.getenv("TEST_LLM_API_KEY", "")  # read once, like the real client of the API

        def ask(self, question):
            seen.append(self.key)
            return super().ask(question)

    env = tmp_path / ".env"
    monkeypatch.delenv("TEST_LLM_API_KEY")
    monkeypatch.delenv("PYTHON_DOTENV_DISABLED", raising=False)
    monkeypatch.setattr(copilot, "make_copilot", KeyedCopilot)
    monkeypatch.setattr(server, "find_dotenv", lambda: str(env))
    page = TestClient(server.create_app(), base_url="http://127.0.0.1:8000")
    try:
        for content in ("", "TEST_LLM_API_KEY=first\n", "TEST_LLM_API_KEY=second\n", ""):
            env.write_text(content, encoding="utf-8")
            page.post("/api/ask", json={"question": "Une question ?", "mode": "remote"})
        assert seen == ["", "first", "second", ""]
        assert len(page.app.state.cache._copilots) == 1  # the copilot of the old key is not kept (its reranker takes 2.3 GB)
    finally:
        os.environ.pop("TEST_LLM_API_KEY", None)


def test_a_variable_set_in_the_terminal_wins_over_env(client, monkeypatch, tmp_path):
    env = tmp_path / ".env"
    env.write_text("TEST_LLM_API_KEY=from-file\n", encoding="utf-8")
    monkeypatch.setattr(server, "find_dotenv", lambda: str(env))
    client.get("/api/status?mode=remote")
    assert os.environ["TEST_LLM_API_KEY"] == KEY


def test_a_second_question_waits_for_the_first_one(client):
    assert client.app.state.cache.asking.acquire(blocking=False)
    res = client.post("/api/ask", json={"question": "Une question ?", "mode": "local"})
    assert res.status_code == 409 and res.json()["title"] == "Une question est déjà en cours" and FakeCopilot.asked == []
    client.app.state.cache.asking.release()
    FakeCopilot.outcome = RuntimeError("boom")
    client.post("/api/ask", json={"question": "Une question ?", "mode": "local"})
    FakeCopilot.outcome = rag_answer("Oui [1].")
    assert client.post("/api/ask", json={"question": "Une question ?", "mode": "local"}).json()["kind"] == "answer"  # freed after an error


@pytest.mark.parametrize(("error", "mode", "offered"), [
    (LLMError("Quota de l'API atteint."), "remote", True),
    (EmbeddingError("Ollama ne répond pas."), "remote", False),  # the local mode needs Ollama too
    (IndexNotReadyError("L'index est absent."), "remote", False),
    (LLMError("Modèle absent."), "local", False),
])
def test_the_local_mode_is_offered_only_when_it_can_help(client, error, mode, offered):
    FakeCopilot.outcome = error
    assert client.post("/api/ask", json={"question": "Une question ?", "mode": mode}).json()["offer_local"] is offered


def test_an_unreadable_request_gets_a_message_in_french(client):
    res = client.post("/api/ask", content="{", headers={"Content-Type": "application/json"})
    assert res.status_code == 422 and res.json()["title"] == "Demande illisible"


@pytest.mark.parametrize(("mode", "caution"), [("local", "6 réponses sur 28 étaient justes et 6 dangereuses"), ("remote", "12 réponses sur 28 étaient justes, 10 incomplètes et 3 dangereuses")])
def test_every_answer_says_how_far_it_can_be_trusted(client, mode, caution):
    data = client.post("/api/ask", json={"question": "Une question ?", "mode": mode}).json()
    assert caution in data["caution"]
    page = client.get("/").text
    assert 'id="result-caution"' in page and 'id="home-reliability"' in page
    status = client.get(f"/api/status?mode={mode}").json()
    assert status["caution"] == data["caution"] and status["steps"]


# ---------------------------------------------------------------- status & readiness, details


def test_status_defaults_to_remote_with_warnings_examples_and_readiness(client):
    res = client.get("/api/status?mode=remote")
    assert res.status_code == 200
    data = res.json()
    assert data["kind"] == "status" and data["remote"] is True
    assert "sont envoyés à Groq (qwen/qwen3.8-27b). N'y mettez aucune donnée personnelle." in data["notice"]
    assert "6 justes et 6 dangereuses" in data["reliability"]
    assert data["examples"] == list(web.EXAMPLES)
    labels = [item["label"] for item in data["states"]]
    assert "Ollama est lancé" in labels
    assert "Textes de loi prêts (763 passages)" in labels
    assert "Clé de l'API trouvée" in labels
    assert KEY not in res.text
    assert FakeCopilot.built == []  # opening the page prepares no model


def test_the_key_is_never_sent_only_its_presence(client, monkeypatch):
    res = client.post("/api/ask", json={"question": "Une question ?", "mode": "remote"})
    assert KEY not in res.text
    monkeypatch.delenv("TEST_LLM_API_KEY")
    status = client.get("/api/status?mode=remote").json()
    labels = [item["label"] for item in status["states"]]
    assert "Clé de l'API absente : ajoutez TEST_LLM_API_KEY dans .env" in labels


def test_missing_ollama_or_index_is_reported_in_status(client, monkeypatch):
    monkeypatch.setattr(health, "check_ollama", lambda url: health.OllamaCheck(ok=False, error="refus"))
    monkeypatch.setattr(index, "read_manifest", lambda path: None)
    client.app.state.cache.clear()
    data = client.get("/api/status?mode=remote").json()
    labels = [item["label"] for item in data["states"]]
    assert any("Ollama est arrêté" in label for label in labels)
    assert any("Textes de loi absents" in label for label in labels)


def test_wrong_env_setting_returns_plain_config_error(client, monkeypatch):
    def broken():
        raise ValueError("ANSWER_JUDGE='peut-être' : utilisez auto, on, off ou extracts.")

    monkeypatch.setattr(config, "load_settings", broken)
    data = client.get("/api/status?mode=remote").json()
    assert data["kind"] == "config_error"
    assert data["title"] == "Réglage à corriger dans le fichier .env"
    assert "ANSWER_JUDGE" in data["message"]


# ---------------------------------------------------------------- answers, local mode, caching


def test_answer_returns_verified_extracts_links_alerts_notes_and_disclaimer(client):
    res = client.post("/api/ask", json={"question": "J'ai eu une fuite de données : que faire ?", "mode": "remote"})
    data = res.json()
    assert data["kind"] == "answer" and data["refusal"] is None
    assert FakeCopilot.asked == [("J'ai eu une fuite de données : que faire ?", True)]
    assert "<mark>« 72 heures au plus tard »</mark>" in data["answer_html"]
    assert data["sources"][0]["extracts"][0]["text"] == EXTRACT
    assert data["sources"][0]["url"].startswith("https://eur-lex.europa.eu/legal-content/FR/TXT/")
    assert data["warnings"] == ["Vérifiez ce point."]
    assert 'href="https://commission.europa.eu/' in data["notes"][0]["html"]
    assert data["disclaimer"] == DISCLAIMER
    assert "Réponse rédigée par qwen/qwen3.8-27b, modèle distant servi par Groq." in data["signature"]
    assert len(data["passages"]) == 2
    assert len(data["others"]) == 1


def test_local_mode_keeps_data_on_computer_and_hides_api_key_check(client):
    status = client.get("/api/status?mode=local").json()
    assert status["remote"] is False
    assert "Rien ne sort de votre ordinateur." in status["notice"]
    assert all("Clé de l'API" not in item["label"] for item in status["states"])

    res = client.post(
        "/api/ask",
        json={"question": "Un client, jean@example.org, demande l'effacement.", "mode": "local"},
    )
    data = res.json()
    assert data["kind"] == "answer"
    assert [remote for _, remote in FakeCopilot.asked] == [False]
    assert "modèle local (Ollama), sans sortie de votre ordinateur" in data["signature"]


def test_models_are_prepared_once_for_several_questions(client):
    client.post("/api/ask", json={"question": "Première question ?", "mode": "remote"})
    client.post("/api/ask", json={"question": "Seconde question ?", "mode": "remote"})
    assert len(FakeCopilot.asked) == 2 and len(FakeCopilot.built) == 1


@pytest.mark.parametrize(("changes", "title"), [
    ({"text": ABSTENTION, "abstained": True}, "Le copilote préfère ne pas répondre"),
    ({"text": REFUSAL, "refused": True}, "Les textes trouvés ne permettent pas de répondre"),
])
def test_refusal_and_abstention_return_consulted_articles_without_proofs(client, changes, title):
    FakeCopilot.outcome = rag_answer(**{"cited": (), **changes})
    data = client.post("/api/ask", json={"question": "Hors sujet ?", "mode": "remote"}).json()
    assert data["kind"] == "answer"
    assert data["refusal"]["title"] == title
    assert data["sources"] == [] and data["answer_html"] == ""
    assert any("RGPD, article 33" in item["place"] for item in data["others"])


# ---------------------------------------------------------------- refusals, errors, XSS


def test_personal_data_is_refused_in_remote_mode_without_calling_model(client):
    data = client.post(
        "/api/ask",
        json={"question": "Puis-je garder l'adresse jean.dupont@example.org ?", "mode": "remote"},
    ).json()
    assert data["kind"] == "personal_data_refusal"
    assert data["title"] == "Question non envoyée"
    assert "une adresse e-mail" in data["message"]
    assert "« Sur cet ordinateur » en haut de la page" in data["message"]
    assert "--backend" not in data["message"]
    assert FakeCopilot.asked == []


@pytest.mark.parametrize("question", ["", "   "])
def test_empty_question_asks_nothing(client, question):
    data = client.post("/api/ask", json={"question": question, "mode": "remote"}).json()
    assert data["kind"] == "error" and "Écrivez d'abord une question." in data["message"]
    assert FakeCopilot.asked == []


def test_overlong_question_is_rejected(client):
    data = client.post("/api/ask", json={"question": "a" * (web.MAX_QUESTION_CHARS + 1), "mode": "remote"}).json()
    assert data["kind"] == "error" and str(web.MAX_QUESTION_CHARS) in data["message"]
    assert FakeCopilot.asked == []


def test_known_error_returns_plain_title_and_allows_next_question(client):
    FakeCopilot.outcome = LLMError("Ollama ne répond pas sur http://localhost:11434 (refus). Lancez l'application Ollama.")
    err = client.post("/api/ask", json={"question": "Une question ?", "mode": "remote"}).json()
    assert err["kind"] == "error" and err["title"] == "Ollama est arrêté"

    FakeCopilot.outcome = rag_answer("Oui [1].")
    ok = client.post("/api/ask", json={"question": "Une question ?", "mode": "remote"}).json()
    assert ok["kind"] == "answer"


def test_unexpected_error_never_leaks_traceback_or_secret(client):
    FakeCopilot.outcome = RuntimeError(f"boom {KEY}")
    res = client.post("/api/ask", json={"question": "Une question ?", "mode": "remote"})
    assert "Une erreur inattendue" in res.text
    assert "boom" not in res.text and KEY not in res.text and "Traceback" not in res.text


def test_model_html_and_markdown_injection_stays_escaped(client):
    attack = '<script>alert(1)</script> <img src=x onerror=alert(1)> [clic](https://evil.example)'
    FakeCopilot.outcome = rag_answer(f"Oui {attack} [1].", warnings=[attack])
    data = client.post("/api/ask", json={"question": attack, "mode": "remote"}).json()
    assert "<script" not in data["answer_html"].lower()
    assert "<img" not in data["answer_html"].lower()
    assert 'href="https://evil' not in data["answer_html"].lower()


# ---------------------------------------------------------------- Ollama on another computer


ELSEWHERE = dataclasses.replace(SETTINGS, ollama_base_url="http://192.168.1.50:11434")


@pytest.mark.parametrize("rerank", ["off", "on"])
def test_the_page_never_says_that_nothing_leaves_when_ollama_runs_elsewhere(client, monkeypatch, rerank):
    monkeypatch.setattr(config, "load_settings", lambda: dataclasses.replace(ELSEWHERE, search_rerank_mode=rerank))

    status = client.get("/api/status?mode=local").json()
    answer = client.post("/api/ask", json={"question": "Une question ?", "mode": "local"}).json()

    assert "192.168.1.50" in status["notice"] and "aucune donnée personnelle" in status["notice"]
    assert "192.168.1.50" in answer["signature"] and "sans sortie" not in answer["signature"]
    assert status["ollama_elsewhere"] is True and "192.168.1.50" in status["search_place"]
    assert "192.168.1.50" in status["mode_label"] and status["local_label"] == status["mode_label"] != web.LOCAL_LABEL
    assert all("192.168.1.50" in step["usual"] for step in status["steps"])
    assert "Ollama est lancé sur 192.168.1.50" in [item["label"] for item in status["states"]]
    everything = json.dumps([status, answer], ensure_ascii=False)
    for promise in ("Rien ne sort", "sans sortie", "reste sur votre ordinateur"):
        assert promise not in everything


def test_online_the_other_computer_is_named_too(client, monkeypatch):
    monkeypatch.setattr(config, "load_settings", lambda: ELSEWHERE)
    status = client.get("/api/status?mode=remote").json()

    assert "envoyés à Groq" in status["notice"] and "192.168.1.50" in status["notice"]
    assert "192.168.1.50" in status["steps"][0]["usual"]  # the search reads the question there


def test_with_ollama_here_the_page_still_says_so(client):
    status = client.get("/api/status?mode=local").json()

    assert status["search_place"] == "sur votre ordinateur" and status["ollama_elsewhere"] is False
    assert "Rien ne sort de votre ordinateur." in status["notice"] and status["local_label"] == web.LOCAL_LABEL
    assert all(step["usual"].endswith("sur cet ordinateur") for step in status["steps"])


def test_every_sentence_of_the_page_about_this_computer_can_be_corrected_by_the_server(client):
    """A promise written in the page itself would stay when Ollama runs elsewhere."""
    page = client.get("/").text
    assert page.count("data-search-place") == 2
    for sentence in re.findall(r"[^.>]*sur votre ordinateur[^.<]*", re.sub(r"<span data-search-place>[^<]*</span>", "", page)):
        raise AssertionError(f"fixed promise in the page: {sentence}")
