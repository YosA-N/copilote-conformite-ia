"""Application settings, read from environment variables and the local .env file."""

import math
import os
import re
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

from compliance_copilot.net import on_this_computer

DEFAULT_OLLAMA_BASE_URL = "http://127.0.0.1:11434"
DEFAULT_API_BASE_URL = "https://api.groq.com/openai/v1"  # remote mode (optional): the copilot stays local by default
DEFAULT_API_MODEL = "qwen/qwen3.8-27b"  # remote model retained in session 7 (eval/results_v3.md); preview at Groq
DEFAULT_API_KEY_ENV = "GROQ_API_KEY"  # the NAME of the variable that holds the key, never the key itself
LLM_BACKENDS = ("ollama", "openai")
DEFAULT_LLM_MODEL = "qwen3:4b-instruct"  # local model, chosen in session 5 (eval/results_v1.md); before: ministral-3:3b
DEFAULT_EMBEDDING_MODEL = "bge-m3"
SEARCH_MODES = ("vector", "hybrid")
LEXICON_TARGETS = ("off", "keywords", "all")
DEVICES = ("gpu", "cpu")
SWITCH_MODES = ("auto", "on", "off")  # SEARCH_RERANK and SEARCH_REWRITE: auto = on in remote mode, off in local mode (session 7 ter)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
INDEX_DIR = PROJECT_ROOT / "data" / "index"
EVAL_DIR = PROJECT_ROOT / "eval"


@dataclass(frozen=True)
class Settings:
    ollama_base_url: str
    llm_model: str
    embedding_model: str
    index_embedding_device: str = "gpu"  # "gpu" or "cpu", used to build the index
    query_embedding_device: str = "cpu"  # used for questions, to leave the GPU to the language model
    llm_num_ctx: int = 8192  # context size in tokens: passages + question + answer
    llm_num_gpu: int | None = 99  # model layers on the GPU (99 = all); None lets Ollama decide
    llm_temperature: float = 0.1
    llm_max_tokens: int = 2000  # room for the verbatim extracts, then the answer (1500 until session 6)
    search_mode: str = "vector"  # "vector" or "hybrid" (vectors + BM25, measured worse in session 5)
    search_lexicon: str = "all"  # "off", "keywords" or "all": add legal wording to the question
    search_max_per_article: int | None = 2  # at most 2 chunks of the same article among the passages
    search_k: int = 5  # passages given to the language model (8 measured at session 6: slower, no gain with the lexicon)
    search_first_paragraph: bool = True  # add the first paragraph of an article when a later one is kept (session 6)
    # cross-encoder reranker on the candidates (optional, needs torch: session 7 bis); "auto", "on" or "off"
    search_rerank_mode: str = "auto"
    search_rerank_candidates: int = 20  # candidates of the vector search given to the reranker
    # the language model adds the legal wording of the question before the search (session 7 ter); "auto", "on" or "off"
    search_rewrite_mode: str = "auto"
    reranker_model: str = "BAAI/bge-reranker-v2-m3"
    # relevance check of the extracts, a second short call: "auto", "on" (one verdict for all), "extracts" (one per extract) or "off"
    answer_judge_mode: str = "auto"
    llm_backend: str = "ollama"  # "ollama" (local, the default) or "openai" (an OpenAI-compatible API: the remote mode)
    llm_api_base_url: str = DEFAULT_API_BASE_URL
    llm_api_model: str = DEFAULT_API_MODEL  # model used in remote mode; llm_model stays the local one
    llm_api_key_env: str = DEFAULT_API_KEY_ENV  # name of the environment variable that holds the API key
    llm_api_reasoning_effort: str = ""  # reasoning_effort sent to the API when set (none, low…, depends on the model); empty = not sent

    @property
    def remote(self) -> bool:
        """True when the answers are written by a remote API, not by the local Ollama server."""
        return self.llm_backend != "ollama"

    @property
    def ollama_elsewhere(self) -> bool:
        """True when Ollama runs on another computer: the question is then sent there, even in local mode."""
        return not on_this_computer(self.ollama_base_url)

    @property
    def search_rerank(self) -> bool:
        """Reranker asked for: SEARCH_RERANK=on, or auto in remote mode (decision of the author, session 7 ter:
        in local mode, rewriting + reranker created 3 dangerous answers and took 74 s per question)."""
        return self.search_rerank_mode == "on" or (self.search_rerank_mode == "auto" and self.remote)

    @property
    def search_rewrite(self) -> bool:
        """Rewriting asked for: SEARCH_REWRITE=on, or auto when the reranker is used in remote mode. Never alone by
        default: the rewriting without the reranker set back v0 and v1 (eval/results_v6.md, section 2)."""
        return self.search_rewrite_mode == "on" or (self.search_rewrite_mode == "auto" and self.remote and self.search_rerank)

    @property
    def answer_judge(self) -> str:
        """The judge used in the chosen mode, on, extracts or off: auto is the judge of each extract in remote mode
        (version 2, eval/results_v9.md) and the single verdict in local mode, where the other one was not measured."""
        if self.answer_judge_mode != "auto":
            return self.answer_judge_mode
        return "extracts" if self.remote else "on"

    @property
    def generation_model(self) -> str:
        """The model that writes the answers in the chosen mode: LLM_API_MODEL in remote mode, else LLM_MODEL."""
        return self.llm_api_model if self.remote else self.llm_model


