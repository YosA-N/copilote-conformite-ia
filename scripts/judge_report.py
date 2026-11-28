"""Compare a reference answers file with replays of the same generations (version 2: the judges), for the author's review.

Lists, for each other series, the questions whose shown answer changes (status or text), and the verified extracts the
judge of each extract found off the point while they hold an exception or a limit (« sauf », « à moins que »,
« à l'exception », « ne s'applique pas »): such an extract is useful by the rule of the judge, so each one is to be read.
Nothing is judged here: the author reviews the answers.

Usage, from the repository root:
    .venv\\Scripts\\python scripts\\judge_report.py eval\\answers_v9a_remote.md b=eval\\answers_v9b_remote.md c=eval\\answers_v9c_remote.md
"""

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

from answer_questions import JUDGED_OUT_TITLE  # same folder: the title written above the extracts judged off the point

SECTION_TITLE = re.compile(r"^## (?P<id>\w+) — (?P<question>.*)$", re.MULTILINE)
SUMMARY_ROW = re.compile(r"^\| (?P<id>\w+) \| .* \| \d+/\d+ \| (?P<refusal>oui|non|abstention) \| .* \| \d+ s \|$", re.MULTILINE)
ANSWER_HEADING = "### Réponse du copilote"
EXCEPTION_WORDS = re.compile(r"\bsauf\b|\bà moins que\b|\bà l['’]exception\b|\bne s['’]applique pas\b", re.IGNORECASE)
STATUS = {"non": "réponse", "abstention": "abstention", "oui": "refus"}


@dataclass
class Shown:
    id: str
    question: str
    status: str  # réponse, abstention or refus
    text: str  # the answer shown to the user
    judged_out: list[str] = field(default_factory=list)  # "[n] « … »" lines of the extracts judged off the point


def parse(text: str) -> dict[str, Shown]:
    rows = {match["id"]: match["refusal"] for match in SUMMARY_ROW.finditer(text)}
    titles = list(SECTION_TITLE.finditer(text))
    shown = {}
    for index, title in enumerate(titles):
        body = text[title.end(): titles[index + 1].start() if index + 1 < len(titles) else len(text)]
        answer = body.split(ANSWER_HEADING, 1)[1] if ANSWER_HEADING in body else ""
        quoted = []
        for line in answer.splitlines():
            if line.startswith("###"):
                break
            if line.startswith(">"):
                quoted.append(line[1:].strip())
        judged_out = []
        if JUDGED_OUT_TITLE in body:
            for line in body.split(JUDGED_OUT_TITLE, 1)[1].splitlines():
                if line.startswith("- ["):
                    judged_out.append(line[2:])
                elif judged_out or line.strip():  # blank lines before the list are skipped; the list ends at the next other line
                    break
        shown[title["id"]] = Shown(title["id"], title["question"].strip(), STATUS[rows[title["id"]]], " ".join(quoted).strip(), judged_out)
    return shown


def changed_answers(base: dict[str, Shown], other: dict[str, Shown]) -> list[tuple[Shown, Shown]]:
    """The questions whose shown answer differs (status or text), in the order of the reference file."""
    return [(base[id_], other[id_]) for id_ in base if id_ in other and (base[id_].status, base[id_].text) != (other[id_].status, other[id_].text)]


def exception_extracts(series: dict[str, Shown]) -> list[tuple[str, str]]:
    """(id, extract) for the extracts judged off the point that hold an exception or a limit."""
    return [(item.id, extract) for item in series.values() for extract in item.judged_out if EXCEPTION_WORDS.search(extract)]


def main() -> int:
    parser = argparse.ArgumentParser(description="Réponses qui changent entre une série de référence et ses rejeux.")
    parser.add_argument("reference", type=Path, help="fichier de réponses de référence (a)")
    parser.add_argument("series", nargs="+", help="label=fichier des rejeux, par exemple b=eval/answers_v9b_remote.md")
    args = parser.parse_args()
    base = parse(args.reference.read_text(encoding="utf-8"))
    for argument in args.series:
        label, _, path = argument.partition("=")
        other = parse(Path(path).read_text(encoding="utf-8"))
        changes = changed_answers(base, other)
        print(f"## {label} : {len(changes)} réponse(s) affichée(s) changent par rapport à la référence\n")
        print("| # | Référence | " + label + " | Question |\n|---|---|---|---|")
        for before, after in changes:
            same = " (même statut, texte changé)" if before.status == after.status else ""
            print(f"| {before.id} | {before.status} | {after.status}{same} | {before.question} |")
        judged_out = sum(len(item.judged_out) for item in other.values())
        if judged_out:
            flagged = exception_extracts(other)
            print(f"\nExtraits jugés NON par le contrôle par extrait : {judged_out} ; dont {len(flagged)} avec « sauf », « à moins que », "
                  "« à l'exception » ou « ne s'applique pas » :\n")
            for id_, extract in flagged:
                print(f"- {id_} : {extract}")
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
