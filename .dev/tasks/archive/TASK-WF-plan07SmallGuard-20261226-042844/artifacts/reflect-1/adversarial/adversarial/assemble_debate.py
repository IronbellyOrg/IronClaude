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
    "INV-001": "Round 3, both advocates ACCEPT: in the \"linked-skill\" case `project-guidance` is the relative link "
               "`../alias` and `.dev/alias` is the relative link `../.claude/skills/x`, so a helper that reads each "
               "link once, or mishandles relative links, fails the case. No new case; still four. In the repair of "
               "the scaffold check (plan line 38).",
    "INV-002": "Round 3, both advocates ACCEPT: the \"linked-skill\" case puts user text in `shared-x/SKILL.md` and "
               "adds `--force`; it asserts that `shared-x` holds only `SKILL.md` with the same bytes. Fails on "
               "today's code (exit 0, file replaced). In the repair of plan line 38.",
    "INV-003": "Round 3: first advocate ACCEPT, second QUALIFY (in the templates row the edited file is not the "
               "first skipped file; the change is needed in all three rows all the same). Both: the test also edits "
               "`row.victims(target)[-1]` and the list under the note is exactly the two keys in order. Count text, "
               "settled by the judge: `\"  2 kept \" in message` (second advocate), which cannot match 12. In the "
               "repair of the note-names test (plan line 47).",
    "INV-004": "Round 3, both advocates ACCEPT: a last call after deleting `~/.local/bin/codegraph` asserts one "
               "download and that the link points at the version folder's `bin/codegraph`. Both: it must be the "
               "last call, because discovery returns early once that link is good (`install_codegraph.py:273-278`). "
               "In the repair of the reuse test (plan line 42).",
    "INV-005": "Round 3, both advocates ACCEPT: one call shows a true `fresh` stays true and one shows a false "
               "`fresh` stays false, both with `complete` true. Order, settled by the judge: the first advocate's "
               "(a third call with nothing changed, then `fresh` set false together with the last call). In the "
               "repair of plan line 42.",
    "INV-006": "Round 3, both advocates ACCEPT, a separate Medium: in the \"project-guidance\" case the same command "
               "without `--scaffold` exits 0 and writes the report. In plan line 38.",
    "INV-007": "Round 3, both advocates ACCEPT, no separate finding: the record taken before the run holds every "
               "path under `.claude/`, folders included, with the bytes of each file. In plan line 38.",
}

# --- invariant-probe.md -------------------------------------------------
raw = read("invariant-probe-raw.md")
entries = re.findall(
    r"^ID: (INV-\d+)\nCATEGORY: (.+)\nASSUMPTION: (.+)\nSTATUS: (.+)\nSEVERITY: (.+)\nEVIDENCE: (.+)$",
    raw,
    flags=re.M,
)
assert len(entries) == 13, len(entries)
before = [e for e in entries if e[3] == "UNADDRESSED"]
assert {e[0] for e in before} == set(RESOLVED), [e[0] for e in before]
high_before = [e[0] for e in before if e[4] == "HIGH"]
assert high_before == ["INV-001", "INV-002", "INV-003"], high_before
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
    + "- The three HIGH items blocked convergence. Round 3 was run for the seven unaddressed items "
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
    "- Convergence achieved: 100% of diff points (15 of 15) and 7 of 7 probe items settled, status CONVERGED "
    "(no HIGH unaddressed item left)\n"
    "- Convergence threshold: 80%\n"
    "- Focus areas: correctness, coverage, deviation-classification\n"
    "- Advocate count: 2 (model alias sonnet for both sides; fault-finder sonnet; judge: the orchestrating session). "
    "Every helper session's record shows claude-sonnet-5-6.\n"
    "- Note: Rounds 2 and 3 used a fresh advocate session per side that read the earlier round files (a follow-up "
    "message to a helper session is refused by the launch-level guard).\n"
    "- Nobody ran a test or the proposed helper; every pass and fail prediction comes from reading the code.",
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
    "Action taken: a further debate round (Round 3) on the seven unaddressed items."
    % (
        len(entries), len(before), count_before["HIGH"], count_before["MEDIUM"], count_before["LOW"],
        len(entries) - len(before), count_before["HIGH"], ", ".join(high_before),
    ),
    "## Round 3: The probe's unaddressed items",
    "### Variant 1 Advocate (fresh advocate, sonnet)\n\n" + demote(read("round3-variant-1.md")),
    "### Variant 2 Advocate (fresh advocate, sonnet)\n\n" + demote(read("round3-variant-2.md")),
    "### Result of Round 3\n\n"
    "Both advocates accept all seven items (the second qualifies one detail of INV-003) and agree on each repair. "
    "Six items go into the repairs of findings that are already blocking (INV-001, INV-002 and INV-007 into the "
    "scaffold check, INV-003 into the note names, INV-004 and INV-005 into the reuse test); INV-006 is a separate "
    "Medium. Two wording differences were settled by the judge: the count text of INV-003 (the second advocate's "
    "`\"  2 kept \"`) and the order of the calls for INV-005 (the first advocate's). After Round 3: %d UNADDRESSED "
    "(%d HIGH). No HIGH-severity UNADDRESSED invariant: convergence is not blocked." % (len(un), count["HIGH"]),
    MATRIX
    + "\n- Status after Round 2: agreement reached, but BLOCKED_BY_INVARIANTS: the probe of Round 2.5 found 3 HIGH "
    "unaddressed items (INV-001, INV-002, INV-003)\n"
    "- Round 3 (the seven unaddressed probe items, one fresh advocate per side): all seven accepted and settled\n"
    "- Status: CONVERGED (15 of 15 diff points, 7 of 7 probe items settled, no HIGH unaddressed item left)\n"
    "- Unresolved points: none",
]
(HERE / "debate-transcript.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
print("entries", len(entries), "before", count_before, "after", count)
