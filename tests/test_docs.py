"""The links between the documentation pages: every file and every section they point to exists."""

import json
import re
from collections import Counter
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
PAGES = [ROOT / "README.md", ROOT / "SECURITY.md", ROOT / "CLAUDE.md", ROOT / "eval" / "README.md", *sorted((ROOT / "docs").glob("*.md"))]


def anchors(path: Path) -> set[str]:
    """The section anchors as GitHub builds them: small letters, no punctuation, hyphens for the spaces."""
    titles = re.findall(r"^#{1,6}\s+(.+)$", path.read_text(encoding="utf-8"), re.MULTILINE)
    return {re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-") for title in titles}


@pytest.mark.parametrize("page", PAGES, ids=lambda path: path.relative_to(ROOT).as_posix())
def test_the_links_of_a_page_lead_somewhere(page):
    text = re.sub(r"```.*?```|`[^`\n]*`", "", page.read_text(encoding="utf-8"), flags=re.DOTALL)
    broken = []
    for target in re.findall(r"\]\(([^)\s]+)\)", text):
        if target.startswith(("https://", "mailto:")):
            continue
        name, _, anchor = target.partition("#")
        path = (page.parent / name).resolve() if name else page
        if not path.exists() or (anchor and anchor not in anchors(path)):
            broken.append(target)
    assert broken == []


def test_the_readme_keeps_the_notices_that_must_stay():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "pas un conseil juridique" in text
    assert "Creative Commons Attribution 4.0" in text and "© Union européenne" in text  # asked by EUR-Lex


def mean_verdicts(*runs: list[str]) -> list[float]:
    """Mean number of juste, partiel, faux and dangereux answers per run; one run may be made of several review files."""
    counts = Counter()
    for versions in runs:
        for version in versions:
            lines = (ROOT / "eval" / "reviews" / f"{version}.jsonl").read_text(encoding="utf-8").splitlines()
            counts.update(json.loads(line)["verdict"] for line in lines if line.strip())
    return [counts[verdict] / len(runs) for verdict in ("juste", "partiel", "faux", "dangereux")]


@pytest.mark.parametrize(
    ("mode", "exam", "runs"),
    [
        ("local", "final", [["final_local_v2", "final_local_author"]]),
        ("distant", "final", [["final_remote_v2", "final_remote_author"]]),
        ("local", "2", [["exam2_local_1"], ["exam2_local_2"], ["exam2_local_3"]]),
        ("distant", "2", [["exam2_remote_1"], ["exam2_remote_2"], ["exam2_remote_3"]]),
    ],
)
def test_the_exam_figures_of_the_readme_are_those_of_the_reviews(mode, exam, runs):
    rows, current = {}, None
    for line in (ROOT / "README.md").read_text(encoding="utf-8").splitlines():
        cells = [cell.strip(" *") for cell in line.strip("|").split("|")]
        if len(cells) == 7 and cells[1] in ("local", "distant"):
            current = cells[0] or current  # the second row of an exam leaves its name out
            rows[current.split(",")[0].removeprefix("Examen "), cells[1]] = cells[3:]
    shown = [float(cell.replace(",", ".")) for cell in rows[exam, mode]]
    assert shown == [round(value, 1) for value in mean_verdicts(*runs)]


def test_every_command_of_the_documentation_names_a_script_that_exists():
    for page in [page for page in PAGES if page.name != "CLAUDE.md"]:  # CLAUDE.md also names scripts still to be written
        for name in re.findall(r"scripts[\\/](\w+\.py)", page.read_text(encoding="utf-8")):
            assert (ROOT / "scripts" / name).exists(), f"{page.name}: {name}"


def test_no_command_of_the_documentation_overwrites_reviewed_answers():
    """answer_questions.py replaces eval/answers_<version>.md: an example must not name a version that has been reviewed."""
    for page in PAGES:
        for version in re.findall(r"answer_questions\.py[^\n`]*--version (\w+)", page.read_text(encoding="utf-8")):
            assert not (ROOT / "eval" / f"answers_{version}.md").exists(), f"{page.name}: --version {version}"
