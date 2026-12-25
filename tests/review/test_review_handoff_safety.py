"""Tests for the /sc:handoff secret safety wrapper.

No complete secret literal lives in this file: every token is built at test
time from a prefix literal plus a random suffix.
"""

from __future__ import annotations

import inspect
import json
import re
import secrets
import string

import pytest

from superclaude.cli.audit.credential_scanner import REDACTION_MARKER, scan_content
from superclaude.cli.review.handoff import safety
from superclaude.cli.review.handoff.safety import (
    EXTRA_PATTERNS,
    UNSCANNABLE_MARKER,
    redact_text,
    scan_json_line,
)

ALNUM = string.ascii_letters + string.digits
UPPER = string.ascii_uppercase + string.digits


def rand(n: int, alphabet: str = ALNUM) -> str:
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _pem(kind: str = "PRIVATE KEY") -> str:
    return f"-----BEGIN {kind}-----\n{rand(64)}\n{rand(64)}\n-----END {kind}-----"


# pattern name -> builder returning (text holding the token, secret part)
def _case(prefix: str, suffix: str, tail: str = "") -> tuple[str, str]:
    return f"note {prefix}{suffix}{tail} end", suffix


CASES = {
    "aws_access_key": lambda: _case("AKIA", rand(16, UPPER)),
    "aws_secret_key": lambda: _case("aws_secret_access_key=", rand(40)),
    "github_token": lambda: _case("ghs_", rand(40)),
    "github_classic_token": lambda: _case("ghp_", rand(36)),
    "generic_api_key": lambda: _case("api_key=", rand(24)),
    "generic_token": lambda: _case("token=", rand(24)),
    "generic_password": lambda: _case("password=", rand(12)),
    "private_key": lambda: (f"a\n{_pem()}\nb", "-----BEGIN"),
    "slack_token": lambda: _case("xoxb-", rand(14, string.digits)),
    "stripe_key": lambda: _case("sk_live_", rand(26)),
    "openai_style_key": lambda: _case("sk-proj-", rand(40)),
    "google_api_key": lambda: _case("AIza", rand(35, ALNUM + "_-")),
    "jwt": lambda: _case("eyJ", f"{rand(12)}.eyJ{rand(12)}.{rand(16)}"),
    "bearer_header": lambda: _case("Authorization: Bearer ", rand(32)),
    "url_credentials": lambda: _case("postgres://user:", rand(14), "@db.internal"),
    "private_key_field": lambda: _case('"private_key": "', rand(40), '"'),
}


def test_cases_cover_every_pattern():
    names = {name for name, _pat, _shared in safety._PATTERNS} | {"private_key"}
    assert set(CASES) == names
    assert len(EXTRA_PATTERNS) == 6


@pytest.mark.parametrize("name", sorted(CASES))
def test_every_pattern_redacts_and_reports_no_matched_text(name, capsys):
    text, secret_part = CASES[name]()
    result = redact_text(text, source_label="src.jsonl")
    assert secret_part not in result.text
    assert REDACTION_MARKER in result.text
    assert result.hits[name] >= 1
    last_line = text.count("\n") + 1
    assert all(
        h.label == "src.jsonl" and 1 <= h.line <= last_line for h in result.reports
    )
    shown = repr(result) + str(result.hits) + repr(result.reports)
    assert secret_part not in shown
    assert text not in shown
    out = capsys.readouterr()
    assert out.out == "" and out.err == ""


def test_placeholder_nearby_does_not_exempt_a_real_token():
    token = "ghp_" + rand(36)
    text = f"{token}.....os.getenv('X')"  # 5 characters apart, one string
    assert scan_content("x", text).real_secret_count == 0  # the old scanner misses it
    result = redact_text(text, source_label="t")
    assert token not in result.text
    assert result.hits["github_token"] == 1
    assert result.text.endswith("os.getenv('X')")


@pytest.mark.parametrize(
    "text",
    [
        "api_key=${API_KEY}",
        "password=${DB_PASSWORD}",
        "password=changeme",
        "token: xxxxxxxxxxxxxxxxxxxxxxxx",
    ],
)
def test_proven_placeholder_values_are_exempt(text):
    result = redact_text(text, source_label="t")
    assert result.text == text
    assert not result.hits


def test_placeholder_exemption_is_per_match_not_per_line():
    token = "ghp_" + rand(36)
    result = redact_text(f"password=${{DB_PASSWORD}} then {token}", source_label="t")
    assert "password=${DB_PASSWORD}" in result.text
    assert token not in result.text


def test_two_tokens_of_one_pattern_are_both_redacted():
    a, b = "ghp_" + rand(36), "ghp_" + rand(36)
    result = redact_text(f"first {a} second {b}", source_label="t")
    assert a not in result.text and b not in result.text
    assert result.hits["github_token"] == 2
    assert result.text.count(REDACTION_MARKER) == 2


def test_report_carries_line_number_of_the_match():
    token = "ghp_" + rand(36)
    result = redact_text(f"one\ntwo\nthree {token}", source_label="f.txt")
    assert [(h.pattern, h.label, h.line) for h in result.reports][0] == (
        "github_token",
        "f.txt",
        3,
    )


