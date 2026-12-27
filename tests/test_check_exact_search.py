"""Offline tests for scripts/check_exact_search.py: what it reports about two launches and the state before the change."""

import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_exact_search.py"
spec = importlib.util.spec_from_file_location("check_exact_search", SCRIPT)
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)


def entry(*passages: str, expected=("gdpr:art_6",), seconds=0.002) -> dict:
    return {"passages": list(passages), "expected": list(expected), "seconds": seconds}


def test_the_report_names_the_unstable_and_the_lost_questions():
    before = {"local": {"q01": entry("gdpr:art_6"), "q02": entry("gdpr:art_6"), "h01": entry("gdpr:art_1", expected=())}}
    first = {"local": {"q01": entry("gdpr:art_6:par_1"), "q02": entry("gdpr:art_9"), "h01": entry("gdpr:art_1", expected=())}}
    second = {"local": {**first["local"], "h01": entry("gdpr:art_2", expected=())}}

    report = "\n".join(check.compare(before, first, second))

    assert "3 questions, dont 2 avec un article attendu" in report
    assert "entre les deux lancements : 1 (h01)" in report
    assert "d'avant le changement : 2 (q01, q02)" in report
    assert "2 avant, 1 après ; perdues : q02 ; gagnées : aucune" in report


def test_the_reranker_scores_come_back_in_the_order_of_the_passages(tmp_path):
    class Reranker:
        model, max_length, calls = "fake", 512, 0

        def score(self, question, texts):
            self.calls += 1
            return [float(len(text)) for text in texts]

    inner = Reranker()
    cached = check.CachedReranker(inner, check.DiskCache(tmp_path / "scores.jsonl"))

    assert cached.score("?", ["trois", "un", "deux"]) == [5.0, 2.0, 4.0]
    assert cached.score("?", ["deux", "trois", "un"]) == [4.0, 5.0, 2.0] and inner.calls == 1
