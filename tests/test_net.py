"""Where a question may go: no redirection is followed, no file is opened, and another computer is never called "this one"."""

import email.message
import io
import urllib.request
import urllib.response

import pytest

from compliance_copilot import net
from compliance_copilot.config import Settings
from compliance_copilot.embeddings import EmbeddingError, OllamaEmbedder
from compliance_copilot.index import search
from compliance_copilot.llm import LLMError, OllamaChatModel, OpenAICompatibleChatModel
from compliance_copilot.privacy import PersonalDataError, check_failure_message

KEY_ENV = "TEST_LLM_API_KEY"
MESSAGES = [{"role": "user", "content": "Qu'est-ce que le RGPD ?"}]
ELSEWHERE = "http://192.168.1.50:11434"


@pytest.fixture
def redirecting(monkeypatch):
    """The network answers every request with a redirection to other.example; the addresses called are recorded."""
    called = []

    def install(code):
        def reply(handler, request):
            called.append(request.full_url)
            headers = email.message.Message()
            headers["Location"] = "http://other.example/elsewhere"
            response = urllib.response.addinfourl(io.BytesIO(b""), headers, request.full_url, code)
            response.msg = "Moved"
            return response

        monkeypatch.setattr(urllib.request.HTTPHandler, "http_open", reply)
        monkeypatch.setattr(urllib.request.HTTPSHandler, "https_open", reply)
        monkeypatch.setenv(KEY_ENV, "not-a-real-key")
        return called

    return install


@pytest.mark.parametrize("code", [301, 302, 303, 307, 308])
def test_no_redirection_is_followed(redirecting, code):
    called = redirecting(code)
    api = OpenAICompatibleChatModel("https://api.example.test/v1", "big-model", KEY_ENV)

    with pytest.raises(LLMError, match="autre adresse"):
        api.generate(MESSAGES)
    with pytest.raises(LLMError, match="autre adresse"):
        api.list_models()
    with pytest.raises(LLMError, match=str(code)):
        OllamaChatModel("http://localhost:11434", "small-model").generate(MESSAGES)
    with pytest.raises(EmbeddingError, match=str(code)):
        OllamaEmbedder("http://localhost:11434", "bge-m3").embed(["Une question"])
    assert called == ["https://api.example.test/v1/chat/completions", "https://api.example.test/v1/models",
                      "http://localhost:11434/api/chat", "http://localhost:11434/api/embed"]  # never other.example


@pytest.mark.parametrize("address", ["file://localhost/C:/secret", "ftp://localhost/x", "localhost:11434", "https://", ""])
def test_only_web_addresses_are_opened(monkeypatch, address):
    monkeypatch.setenv(KEY_ENV, "not-a-real-key")
    monkeypatch.setattr(net, "_opener", lambda: pytest.fail("the address was opened"))

    with pytest.raises(LLMError, match="LLM_API_BASE_URL"):
        OpenAICompatibleChatModel(address, "big-model", KEY_ENV).generate(MESSAGES)
    with pytest.raises(LLMError, match="OLLAMA_BASE_URL"):
        OllamaChatModel(address, "small-model").generate(MESSAGES)
    with pytest.raises(EmbeddingError, match="OLLAMA_BASE_URL"):
        OllamaEmbedder(address, "bge-m3").embed(["Une question"])


@pytest.mark.parametrize("address, here", [
    ("http://localhost:11434", True), ("http://127.0.0.1:11434", True), ("http://127.0.0.2", True), ("http://[::1]:11434", True),
    (ELSEWHERE, False), ("http://ollama.example.test", False), ("http://localhost.example.test", False), ("http://0.0.0.0:11434", False),
])
def test_another_computer_is_never_taken_for_this_one(address, here):
    settings = Settings(ollama_base_url=address, llm_model="small-model", embedding_model="bge-m3")

    assert net.on_this_computer(address) is here
    assert settings.ollama_elsewhere is not here and settings.remote is False  # remote: the API, which changes the search
    assert OllamaEmbedder(address, "bge-m3").remote is not here and OllamaChatModel(address, "small-model").remote is not here


def test_personal_data_is_not_sent_to_ollama_on_another_computer(monkeypatch, index_dir, fake_embedder):
    """Even for a search alone (scripts/search.py), where no model writes an answer."""
    embedder = OllamaEmbedder(ELSEWHERE, fake_embedder.model)
    monkeypatch.setattr(net, "_opener", lambda: pytest.fail("the question was sent"))

    with pytest.raises(PersonalDataError, match="Ollama .192.168.1.50., qui est un autre ordinateur") as error:
        search("Puis-je garder l'adresse jean.dupont@example.org ?", index_dir, embedder)
    assert "jean.dupont" not in str(error.value) and "--backend ollama" not in str(error.value)


def test_a_failed_check_gives_advice_that_works():
    assert "--backend ollama" in check_failure_message("Groq")
    elsewhere = check_failure_message("Ollama (192.168.1.50)")
    assert "--backend ollama" not in elsewhere and "OLLAMA_BASE_URL" in elsewhere
