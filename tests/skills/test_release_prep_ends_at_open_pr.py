"""Release prep ends at its open pull request; release testing runs the merge check (issue 1374).

Owner decision (Clay, 17 Dec 2026, 3:50 PM Central): "after a merge we are not going to run release
prep again". So prep has no Wave 4, no `check --pr` run of its own and prints no command for a
person; the check of the merged prep pull request moves to the first step of release testing.
Every case except the regression pin of the issue 1448 section failed on the text before the
change. Only tracked files are read.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PREP_SKILL = ROOT / "src/superclaude/skills/sc-release-prep-protocol/SKILL.md"
PREP_COMMAND = ROOT / "src/superclaude/commands/release-prep.md"
TESTING_DIR = ROOT / "src/superclaude/skills/sc-release-testing-protocol"
TESTING_SKILL = TESTING_DIR / "SKILL.md"
TESTING_COMMAND = ROOT / "src/superclaude/commands/release-testing.md"
PROMOTE_SH = TESTING_DIR / "scripts/promote.sh"
PROCEDURE = ROOT / "docs/developer-guide/release-procedure.md"
PIPELINE = ROOT / "docs/developer-guide/release-pipeline.md"
COMMANDS = ROOT / "docs/user-guide/commands.md"
HOW_WE_WORK = ROOT / "src/superclaude/core/HOW-WE-WORK.md"


def _flat(path: Path) -> str:
    return re.sub(r"\s+", " ", path.read_text(encoding="utf-8")).strip()


def _lines(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()


# --- release prep: no run after the merge --------------------------------------------------------


def test_the_prep_skill_has_no_wave_after_the_pull_request():
    text = PREP_SKILL.read_text(encoding="utf-8")
    assert re.findall(r"\*\*Wave (\d), ", text) == ["0", "1", "2", "3"]
    for gone in (
        "Wave 4, after the merge",
        "PREP_MERGED",
        "check X.Y.Z --pr",
        "`CHECK_FAILED` on `check --pr`",
        "then runs the prep command again",
        "the owner merges, then reruns",
    ):
        assert gone not in text, gone


def test_the_prep_skill_ends_at_the_open_clean_pull_request_and_prints_no_command():
    lines = _lines(PREP_SKILL)
    start = next(i for i, ln in enumerate(lines) if "**Wave 3, pull request.**" in ln)
    wave3 = re.sub(r"\s+", " ", " ".join(lines[start : start + 2]))
    assert (
        "Prep ends when its one pull request is open, green and clean; it is never run "
        "again after the merge, and it prints no command for a person to run."
    ) in wave3
    assert (
        "`PREP_PR_OPEN` | The line is the result; prep ends here and nothing is run again |"
        in " ".join(lines)
    )


def test_a_merged_prep_pr_in_wave_1_is_printed_and_ends_the_run():
    flat = _flat(PREP_SKILL)
    assert (
        "`PREP_PR_MERGED`: print the line and stop; there is nothing left to run."
        in flat
    )
    assert "the rerun after the merge needs the version typed" not in flat


def test_the_prep_command_says_prep_is_not_run_after_the_merge():
    flat = _flat(PREP_COMMAND)
    assert "the rerun after the merge" not in flat
    assert "prints the next command with its commit sha" not in flat
    assert "prep is not run again after the merge" in flat
    assert "PREP_MERGED" not in flat
    (row,) = [
        ln for ln in _lines(PREP_COMMAND) if ln.startswith("| `/sc:release-testing` |")
    ]
    assert "commit sha this command prints" not in row
    assert "checks the merged prep pull request itself" in row


# --- release prep: no command relayed from the pull request tool (issue 1448) --------------------

NO_RELAY_BULLET = (
    "Repeat, in any sentence or in the `next:` field, a command, flag or snippet that "
    "pr-submit or another skill printed, or build one from its text; say in words what "
    "the owner does."
)


def _between(path: Path, start: str, end: str | None = None) -> str:
    """The text of a file from the first `start` marker up to the next `end` marker, flattened."""
    text = path.read_text(encoding="utf-8")
    head = text.index(start)
    stop = text.index(end, head) if end else len(text)
    return re.sub(r"\s+", " ", text[head:stop]).strip()


def test_the_wave_3_of_the_prep_skill_reads_back_three_fields_and_gives_the_held_draft_sentence():
    # cut at Wave 3: the phrase "Read back only" also sits in the Wave 2 line about the docs update
    wave3 = _between(PREP_SKILL, "**Wave 3, pull request.**", "## Return contract")
    for phrase in (
        "Read back only `status`, `merge_guard` and `merge_guard_live`",
        "no command, flag or snippet it printed is repeated, copied or rebuilt",
        "The pull request is still a draft that pr-submit holds",
        "The pull request may still be a draft",
        # the held reason comes from `status` only when `status` itself names it (review of PR 1450)
        "Take <why> from `status` only when `status` itself names it",
        "`terminal_max_rounds` (the review rounds ran out)",
        'for any other `status`, <why> is "the reason was not read back"',
    ):
        assert phrase in wave3, phrase
    # `terminal_halted` names no reason, so the line must not offer it as a source of one
    assert "terminal_halted" not in wave3


def test_the_return_contract_of_the_prep_skill_takes_the_pull_request_words_from_wave_3():
    contract = _between(PREP_SKILL, "## Return contract", "## Error handling")
    for phrase in (
        "takes its words from this skill, the script's last line and the three fields "
        "Wave 3 names, never from the rest of the pr-submit report",
        "a held draft",
        "the pull request sentence is the one Wave 3 gives, and no command, flag or "
        "snippet is written",
    ):
        assert phrase in contract, phrase


def test_both_will_not_lists_and_the_outputs_paragraph_ban_relaying_a_command():
    # each location on its own: the equality test of the two lists passes when both lose the bullet
    skill_will_not = _between(PREP_SKILL, "## Will Not Do")
    command_will_not = _between(PREP_COMMAND, "**Will Not:**", "## Activation")
    assert NO_RELAY_BULLET in skill_will_not
    assert NO_RELAY_BULLET in command_will_not
    outputs = _between(PREP_COMMAND, "## Outputs", "## Boundaries")
    assert (
        "No sentence repeats a command that pr-submit printed; a held draft is said in "
        "words."
    ) in outputs


def test_regression_pin_neither_prep_file_holds_a_command_of_the_pull_request_tool():
    """Regression pin, not a fix check: both files are free of these strings today (issue 1448)."""
    for path in (PREP_SKILL, PREP_COMMAND):
        flat = _flat(path)
        for command in ("pr ready", "--merge-guard", "--resume"):
            assert command not in flat, (path.name, command)


# --- release testing: the moved check ------------------------------------------------------------


def test_release_testing_runs_the_merge_check_as_its_first_step():
    flat = _flat(TESTING_SKILL)
    step = (
        "(0) The prep check, once, before anything else of this wave: the commit to test is the "
        "merge commit of the merged prep pull request."
    )
    assert step in flat
    for part in (
        "scripts/release_prep.py propose V",
        "`PREP_PR_MERGED`",
        "scripts/release_prep.py check V --pr <n>",
        "`PREP_MERGED`",
        "its `commit=` is the commit to test",
        "only the allowed release and docs files",
    ):
        assert part in flat, part
    assert flat.index(step) < flat.index("(a) `scripts/file-tests.sh propose")
    assert (
        "`C` is the owner's `--commit`, else the `commit=` of the prep check (0)"
        in flat
    )


def test_release_testing_stops_when_the_prep_check_does_not_pass():
    rows = [ln for ln in _lines(TESTING_SKILL) if ln.startswith("| The prep check")]
    assert len(rows) == 1
    for part in ("`PREP_PR_OPEN`", "`CHECK_FAILED`", "`REFUSED`", "| Yes |"):
        assert part in rows[0], part


def test_the_release_testing_command_names_the_merge_check():
    assert "checks the merged prep pull request first" in _flat(TESTING_COMMAND)


def test_promote_sh_no_longer_sends_a_person_back_to_prep_after_the_merge():
    text = PROMOTE_SH.read_text(encoding="utf-8")
    assert "(it prints the prep merge sha)" not in text
    assert "rerun '/sc:release-testing --commit <that sha>'" not in text
    assert "pass the merge commit of that pull request as --commit" in text


# --- docs and routing guide ----------------------------------------------------------------------


def test_the_release_procedure_says_prep_is_not_run_again_after_the_merge():
    flat = _flat(PROCEDURE)
    assert (
        "then runs `/sc:release-prep X.Y.Z` again, which prints the next command"
        not in flat
    )
    assert "Prep ends when its one pull request is open, green and clean" in flat
    assert "prep is not run again after the merge" in flat
    assert (
        "Release testing starts with the check of the merged prep pull request" in flat
    )


def test_the_pipeline_and_user_guide_describe_the_merge_check_as_release_testings():
    assert "`check X.Y.Z --pr N` is run by release testing" in _flat(PIPELINE)
    commands = _flat(COMMANDS)
    assert "prep is not run again after the merge" in commands
    assert (
        "`PREP_MERGED`: the merge commit passed the check and the line carries the commit to "
        "test (release testing runs this check)"
    ) in commands
    assert "and then prints the commit to test" not in _flat(HOW_WE_WORK)


def test_recheck_the_default_commit_is_the_prep_merge_commit_everywhere():
    """Fresh re-check F1 to F3: no table still says the default is the tip of development."""
    for path in (TESTING_COMMAND, COMMANDS):
        flat = _flat(path)
        assert "Without it, the tip of the development branch" not in flat, path.name
        assert (
            "Without it, the merge commit of the merged prep pull request (found by the "
            "prep check)"
        ) in flat, path.name
    step = _flat(TESTING_SKILL)
    assert "with `--commit`, skip the plain `propose V` call" in step
    guide = _flat(COMMANDS)
    assert (
        "Its first step is the check of the merged prep pull request: only the allowed "
        "release and docs files, and its merge commit is the commit to test"
    ) in guide


def test_recheck_2_no_guide_still_says_the_default_is_the_development_tip():
    """Second fresh re-check: the routing guide (and its plugin copy) and the flags page."""
    mirror = ROOT / "plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md"
    for path in (HOW_WE_WORK, mirror):
        flat = _flat(path)
        assert (
            "Without `--commit` it tests the tip of the development branch" not in flat
        )
        assert (
            "Without `--commit` it tests the merge commit of the merged prep pull request"
            in flat
        ), path
    flags = _flat(ROOT / "docs/user-guide/flags.md")
    assert "default the tip of the development branch" not in flags
    assert "default the merge commit of the merged prep pull request" in flags
