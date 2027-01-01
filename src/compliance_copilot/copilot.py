"""One way to ask the copilot a question, shared by scripts/ask.py, scripts/answer_questions.py and the web page.

The settings reach the core (rag.answer_question) here and nowhere else: what is measured in eval/ is what the command
line and the page show. This module adds no rule of its own; the guards (personal data, verified extracts, judge,
adequacy decisions) stay in the core.
"""

import dataclasses
import urllib.parse
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from compliance_copilot.config import INDEX_DIR, Settings
from compliance_copilot.embeddings import Embedder, EmbeddingError, make_embedder
from compliance_copilot.index import IndexNotReadyError
from compliance_copilot.llm import ChatModel, LLMError, make_chat_model, provider_name
from compliance_copilot.rag import RagAnswer, answer_question
from compliance_copilot.rerank import Reranker, RerankerError, make_reranker

# What can go wrong while preparing the models or answering; every message can be shown to the user as is.
# PersonalDataError is apart: it is a refusal, not a failure.
COPILOT_ERRORS = (IndexNotReadyError, EmbeddingError, LLMError, RerankerError)


@dataclass
class Copilot:
    """The models of the chosen mode, ready to answer; built once, then used for any number of questions."""

    settings: Settings
    embedder: Embedder
    chat_model: ChatModel
    reranker: Reranker | None = None
    index_dir: Path = INDEX_DIR

    def ask(self, question: str, on_text: Callable[[str], None] | None = None, k: int | None = None) -> RagAnswer:
        """Answer one question with the settings of this copilot; k replaces SEARCH_K for this question only."""
        settings = self.settings
        return answer_question(
            question, self.index_dir, self.embedder, self.chat_model,
            k=k or settings.search_k,
            on_text=on_text,
            mode=settings.search_mode,
            lexicon=settings.search_lexicon,
            max_per_article=settings.search_max_per_article,
            judge=settings.answer_judge,
            first_paragraph=settings.search_first_paragraph,
            reranker=self.reranker,
            rerank_candidates=settings.search_rerank_candidates,
            rewrite=settings.search_rewrite,
        )


def make_copilot(settings: Settings) -> Copilot:
    """Prepare the models of the chosen mode. The settings must come from rerank.resolve_search, which decides the
    search for this run (and gives the notice to show when torch is missing)."""
    if "auto" in (settings.search_rerank_mode, settings.search_rewrite_mode):
        raise ValueError("recherche non décidée : passez d'abord les réglages à rerank.resolve_search")
    return Copilot(
        settings=settings,
        embedder=make_embedder(settings, settings.query_embedding_device),
        chat_model=make_chat_model(settings),
        reranker=make_reranker(settings),
    )


def apply_overrides(settings: Settings, backend: str | None, model: str | None) -> Settings:
    """backend replaces LLM_BACKEND for this run; model replaces the model of the chosen mode
    (LLM_API_MODEL in remote mode, LLM_MODEL in local mode)."""
    if backend:
        settings = dataclasses.replace(settings, llm_backend=backend)
    if model:
        settings = dataclasses.replace(settings, **{"llm_api_model" if settings.remote else "llm_model": model})
    return settings


def ollama_host(settings: Settings) -> str:
    return urllib.parse.urlparse(settings.ollama_base_url).hostname or settings.ollama_base_url


def remote_notice(settings: Settings) -> str:
    """What leaves this computer, and to whom; to show when settings.remote or settings.ollama_elsewhere."""
    if not settings.remote:
        return (
            f"Ollama tourne sur un autre ordinateur ({ollama_host(settings)}) : votre question et les extraits de loi lui sont envoyés. "
            "N'y mettez aucune donnée personnelle."
        )
    return (
        f"Mode distant : votre question et les extraits de loi sont envoyés à {provider_name(settings.llm_api_base_url)} "
        f"({settings.generation_model}). N'y mettez aucune donnée personnelle."
        + (f" La question est aussi envoyée à {ollama_host(settings)}, où tourne Ollama." if settings.ollama_elsewhere else "")
    )


def signature(settings: Settings) -> str:
    """Who wrote the answer, shown under every answer."""
    if settings.remote:
        return f"Réponse rédigée par {settings.generation_model}, modèle distant servi par {provider_name(settings.llm_api_base_url)}."
    if settings.ollama_elsewhere:
        return f"Réponse rédigée par {settings.generation_model}, avec Ollama sur un autre ordinateur ({ollama_host(settings)})."
    return f"Réponse rédigée par {settings.generation_model}, modèle local (Ollama), sans sortie de votre ordinateur."
