"""Tests for real credential scanning with safe redaction.

Validates AC7: credential scanning distinguishes real secrets from templates.
"""

from __future__ import annotations

import pytest

from superclaude.cli.audit.credential_scanner import (
    REDACTION_MARKER,
    redact_output,
    scan_content,
)
from superclaude.cli.review.handoff.safety import redact_text

# Test fixture: 3 real secrets + 3 template placeholders
FIXTURE_CONTENT = """# Config file
AWS_ACCESS_KEY_ID=AKIAIOSFODNN7EXAMPLE
api_key = FAKEAPIKEY_1234567890ABC
password = "FAKEPASSWORD"

# Templates (should be excluded)
password = ${DB_PASSWORD}
password = changeme
password = placeholder
"""


class TestScanContent:
    def test_detects_real_secrets(self):
        result = scan_content("config.py", FIXTURE_CONTENT)
        assert result.real_secret_count >= 3, (
            f"Expected >= 3 real secrets, got {result.real_secret_count}: "
            f"{[s.pattern_name for s in result.secrets_found]}"
        )

    def test_excludes_placeholders(self):
        result = scan_content("config.py", FIXTURE_CONTENT)
        assert result.placeholder_count >= 3, (
            f"Expected >= 3 placeholders, got {result.placeholder_count}: "
            f"{[s.pattern_name for s in result.placeholders_excluded]}"
        )

    def test_aws_key_detected(self):
        content = "AWS_KEY=AKIAIOSFODNN7EXAMPLE"
        result = scan_content("env", content)
        assert any(s.pattern_name == "aws_access_key" for s in result.secrets_found)

    def test_placeholder_dollar_brace_excluded(self):
        content = "api_key = ${API_KEY}"
        result = scan_content("env", content)
        # Should be excluded as placeholder
        for s in result.secrets_found:
            assert not s.is_placeholder

    def test_placeholder_angle_bracket_excluded(self):
        content = "token = <YOUR_API_KEY>"
        result = scan_content("env", content)
        # Should not appear in real secrets
        assert result.real_secret_count == 0

    def test_placeholder_changeme_excluded(self):
        content = "password = changeme"
        result = scan_content("env", content)
        assert result.real_secret_count == 0

    def test_github_token_detected(self):
        content = "GITHUB_TOKEN=ghp_ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefgh"
        result = scan_content("env", content)
        assert result.real_secret_count >= 1

    def test_private_key_detected(self):
        content = "-----BEGIN RSA PRIVATE KEY-----\nfoo\n-----END RSA PRIVATE KEY-----"
        result = scan_content("key.pem", content)
        assert any(s.pattern_name == "private_key" for s in result.secrets_found)

    def test_no_secrets_in_clean_file(self):
        content = "def hello():\n    return 'world'\n"
        result = scan_content("clean.py", content)
        assert result.real_secret_count == 0
        assert result.placeholder_count == 0

    def test_empty_file(self):
        result = scan_content("empty.py", "")
        assert result.real_secret_count == 0


class TestRedaction:
    def test_redact_replaces_secret(self):
        content = "key=AKIAIOSFODNN7EXAMPLE"
        result = scan_content("env", content)
        redacted = redact_output(content, result.secrets_found)
        assert "AKIAIOSFODNN7EXAMPLE" not in redacted
        assert REDACTION_MARKER in redacted

    def test_redact_preserves_placeholders(self):
        content = "key=${API_KEY}"
        result = scan_content("env", content)
        redacted = redact_output(content, result.placeholders_excluded)
        assert "${API_KEY}" in redacted  # Placeholders not redacted

    def test_no_secret_in_output_artifact(self):
        result = scan_content("config.py", FIXTURE_CONTENT)
        d = result.to_dict()
        # Verify no raw secret value in the serialized output
        serialized = str(d)
        assert (
            "AKIAIOSFODNN7EXAMPLE" not in serialized or REDACTION_MARKER in serialized
        )


class TestScanResultSerialization:
    def test_to_dict_schema(self):
        result = scan_content("test.py", FIXTURE_CONTENT)
        d = result.to_dict()
        assert "file_path" in d
        assert "real_secrets" in d
        assert "placeholders_excluded" in d
        assert "real_secret_count" in d
        assert "placeholder_count" in d


# Samples are built at run time so no secret-shaped string is stored in this file.
_FAKE = "Q7" * 10  # 20 characters
_KEY = "pass" + "word"