class SettingsError(ValueError):
    """A value of .env cannot be used; str() names the variable and says what to write."""


JUDGE_SETTINGS = ("auto", "on", "off", "extracts")
SAME_MEANING = {"1": "on", "true": "on", "oui": "on", "0": "off", "false": "off", "non": "off"}


def _text(name: str, default: str) -> str:
    """The value of the variable; missing or empty: the default."""
    return os.getenv(name, "").strip() or default


def _ollama_url() -> str:
    """OLLAMA_BASE_URL, with 127.0.0.1 in place of « localhost »: Windows tries ::1 first, where Ollama does not listen, and
    loses 2 s at each call (measured on 01/01/2027). Both names mean this computer."""
    url = _text("OLLAMA_BASE_URL", DEFAULT_OLLAMA_BASE_URL).rstrip("/")
    return re.sub(r"^(https?://)localhost(?=[:/]|$)", r"\g<1>127.0.0.1", url, flags=re.IGNORECASE)


def _choice(name: str, default: str, allowed: tuple[str, ...], same_meaning: dict[str, str] | None = None) -> str:
    """One of the allowed words, in small letters; anything else is refused with a clear message."""
    written = _text(name, default).lower()
    value = (same_meaning or {}).get(written, written)
    if value not in allowed:
        listed = ", ".join(allowed[:-1]) + " ou " + allowed[-1]
        raise SettingsError(f"{name}={written!r} dans .env : valeur inconnue, utilisez {listed}.")
    return value


def _number(name: str, default: str, kind: type = int, minimum: int | None = 1):
    """A number, at least equal to the minimum; anything else is refused with a clear message."""
    written = _text(name, default)
    try:
        value = kind(written)
    except ValueError:
        value = None
    if value is None or not math.isfinite(value) or (minimum is not None and value < minimum):
        expected = "un nombre entier" if kind is int else "un nombre, avec un point"
        raise SettingsError(f"{name}={written!r} dans .env : il faut {expected}"
                            + (f", au moins {minimum}" if minimum is not None else "") + f" (par exemple {default}).")
    return value


def _optional_int(name: str, default: str, minimum: int | None = None) -> int | None:
    """Like _number, but an empty value has a meaning of its own: None."""
    return _number(name, default, minimum=minimum) if os.getenv(name, default).strip() else None


def judge_setting(name: str = "ANSWER_JUDGE", default: str = "auto") -> str:
    """auto, on (1, true, oui), off (0, false, non) or extracts (extraits); anything else is refused with a clear message."""
    return _choice(name, default, JUDGE_SETTINGS, {**SAME_MEANING, "extraits": "extracts"})


def switch_mode(name: str, default: str = "auto") -> str:
    """auto / on / off from the environment variable; 1, true, oui mean on and 0, false, non mean off."""
    return _choice(name, default, SWITCH_MODES, SAME_MEANING)


def load_settings() -> Settings:
    """Load settings from .env (if present), falling back to the defaults above. SettingsError if a value cannot be used."""
    load_dotenv()
    return Settings(
        ollama_base_url=_ollama_url(),
        llm_model=_text("LLM_MODEL", DEFAULT_LLM_MODEL),
        embedding_model=_text("EMBEDDING_MODEL", DEFAULT_EMBEDDING_MODEL),
        index_embedding_device=_choice("INDEX_EMBEDDING_DEVICE", "gpu", DEVICES),
        query_embedding_device=_choice("QUERY_EMBEDDING_DEVICE", "cpu", DEVICES),
        llm_num_ctx=_number("LLM_NUM_CTX", "8192"),
        llm_num_gpu=_optional_int("LLM_NUM_GPU", "99"),
        llm_temperature=_number("LLM_TEMPERATURE", "0.1", kind=float, minimum=0),
        llm_max_tokens=_number("LLM_MAX_TOKENS", "2000"),
        search_mode=_choice("SEARCH_MODE", "vector", SEARCH_MODES),
        search_lexicon=_choice("SEARCH_LEXICON", "all", LEXICON_TARGETS),
        search_max_per_article=_optional_int("SEARCH_MAX_PER_ARTICLE", "2", minimum=0),
        search_k=_number("SEARCH_K", "5"),
        search_first_paragraph=_choice("SEARCH_FIRST_PARAGRAPH", "on", ("on", "off"), SAME_MEANING) == "on",
        search_rerank_mode=switch_mode("SEARCH_RERANK"),
        search_rerank_candidates=_number("SEARCH_RERANK_CANDIDATES", "20"),
        search_rewrite_mode=switch_mode("SEARCH_REWRITE"),
        reranker_model=_text("RERANKER_MODEL", "BAAI/bge-reranker-v2-m3"),
        answer_judge_mode=judge_setting(),
        llm_backend=_choice("LLM_BACKEND", "ollama", LLM_BACKENDS),
        llm_api_base_url=_text("LLM_API_BASE_URL", DEFAULT_API_BASE_URL).rstrip("/"),
        llm_api_model=_text("LLM_API_MODEL", DEFAULT_API_MODEL),
        llm_api_key_env=_text("LLM_API_KEY_ENV", DEFAULT_API_KEY_ENV),
        llm_api_reasoning_effort=_text("LLM_API_REASONING_EFFORT", "").lower(),
    )
