"""Offline tests for the copilot shared by ask.py, answer_questions.py and the web page: what is measured in eval/
is what every entry point shows, because the settings are passed to the core in one place only."""

import dataclasses
import inspect
from pathlib import Path

import pytest
from conftest import FakeChatModel, FakeEmbedder

from compliance_copilot import copilot
from compliance_copilot.config import Settings
from compliance_copilot.copilot import Copilot, apply_overrides, make_copilot, remote_notice, signature
from compliance_copilot.rag import answer_question
from compliance_copilot.rerank import resolve_search

LOCAL = Settings(ollama_base_url="http://localhost:11434", llm_model="qwen3:4b-instruct", embedding_model="bge-m3")
REMOTE = dataclasses.replace(LOCAL, llm_backend="openai", llm_api_key_env="TEST_LLM_API_KEY")


def asked_with(monkeypatch, settings: Settings, **kwargs) -> dict:
    """The arguments that reach the core for these settings."""
    received = {}

    def fake_answer(*args, **named):
        received.update(inspect.signature(answer_question).bind(*args, **named).arguments)
        return "answer"

    monkeypatch.setattr(copilot, "answer_question", fake_answer)
    model = Copilot(settings, FakeEmbedder(), FakeChatModel(), reranker="the reranker", index_dir=Path("index"))
    assert model.ask("Une question ?", **kwargs) == "answer"
    return received


def test_every_setting_of_the_search_and_of_the_judge_reaches_the_core(monkeypatch):
    settings = dataclasses.replace(
        LOCAL, search_k=7, search_mode="hybrid", search_lexicon="keywords", search_max_per_article=3, search_first_paragraph=False,
        search_rerank_candidates=11, search_rewrite_mode="on", answer_judge_mode="extracts",
    )
    received = asked_with(monkeypatch, settings)

    assert received["question"] == "Une question ?" and received["index_dir"] == Path("index")
    assert {name: received[name] for name in ("k", "mode", "lexicon", "max_per_article", "first_paragraph", "reranker",
                                              "rerank_candidates", "rewrite", "judge")} == {
        "k": 7, "mode": "hybrid", "lexicon": "keywords", "max_per_article": 3, "first_paragraph": False,
        "reranker": "the reranker", "rerank_candidates": 11, "rewrite": True, "judge": "extracts",
    }


def test_each_parameter_of_the_core_is_given_so_that_a_new_one_cannot_be_forgotten(monkeypatch):
    assert set(asked_with(monkeypatch, LOCAL)) == set(inspect.signature(answer_question).parameters)


def test_the_number_of_passages_can_be_replaced_for_one_question(monkeypatch):
    assert asked_with(monkeypatch, LOCAL, k=3)["k"] == 3


@pytest.mark.parametrize(("settings", "judge", "rewrite"), [(LOCAL, "on", False), (REMOTE, "extracts", True)])
def test_the_modes_keep_their_measured_configuration(monkeypatch, settings, judge, rewrite):
    decided, _ = resolve_search(settings, installed=lambda: True)
    received = asked_with(monkeypatch, decided)
    assert (received["judge"], received["rewrite"], received["k"], received["max_per_article"]) == (judge, rewrite, 5, 2)


def test_make_copilot_builds_the_models_of_the_chosen_mode(monkeypatch):
    monkeypatch.setenv("TEST_LLM_API_KEY", "test-value")
    decided, _ = resolve_search(REMOTE, installed=lambda: True)
    remote = make_copilot(decided)
    assert remote.chat_model.remote is True and remote.chat_model.model == REMOTE.llm_api_model
    assert remote.reranker is not None and remote.embedder.model == "bge-m3"

    local = make_copilot(resolve_search(LOCAL)[0])
    assert local.chat_model.remote is False and local.reranker is None


def test_make_copilot_refuses_settings_whose_search_was_not_decided():
    """auto must go through resolve_search first: without torch, it falls back to a search without rewriting."""
    with pytest.raises(ValueError, match="resolve_search"):
        make_copilot(REMOTE)


def test_the_notice_and_the_signature_name_the_model_and_the_provider():
    assert remote_notice(REMOTE) == (
        "Mode distant : votre question et les extraits de loi sont envoyés à Groq (qwen/qwen3.8-27b). "
        "N'y mettez aucune donnée personnelle."
    )
    assert signature(REMOTE) == "Réponse rédigée par qwen/qwen3.8-27b, modèle distant servi par Groq."
    assert signature(LOCAL) == "Réponse rédigée par qwen3:4b-instruct, modèle local (Ollama), sans sortie de votre ordinateur."


def test_overrides_touch_only_the_model_of_the_chosen_mode():
    assert apply_overrides(LOCAL, None, None) is LOCAL
    remote = apply_overrides(LOCAL, "openai", None)
    assert remote.llm_backend == "openai" and remote.generation_model == "qwen/qwen3.8-27b" and remote.llm_model == LOCAL.llm_model
    remote = apply_overrides(LOCAL, "openai", "other/remote-model")
    assert remote.llm_api_model == "other/remote-model" and remote.llm_model == LOCAL.llm_model
    local = apply_overrides(REMOTE, "ollama", "ministral-3:3b")
    assert local.llm_model == "ministral-3:3b" and local.llm_api_model == REMOTE.llm_api_model
    assert apply_overrides(LOCAL, None, "ministral-3:3b").llm_model == "ministral-3:3b"
