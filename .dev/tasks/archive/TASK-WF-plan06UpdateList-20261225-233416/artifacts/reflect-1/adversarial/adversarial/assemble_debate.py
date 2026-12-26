"""Assemble invariant-probe.md and debate-transcript.md from the round files.

The only text written here that is not copied from a round file is the RESOLVED table below:
the status of each probe item after Round 3, with the lines of the Round 3 files that settle it.
"""

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    return (HERE / name).read_text(encoding="utf-8").strip()


def demote(text):
    """Push headings two levels down so a round file nests under its transcript heading."""
    return re.sub(r"^(#+) ", lambda m: "#" * (len(m.group(1)) + 2) + " ", text, flags=re.M)


# Probe items the fault-finder marked UNADDRESSED, and how Round 3 settled each one.
RESOLVED = {
    "INV-001": "Round 3, both advocates: the check is called three times (no skill installed; one skill installed; "
               "a readable command whose skill is missing), so each of the three returns of `doctor.py:362-380` is "
               "reached with an unreadable file present. Both reject the fault-finder's own fix as not enough alone. "
               "In the repair of the unreadable-file test (plan line 48).",
    "INV-002": "Round 3, both advocates: every one of the three calls asserts the unreadable line in `warnings` as "
               "well as `details`. In the repair of the unreadable-file test (plan line 48).",
    "INV-003": "Round 3, both advocates: a second unreadable entry and the exact two-path line; a build that stops at "
               "the first unreadable file names only one, in any visiting order. Both reject `sorted()` in plan line 99 "
               "as a fix. In the repair of plan line 48.",
    "INV-004": "Round 3, both advocates: a first call of `install-skill no-such-skill`, before the replacement, "
               "asserts exit code 1 and the mark once (passes today, a guard). In the cross-mark repair (plan line 42).",
    "INV-005": "Round 3, both advocates: the same second unreadable entry as INV-003; the asserted line holds both "
               "paths. In the repair of plan line 48.",
    "INV-010": "Round 3, both advocates: plan line 27 says \"before the first commit\" and plan line 29 says "
               "\"before each commit\"; code taken in before the changelog commit is not retested, and the plan says so. "
               "In the changelog-commit repair.",
}

# --- invariant-probe.md -------------------------------------------------
raw = read("invariant-probe-raw.md")
entries = re.findall(
    r"^ID: (INV-\d+)\nCATEGORY: (.+)\nASSUMPTION: (.+)\nSTATUS: (.+)\nSEVERITY: (.+)\nEVIDENCE: (.+)$",
    raw,
    flags=re.M,
)
assert len(entries) == 10, len(entries)
before = [e for e in entries if e[3] == "UNADDRESSED"]
assert {e[0] for e in before} == set(RESOLVED), [e[0] for e in before]
high_before = [e[0] for e in before if e[4] == "HIGH"]
assert high_before == ["INV-001", "INV-002"], high_before
final = [
    (i, c, a, "ADDRESSED" if i in RESOLVED else s, v, e + (" " + RESOLVED[i] if i in RESOLVED else ""))
    for i, c, a, s, v, e in entries
]
rows = [
    "| %s | %s | %s | %s | %s | %s |" % (i, c, a.replace("|", "/"), s, v, e.replace("|", "/"))
    for i, c, a, s, v, e in final
]
un = [e for e in final if e[3] == "UNADDRESSED"]
count = {sev: sum(1 for e in un if e[4] == sev) for sev in ("HIGH", "MEDIUM", "LOW")}
count_before = {sev: sum(1 for e in before if e[4] == sev) for sev in ("HIGH", "MEDIUM", "LOW")}
(HERE / "invariant-probe.md").write_text(
    "# Invariant Probe Results\n\n## Round 2.5: Fault-Finder Analysis (status after Round 3)\n\n"
    "| ID | Category | Assumption | Status | Severity | Evidence |\n"
    "|----|----------|------------|--------|----------|----------|\n"
    + "\n".join(rows)
    + "\n\n## Summary\n\n"
    + "- **Total findings**: %d\n- **ADDRESSED**: %d\n- **UNADDRESSED**: %d\n"
    % (len(final), len(final) - len(un), len(un))
    + "".join("  - %s: %d\n" % (k, v) for k, v in count.items())
    + "\n## Status as the fault-finder returned it (before Round 3)\n\n"
    + "- UNADDRESSED: %d (HIGH %d: %s; MEDIUM %d; LOW %d). ADDRESSED: %d.\n"
    % (len(before), count_before["HIGH"], ", ".join(high_before), count_before["MEDIUM"], count_before["LOW"],
       len(entries) - len(before))
    + "- The two HIGH items blocked convergence. Round 3 was run for the six unaddressed items "
    "(round3-variant-1.md, round3-variant-2.md); the Evidence column above ends with how each was settled.\n"
    + "\nThe fault-finder's full text, including what it checked with no finding, is in invariant-probe-raw.md.\n",
    encoding="utf-8",
)
assert count["HIGH"] == 0

