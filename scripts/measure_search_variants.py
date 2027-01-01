"""Measure the search improvements of eval/results_v10.md, one at a time, against the current remote search.

The query rewriting is not asked again: its terms are those recorded in eval/runs/answers_v9a_remote.jsonl, the same for
every variant (no call to Groq). Vectors and reranker scores are kept in data/search_cache/ (ignored by Git): a run that
stops, for example on battery, continues where it was. The copilot itself is not changed by this script.

Variants: reference (reranker on 20 candidates), fusion (its ranks and the vector ranks fused, RRF), keywords (up to 10
BM25 candidates more for the reranker), whole (the reranker reads 1,024 tokens instead of 512).

Usage, from the repository root (needs Ollama for the vectors, torch for the reranker; on mains power):
    .venv\\Scripts\\python scripts\\measure_search_variants.py --variants reference,fusion,keywords,whole
    .venv\\Scripts\\python scripts\\measure_search_variants.py --variants reference,keywords,whole --time 10
"""

import argparse
import hashlib
import json
import statistics
import sys
import time
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from compliance_copilot.cli import run
from compliance_copilot.config import EVAL_DIR, INDEX_DIR, PROJECT_ROOT, load_settings
from compliance_copilot.embeddings import make_embedder
from compliance_copilot.evaluation import article_level, first_hit_rank, load_questions
from compliance_copilot.index import (
    _first_paragraphs,
    _keyword_index,
    closest_chunks,
    limit_per_article,
    open_collection,
    read_manifest,
    with_first_paragraphs,
)
from compliance_copilot.lexical import reciprocal_rank_fusion
from compliance_copilot.lexicon import expand_query
from compliance_copilot.rerank import MAX_LENGTH, CrossEncoderReranker

RECORDS = EVAL_DIR / "runs" / "answers_v9a_remote.jsonl"
CACHE_DIR = PROJECT_ROOT / "data" / "search_cache"
SETS = ["questions_v0", "questions_v1", "questions_v2", "questions_author", "questions_exam2"]
CANDIDATES, PLACES, PER_ARTICLE = 20, 5, 2  # the current remote search
KEYWORD_CANDIDATES = 10  # fixed before the measures (results_v10.md, section 3)
WHOLE_LENGTH = 1024
VARIANTS = ("reference", "fusion", "keywords", "whole")


class DiskCache:
    """key → value, one JSON line each, written as soon as it is computed."""

    def __init__(self, path: Path):
        self.path = path
        self.data: dict[str, object] = {}
        if path.exists():
            for line in path.read_text(encoding="utf-8").splitlines():
                try:
                    key, value = json.loads(line)
                except ValueError:
                    continue  # a line cut by an interruption: computed again
                self.data[key] = value

    @staticmethod
    def key(*parts: str) -> str:
        return hashlib.sha256("\x00".join(parts).encode("utf-8")).hexdigest()[:24]

    def get(self, keys: list[str], items: list[str], compute: Callable[[list[str]], list]) -> list:
        todo = {key: item for key, item in zip(keys, items) if key not in self.data}
        if todo:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with self.path.open("a", encoding="utf-8") as file:
                for key, value in zip(todo, compute(list(todo.values()))):
                    self.data[key] = value
                    file.write(json.dumps([key, value]) + "\n")
        return [self.data[key] for key in keys]


@dataclass
class Case:
    """One question and what the search gives before the reranker."""

    set: str
    id: str
    text: str  # question, lexicon and rewriting terms: what the vector search and the reranker read
    expected: list[str]  # at the article level
    by_vector: list[str]
    by_keywords: list[str]
    recorded: list[str]  # the passages really given to the model in the recorded run


def length_read(reranker, question: str, text: str) -> int:
    """The length limit that names the score of a pair in the cache: a pair that fits in 512 tokens has the same score
    with a longer limit, so it is not computed twice."""
    if reranker.max_length <= MAX_LENGTH:
        return reranker.max_length
    reranker._load()
    return reranker.max_length if len(reranker._tokenizer(question, text)["input_ids"]) > MAX_LENGTH else MAX_LENGTH


