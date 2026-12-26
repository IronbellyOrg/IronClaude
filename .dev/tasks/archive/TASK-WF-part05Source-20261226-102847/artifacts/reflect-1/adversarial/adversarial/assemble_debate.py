"""Assemble invariant-probe.md and debate-transcript.md from the round files.

The only text written here that is not copied from a round file is the RESOLVED table below:
the status of each probe item after Round 3, with what the Round 3 files say that settles it.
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
    "INV-001": "Round 3, both advocates ACCEPT, Blocking (Decision), a new finding: the proof registers its "
               "stand-in servers before the variable is exported, while the installer adds with it set, and the "
               "success rule of plan line 49 ignores the stored text. Repair: plan line 43 registers with "
               "`SC_PROOF_VALUE` exported and the reference in single quotes; plan line 49 also requires the "
               "stored value of `proof-a` to be exactly `${SC_PROOF_VALUE}`.",
    "INV-002": "Round 3, both advocates QUALIFY, Medium (the fault-finder said HIGH; the plan's required behaviour "
               "is right and only the new test is too loose): the typed-key case also asserts that the output "
               "does not hold \"if the older registration held\". In the repair of the replaced-key message.",
    "INV-003": "Round 3, both advocates ACCEPT, Medium: a third case of the new test, with `Scope: Project config`, "
               "must print the conditional sentence. Text used: the second advocate's, which also puts a typed "
               "key into the user's own entry, so that a build that ignores the reported location fails. In the "
               "repair of the replaced-key message.",
    "INV-004": "Round 3, one ACCEPT and one QUALIFY, both Medium: the proof records the second add's standard "
               "output and error output apart, and Task 2 looks for \"already exists\" in the output that "
               "carried it. In the repair of the stored gateway entry.",
    "INV-005": "Round 3, both advocates ACCEPT, Medium: the addition to plan line 52 says \"or says why none was "
               "stored\". In the repair of the stored gateway entry.",
    "INV-006": "Round 3, both advocates ACCEPT, Medium, a new finding: `test_unset_variable_keeps_the_existing_server` "
               "(plan line 136) runs with the variable unset and with it set to an empty string.",
    "INV-007": "Round 3, both advocates QUALIFY, Medium, outside the source: the re-register line prints an older "
               "entry's command, arguments or headers as it does today. The fault-finder's code change is not "
               "taken (it clashes with plan line 150 and misses the headers); plan line 32 names it as a follow-up.",
    "INV-008": "Round 3, one ACCEPT and one QUALIFY, both Medium: plan line 31 lists `./artifacts/t6-acceptance.md` "
               "and says \"not run\" when no log arrived. In the repair of the folder-wide run.",
    "INV-009": "Round 3, both advocates QUALIFY, Medium: the fault-finder's rule (a value that starts with `${` is "
               "not a typed key) is rejected by both, because `${NAME:-x}` can carry a typed key; such a value, "
               "and an `env` that is not an object, count as unknown. In the repair of the replaced-key message.",
}

# --- invariant-probe.md -------------------------------------------------
raw = read("invariant-probe-raw.md")
entries = re.findall(
    r"^ID: (INV-\d+)\nCATEGORY: (.+)\nASSUMPTION: (.+)\nSTATUS: (.+)\nSEVERITY: (.+)\nEVIDENCE: (.+)$",
    raw,
    flags=re.M,
)
assert len(entries) == 14, len(entries)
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
    "The Severity column is the fault-finder's own; the grade both advocates gave in Round 3 is in the Evidence column.\n\n"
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
    + "- The two HIGH items blocked convergence. Round 3 was run for the nine unaddressed items "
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
    "- Convergence achieved: 13 of 13 diff points resolved by agreement of both advocates on every grade (100%), and "
    "9 of 9 probe items settled, status CONVERGED (no HIGH unaddressed item left)\n"
    "- Convergence threshold: 80%\n"
    "- Focus areas: correctness, coverage, deviation-classification\n"
    "- Advocate count: 2 (model alias sonnet for both sides; fault-finder sonnet; judge: the orchestrating session). "
    "Every helper session's record shows claude-sonnet-5-6.\n"
    "- Note: Rounds 2 and 3 used a fresh advocate session per side that read the earlier round files (a follow-up "
    "message to a helper session is refused by the launch-level guard). The variant copies keep the header lines "
    "that name persona and model, so the comparison was not strictly blind.\n"
    "- Nobody ran a test, the installer or the real Claude Code program; every pass and fail prediction comes from reading the code.",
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
    "Action taken: a further debate round (Round 3) on the nine unaddressed items."
    % (
        len(entries), len(before), count_before["HIGH"], count_before["MEDIUM"], count_before["LOW"],
        len(entries) - len(before), count_before["HIGH"], ", ".join(high_before),
    ),
    "## Round 3: The probe's unaddressed items",
    "### Variant 1 Advocate (fresh advocate, sonnet)\n\n" + demote(read("round3-variant-1.md")),
    "### Variant 2 Advocate (fresh advocate, sonnet)\n\n" + demote(read("round3-variant-2.md")),
    "### Result of Round 3\n\n"
    "Both advocates give the same grade to all nine items; none is rejected. INV-001 is a new blocking finding "
    "(Blocking, Decision): the proof's success rule. INV-002, INV-003 and INV-009 go into the repair of the "
    "replaced-key message, INV-004 and INV-005 into the repair of the stored gateway entry, INV-008 into the repair "
    "of the folder-wide run, INV-006 is a new Medium finding (the empty variable), and INV-007 is a Medium finding "
    "outside the source that the plan names as a follow-up. Where the two repair texts differed in wording, the "
    "judge uses the stricter one (for INV-003 and INV-009 the second advocate's, for INV-001 the first advocate's "
    "single sentence with the single quotes). After Round 3: %d UNADDRESSED (%d HIGH). "
    "No HIGH-severity UNADDRESSED invariant: convergence is not blocked." % (len(un), count["HIGH"]),
    MATRIX
    + "\n- Status after Round 2: agreement reached, but BLOCKED_BY_INVARIANTS: the probe of Round 2.5 found 2 HIGH "
    "unaddressed items (INV-001, INV-002)\n"
    "- Round 3 (the nine unaddressed probe items, one fresh advocate per side): all nine settled with the same grade from both sides\n"
    "- Status: CONVERGED (13 of 13 diff points, 9 of 9 probe items settled, no HIGH unaddressed item left)\n"
    "- Unresolved points: none",
]
(HERE / "debate-transcript.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
print("entries", len(entries), "before", count_before, "after", count)
