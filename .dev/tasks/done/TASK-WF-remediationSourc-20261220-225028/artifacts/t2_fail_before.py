"""Task 2 evidence: the new test bodies against the EARLIER first-line rule (read-only).

The earlier function is copied here from the version in HEAD (the first-line test
`_BADGE.search(first)`), and the bodies come from the new test file's own helpers.
"""

import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
spec = importlib.util.spec_from_file_location(
    "t_codex", ROOT / "tests/pr_submit/test_codex_reviews.py"
)
t = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t)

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


b = t.security_body
bl = t.security_badge_line
rows = []
for p in ("P0", "P1", "P2", "P3"):
    rows.append((f"security-layout {p} (want {p})", old_parse(b(bl(p, p))), p))
rows.append(("quote-first-line (want None)", old_parse("> " + t.badge("P1", "P1")), None))
rows.append(
    (
        "inline-code first line (want None)",
        old_parse("`![P1 Badge](https://img.shields.io/badge/P1-orange?style=flat)`"),
        None,
    )
)
rows.append(
    ("carriage-return marker (want P1)", old_parse(b(bl("P1", "P1")).replace("\n", "\r\n")), "P1")
)
rows.append(
    ("trailing-space marker (want P1)", old_parse(b(bl("P1", "P1"), marker=t.SECURITY_MARKER + "  ")), "P1")
)
wrong = 0
for name, got, want in rows:
    flag = "FAILS-ON-EARLIER-RULE" if got != want else "passes-on-earlier-rule"
    wrong += got != want
    print(f"{flag:24} {name}: earlier rule gave {got!r}")
print("cases the earlier rule got wrong:", wrong, "of", len(rows))
