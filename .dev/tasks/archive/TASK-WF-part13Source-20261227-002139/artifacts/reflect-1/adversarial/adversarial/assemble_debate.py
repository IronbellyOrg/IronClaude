"""Assemble invariant-probe.md and debate-transcript.md from the round files.

The only text written here that is not copied from a round file is the JUDGE table below:
what the judge does with each probe item the fault-finder marked UNADDRESSED.
"""

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    return (HERE / name).read_text(encoding="utf-8").strip()


def demote(text):
    """Push headings two levels down so a round file nests under its transcript heading."""
    return re.sub(r"^(#+) ", lambda m: "#" * (len(m.group(1)) + 2) + " ", text, flags=re.M)


# Probe items the fault-finder marked UNADDRESSED, and what the judge does with each.
JUDGE = {
    "INV-002": "Judge: Note. Older installer behaviour that this part does not change; listed for the coordinator.",
    "INV-005": "Judge: Note. Older installer behaviour that this part does not change; the advice text is kept as it is.",
    "INV-009": "Judge: taken into the Medium finding on the replaced settings test (the lost non-empty assertion, "
               "with the missing start value of both ids on).",
    "INV-012": "Judge: Note. Wording of the module description, lines 15 and 16.",
    "INV-014": "Judge: Note, not a defect of the plan. The pin and the install commands are unchanged by this part and "
               "the real-install check of part 03 lapses by the source; goes to the coordinator as an open point.",
    "INV-015": "Judge: Note. A saved run of the untouched test file would make the failing-test evidence stronger.",
}

# --- invariant-probe.md -------------------------------------------------
raw = read("invariant-probe-raw.md")
entries = re.findall(
    r"^ID: (INV-\d+)\nCATEGORY: (.+)\nASSUMPTION: (.+)\nSTATUS: (.+)\nSEVERITY: (.+)\nEVIDENCE: (.+)$",
    raw,
    flags=re.M,
)
assert len(entries) == 15, len(entries)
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
    + "\nNo HIGH-severity UNADDRESSED item: convergence is not blocked and no further round was run. "
    "The one MEDIUM item (INV-014) is a warning and does not block.\n"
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
    "- Convergence achieved: 7 of 7 diff points with the same grade from both advocates (100%); status CONVERGED "
    "(every taxonomy level covered, no HIGH unaddressed probe item)\n"
    "- Convergence threshold: 80%\n"
    "- Focus areas: correctness, coverage, deviation-classification\n"
    "- Advocate count: 2 (model alias sonnet for both sides; fault-finder sonnet; judge: the orchestrating session). "
    "The model each helper really ran on was not checked.\n"
    "- Note: Round 2 used a fresh advocate session per side that read the earlier round files (a follow-up message to "
    "a helper session is refused by the launch-level guard). The variant copies keep the header lines that name "
    "persona and model, so the comparison was not strictly blind.\n"
    "- Nobody ran a test or the installer; every pass and fail prediction comes from reading the code.",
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
    + "\n\n## Convergence Assessment\n\n- Points resolved: 7 of 7\n- Alignment: 100%\n- Threshold: 80%\n"
    "- Status: CONVERGED\n- Unresolved points: none",
]
(HERE / "debate-transcript.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
print("entries", len(entries), "unaddressed", count)
