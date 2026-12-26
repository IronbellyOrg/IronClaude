"""Repository guard: no tracked handoff file holds a complete secret-shaped literal.

The patterns are those of the handoff redactor, read over the raw file text. Three
matches are not a secret and are skipped: a ``${...}`` reference, a shared
placeholder, and a private-key marker or field with no key body behind it.
"""

from __future__ import annotations

import re
import secrets
from pathlib import Path

from superclaude.cli.review.handoff import safety

REPO = Path(__file__).resolve().parents[2]
ROOTS = (
    "tests/review/test_review_handoff_*",
    "src/superclaude/cli/review/handoff/**/*",
    ".dev/handoff-eval/**/*",
    "tests/fixtures/handoff/**/*",
    "src/superclaude/cli/eval/suites/handoff_*",
)
BODY = r"[A-Za-z0-9+/=]{16,}"
# these two redactor patterns match a bare marker, so here they need a body
WITH_BODY = {
    "private_key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----(?:\\n|\s)*" + BODY),
    "private_key_field": re.compile(r'"private_key"\s*:\s*"[^"\n]{0,80}?' + BODY),
}


def _secrets_in(text: str) -> list[str]:
    """Names of the patterns that match; never the matched text."""
    found = []
    for name, pattern, shared in [*safety._PATTERNS, *safety._LAST_PASS_PATTERNS]:
        pattern = WITH_BODY.get(name, pattern)
        for match in pattern.finditer(text):
            if "${" in match.group(0) or (shared and safety._is_placeholder(match)):
                continue
            found.append(name)
    found += ["private_key" for _ in WITH_BODY["private_key"].finditer(text)]
    return found


def test_no_secret_in_tracked_handoff_files():
    files = [
        path
        for root in ROOTS
        for path in REPO.glob(root)
        if path.is_file() and "__pycache__" not in path.parts
    ]
    assert any(path.name == "cases.py" for path in files)
    bad = {
        str(path.relative_to(REPO)): names
        for path in files
        if (names := _secrets_in(path.read_text(encoding="utf-8", errors="replace")))
    }
    assert bad == {}


def test_the_guard_sees_a_whole_secret():
    token = "ghp_" + secrets.token_hex(20)
    pem = "-----BEGIN " + "PRIVATE KEY-----\n" + secrets.token_hex(20)
    assert "github_token" in _secrets_in(f"x = '{token}'")
    assert "private_key" in _secrets_in(pem)
