"""Offline tests of the web page (scripts/app.py) with Streamlit's AppTest and a fake copilot: the page is really run,
but no model, no index and no network. Skipped when the optional dependency is not installed (pip install -e .[web])."""

import dataclasses
import tomllib
from pathlib import Path

import pytest

pytest.importorskip("streamlit", reason="optional: pip install -e .[web]")

import streamlit as st  # noqa: E402
from streamlit.testing.v1 import AppTest  # noqa: E402
from test_web import EXTRACT, rag_answer  # noqa: E402

from compliance_copilot import config, copilot, health, index, web  # noqa: E402
from compliance_copilot.config import Settings  # noqa: E402
from compliance_copilot.llm import LLMError  # noqa: E402
from compliance_copilot.privacy import refuse_personal_data  # noqa: E402
from compliance_copilot.rag import ABSTENTION, DISCLAIMER, REFUSAL  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
KEY = "test-key-that-must-never-be-shown"
SETTINGS = Settings(ollama_base_url="http://localhost:11434", llm_model="qwen3:4b-instruct", embedding_model="bge-m3",
                    llm_api_key_env="TEST_LLM_API_KEY", search_rerank_mode="off", search_rewrite_mode="off")


class FakeCopilot:
    """Answers like the core would, after the same guard of the personal data (the first thing rag.answer_question does)."""

    asked: list[tuple[str, bool]] = []  # the questions that passed the guard, and whether the mode was remote
    built: list[Settings] = []
    outcome: object = None  # the answer to return, or the error to raise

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
def page(monkeypatch):
    """A function that opens the page, with everything ready: Ollama, the index and the key."""
    monkeypatch.chdir(ROOT)  # where .streamlit/config.toml is read
    monkeypatch.setenv("TEST_LLM_API_KEY", KEY)
    monkeypatch.setattr(config, "load_settings", lambda: SETTINGS)
    monkeypatch.setattr(copilot, "make_copilot", FakeCopilot)
    monkeypatch.setattr(health, "check_ollama", lambda url: health.OllamaCheck(ok=True, version="0"))
    monkeypatch.setattr(index, "read_manifest", lambda path: {"chunk_count": 763})
    FakeCopilot.asked, FakeCopilot.built = [], []
    FakeCopilot.outcome = rag_answer("Oui, « 72 heures au plus tard » [1].", warnings=["Vérifiez ce point."])
    st.cache_resource.clear()
    st.cache_data.clear()

    def open_page() -> AppTest:
        app = AppTest.from_file(str(ROOT / "scripts" / "app.py"), default_timeout=30).run()
        assert not app.exception
        return app

    return open_page


def shown(app: AppTest) -> str:
    """Everything the page displays, as one text."""
    pieces = []
    for element in app:
        proto = getattr(element, "proto", None)
        pieces += [str(getattr(proto, name, "")) for name in ("body", "label", "placeholder", "text")]
        pieces += [str(caption) for caption in getattr(proto, "captions", [])]
    return "\n".join(pieces)


def ask(app: AppTest, question: str) -> AppTest:
    app.text_area(key="question").input(question)
    app = next(button for button in app.button if button.label == "Poser la question").click().run()
    assert not app.exception
    return app


# ---------------------------------------------------------------- first view


def test_the_page_opens_in_remote_mode_with_its_warnings_and_three_examples(page):
    app = page()
    text = shown(app)
    assert app.radio(key="mode").value == web.REMOTE_LABEL
    assert "sont envoyés à Groq (qwen/qwen3.8-27b). N'y mettez aucune donnée personnelle." in text
    assert "Démo hors ligne : réponses peu fiables." in text and "6 justes et 6 dangereuses" in text
    assert all(example in text for example in web.EXAMPLES)
    assert "Ollama est lancé" in text and "763 passages" in text
    assert FakeCopilot.built == []  # opening the page prepares no model and sends nothing


def test_the_key_is_never_shown_only_its_presence(page, monkeypatch):
    app = ask(page(), "Une question ?")
    assert "Clé de l&#x27;API trouvée" in shown(app) and KEY not in shown(app)
    monkeypatch.delenv("TEST_LLM_API_KEY")
    assert "Clé de l&#x27;API absente : ajoutez TEST_LLM_API_KEY dans .env" in shown(page())


def test_the_configuration_keeps_the_page_on_this_computer_without_telemetry():
    settings = tomllib.loads((ROOT / ".streamlit" / "config.toml").read_text(encoding="utf-8"))
    assert settings["server"]["address"] == "localhost"
    assert settings["server"]["allowedHosts"] == ["localhost", "127.0.0.1"]
    assert settings["browser"]["gatherUsageStats"] is False
    assert settings["client"]["showErrorDetails"] == "none"


def test_the_page_stops_when_it_could_be_reached_from_the_network(page, monkeypatch):
    read = st.get_option
    monkeypatch.setattr(st, "get_option", lambda name: "0.0.0.0" if name == "server.address" else read(name))
    app = page()
    assert "Page arrêtée par sécurité" in shown(app) and not app.text_area and not app.button


# ---------------------------------------------------------------- answers


def test_an_answer_comes_with_its_extract_its_link_its_alerts_and_the_legal_warning(page):
    app = ask(page(), "J'ai eu une fuite de données : que faire ?")
    text = shown(app)
    assert FakeCopilot.asked == [("J'ai eu une fuite de données : que faire ?", True)]
    assert "<mark>« 72 heures au plus tard »</mark>" in text and f"<mark>{EXTRACT}</mark>" in text
    assert "https://eur-lex.europa.eu/legal-content/FR/TXT/" in text and "Lire l&#x27;article sur EUR-Lex" in text
    assert "Un point à vérifier" in text and "Vérifiez ce point." in text
    assert web.escape(DISCLAIMER) in text
    assert "Réponse rédigée par qwen/qwen3.8-27b, modèle distant servi par Groq." in text
    assert not app.text_area(key="question").disabled  # the page is unlocked again


