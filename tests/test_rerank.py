"""The optional reranker: off by default, nothing imported then (the copilot runs without torch), and when a
reranker is given, the candidates of the search are reordered by its scores before the per-article limit."""

import contextlib
import subprocess
import sys
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace

from conftest import FakeEmbedder

from compliance_copilot.config import Settings, switch_mode
from compliance_copilot.index import search
from compliance_copilot.rerank import (
    DEFAULT_RERANKER_MODEL,
    DEFAULT_RERANKER_REVISION,
    FALLBACK_NOTICE,
    CrossEncoderReranker,
    RerankerError,
    make_reranker,
    resolve_search,
)


class FakeReranker:
    """Scores a text by the number of times a wanted word appears in it; records what it was asked."""

    model = "fake-reranker"

    def __init__(self, wanted: str):
        self.wanted = wanted
        self.calls: list[tuple[str, int]] = []

    def score(self, question, texts):
        self.calls.append((question, len(texts)))
        return [float(text.lower().count(self.wanted)) for text in texts]


def test_reranker_is_off_by_default_and_nothing_heavy_is_imported():
    assert make_reranker(Settings(ollama_base_url="", llm_model="m", embedding_model="e")) is None
    code = ("import sys; import compliance_copilot.rerank, compliance_copilot.index, compliance_copilot.rag; "
            "print(sorted(m for m in ('torch', 'transformers') if m in sys.modules))")
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True)
    assert result.stdout.strip() == "[]"


def test_reranker_reorders_the_candidates_before_the_per_article_limit(index_dir, fake_embedder: FakeEmbedder):
    plain = search("désignation délégué", index_dir, fake_embedder, k=3)
    reranker = FakeReranker("haut risque")
    reranked = search("désignation délégué", index_dir, fake_embedder, k=3, reranker=reranker, rerank_candidates=6)

    assert [r.id for r in plain] != [r.id for r in reranked]
    assert {reranked[0].id, reranked[1].id} == {"ai_act:art_4a", "ai_act:anx_III"}  # the two chunks that say « haut risque »
    assert reranked[0].rerank_score and reranked[0].rerank_score >= (reranked[1].rerank_score or 0)
    assert reranked[0].score <= 1.0  # the shown score stays the cosine similarity
    assert reranker.calls == [("désignation délégué", 6)]
    assert [r.rank for r in reranked] == [1, 2, 3]


def loaded_revisions(monkeypatch, model: str) -> list[tuple[str, str | None]]:
    """What the reranker asks Hugging Face for, with torch and transformers replaced by fakes (nothing is downloaded)."""
    asked = []

    class Loader:
        @staticmethod
        def from_pretrained(name, revision=None):
            asked.append((name, revision))
            return SimpleNamespace(eval=lambda: None)

    monkeypatch.setitem(sys.modules, "torch", SimpleNamespace(set_num_threads=lambda n: None, get_num_threads=lambda: 1))
    monkeypatch.setitem(sys.modules, "transformers", SimpleNamespace(AutoTokenizer=Loader, AutoModelForSequenceClassification=Loader))
    CrossEncoderReranker(model)._load()
    return asked


def test_the_default_reranker_is_loaded_at_a_fixed_revision(monkeypatch):
    assert len(DEFAULT_RERANKER_REVISION) == 40  # a full commit hash: neither a branch nor a tag, which can move
    assert loaded_revisions(monkeypatch, DEFAULT_RERANKER_MODEL) == [(DEFAULT_RERANKER_MODEL, DEFAULT_RERANKER_REVISION)] * 2


def test_another_reranker_does_not_get_the_revision_of_the_default_one(monkeypatch):
    assert loaded_revisions(monkeypatch, "other/reranker") == [("other/reranker", None)] * 2


def test_missing_torch_gives_a_clear_error(monkeypatch):
    import builtins

    real_import = builtins.__import__

    def no_torch(name, *args, **kwargs):
        if name == "torch":
            raise ImportError("No module named 'torch'", name="torch")
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", no_torch)
    try:
        CrossEncoderReranker("any/model").score("q", ["t"])
    except RerankerError as error:
        assert "torch" in str(error) and "pip install -e .[rerank]" in str(error) and "SEARCH_RERANK=auto ou off" in str(error)
    else:
        raise AssertionError("RerankerError expected")


def test_the_copilot_and_its_scripts_work_when_torch_is_not_installed():
    """torch and transformers made impossible to import, as on a machine installed with requirements.txt only."""
    code = """
import importlib.util, sys
from dataclasses import replace
from pathlib import Path
sys.modules['torch'] = None
sys.modules['transformers'] = None
from compliance_copilot.config import Settings
from compliance_copilot import index, rag
from compliance_copilot.rerank import FALLBACK_NOTICE, RerankerError, make_reranker, resolve_search
for name in ('ask', 'search', 'answer_questions', 'compare_retrieval'):
    spec = importlib.util.spec_from_file_location(name, Path('scripts') / f'{name}.py')
    spec.loader.exec_module(importlib.util.module_from_spec(spec))
settings = Settings(ollama_base_url='', llm_model='m', embedding_model='e')
assert make_reranker(settings) is None
# remote mode, auto: back to the configuration validated before session 7 ter, with a notice
remote, notice = resolve_search(replace(settings, llm_backend='openai'))
assert notice == FALLBACK_NOTICE and not remote.search_rerank and not remote.search_rewrite and make_reranker(remote) is None
try:
    make_reranker(replace(settings, search_rerank_mode='on')).score('q', ['t'])
except RerankerError as error:
    assert 'pip install -e .[rerank]' in str(error) and 'SEARCH_RERANK=auto ou off' in str(error)
    print('OK')
"""
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, cwd=root)
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip().endswith("OK")


