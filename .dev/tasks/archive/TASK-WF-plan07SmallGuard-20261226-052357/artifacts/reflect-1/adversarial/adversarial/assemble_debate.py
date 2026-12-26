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
    "INV-001": "Round 3, both advocates ACCEPT: the rule goes into the Constraints for every pytest run on this "
               "machine, whoever starts it (a task, the executor's own checks, a reviewer, the full run): the "
               "command prefix and `--deselect` with the full test id; `make test` and a bare `uv run pytest` are "
               "not used. Text used: the second advocate's, the stricter one. In the repair of the outside-programs "
               "finding (plan lines 26, 29, 149).",
    "INV-002": "Round 3, both advocates ACCEPT: the same command with `--collect-only -q` is run first and must "
               "report `1 deselected`, and the result line of the real run must say `1 deselected`. In the repair "
               "of plan lines 29 and 149.",
    "INV-003": "Round 3, both advocates ACCEPT: plan line 26 says \"Each pytest run on this machine\" and plan line "
               "29 spells the full run with the prefix. A test that fails only under the temporary home is reported "
               "to the coordinator; the prefix is not dropped. In the repair of plan lines 26 and 29.",
    "INV-004": "Round 3, both advocates ACCEPT: plan line 23 says the check follows the way to each scaffold "
               "file's folder and names what is not checked; the Goal and the changelog bullet use the same words. "
               "In the Medium finding on the wording of the limit (plan lines 15, 23, 161).",
    "INV-005": "Round 3, both advocates ACCEPT: a sentence after plan line 22 names the two departures from the "
               "source (the helper also refuses a step inside the folder `.claude` links to; six cases, nine "
               "failing and five passing). In the repair of the linked-`.claude` finding.",
    "INV-006": "Round 3, both advocates ACCEPT: \"linked-claude\" joins the list of plan line 49, "
               "\"claude-md-link\" checks only `refs/README.md`, and the case text says `real-claude/skills/x` is "
               "a real folder the test creates. In the repair of the linked-`.claude` finding.",
    "INV-007": "Round 3, both advocates ACCEPT, a Note: the sentence after plan line 104 says \"a link loop on the "
               "way to a scaffold file's folder\" and that a loop at `SKILL.md` or `README.md` itself is not seen.",
    "INV-008": "Round 3, both advocates ACCEPT: the test asserts the whole bracket of the note, from \"(run with "
               "--force or\" to \"first):\". In the Medium finding on the advice words (plan lines 61, 139).",
    "INV-009": "Round 3, both advocates ACCEPT: plan line 32 also makes the pull request say that the one test was "
               "left out of every local run and that the CI test job is expected to run it. In the repair of the "
               "outside-programs finding.",
}

# --- invariant-probe.md -------------------------------------------------
raw = read("invariant-probe-raw.md")
entries = re.findall(
    r"^ID: (INV-\d+)\nCATEGORY: (.+)\nASSUMPTION: (.+)\nSTATUS: (.+)\nSEVERITY: (.+)\nEVIDENCE: (.+)$",
    raw,
    flags=re.M,
)
assert len(entries) == 9, len(entries)
before = [e for e in entries if e[3] == "UNADDRESSED"]
assert {e[0] for e in before} == set(RESOLVED), [e[0] for e in before]
high_before = [e[0] for e in before if e[4] == "HIGH"]
assert high_before == ["INV-001"], high_before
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
    + "- The one HIGH item blocked convergence. Round 3 was run for the nine unaddressed items "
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
    "- Convergence achieved: 13 of 13 diff points resolved (12 by agreement of both advocates, 92%; the grade and "
    "repair of C-004 by the judge) and 9 of 9 probe items settled, status CONVERGED (no HIGH unaddressed item left)\n"
    "- Convergence threshold: 80%\n"
    "- Focus areas: correctness, coverage, deviation-classification\n"
    "- Advocate count: 2 (model alias sonnet for both sides; fault-finder sonnet; judge: the orchestrating session). "
    "Every helper session's record shows claude-sonnet-5-6.\n"
    "- Note: Rounds 2 and 3 used a fresh advocate session per side that read the earlier round files (a follow-up "
    "message to a helper session is refused by the launch-level guard). The variant copies keep the header lines "
    "that name persona and model, so the comparison was not strictly blind.\n"
    "- Nobody ran a test, the installer or the proposed helper; every pass and fail prediction comes from reading the code.",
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
    "Both advocates accept all nine items with no difference in grade. Four items go into the repair of the "
    "outside-programs finding (INV-001, INV-002, INV-003, INV-009), two into the repair of the linked-`.claude` "
    "finding (INV-005, INV-006), one into the Medium finding on the wording of the limit (INV-004), one into the "
    "Medium finding on the advice words (INV-008), and INV-007 is a Note. Four repair texts differed in wording; "
    "the judge uses the second advocate's, which are the stricter ones. After Round 3: %d UNADDRESSED (%d HIGH). "
    "No HIGH-severity UNADDRESSED invariant: convergence is not blocked." % (len(un), count["HIGH"]),
    MATRIX
    + "\n- Status after Round 2: agreement reached, but BLOCKED_BY_INVARIANTS: the probe of Round 2.5 found 1 HIGH "
    "unaddressed item (INV-001)\n"
    "- Round 3 (the nine unaddressed probe items, one fresh advocate per side): all nine accepted and settled\n"
    "- Status: CONVERGED (13 of 13 diff points, 9 of 9 probe items settled, no HIGH unaddressed item left)\n"
    "- Unresolved points: none",
]
(HERE / "debate-transcript.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
print("entries", len(entries), "before", count_before, "after", count)
