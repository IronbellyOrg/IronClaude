"""Assemble invariant-probe.md and debate-transcript.md from the round files (no text is invented here)."""

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    return (HERE / name).read_text(encoding="utf-8").strip()


def demote(text):
    """Push headings two levels down so a round file nests under its transcript heading."""
    return re.sub(r"^(#+) ", lambda m: "#" * (len(m.group(1)) + 2) + " ", text, flags=re.M)


# --- invariant-probe.md -------------------------------------------------
raw = read("invariant-probe-raw.md")
entries = re.findall(
    r"^ID: (INV-\d+)\nCATEGORY: (.+)\nASSUMPTION: (.+)\nSTATUS: (.+)\nSEVERITY: (.+)\nEVIDENCE: (.+)$",
    raw,
    flags=re.M,
)
assert len(entries) == 13, len(entries)
rows = [
    "| %s | %s | %s | %s | %s | %s |" % (i, c, a.replace("|", "/"), s, v, e.replace("|", "/"))
    for i, c, a, s, v, e in entries
]
un = [e for e in entries if e[3] == "UNADDRESSED"]
count = {sev: sum(1 for e in un if e[4] == sev) for sev in ("HIGH", "MEDIUM", "LOW")}
(HERE / "invariant-probe.md").write_text(
    "# Invariant Probe Results\n\n## Round 2.5: Fault-Finder Analysis\n\n"
    "| ID | Category | Assumption | Status | Severity | Evidence |\n"
    "|----|----------|------------|--------|----------|----------|\n"
    + "\n".join(rows)
    + "\n\n## Summary\n\n"
    + "- **Total findings**: %d\n- **ADDRESSED**: %d\n- **UNADDRESSED**: %d\n"
    % (len(entries), len(entries) - len(un), len(un))
    + "".join("  - %s: %d\n" % (k, v) for k, v in count.items())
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
    "- Rounds completed: 2, plus Round 2.5 (invariant probe)\n"
    "- Convergence achieved: 100% of diff points (8 of 8), status CONVERGED (no HIGH unaddressed item)\n"
    "- Convergence threshold: 80%\n"
    "- Focus areas: correctness, coverage, deviation-classification\n"
    "- Advocate count: 2 (model alias sonnet for both sides; fault-finder sonnet; judge: the orchestrating session)\n"
    "- Note: Round 2 used a fresh advocate session per side that read the Round 1 files (a follow-up message to a "
    "helper session was refused by the launch-level guard in the previous run of this pipeline and was not tried again).\n"
    "- Orchestrator observations given to both Round 2 advocates: (O1) run output of 2026-12-25: "
    "`uv run pytest tests/cli/test_install_user_setup.py --collect-only -q -k \"defaults or opt_out or pin or plugins or skill_creator\"` "
    "selects 37 of 72 existing tests, among them `test_settings_defaults_carry_old_ponytail_opt_out`; (O2) plan line 34 item (a) "
    "was written on the coordinator's instruction to record acceptance check 4 as not verified, and the coordinator forbids "
    "running the installer on this machine; (O3) every `Path.home()` in the installer is guarded by `if home is None` and its "
    "environment reads are inside functions; (O4, second rebuttal only) the pull request names the sub-issue with a Refs line "
    "and only the coordinator closes a sub-issue.",
    "## Round 1: Advocate Statements",
    "### Variant 1 Advocate (reviewer-1-card, sonnet)\n\n" + demote(read("round1-variant-1.md")),
    "### Variant 2 Advocate (reviewer-2-card, sonnet)\n\n" + demote(read("round1-variant-2.md")),
    "## Round 2: Rebuttals",
    "### Variant 1 Rebuttal (fresh advocate, sonnet)\n\n" + demote(read("round2-variant-1.md")),
    "### Variant 2 Rebuttal (fresh advocate, sonnet)\n\n" + demote(read("round2-variant-2.md")),
    "## Round 2.5: Invariant Probe\n\n"
    "%d items probed: %d UNADDRESSED (%d HIGH, %d MEDIUM, %d LOW) and %d ADDRESSED. Table in invariant-probe.md.\n\n"
    "No HIGH-severity UNADDRESSED invariant: convergence is not blocked.\n\n"
    "WARNING: %d MEDIUM-severity UNADDRESSED invariant(s) detected\nItems: %s\n"
    "They do not block convergence; they are carried into the merged verdict (see merge-log.md)."
    % (
        len(entries), len(un), count["HIGH"], count["MEDIUM"], count["LOW"], len(entries) - len(un),
        count["MEDIUM"], ", ".join(e[0] for e in un if e[4] == "MEDIUM"),
    ),
    MATRIX,
]
(HERE / "debate-transcript.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
print("entries", len(entries), count)
