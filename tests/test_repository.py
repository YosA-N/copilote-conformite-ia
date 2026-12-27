"""What protects the repository itself: ignored files, pinned dependencies, a CI without rights nor secrets."""

import re
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")


@pytest.mark.parametrize("name", [".env", ".env.local", ".env.bak", ".env.save", "src/.env", ".streamlit/secrets.toml", "data/index/x"])
def test_files_that_may_hold_a_secret_are_ignored(name):
    assert git("check-ignore", "-q", "--no-index", name).returncode == 0


def test_only_the_example_of_env_is_tracked_and_it_holds_no_key():
    tracked = [name for name in git("ls-files").stdout.splitlines() if re.search(r"(^|/)\.env", name)]
    assert tracked == [".env.example"] and git("check-ignore", "-q", "--no-index", ".env.example").returncode == 1
    text = (ROOT / ".env.example").read_text(encoding="utf-8")
    assert re.findall(r"^#?\s*GROQ_API_KEY=(.*)$", text, re.MULTILINE) == [""]


def test_every_dependency_has_an_exact_version():
    lines = (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines()
    needed = [line for line in lines if line.strip() and not line.startswith("#")]
    assert needed.pop() == "-e ." and all(re.fullmatch(r"[A-Za-z0-9_.\-\[\]]+==[0-9][\w.]*", line) for line in needed)


def test_the_ci_reads_only_uses_no_secret_and_pins_its_actions():
    for path in (ROOT / ".github" / "workflows").glob("*.yml"):
        text = path.read_text(encoding="utf-8")
        assert "permissions:\n  contents: read" in text and "pull_request_target" not in text and "${{ secrets" not in text
        used = re.findall(r"uses:\s*(\S+)", text)
        assert used and all(re.fullmatch(r"[\w./-]+@[0-9a-f]{40}", action) for action in used)
