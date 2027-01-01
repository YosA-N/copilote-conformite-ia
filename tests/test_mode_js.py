"""The mode shown by the web page is always the mode used (static/mode.js), run with Node.js, without a browser.

Defect found on 31/12/2026: the page still showed « Rien ne sort de votre ordinateur » while a question left for Groq.
Skipped when Node.js is absent; the CI runs it on Windows and Ubuntu.
"""

import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

STATIC = Path(__file__).resolve().parents[1] / "src" / "compliance_copilot" / "static"
NODE = shutil.which("node")
assert NODE or not os.getenv("CI"), "Node.js is missing in the CI: the test of the mode would be skipped in silence"
needs_node = pytest.mark.skipif(NODE is None, reason="Node.js absent")

# A server whose answers are released one by one, in the order chosen by the test.
HARNESS = """
const { createModeControl } = require(process.argv[1]);
const waiting = [], seen = [];
const control = createModeControl({
  initial: "remote",
  fetchStatus: (mode) => new Promise((resolve, reject) => waiting.push({ mode, resolve, reject })),
  onChange: (view) => seen.push([view.mode, view.phase, view.canAsk]),
});
const settle = () => new Promise((resolve) => setImmediate(resolve));
const answer = async (index, data) => { waiting[index].resolve(data || { kind: "status", mode: waiting[index].mode }); await settle(); };
const fail = async (index) => { waiting[index].reject(new Error("down")); await settle(); };
(async () => { SCENARIO; console.log(JSON.stringify({ seen, last: control.view() })); })();
"""


def run(scenario: str) -> dict:
    done = subprocess.run([NODE, "-e", HARNESS.replace("SCENARIO", scenario), str(STATIC / "mode.js")],
                          capture_output=True, text=True, encoding="utf-8", timeout=30, check=True)
    return json.loads(done.stdout)


@needs_node
def test_a_click_changes_the_mode_at_once_and_blocks_questions_until_the_server_confirms():
    result = run('control.select("local"); await answer(0); control.select("remote"); await settle();')
    assert result["seen"] == [["local", "checking", False], ["local", "ready", True], ["remote", "checking", False]]
    assert run('control.select("local"); await answer(0); control.select("remote"); await answer(1);')["last"]["canAsk"] is True


@needs_node
def test_a_late_answer_never_brings_back_the_other_mode():
    result = run('control.select("local"); control.select("remote"); await answer(1); await answer(0);')
    assert [result["last"][key] for key in ("mode", "phase", "canAsk")] == ["remote", "ready", True]
    assert result["last"]["status"]["mode"] == "remote"


@needs_node
def test_a_late_failure_does_not_hide_the_mode_chosen_since():
    result = run('control.select("local"); control.select("remote"); await answer(1); await fail(0);')
    assert [result["last"][key] for key in ("mode", "phase")] == ["remote", "ready"]


@needs_node
@pytest.mark.parametrize("failure", [
    "await fail(1);",
    'await answer(1, { kind: "error", title: "Erreur" });',
    'await answer(1, { kind: "config_error" });',
    'await answer(1, { kind: "status", mode: "local" });',  # the server confirms another mode than the one shown
    "waiting[1].resolve(null); await settle();",
])
def test_no_question_can_leave_after_a_failure_until_a_new_check(failure):
    start = f'control.select("local"); await answer(0); control.select("remote"); {failure}'
    last = run(start)["last"]
    assert [last[key] for key in ("mode", "phase", "canAsk", "status")] == ["remote", "failed", False, None]
    assert run(f'{start} control.select("remote"); await answer(2);')["last"]["canAsk"] is True


def test_the_page_has_no_other_mode_than_the_one_of_mode_js():
    script = (STATIC / "app.js").read_text(encoding="utf-8")
    page = (STATIC / "index.html").read_text(encoding="utf-8")
    assert "state.mode" not in script and script.count("createModeControl(") == 1
    assert "const { mode, canAsk } = modeControl.view();" in script and "JSON.stringify({ question, mode })" in script
    assert page.index("/static/mode.js") < page.index("/static/app.js")
    assert 'id="submit-btn" disabled' in page  # no question before the first answer of the server
