"""Offline tests for scripts/judge_report.py: changed answers and extracts judged off the point that hold an exception."""

import importlib.util
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))  # judge_report imports answer_questions from its own folder
spec = importlib.util.spec_from_file_location("judge_report", SCRIPTS / "judge_report.py")
judge_report = importlib.util.module_from_spec(spec)
spec.loader.exec_module(judge_report)

REFERENCE = """# Réponses du copilote — v9a

| # | Question | Extraits vérifiés | Refus | Alertes du code | Temps total |
|---|---|---|---|---|---|
| q01 | Dois-je désigner un DPO ? | 2/2 | abstention | Contrôle de pertinence : … | 30 s |
| q02 | Dois-je tenir un registre ? | 1/1 | non | — | 28 s |

## q01 — Dois-je désigner un DPO ?

### Réponse du copilote

> Les passages trouvés ne traitent pas directement de votre question.

## q02 — Dois-je tenir un registre ?

### Réponse du copilote

> Oui [1].
"""
REPLAY = REFERENCE.replace("| 2/2 | abstention | Contrôle de pertinence : … |", "| 2/2 | non | Contrôle de pertinence par extrait : … |").replace(
    "> Les passages trouvés ne traitent pas directement de votre question.\n",
    "> Oui, dans certains cas [1].\n\n" + judge_report.JUDGED_OUT_TITLE + "\n\n"
    "- [2] « Le paragraphe 1 ne s'applique pas aux traitements effectués par les juridictions »\n"
    "- [3] « Les autorités de contrôle coopèrent entre elles »\n",
)


def test_only_the_answers_that_change_are_listed():
    base, replay = judge_report.parse(REFERENCE), judge_report.parse(REPLAY)

    changes = judge_report.changed_answers(base, replay)

    assert [(before.id, before.status, after.status) for before, after in changes] == [("q01", "abstention", "réponse")]
    assert replay["q01"].text == "Oui, dans certains cas [1]." and len(replay["q01"].judged_out) == 2


def test_extracts_judged_off_the_point_with_an_exception_are_listed():
    flagged = judge_report.exception_extracts(judge_report.parse(REPLAY))

    assert flagged == [("q01", "[2] « Le paragraphe 1 ne s'applique pas aux traitements effectués par les juridictions »")]
    for words in ("sauf si", "à moins que", "à l’exception de", "ne s'applique pas"):
        assert judge_report.EXCEPTION_WORDS.search(f"Cette règle vaut, {words} le cas prévu"), words