def test_an_example_is_asked_in_one_click_and_stays_in_the_field(page):
    app = page()
    app = next(button for button in app.button if button.label == web.EXAMPLES[1]).click().run()
    assert FakeCopilot.asked == [(web.EXAMPLES[1], True)] and app.text_area(key="question").value == web.EXAMPLES[1]
    assert web.EXAMPLES[0] not in [button.label for button in app.button]  # the answer took the place of the examples


def test_the_local_mode_is_a_choice_and_says_that_nothing_leaves_the_computer(page):
    app = page()
    app.radio(key="mode").set_value(web.LOCAL_LABEL).run()
    assert "Rien ne sort de votre ordinateur." in shown(app) and "Clé de l&#x27;API" not in shown(app)
    app = ask(app, "Un client, jean@example.org, demande l'effacement.")  # allowed here: nothing is sent
    assert [remote for _, remote in FakeCopilot.asked] == [False]
    assert "modèle local (Ollama), sans sortie de votre ordinateur" in shown(app)


def test_the_models_are_prepared_once_for_several_questions(page):
    app = ask(page(), "Première question ?")
    ask(app, "Seconde question ?")
    assert len(FakeCopilot.asked) == 2 and len(FakeCopilot.built) == 1


@pytest.mark.parametrize(("changes", "title"), [
    ({"text": ABSTENTION, "abstained": True}, "Le copilote préfère ne pas répondre"),
    ({"text": REFUSAL, "refused": True}, "Les textes trouvés ne permettent pas de répondre"),
])
def test_a_refusal_shows_the_articles_that_were_read(page, changes, title):
    FakeCopilot.outcome = rag_answer(**{"cited": (), **changes})
    app = ask(page(), "Une question hors sujet ?")
    assert title in shown(app) and app.expander[0].label == "Articles lus"
    assert "RGPD, article 33" in shown(app)


def test_the_passages_appear_on_demand_without_asking_again(page):
    app = ask(page(), "Une question ?")
    assert "Passages donnés au modèle" not in [expander.label for expander in app.expander]
    app.toggle(key="show_passages").set_value(True).run()
    assert "Passages donnés au modèle" in [expander.label for expander in app.expander]
    assert len(FakeCopilot.asked) == 1


# ---------------------------------------------------------------- refusals and errors


def test_personal_data_is_refused_in_remote_mode_with_the_words_of_the_page(page):
    app = ask(page(), "Puis-je garder l'adresse jean.dupont@example.org ?")
    text = shown(app)
    assert "Question non envoyée" in text and "une adresse e-mail" in text and "« Sur cet ordinateur » à gauche" in text
    assert "--backend" not in text and FakeCopilot.asked == []


@pytest.mark.parametrize("question", ["", "   "])
def test_an_empty_question_asks_nothing(page, question):
    app = ask(page(), question)
    assert "Écrivez d&#x27;abord une question." in shown(app) and FakeCopilot.asked == []


def test_a_known_error_says_what_happened_and_what_to_do(page):
    FakeCopilot.outcome = LLMError("Ollama ne répond pas sur http://localhost:11434 (refus). Lancez l'application Ollama.")
    app = ask(page(), "Une question ?")
    assert "Ollama est arrêté" in shown(app) and "Lancez l&#x27;application Ollama." in shown(app)
    FakeCopilot.outcome = rag_answer("Oui [1].")
    assert "Ce que dit la loi" in shown(ask(app, "Une question ?"))  # the next question works again


def test_an_unexpected_error_shows_no_detail_on_the_page(page):
    FakeCopilot.outcome = RuntimeError(f"boom {KEY}")
    text = shown(ask(page(), "Une question ?"))
    assert "Une erreur inattendue" in text and "boom" not in text and KEY not in text and "Traceback" not in text


def test_an_unexpected_error_outside_the_answer_is_said_in_french_too(page, monkeypatch):
    def broken(path):
        raise RuntimeError(f"boom {KEY}")

    monkeypatch.setattr(index, "read_manifest", broken)
    app = page()  # no exception shown by Streamlit itself
    assert "Une erreur inattendue" in shown(app) and "boom" not in shown(app) and KEY not in shown(app)


def test_an_error_written_by_an_api_stays_plain_text(page):
    FakeCopilot.outcome = LLMError('L\'API a renvoyé : ![x](https://evil.example/x.png) <img src="https://evil.example/y.png">')
    app = ask(page(), "Une question ?")
    assert '<img' not in shown(app) and not app.error  # shown as escaped HTML, never as Markdown


def test_ollama_or_the_index_missing_is_visible_before_asking(page, monkeypatch):
    monkeypatch.setattr(health, "check_ollama", lambda url: health.OllamaCheck(ok=False, error="refus"))
    monkeypatch.setattr(index, "read_manifest", lambda path: None)
    text = shown(page())
    assert "Ollama est arrêté" in text and "Textes de loi absents" in text


def test_a_wrong_value_in_the_env_file_is_explained(page, monkeypatch):
    def refuse():
        raise ValueError("ANSWER_JUDGE='peut-être' : utilisez auto, on, off ou extracts.")

    monkeypatch.setattr(config, "load_settings", refuse)
    app = page()
    assert "Réglage à corriger dans le fichier .env" in shown(app) and "ANSWER_JUDGE" in shown(app) and not app.text_area
