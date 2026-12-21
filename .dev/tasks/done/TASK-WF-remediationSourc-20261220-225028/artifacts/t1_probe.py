"""Task 1 evidence: parse_codex_priority on the layouts named in the plan (read-only)."""

from superclaude.pr_submit.reviewers import parse_codex_priority

MARK = "<!-- codex-security-review-finding:v1 -->"
HEAD = "### 🛡️ Codex Security Review · _Automatically triggered_"


def badge(n="1", m=None, colour="orange"):
    m = n if m is None else m
    return f"![P{n} Badge](https://img.shields.io/badge/P{m}-{colour}?style=flat)"


LIVE = f"**<sub><sub>{badge()}</sub></sub> Security: title**"


def sec(line, mark=MARK, head=HEAD, tail="\n\nExplanation.\n\nUseful? React with 👍 / 👎."):
    parts = [p for p in (mark, head, line) if p is not None]
    return "\n\n".join(parts) + tail


CASES = {
    "live P1": (sec(LIVE), "P1"),
    "live P0": (sec(f"**<sub><sub>{badge('0')}</sub></sub> x**"), "P0"),
    "live P3": (sec(f"**<sub><sub>{badge('3')}</sub></sub> x**"), "P3"),
    "fixture heading no emoji": (sec(f"**{badge('2', colour='yellow')} Security: a finding**", head="### Codex Security Review"), "P2"),
    "first line ordinary": (f"**{badge('2', colour='yellow')} Title**\n\ntext", "P2"),
    "CR marker": (sec(LIVE, mark=MARK + "\r").replace("\n", "\r\n"), "P1"),
    "trailing space marker": (sec(LIVE, mark=MARK + "  "), "P1"),
    "no badge": (sec("Security: title"), None),
    "two badges": (sec(LIVE + "\n\n" + badge()), None),
    "mismatch": (sec(f"**{badge('1', '2')} x**"), None),
    "P4": (sec(f"**{badge('4')} x**"), None),
    "quote in security layout": (sec(f"> {badge()}"), None),
    "quote first line": (f"> {badge()}\n", None),
    "backticks": (sec(f"`{badge()}`"), None),
    "fence": (sec("```\n" + badge() + "\n```"), None),
    "four spaces": (sec("    " + badge()), None),
    "later paragraph": (sec("Intro prose.\n\n" + badge()), None),
    "marker without heading": (sec(LIVE, head=None), None),
    "heading without marker": (sec(LIVE, mark=None), None),
    "no line after heading": (f"{MARK}\n\n### Codex Security Review {badge()}", None),
    "intro line first": ("An intro line first\n" + badge(), None),
    "not a string": (None, None),
}

bad = 0
for name, (body, want) in CASES.items():
    got = parse_codex_priority(body)
    flag = "ok" if got == want else "FAIL"
    bad += flag == "FAIL"
    print(f"{flag:4} {name}: got={got!r} want={want!r}")
print("failures:", bad)