# --- debate-transcript.md ----------------------------------------------
MATRIX = read("scoring-matrix.md")
parts = [
    "# Adversarial Debate Transcript",
    "## Metadata\n\n"
    "- Depth: standard\n"
    "- Rounds completed: 2, plus Round 2.5 (invariant probe) and one more round (Round 3) for the probe's unaddressed items\n"
    "- Convergence achieved: 100% of diff points (12 of 12) and 6 of 6 probe items settled, status CONVERGED "
    "(no HIGH unaddressed item left)\n"
    "- Convergence threshold: 80%\n"
    "- Focus areas: correctness, coverage, deviation-classification\n"
    "- Advocate count: 2 (model alias sonnet for both sides; fault-finder sonnet; judge: the orchestrating session)\n"
    "- Note: Rounds 2 and 3 used a fresh advocate session per side that read the earlier round files (a follow-up "
    "message to a helper session is refused by the launch-level guard).\n"
    "- Orchestrator observations given to both Round 2 advocates: (O1) `src/superclaude/cli/__init__.py` imports "
    "`main` from `.main`, so any new process that imports a module of `superclaude.cli` loads the real `main.py`; "
    "(O2) the full test run before the commit keeps the normal environment on the written order of the coordinator, "
    "who approves the plan; (O3) collect-only output of 2026-12-25: the whole update test file holds 32 tests and "
    "Task 2's filter selects 32 of 32; nobody ran the tests.",
    "## Round 1: Advocate Statements",
    "### Variant 1 Advocate (reviewer-1-card, sonnet)\n\n" + demote(read("round1-variant-1.md")),
    "### Variant 2 Advocate (reviewer-2-card, sonnet)\n\n" + demote(read("round1-variant-2.md")),
    "## Round 2: Rebuttals",
    "### Variant 1 Rebuttal (fresh advocate, sonnet)\n\n" + demote(read("round2-variant-1.md")),
    "### Variant 2 Rebuttal (fresh advocate, sonnet)\n\n" + demote(read("round2-variant-2.md")),
    "## Round 2.5: Invariant Probe\n\n"
    "%d items probed: %d UNADDRESSED (%d HIGH, %d MEDIUM, %d LOW) and %d ADDRESSED as the fault-finder returned them. "
    "Table in invariant-probe.md.\n\n"
    "CONVERGENCE BLOCKED: %d HIGH-severity UNADDRESSED invariant(s) detected\nBlocking items: %s\n"
    "These invariant violations must be resolved before convergence can be declared.\n"
    "Action taken: a further debate round (Round 3) on the six unaddressed items."
    % (
        len(entries), len(before), count_before["HIGH"], count_before["MEDIUM"], count_before["LOW"],
        len(entries) - len(before), count_before["HIGH"], ", ".join(high_before),
    ),
    "## Round 3: The probe's unaddressed items",
    "### Variant 1 Advocate (fresh advocate, sonnet)\n\n" + demote(read("round3-variant-1.md")),
    "### Variant 2 Advocate (fresh advocate, sonnet)\n\n" + demote(read("round3-variant-2.md")),
    "### Result of Round 3\n\n"
    "Both advocates accept all six items and agree on each repair. After Round 3: %d UNADDRESSED "
    "(%d HIGH). No HIGH-severity UNADDRESSED invariant: convergence is not blocked." % (len(un), count["HIGH"]),
    MATRIX,
]
(HERE / "debate-transcript.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
print("entries", len(entries), "before", count_before, "after", count)
