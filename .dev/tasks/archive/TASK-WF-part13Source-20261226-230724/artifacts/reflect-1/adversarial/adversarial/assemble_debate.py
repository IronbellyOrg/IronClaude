"""Assemble invariant-probe.md and debate-transcript.md from the round files.

The only text written here that is not copied from a round file is the JUDGE table below:
what the judge does with each probe item the fault-finder marked UNADDRESSED (all of them LOW).
"""

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    return (HERE / name).read_text(encoding="utf-8").strip()


def demote(text):
    """Push headings two levels down so a round file nests under its transcript heading."""
    return re.sub(r"^(#+) ", lambda m: "#" * (len(m.group(1)) + 2) + " ", text, flags=re.M)


# Probe items the fault-finder marked UNADDRESSED (all LOW), and what the judge does with each.
JUDGE = {
    "INV-001": "Judge: Note. Goes into the wording of the open point at plan line 21 (limits of the kept entry).",
    "INV-004": "Judge: taken into the Medium finding on pin withdrawal (E-1): the approval text does not offer the "
               "fallback 'ship the same name at a new commit'.",
    "INV-005": "Judge: Note. Goes into the wording of the open point at plan line 21 (only the user's own settings are read).",
    "INV-009": "Judge: Note, folded into the repair of the Task 3 test setup (C-003) as one more test case.",
    "INV-010": "Judge: Note. Goes into the wording of the open point at plan line 21 (entries are copied forward unchecked).",
    "INV-012": "Judge: no finding. The entry confirms that the repair of C-003 clashes with no rule.",
}

# --- invariant-probe.md -------------------------------------------------
raw = read("invariant-probe-raw.md")
entries = re.findall(
    r"^ID: (INV-\d+)\nCATEGORY: (.+)\nASSUMPTION: (.+)\nSTATUS: (.+)\nSEVERITY: (.+)\nEVIDENCE: (.+)$",
    raw,
    flags=re.M,
)
assert len(entries) == 16, len(entries)
un = [e for e in entries if e[3] == "UNADDRESSED"]
assert {e[0] for e in un} == set(JUDGE), [e[0] for e in un]
count = {sev: sum(1 for e in un if e[4] == sev) for sev in ("HIGH", "MEDIUM", "LOW")}
assert count["HIGH"] == 0
rows = [
    "| %s | %s | %s | %s | %s | %s |"
    % (i, c, a.replace("|", "/"), s, v, (e + (" " + JUDGE[i] if i in JUDGE else "")).replace("|", "/"))
    for i, c, a, s, v, e in entries
]
(HERE / "invariant-probe.md").write_text(
    "# Invariant Probe Results\n\n## Round 2.5: Fault-Finder Analysis\n\n"
    "Status and Severity are the fault-finder's own. For an UNADDRESSED item the Evidence column ends with what the judge does with it.\n\n"
    "| ID | Category | Assumption | Status | Severity | Evidence |\n"
    "|----|----------|------------|--------|----------|----------|\n"
    + "\n".join(rows)
    + "\n\n## Summary\n\n"
    + "- **Total findings**: %d\n- **ADDRESSED**: %d\n- **UNADDRESSED**: %d\n"
    % (len(entries), len(entries) - len(un), len(un))
    + "".join("  - %s: %d\n" % (k, v) for k, v in count.items())
    + "\nNo HIGH-severity UNADDRESSED item: convergence is not blocked and no further round was run.\n"
    + "\nThe fault-finder's text as returned is in invariant-probe-raw.md.\n",
    encoding="utf-8",
)

# --- debate-transcript.md ----------------------------------------------
MATRIX = read("scoring-matrix.md")
parts = [
    "# Adversarial Debate Transcript",
    "## Metadata\n\n"
    "- Depth: standard\n"
    "- Rounds completed: 2, plus Round 2.5 (invariant probe)\n"
    "- Convergence achieved: 11 of 12 diff points with the same answer from both advocates (92%), and the same two "
    "blocking findings from both; status CONVERGED (no HIGH unaddressed probe item)\n"
    "- Convergence threshold: 80%\n"
    "- Focus areas: correctness, coverage, deviation-classification\n"
    "- Advocate count: 2 (model alias sonnet for both sides; fault-finder sonnet; judge: the orchestrating session). "
    "The model each helper really ran on was not checked.\n"
    "- Note: Round 2 used a fresh advocate session per side that read the earlier round files (a follow-up message to "
    "a helper session is refused by the launch-level guard). The variant copies keep the header lines that name "
    "persona and model, so the comparison was not strictly blind.\n"
    "- Nobody ran a test or the installer; every pass and fail prediction comes from reading the code. Both Round 2 "
    "advocates ran the style checker `ruff` in its check-only mode, which the brief had not allowed; it changes no file.",
    "## Round 1: Advocate Statements",
    "### Variant 1 Advocate (reviewer-1-card, sonnet)\n\n" + demote(read("round1-variant-1.md")),
    "### Variant 2 Advocate (reviewer-2-card, sonnet)\n\n" + demote(read("round1-variant-2.md")),
    "## Round 2: Rebuttals",
    "### Variant 1 Rebuttal (fresh advocate, sonnet)\n\n" + demote(read("round2-variant-1.md")),
    "### Variant 2 Rebuttal (fresh advocate, sonnet)\n\n" + demote(read("round2-variant-2.md")),
    "## Round 2.5: Invariant Probe\n\n"
    "%d items probed: %d ADDRESSED and %d UNADDRESSED (%d HIGH, %d MEDIUM, %d LOW). Table in invariant-probe.md.\n\n"
    "No HIGH-severity UNADDRESSED invariant: convergence is not blocked."
    % (len(entries), len(entries) - len(un), len(un), count["HIGH"], count["MEDIUM"], count["LOW"]),
    MATRIX
    + "\n- Status: CONVERGED (12 of 12 diff points resolved, no HIGH unaddressed probe item)\n"
    "- Unresolved points: none",
]
(HERE / "debate-transcript.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
print("entries", len(entries), "unaddressed", count)
