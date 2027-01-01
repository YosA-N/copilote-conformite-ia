"""Offline tests for the environment checks: they never contact a real Ollama server."""

import json
import urllib.error

import pytest

from compliance_copilot import health


def test_current_python_is_supported():
    assert health.check_python_version().ok


def test_old_python_is_rejected():
    result = health.check_python_version((3, 10, 0))

    assert not result.ok
    assert result.version == "3.10.0"


def test_ollama_reachable(monkeypatch):
    fake_responses = {
        "http://localhost:11434/api/version": {"version": "0.40.7"},
        "http://localhost:11434/api/tags": {"models": [{"name": "bge-m3:latest"}]},
    }
    monkeypatch.setattr(health, "_get_json", lambda url, timeout: fake_responses[url])

    result = health.check_ollama("http://localhost:11434/")

    assert result.ok
    assert result.version == "0.40.7"
    assert result.models == ["bge-m3:latest"]


def test_ollama_unreachable(monkeypatch):
    def refuse_connection(url, timeout):
        raise urllib.error.URLError("connection refused")

    monkeypatch.setattr(health, "_get_json", refuse_connection)

    result = health.check_ollama("http://localhost:11434")

    assert not result.ok
    assert "connection refused" in result.error


@pytest.mark.parametrize("version, tags", [
    ({"version": "0.40.7"}, {"models": [{"size": 1}]}), ({"version": "0.40.7"}, {"models": ["bge-m3"]}), ({"version": "0.40.7"}, []),
    ({}, {"models": []}), ([], {"models": []}),
])
def test_another_program_on_the_port_is_reported_without_a_crash(monkeypatch, version, tags):
    monkeypatch.setattr(health, "_get_json", lambda url, timeout: version if url.endswith("version") else tags)

    result = health.check_ollama("http://localhost:11434")

    assert not result.ok and "réponse inattendue" in result.error


def test_a_page_that_is_not_json_is_reported_the_same_way(monkeypatch):
    def not_json(url, timeout):
        raise json.JSONDecodeError("Expecting value", "<html>", 0)

    monkeypatch.setattr(health, "_get_json", not_json)
    assert "réponse inattendue" in health.check_ollama("http://localhost:11434").error


def test_no_model_installed_is_not_an_error(monkeypatch):
    monkeypatch.setattr(health, "_get_json", lambda url, timeout: {"version": "1"} if url.endswith("version") else {"models": None})
    assert health.check_ollama("http://localhost:11434").models == []
