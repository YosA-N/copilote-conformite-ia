"""Offline tests for scripts/scan_secrets.py. The fake keys are built at run time, so that this file
does not look like a secret to the scanner itself."""

import importlib.util
from pathlib import Path
from types import SimpleNamespace

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "scan_secrets.py"
spec = importlib.util.spec_from_file_location("scan_secrets", SCRIPT)
scan_secrets = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scan_secrets)

GROQ_LIKE = "gsk_" + "A1b2" * 10
OPENAI_LIKE = "sk-" + "Z9y8" * 8


def test_key_shapes_are_found():
    assert scan_secrets.find_secrets(f"key: {GROQ_LIKE}", []) == ["clé Groq (gsk_…)"]
    assert "clé OpenAI (sk-…)" in scan_secrets.find_secrets(f"OPENAI={OPENAI_LIKE}", [])
    assert "affectation d'une clé" in scan_secrets.find_secrets('api_key = "' + "q" * 24 + '"', [])


def test_other_common_secrets_are_found():
    for prefix, kind in [("ghp_", "jeton GitHub"), ("github_pat_", "jeton GitHub"), ("hf_", "jeton Hugging Face")]:
        assert kind in scan_secrets.find_secrets(f"value {prefix}{'A1b2' * 10}", [])
    assert "clé privée" in scan_secrets.find_secrets("-----BEGIN " + "OPENSSH PRIVATE KEY-----", [])


def test_values_of_secret_variables_of_env_are_found_without_being_returned(tmp_path):
    secret = "my-own-" + "s3cr3t" * 4
    env = tmp_path / ".env"
    env.write_text(f"LLM_MODEL=qwen3:4b-instruct\nGROQ_API_KEY={secret}\nLLM_API_KEY_ENV=GROQ_API_KEY\n", encoding="utf-8")

    values = scan_secrets.secret_values(env)
    found = scan_secrets.find_secrets(f"oops {secret} committed", values)

    assert values == [secret]  # LLM_API_KEY_ENV holds a variable name, not a secret; LLM_MODEL is not secret
    assert found == ["valeur d'une variable secrète de .env"] and all(secret not in kind for kind in found)


def test_ordinary_code_is_not_taken_for_a_secret():
    code = (
        "tokens_per_second=completion_tokens / writing_seconds\n"
        "llm_api_key_env=os.getenv('LLM_API_KEY_ENV', DEFAULT_API_KEY_ENV)\n"
        "LLM_API_KEY_ENV=GROQ_API_KEY\n"
    )

    assert scan_secrets.find_secrets(code, []) == []


def test_all_scans_the_tracked_files_instead_of_the_staged_ones(monkeypatch, capsys):
    """In CI nothing is staged: --all reads every tracked file."""
    asked = []

    def fake_git(*args):
        asked.append(args)
        if "--error-unmatch" in args:
            return SimpleNamespace(stdout="", returncode=1)  # .env is not tracked
        text = "clean.py\nleak.py\n" if "ls-files" in args else f"key: {GROQ_LIKE}" if args[-1].endswith("leak.py") else "x = 1"
        return SimpleNamespace(stdout=text, returncode=0)

    monkeypatch.setattr(scan_secrets, "git", fake_git)
    monkeypatch.setattr(scan_secrets, "secret_values", lambda path: [])

    assert scan_secrets.main(["--all"]) == 1
    shown = capsys.readouterr().out
    assert "leak.py : clé Groq" in shown and "clean.py" not in shown and GROQ_LIKE not in shown
    assert not any("--cached" in args for args in asked)


def test_a_file_that_cannot_be_read_blocks_the_scan(monkeypatch, capsys):
    def fake_git(*args):
        if args[0] == "show":
            return SimpleNamespace(stdout="", returncode=128)
        if "--error-unmatch" in args:
            return SimpleNamespace(stdout="", returncode=1)
        return SimpleNamespace(stdout="file.py\n", returncode=0)

    monkeypatch.setattr(scan_secrets, "git", fake_git)
    monkeypatch.setattr(scan_secrets, "secret_values", lambda path: [])

    assert scan_secrets.main(["--all"]) == 1 and "file.py : illisible" in capsys.readouterr().out


def test_a_staged_file_with_an_accent_in_its_name_is_read(monkeypatch, capsys):
    """Without core.quotepath=off, Git writes « cl\\303\\251.py »: the file could not be read."""
    def fake_git(*args):
        if "--error-unmatch" in args:
            return SimpleNamespace(stdout="", returncode=1)
        if "diff" in args:
            return SimpleNamespace(stdout="clé.py\n" if "core.quotepath=off" in args else '"cl\\303\\251.py"\n', returncode=0)
        known = args[-1].endswith("clé.py")
        return SimpleNamespace(stdout=f"key: {GROQ_LIKE}" if known else "", returncode=0 if known else 128)

    monkeypatch.setattr(scan_secrets, "git", fake_git)
    monkeypatch.setattr(scan_secrets, "secret_values", lambda path: [])
    assert scan_secrets.main([]) == 1
    assert "clé Groq" in capsys.readouterr().out
