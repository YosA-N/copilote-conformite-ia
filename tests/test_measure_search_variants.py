"""Offline tests for scripts/measure_search_variants.py: the order of each variant, the criterion, the cache."""

import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "measure_search_variants.py"
spec = importlib.util.spec_from_file_location("measure_search_variants", SCRIPT)
msv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(msv)


def case(**changes) -> "msv.Case":
    values = {"set": "questions_v0", "id": "q01", "text": "?", "expected": ["gdpr:art_6"], "recorded": [],
              "by_vector": [f"gdpr:art_{n}" for n in range(6, 36)], "by_keywords": ["gdpr:art_6", "gdpr:art_90", "gdpr:art_91"]}
    return msv.Case(**{**values, **changes})


def test_only_the_keyword_variant_adds_candidates_and_never_twice():
    assert msv.candidates(case(), "reference") == [f"gdpr:art_{n}" for n in range(6, 26)]
    assert msv.candidates(case(), "whole") == msv.candidates(case(), "fusion") == msv.candidates(case(), "reference")
    assert msv.candidates(case(), "keywords")[20:] == ["gdpr:art_90", "gdpr:art_91"]
    many = case(by_keywords=[f"ai_act:art_{n}" for n in range(1, 31)])
    assert len(msv.candidates(many, "keywords")) == 20 + msv.KEYWORD_CANDIDATES


def test_fusion_brings_back_a_first_vector_result_that_the_reranker_put_low():
    c = case()
    scores = {chunk: float(n) for n, chunk in enumerate(c.by_vector[:20])}  # the reranker reverses the vector order
    scores["gdpr:art_6"] = 13.5  # first by vector, sixth by reranker

    assert msv.final_order(c, "reference", scores).index("gdpr:art_6") == 6
    assert msv.final_order(c, "fusion", scores).index("gdpr:art_6") == 0


def test_passages_keep_two_per_article_and_five_places():
    order = [f"gdpr:art_9:par_{n}" for n in (1, 2, 3)] + [f"gdpr:art_{n}" for n in range(20, 26)]

    assert msv.passages(order, {}) == ["gdpr:art_9:par_1", "gdpr:art_9:par_2", "gdpr:art_20", "gdpr:art_21", "gdpr:art_22"]


def test_compare_counts_articles_and_the_questions_won_and_lost():
    cases = [case(id="q01", expected=["gdpr:art_6", "gdpr:art_7"]), case(id="q02"), case(id="q03", set="questions_v1")]
    base = {"q01": ["gdpr:art_6"], "q02": ["gdpr:art_6"], "q03": ["gdpr:art_9"]}
    other = {"q01": ["gdpr:art_6", "gdpr:art_7:par_1"], "q02": ["gdpr:art_9"], "q03": ["gdpr:art_6:par_1"]}

    result = msv.compare(cases, base, other)

    assert (result["articles"], result["served"], result["won"], result["lost"]) == (3, 2, ["q03"], ["q02"])
    assert result["served_by_set"] == {"questions_v0": 1, "questions_v1": 1}


def test_the_criterion_names_every_condition_that_is_not_met():
    sets = {"questions_v0": 10, "questions_v1": 16}
    reference = {"served": 60, "articles": 70, "served_by_set": sets, "won": [], "lost": []}
    good = {"served": 63, "articles": 74, "served_by_set": sets, "won": ["a", "b", "c"], "lost": []}
    assert msv.accepted(reference, good, 1.4) == []
    assert msv.accepted(reference, {**good, "won": ["a", "b", "c", "d"], "lost": ["e"]}, 1.0) == []
    bad = {"served": 61, "articles": 69, "served_by_set": {**sets, "questions_v1": 15}, "won": ["a", "b"], "lost": ["c"]}
    assert len(msv.accepted(reference, bad, 1.6)) == 5


def test_the_cache_computes_each_item_once_and_survives_a_line_cut_by_a_stop(tmp_path):
    path, asked = tmp_path / "cache" / "scores.jsonl", []

    def compute(items):
        asked.extend(items)
        return [len(item) for item in items]

    assert msv.DiskCache(path).get(["k1", "k2"], ["a", "bb"], compute) == [1, 2]
    with path.open("a", encoding="utf-8") as file:
        file.write('["k3", 3')  # the computer stopped while writing
    assert msv.DiskCache(path).get(["k1", "k2"], ["a", "bb"], compute) == [1, 2]
    assert asked == ["a", "bb"]


def test_a_pair_that_fits_in_512_tokens_is_not_scored_again_with_a_longer_limit():
    class Reranker:
        max_length = 1024

        def _load(self):
            self._tokenizer = lambda question, text: {"input_ids": list(range(len(text)))}

    assert msv.length_read(Reranker(), "?", "x" * 512) == 512
    assert msv.length_read(Reranker(), "?", "x" * 513) == 1024