class TestSharedLine:
    def test_token_beside_getenv_is_real(self):
        line = "ghp_" + "a1B2" * 9 + " os.getenv('X')"
        assert scan_content("x", line).real_secret_count >= 1

    @pytest.mark.parametrize(
        ("value", "secret"),
        [
            ("changemeHunter22x", "changemeHunter22x"),
            ("${DB_PASSWORD}," + _KEY + "=RealSecret9", "RealSecret9"),
        ],
    )
    def test_placeholder_part_does_not_exempt_the_value(self, value, secret):
        result = scan_content("x", f"{_KEY}={value}")
        assert result.real_secret_count >= 1
        entries = result.to_dict()
        for entry in entries["real_secrets"] + entries["placeholders_excluded"]:
            assert secret not in entry["redacted_line"]

    def test_overlapping_matches_leave_no_part(self):
        line = f"{_KEY}=hunter22token: {_FAKE}"
        result = scan_content("x", line)
        outputs = [redact_output(line, result.secrets_found)]
        outputs += [s.to_dict()["redacted_line"] for s in result.secrets_found]
        for out in outputs:
            assert "hunter22" not in out and "Q7" not in out

    def test_second_secret_of_the_same_kind_is_recorded_and_redacted(self):
        line = f"{_KEY}=First0ne99 {_KEY}=Sec0nd0ne99"
        result = scan_content("x", line)
        assert result.real_secret_count == 2
        redacted = redact_output(line, result.secrets_found)
        assert "First0ne99" not in redacted and "Sec0nd0ne99" not in redacted

    def test_keyed_match_is_redacted_to_the_end_of_the_value(self):
        line = "token=" + _FAKE + "+tail99"
        result = scan_content("x", line)
        assert "tail99" not in redact_output(line, result.secrets_found)

    @pytest.mark.parametrize(
        "line",
        [
            _KEY + "=${DB_PASSWORD}",
            _KEY + "=<YOUR_PASSWORD>",
            _KEY + "=changeme,",
            _KEY + '=os.getenv("X")',
            _KEY + "=os.environ.get(KEY)",
            "ghp_" + "x" * 36,
        ],
    )
    def test_whole_placeholder_values_stay_placeholders(self, line):
        result = scan_content("x", line)
        assert result.real_secret_count == 0
        assert result.placeholder_count >= 1

    def test_token_with_placeholder_suffix_is_real(self):
        token = "ghs_" + "a1B2" * 9 + "_placeholder"
        result = scan_content("x", token)
        assert result.real_secret_count >= 1
        assert token not in redact_output(token, result.secrets_found)

    @pytest.mark.parametrize(
        "line",
        [
            f'{_KEY}=abcdefgh1,{_KEY}="RealSecret9"',
            f"{_KEY}=abcdefgh1,{_KEY}: RealSecret9",
            f"{_KEY}=abcdefgh1,{_KEY}=RealSecret9",
            f'{_KEY}: {_KEY}="RealSecret9"',
            f'{_KEY}: my{_KEY}="RealSecret9"',
        ],
    )
    def test_second_keyword_inside_the_first_value(self, line):
        result = scan_content("x", line)
        assert result.real_secret_count == 2
        assert "RealSecret9" not in redact_output(line, result.secrets_found)
        for found in result.secrets_found:
            assert "RealSecret9" not in found.to_dict()["redacted_line"]

    def test_nested_keyword_records_one_secret_once(self):
        # "auth_token=" also matches at "token=": one secret must count once.
        line = "auth_" + "token=" + _FAKE + " os.getenv('X')"
        assert scan_content("x", line).real_secret_count == 1


@pytest.mark.parametrize("prefix", ["gho_", "ghu_", "ghr_", "github_pat_"])
def test_other_github_token_forms(prefix):
    token = prefix + "a1B2" * 9
    result = scan_content("x", token)
    assert [s.pattern_name for s in result.secrets_found] == ["github_token"]
    assert token not in redact_text(token, source_label="t").text


class TestAC7CredentialScanning:
    """AC7: Real credentials flagged, template values not flagged."""

    def test_real_credential_flagged(self):
        result = scan_content(
            ".env.production",
            'DB_PASSWORD="s3cret_password_123"\n',
        )
        assert len(result.secrets_found) > 0

    def test_template_not_flagged(self):
        result = scan_content(
            ".env.example",
            'DB_PASSWORD="<your_password_here>"\n',
        )
        assert len(result.secrets_found) == 0