LOCAL = Settings(ollama_base_url="", llm_model="m", embedding_model="e")
REMOTE = replace(LOCAL, llm_backend="openai")


def test_auto_turns_rewriting_and_reranker_on_in_remote_mode_only():
    """Decision of the author, session 7 ter: on in remote mode, off in local mode (3 dangerous answers created)."""
    assert (LOCAL.search_rerank, LOCAL.search_rewrite) == (False, False)
    assert (REMOTE.search_rerank, REMOTE.search_rewrite) == (True, True)
    # never the rewriting alone by default: it set back v0 and v1
    assert replace(REMOTE, search_rerank_mode="off").search_rewrite is False
    # what .env says explicitly is kept
    assert replace(LOCAL, search_rerank_mode="on", search_rewrite_mode="on").search_rewrite is True
    assert replace(REMOTE, search_rewrite_mode="off").search_rewrite is False


def test_auto_falls_back_without_rewriting_when_torch_is_missing():
    decided, notice = resolve_search(REMOTE, installed=lambda: False)
    assert notice == FALLBACK_NOTICE and "pip install -e .[rerank]" in notice
    assert (decided.search_rerank_mode, decided.search_rewrite_mode) == ("off", "off")
    assert make_reranker(decided) is None
    # explicit rewriting is not kept alone either in the fallback
    decided, _ = resolve_search(replace(REMOTE, search_rewrite_mode="on"), installed=lambda: False)
    assert decided.search_rewrite is False


def test_resolve_search_keeps_the_choice_when_torch_is_installed_or_when_asked_explicitly():
    decided, notice = resolve_search(REMOTE, installed=lambda: True)
    assert notice == "" and (decided.search_rerank_mode, decided.search_rewrite_mode) == ("on", "on")
    assert isinstance(make_reranker(decided), CrossEncoderReranker)  # nothing loaded before the first score
    decided, notice = resolve_search(LOCAL, installed=lambda: False)
    assert notice == "" and (decided.search_rerank, decided.search_rewrite) == (False, False)
    # SEARCH_RERANK=on written in .env: no silent fallback, the reranker gives its clear error on first use
    decided, notice = resolve_search(replace(REMOTE, search_rerank_mode="on"), installed=lambda: False)
    assert notice == "" and decided.search_rerank is True


def test_switch_mode_reads_auto_on_off(monkeypatch):
    monkeypatch.delenv("SEARCH_RERANK", raising=False)
    assert switch_mode("SEARCH_RERANK") == "auto"
    for value, mode in (("ON", "on"), ("oui", "on"), ("1", "on"), ("Off", "off"), ("non", "off"), (" auto ", "auto")):
        monkeypatch.setenv("SEARCH_RERANK", value)
        assert switch_mode("SEARCH_RERANK") == mode
    monkeypatch.setenv("SEARCH_RERANK", "parfois")
    try:
        switch_mode("SEARCH_RERANK")
    except ValueError as error:
        assert "auto, on ou off" in str(error)
    else:
        raise AssertionError("ValueError expected")


# ---------------------------------------------------------------- speed: texts of similar lengths together (01/01/2027)


def test_texts_are_computed_by_length_and_each_score_returns_to_its_text():
    batches = []

    class Logits(list):
        def view(self, _):
            return self

        def float(self):
            return self

        def tolist(self):
            return list(self)

    def tokenizer(questions, texts, **options):
        assert questions == ["la question"] * len(texts) and options["max_length"] == 512 and options["truncation"]
        batches.append([len(text) for text in texts])
        return {"texts": texts}

    reranker = CrossEncoderReranker(batch_size=2)
    reranker._torch = SimpleNamespace(inference_mode=contextlib.nullcontext)
    reranker._tokenizer = tokenizer
    reranker._network = lambda texts: SimpleNamespace(logits=Logits(float(text.split()[0]) for text in texts))  # score: its own number
    texts = ["1 " + "a" * 90, "2 b", "3 " + "c" * 50, "4 " + "d" * 89, "5 e"]

    assert reranker.score("la question", texts) == [1.0, 2.0, 3.0, 4.0, 5.0]
    assert batches == [[3, 3], [52, 91], [92]]  # each text once, the lengths side by side
    assert texts[0].startswith("1 ") and reranker.score("la question", []) == []  # the caller's list is not reordered
