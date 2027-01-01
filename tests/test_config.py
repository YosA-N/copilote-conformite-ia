"""The values of .env: read once, with a clear message in French when one cannot be used."""

import pytest

from compliance_copilot import cli, config
from compliance_copilot.config import SettingsError, load_settings

VARIABLES = ["OLLAMA_BASE_URL", "LLM_MODEL", "EMBEDDING_MODEL", "INDEX_EMBEDDING_DEVICE", "QUERY_EMBEDDING_DEVICE", "LLM_NUM_CTX",
             "LLM_NUM_GPU", "LLM_TEMPERATURE", "LLM_MAX_TOKENS", "SEARCH_MODE", "SEARCH_LEXICON", "SEARCH_MAX_PER_ARTICLE", "SEARCH_K",
             "SEARCH_FIRST_PARAGRAPH", "SEARCH_RERANK", "SEARCH_RERANK_CANDIDATES", "SEARCH_REWRITE", "RERANKER_MODEL", "ANSWER_JUDGE",
             "LLM_BACKEND", "LLM_API_BASE_URL", "LLM_API_MODEL", "LLM_API_KEY_ENV", "LLM_API_REASONING_EFFORT"]


@pytest.fixture(autouse=True)
def no_env_file(monkeypatch):
    monkeypatch.setattr(config, "load_dotenv", lambda: None)
    for name in VARIABLES:
        monkeypatch.delenv(name, raising=False)


def test_without_env_the_settings_are_those_of_the_measures():
    settings = load_settings()

    assert (settings.llm_num_ctx, settings.llm_num_gpu, settings.llm_temperature, settings.llm_max_tokens) == (8192, 99, 0.1, 2000)
    assert (settings.search_mode, settings.search_lexicon, settings.search_k, settings.search_max_per_article) == ("vector", "all", 5, 2)
    assert settings.search_first_paragraph is True and settings.search_rerank_candidates == 20
    assert (settings.index_embedding_device, settings.query_embedding_device, settings.llm_backend) == ("gpu", "cpu", "ollama")


def test_an_empty_value_is_the_default_except_where_empty_has_a_meaning(monkeypatch):
    default = load_settings()
    for name in VARIABLES:
        monkeypatch.setenv(name, "")
    empty = load_settings()

    assert empty.llm_num_gpu is None and empty.search_max_per_article is None  # let Ollama choose; no limit
    assert {k for k, v in vars(empty).items() if v != getattr(default, k)} == {"llm_num_gpu", "search_max_per_article"}


@pytest.mark.parametrize("name, value, advice", [
    ("LLM_NUM_CTX", "8k", "nombre entier"), ("LLM_NUM_CTX", "0", "au moins 1"), ("LLM_NUM_GPU", "toutes", "nombre entier"),
    ("LLM_TEMPERATURE", "0,1", "0.1"), ("LLM_TEMPERATURE", "nan", "0.1"), ("LLM_MAX_TOKENS", "-5", "au moins 1"), ("SEARCH_K", "0", "au moins 1"),
    ("SEARCH_MODE", "vecteur", "vector ou hybrid"), ("SEARCH_LEXICON", "tout", "off, keywords ou all"),
    ("SEARCH_FIRST_PARAGRAPH", "peut-être", "on ou off"), ("QUERY_EMBEDDING_DEVICE", "cuda", "gpu ou cpu"),
    ("LLM_BACKEND", "groq", "ollama ou openai"), ("SEARCH_RERANK", "parfois", "auto, on ou off"),
])
def test_a_wrong_value_names_its_variable_and_says_what_to_write(monkeypatch, name, value, advice):
    monkeypatch.setenv(name, value)

    with pytest.raises(SettingsError) as error:
        load_settings()
    assert name in str(error.value) and value in str(error.value) and advice in str(error.value)


def test_the_scripts_show_the_message_instead_of_a_python_error(monkeypatch, capsys):
    monkeypatch.setenv("SEARCH_K", "cinq")

    assert cli.run(lambda: load_settings() and 0) == 1
    shown = capsys.readouterr().out
    assert shown.startswith("[ERREUR] SEARCH_K") and "Traceback" not in shown
    assert cli.run(lambda: 2) == 2


@pytest.mark.parametrize("written, used", [
    ("http://localhost:11434", "http://127.0.0.1:11434"), ("http://LOCALHOST:11434/", "http://127.0.0.1:11434"),
    ("http://localhost", "http://127.0.0.1"), ("http://[::1]:11434", "http://[::1]:11434"),
    ("http://192.168.1.50:11434", "http://192.168.1.50:11434"), ("http://localhost.example.test:11434", "http://localhost.example.test:11434"),
    ("", "http://127.0.0.1:11434"),
])
def test_localhost_is_written_as_the_address_where_ollama_listens(monkeypatch, written, used):
    """Windows tries ::1 first and loses 2 s at each call; another computer is never touched."""
    monkeypatch.setenv("OLLAMA_BASE_URL", written)

    settings = load_settings()
    assert settings.ollama_base_url == used
    assert settings.ollama_elsewhere is ("192.168" in written or "example" in written)