@pytest.mark.parametrize(
    "kind", ["PRIVATE KEY", "RSA PRIVATE KEY", "OPENSSH PRIVATE KEY"]
)
def test_private_key_block_is_suppressed_whole(kind):
    pem = _pem(kind)
    body = pem.splitlines()[1]
    result = redact_text(f"before\n{pem}\nafter", source_label="t")
    assert body not in result.text
    assert "BEGIN" not in result.text and "END" not in result.text
    assert result.text.startswith("before\n") and result.text.endswith("\nafter")
    assert result.hits["private_key"] == 1


def test_private_key_without_close_suppresses_the_rest():
    result = redact_text(
        f"keep\n-----BEGIN PRIVATE KEY-----\n{rand(64)}\nlost", source_label="t"
    )
    assert result.text == f"keep\n{REDACTION_MARKER}"


def test_stuck_text_becomes_unscannable_after_three_passes(monkeypatch):
    marker_pattern = re.compile(re.escape(REDACTION_MARKER))
    monkeypatch.setattr(
        safety, "_PATTERNS", [*safety._PATTERNS, ("stuck", marker_pattern, False)]
    )
    calls = []
    real = safety._find_spans
    monkeypatch.setattr(safety, "_find_spans", lambda t: calls.append(t) or real(t))
    result = redact_text("ghp_" + rand(36), source_label="t")
    assert result.text == UNSCANNABLE_MARKER
    assert len(calls) == safety.MAX_PASSES + 1  # 3 scan-redact passes, 1 check


def test_clean_text_is_returned_unchanged_in_one_scan():
    result = redact_text(
        "nothing secret here\nsk-short, risk-assessment", source_label="t"
    )
    assert result.text == "nothing secret here\nsk-short, risk-assessment"
    assert not result.hits and not result.reports


def test_redact_text_rejects_non_text_without_echoing_it():
    secret = ("ghp_" + rand(36)).encode()
    with pytest.raises(TypeError) as exc:
        redact_text(secret, source_label="t")  # type: ignore[arg-type]
    assert secret.decode() not in str(exc.value)


def test_module_does_not_use_the_scanner_scan_function_or_to_dict():
    source = inspect.getsource(safety)
    assert "scan_content" not in source
    assert "to_dict" not in source


# --- JSON records -----------------------------------------------------------


def test_json_record_with_canary_yields_redacted_line_and_hit_count():
    canary = "ghp_" + rand(36)
    record = {
        "type": "assistant",
        "message": {"content": [{"type": "text", "text": f"use {canary} please"}]},
    }
    result = scan_json_line(json.dumps(record), source_label="log", line_number=7)
    assert canary not in result.text
    assert canary not in repr(result)
    assert sum(result.hits.values()) >= 1
    assert result.hits["github_token"] == 1
    assert result.reports and {h.line for h in result.reports} == {7}
    parsed = json.loads(result.text)
    assert parsed["message"]["content"][0]["text"] == f"use {REDACTION_MARKER} please"


def test_json_placeholder_word_elsewhere_in_record_does_not_hide_a_token():
    canary = "AKIA" + rand(16, UPPER)
    record = {"a": "see os.getenv( and ${HOME}", "b": f"id {canary}", "c": canary}
    result = scan_json_line(json.dumps(record))
    assert canary not in result.text
    assert result.hits["aws_access_key"] == 2


def test_json_escaped_token_is_found_after_decoding():
    suffix = rand(36)
    raw = '{"text": "\\u0067hp_' + suffix + '"}'  # \u0067 is "g"
    assert suffix in raw  # a raw-line scan would not see the token
    result = scan_json_line(raw)
    assert suffix not in result.text
    assert result.hits["github_token"] == 1


@pytest.mark.parametrize(
    "key",
    [
        "api_key",
        "Authorization",
        "client_secret",
        "DB_PASSWORD",
        "refresh_token",
        "credentials",
    ],
)
def test_json_key_deny_list_replaces_the_whole_value(key):
    value = {"nested": ["harmless words", 12]}
    result = scan_json_line(json.dumps({key: value, "keep": "ok"}))
    parsed = json.loads(result.text)
    assert parsed[key] == REDACTION_MARKER
    assert parsed["keep"] == "ok"
    assert result.hits[safety.KEY_DENY_NAME] == 1
    assert "harmless" not in result.text


def test_json_key_that_is_itself_a_secret_is_redacted():
    canary = "ghp_" + rand(36)
    result = scan_json_line(json.dumps({canary: 1, "other": 2}))
    assert canary not in result.text
    assert json.loads(result.text)[REDACTION_MARKER] == 1


def test_json_colliding_redacted_keys_keep_both_values():
    keys = ["ghp_" + rand(36), "ghp_" + rand(36)]
    result = scan_json_line(json.dumps({keys[0]: 1, keys[1]: 2}))
    assert sorted(json.loads(result.text).values()) == [1, 2]


def test_json_line_that_is_not_json_is_redacted_as_text():
    canary = "ghp_" + rand(36)
    result = scan_json_line(f"not json {canary}", line_number=4)
    assert canary not in result.text
    assert result.hits["github_token"] == 1
    assert result.reports[0].line == 4


def test_json_too_deep_falls_back_to_text_redaction():
    canary = "ghp_" + rand(36)
    line = "[" * 3000 + json.dumps(canary) + "]" * 3000
    result = scan_json_line(line)
    assert canary not in result.text


def test_json_scalars_pass_through():
    assert json.loads(scan_json_line('{"n": 3, "b": true, "z": null}').text) == {
        "n": 3,
        "b": True,
        "z": None,
    }