def candidates(case: Case, variant: str) -> list[str]:
    """What the reranker reads: the vector candidates and, for « keywords », the best BM25 results that are not among them."""
    head = case.by_vector[:CANDIDATES]
    if variant != "keywords":
        return head
    return head + [i for i in case.by_keywords if i not in head][:KEYWORD_CANDIDATES]


def final_order(case: Case, variant: str, scores: dict[str, float]) -> list[str]:
    """The order of the candidates before the per-article limit."""
    ids = candidates(case, variant)
    by_reranker = sorted(ids, key=lambda i: scores[i], reverse=True)
    if variant != "fusion":
        return by_reranker
    return [i for i, _ in reciprocal_rank_fusion([by_reranker, ids])]


def passages(order: list[str], first_paragraphs: dict[str, str]) -> list[str]:
    """The passages given to the model, with the same last steps as compliance_copilot.index.search."""
    return with_first_paragraphs(limit_per_article(order, PER_ARTICLE), first_paragraphs)[:PLACES]


def compare(cases: list[Case], base: dict[str, list[str]], other: dict[str, list[str]]) -> dict:
    """The measures of the choice criterion (results_v10.md, section 1) for a variant against the reference."""

    def found(kept: list[str], case: Case) -> int:
        return sum(first_hit_rank(kept, [article]) is not None for article in case.expected)

    served = {c.id: (found(base[c.id], c) > 0, found(other[c.id], c) > 0) for c in cases}
    return {
        "articles": sum(found(other[c.id], c) for c in cases),
        "served": sum(after for _, after in served.values()),
        "served_by_set": {s: sum(served[c.id][1] for c in cases if c.set == s) for s in dict.fromkeys(c.set for c in cases)},
        "won": [i for i, (before, after) in served.items() if after and not before],
        "lost": [i for i, (before, after) in served.items() if before and not after],
    }


def accepted(reference: dict, variant: dict, time_ratio: float) -> list[str]:
    """The conditions of the criterion that the variant does not meet (empty: it can be recommended)."""
    failed = []
    if variant["served"] - reference["served"] < 2:
        failed.append("moins de 2 questions servies de plus")
    if any(variant["served_by_set"][s] < reference["served_by_set"][s] for s in ("questions_v0", "questions_v1")):
        failed.append("recul sur v0 ou v1")
    if len(variant["lost"]) > 1 or len(variant["won"]) < 3 * len(variant["lost"]):
        failed.append("trop de questions perdues")
    if variant["articles"] < reference["articles"]:
        failed.append("moins d'articles attendus trouvés")
    if time_ratio > 1.5:
        failed.append("temps au-delà de 1,5 fois la référence")
    return failed


def load_cases(settings) -> tuple[list[Case], dict[str, str], dict[str, str]]:
    """The cases, the text of every chunk, and the first paragraphs of the split articles."""
    records = {(entry := json.loads(line))["id"]: entry for line in RECORDS.read_text(encoding="utf-8").splitlines() if line.strip()}
    questions = [(name, q) for name in SETS for q in load_questions(EVAL_DIR / f"{name}.jsonl") if q.expected]
    manifest = read_manifest(INDEX_DIR)
    if manifest is None:
        sys.exit("[ERREUR] L'index n'existe pas encore : lancez d'abord scripts\\build_index.py.")
    stored = open_collection(INDEX_DIR).get(include=["documents"])
    texts = dict(zip(stored["ids"], stored["documents"]))
    keyword_index = _keyword_index(INDEX_DIR, manifest)
    embedder, vectors = make_embedder(settings, settings.query_embedding_device), DiskCache(CACHE_DIR / "vectors.jsonl")
    asked = []
    for _, question in questions:
        terms = records[question.id]["rewrite_terms"]
        asked.append(expand_query(question.question) + (f" ({' ; '.join(terms)})" if terms else ""))
    found = vectors.get([DiskCache.key(embedder.model, text) for text in asked], asked, embedder.embed)
    cases = []
    for (name, question), text, vector in zip(questions, asked, found):
        by_vector = list(closest_chunks(vector, INDEX_DIR, manifest, CANDIDATES))
        by_keywords = [i for i, _ in keyword_index.search(text, CANDIDATES + KEYWORD_CANDIDATES)]
        cases.append(Case(name, question.id, text, article_level(question.expected), by_vector, by_keywords,
                          [p["id"] for p in records[question.id]["passages"]]))
    return cases, texts, _first_paragraphs(INDEX_DIR, manifest)


