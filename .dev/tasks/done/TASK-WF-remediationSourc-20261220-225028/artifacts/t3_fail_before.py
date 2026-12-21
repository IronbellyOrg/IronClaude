"""Task 3 evidence: the new caller test fails when the parser goes back to the earlier rule.

The earlier first-line rule is patched into `superclaude.pr_submit.reviewers` (both callers,
`_codex_selection` and `list_review_threads`, look the parser up there) and the new test
function is called on the PR 336 fixture. Read-only.
"""

import importlib.util
import json
import re
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
spec = importlib.util.spec_from_file_location(
    "t_codex", ROOT / "tests/pr_submit/test_codex_reviews.py"
)
t = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t)

from superclaude.pr_submit import reviewers  # noqa: E402

_BADGE = re.compile(r"!\[P(\d) Badge\]\(https://img\.shields\.io/badge/P(\d)-[^)\s]*\)")


def old_parse(body):
    if not isinstance(body, str):
        return None
    badges = _BADGE.findall(body)
    if len(badges) != 1:
        return None
    alt, url = badges[0]
    if alt != url or alt not in "0123":
        return None
    first = next((line for line in body.splitlines() if line.strip()), "")
    if not _BADGE.search(first):
        return None
    return f"P{alt}"


def load():
    return json.loads(
        (ROOT / "tests/pr_submit/fixtures/codex-findings-pr336.json").read_text()
    )


t.test_security_layout_p1_reaches_both_callers_of_the_parser(load())
print("current rule: new caller test passes")

real = reviewers.parse_codex_priority
reviewers.parse_codex_priority = old_parse
try:
    t.test_security_layout_p1_reaches_both_callers_of_the_parser(load())
    print("earlier rule: new caller test PASSES (unexpected)")
except AssertionError as exc:
    line = traceback.extract_tb(exc.__traceback__)[-1]
    print(f"earlier rule: new caller test FAILS as expected at test line {line.lineno}: {line.line}")
finally:
    reviewers.parse_codex_priority = real

# The second caller on its own: under the earlier rule the changed thread's row has no priority.
snap = load()
first_codex = next(
    th
    for th in snap["threads"]
    if th["comments"]["nodes"][0]["author"]["login"] == t.CODEX
)["comments"]["nodes"][0]
first_codex["body"] = t.security_body(t.security_badge_line("P1", "P1"))
reviewers.parse_codex_priority = old_parse
try:
    rows = reviewers.list_review_threads(snap, t.CONTRACT)
finally:
    reviewers.parse_codex_priority = real
row = next(r for r in rows if r["comment_id"] == first_codex["databaseId"])
print("earlier rule, list_review_threads row of the changed thread:", row["priority"], row["severity"])
rows = reviewers.list_review_threads(snap, t.CONTRACT)
row = next(r for r in rows if r["comment_id"] == first_codex["databaseId"])
print("current rule, list_review_threads row of the changed thread:", row["priority"], row["severity"])