def main() -> int:
    parser = argparse.ArgumentParser(description="Mesure les améliorations de la recherche (eval/results_v10.md).")
    parser.add_argument("--variants", default="reference", help=f"parmi : {', '.join(VARIANTS)}")
    parser.add_argument("--time", type=int, default=0, metavar="N", help="chronométrer aussi le reranker sur N questions, sans cache")
    args = parser.parse_args()
    variants = list(dict.fromkeys(["reference", *args.variants.split(",")]))
    if set(variants) - set(VARIANTS):
        parser.error(f"variante inconnue (attendues : {', '.join(VARIANTS)})")

    settings = load_settings()
    cases, texts, firsts = load_cases(settings)
    rerankers = {MAX_LENGTH: CrossEncoderReranker(settings.reranker_model)}
    if "whole" in variants:
        rerankers[WHOLE_LENGTH] = CrossEncoderReranker(settings.reranker_model, max_length=WHOLE_LENGTH)
    cache = DiskCache(CACHE_DIR / "rerank_scores.jsonl")
    kept: dict[str, dict[str, list[str]]] = {}
    for variant in variants:
        reranker = rerankers[WHOLE_LENGTH if variant == "whole" else MAX_LENGTH]
        kept[variant] = {}
        for number, case in enumerate(cases, start=1):
            ids = sorted(candidates(case, variant), key=lambda i: len(texts[i]))  # similar lengths together: less padding
            keys = [DiskCache.key(reranker.model, str(length_read(reranker, case.text, texts[i])), case.text, texts[i]) for i in ids]
            scores = cache.get(keys, [texts[i] for i in ids], lambda batch: reranker.score(case.text, batch))
            kept[variant][case.id] = passages(final_order(case, variant, dict(zip(ids, scores))), firsts)
            if number % 10 == 0:
                print(f"… {variant} : {number}/{len(cases)}", file=sys.stderr, flush=True)

    same = sum(kept["reference"][c.id] == c.recorded for c in cases)
    print(f"Fidélité : la référence redonne les passages enregistrés pour {same} questions sur {len(cases)}.\n")
    ratios = dict.fromkeys(variants, 1.0)
    if args.time:
        seconds = {}
        for variant in variants:
            reranker = rerankers[WHOLE_LENGTH if variant == "whole" else MAX_LENGTH]
            reranker.score("échauffement", ["texte"])  # the loading of the model is not counted
            times = []
            for case in cases[:: max(1, len(cases) // args.time)][: args.time]:
                start = time.perf_counter()
                reranker.score(case.text, [texts[i] for i in candidates(case, variant)])
                times.append(time.perf_counter() - start)
            seconds[variant] = statistics.median(times)
            ratios[variant] = seconds[variant] / seconds["reference"]
        print("Reranker, médiane par question : " + ", ".join(f"{v} {s:.1f} s (× {ratios[v]:.2f})" for v, s in seconds.items()) + "\n")
    results = {variant: compare(cases, kept["reference"], kept[variant]) for variant in variants}
    total = sum(len(c.expected) for c in cases)
    print(f"| Variante | Articles attendus trouvés (sur {total}) | Questions servies (sur {len(cases)}) | "
          + " | ".join(s.removeprefix("questions_") for s in SETS) + " | Gagnées | Perdues | Conditions non remplies |")
    print("|---|" + "---|" * (5 + len(SETS)))
    for variant, r in results.items():
        failed = "—" if variant == "reference" else "; ".join(accepted(results["reference"], r, ratios[variant])) or "aucune"
        print(f"| {variant} | {r['articles']} | {r['served']} | " + " | ".join(str(r["served_by_set"][s]) for s in SETS)
              + f" | {', '.join(r['won']) or '—'} | {', '.join(r['lost']) or '—'} | {failed} |")
    return 0


if __name__ == "__main__":
    sys.exit(run(main))
