"""Static tests for the /sc:iteration-plan command file (design sections 3 and 13, rules R1, R5, R7, R8, R14, R22).

Enforcement type: STATIC (command file text). The Activation section lives in the command file, not in the skill's SKILL.md,
so these tests read the command. Each check is a function of the command and skill text, so a negative test breaks one
thing in a copy of the text and asserts that the same check raises.
"""

import re
from pathlib import Path

import pytest

from tests.skills.test_iteration_plan_protocol import DENY_BRANCHES, DENY_NAMES

ROOT = Path(__file__).resolve().parents[2]
COMMAND = ROOT / "src/superclaude/commands/iteration-plan.md"
SKILL = ROOT / "src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md"

SECTIONS = [
    "Triggers",
    "Usage",
    "Options",
    "Examples",
    "Outputs",
    "Boundaries",
    "Activation",
    "STOP rules (checked after Activation)",
    "Related Commands",
]
USAGE_FLAGS = {
    "--config",
    "--iteration",
    "--resume",
    "--refresh",
    "--status",
    "--take-over",
    "--amend-config",
}


def _command() -> str:
    return COMMAND.read_text(encoding="utf-8")


def _skill() -> str:
    return SKILL.read_text(encoding="utf-8")


def _frontmatter(text: str) -> dict:
    head = text.split("\n---\n", 1)[0]
    assert head.startswith("---\n")
    fields = {}
    for line in head[4:].splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


def _bullets(text: str, start: str, end: str) -> list[str]:
    block = text.split(start, 1)[1].split(end, 1)[0]
    return [ln[2:].strip() for ln in block.splitlines() if ln.startswith("- ")]


def _section(text: str, heading: str) -> str:
    head = text.index(f"\n## {heading}\n") + 1
    tail = text.find("\n## ", head)
    return text[head : tail if tail != -1 else len(text)]


# -- the checks --------------------------------------------------------------------


def check_frontmatter(text: str) -> None:
    assert text.startswith("---\n"), "the file must open with ---"
    fields = _frontmatter(text)
    assert fields["name"] == "iteration-plan"
    assert fields["version"] and fields["description"]
    assert fields["category"] == "workflow"
    assert fields["complexity"]
    assert "mcp-servers" in fields and "personas" in fields
    assert fields["argument-hint"]


def check_section_order(text: str) -> None:
    headings = re.findall(r"^## (.+)$", text, re.M)
    assert headings == SECTIONS, f"sections are {headings}"


def check_activation(text: str) -> None:
    assert "\n## Activation\n" in text, "the command has no Activation section"
    activation = _section(text, "Activation")
    assert "> Skill sc:iteration-plan-protocol" in activation
    assert (
        "Do NOT proceed with protocol execution using only this command file"
        in activation
    )
    assert "~/.claude/skills/sc-iteration-plan-protocol/SKILL.md" in activation, (
        "the installed path"
    )
    assert ".claude/skills/sc-iteration-plan-protocol/SKILL.md" in activation.replace(
        "~/.claude/skills/sc-iteration-plan-protocol/SKILL.md", ""
    ), "the project path"


def check_usage(text: str) -> None:
    usage = _section(text, "Usage")
    block = usage.split("```text", 1)[1].split("```", 1)[0]
    assert re.findall(r"^/sc:iteration-plan\b", block, re.M), (
        "usage lines start with the command"
    )
    assert set(re.findall(r"--[a-z-]+", block)) == USAGE_FLAGS, (
        "the usage block names the seven flags and no other"
    )
    assert "--wave" not in text and "--unattended" not in text, (
        "no --wave and no --unattended"
    )


OPTIONS_HEADER = ["Flag", "Takes", "Default", "Meaning", "Needs or refuses"]
COMMAND_LINE = re.compile(r"^/sc:iteration-plan(?:\s|$)")


def _usage_flags(text: str) -> set[str]:
    block = _section(text, "Usage").split("```text", 1)[1].split("```", 1)[0]
    return set(re.findall(r"--[a-z-]+", block))


def _option_rows(text: str) -> tuple[list[str], list[list[str]]]:
    lines = [ln for ln in _section(text, "Options").splitlines() if ln.startswith("|")]
    cells = [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in lines]
    assert len(cells) >= 3, "the Options table has no rows"
    return cells[0], cells[2:]


CONFIG_PY = (
    ROOT / "src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/config.py"
)


def _default_run_root() -> str:
    """The default run root, read from the config loader's constant so the rows cannot drift from the code."""
    found = re.search(r'^DEFAULT_RUN_ROOT = "([^"]+)"', CONFIG_PY.read_text(), re.M)
    assert found, "config.py holds no DEFAULT_RUN_ROOT"
    return found.group(1)


def check_options(text: str) -> None:
    header, rows = _option_rows(text)
    assert header == OPTIONS_HEADER, f"the Options header is {header}"
    flags = []
    for row in rows:
        assert len(row) == len(OPTIONS_HEADER), f"a row has {len(row)} cells: {row}"
        found = re.fullmatch(r"`(--[a-z-]+)`", row[0])
        assert found, f"the flag cell is not one backticked flag: {row[0]}"
        flags.append(found.group(1))
        assert row[2] and row[3], f"{row[0]} has a blank Default or Meaning"
    assert len(flags) == len(set(flags)), f"a flag is listed twice: {flags}"
    usage = _usage_flags(text)
    assert not usage - set(flags), f"dropped from Options: {sorted(usage - set(flags))}"
    assert not set(flags) - usage, f"not in Usage: {sorted(set(flags) - usage)}"
    hint = re.search(r"^argument-hint: (.*)$", text, re.M)
    assert hint, "the command has no argument-hint"
    missing = [flag for flag in flags if flag not in hint.group(1)]
    assert not missing, f"argument-hint does not list: {missing}"
    resume = next(row for row in rows if row[0] == "`--resume`")
    assert _default_run_root() in resume[4], (
        "the --resume row does not name the default run root"
    )
    status = next(row for row in rows if row[0] == "`--status`")
    assert "`dir=`" in resume[4] and "`dir=`" in status[4], (
        "the --resume and --status rows do not name the dir= value"
    )


def check_examples(text: str) -> None:
    block = _section(text, "Examples").split("```text", 1)[1].split("```", 1)[0]
    lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
    assert lines, "the Examples block is empty"
    usage = _usage_flags(text)
    for line in lines:
        assert COMMAND_LINE.match(line), f"not a command line: {line}"
        flags = set(re.findall(r"--[a-z-]+", line))
        assert flags <= usage, f"flags not in Usage: {sorted(flags - usage)} in {line}"
        assert "--refresh" not in flags, f"--refresh is not built: {line}"
        assert not {"--status", "--resume"} & flags or re.search(
            r"--(?:status|resume)\s+<run-id>", line
        ), f"no run id: {line}"
        assert not ("--resume" in flags and "--config" in flags), (
            f"--resume with --config: {line}"
        )
        assert "--resume" in flags or not {"--take-over", "--amend-config"} & flags, (
            f"--take-over or --amend-config without --resume: {line}"
        )
    assert any("--resume" not in ln and "--status" not in ln for ln in lines), (
        "no first-run example"
    )
    assert any("--resume" in ln for ln in lines), "no --resume example"
    assert any("--status" in ln for ln in lines), "no --status example"


def check_stop_rules_after_activation(text: str) -> None:
    assert text.index("## Activation") < text.index("## STOP rules"), (
        "the usage stop comes after Activation"
    )
    rules = _section(text, "STOP rules (checked after Activation)")
    for needle in (
        "E-ITER-NOT-A-PERSON-SESSION",
        "print no block",
        "Any other flag",
        "`--refresh` or `--status` without a run id",
        "`--resume` with `--config`",
        "`--take-over` or `--amend-config` without `--resume`",
        "usage block",
        "no write",
    ):
        assert needle in rules, f"STOP rules lack: {needle}"


def check_boundaries(command: str, skill: str) -> None:
    will = _bullets(command, "**Will:**", "**Will Not:**")
    will_not = _bullets(command, "**Will Not:**", "## Activation")
    skill_will = _bullets(skill, "## Will Do", "## Will Not Do")
    skill_will_not = _bullets(skill, "## Will Not Do", "\n## ")
    assert will and will_not
    assert will == skill_will, "Will bullets differ from the skill's Will Do"
    assert will_not == skill_will_not, (
        "Will Not bullets differ from the skill's Will Not Do"
    )


def check_text_rules(text: str) -> None:
    assert "src/superclaude/" not in text
    assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)
    assert "never a worker" in text
    assert "Triggers" in text and "Explicit only" in _section(text, "Triggers")
    names = re.compile(r"\b(?:%s)\b" % "|".join(re.escape(n) for n in DENY_NAMES), re.I)
    assert not names.search(text), "a name of the deny list"
    assert not re.search(
        r"`(?:%s)`|\borigin/\w+|--repo[ =]+[\w.-]+/[\w.-]+" % "|".join(DENY_BRANCHES),
        text,
    ), "a branch or repository literal"
    assert not re.search(r"(?<![\w.-])\d{5}(?![\w.-])", text), "a run of five digits"


@pytest.mark.parametrize("flag", sorted(USAGE_FLAGS))
def test_a_flag_dropped_from_the_argument_hint_fails(flag):
    hint = re.search(r"^argument-hint: (.*)$", _command(), re.M).group(0)
    broken = _command().replace(hint, hint.replace(flag, "--removed"), 1)
    with pytest.raises(AssertionError, match="argument-hint does not list"):
        check_options(broken)


# -- positive tests -----------------------------------------------------------------


def test_frontmatter_fields():
    check_frontmatter(_command())


def test_the_sections_are_in_the_order_of_the_coordinator_command():
    check_section_order(_command())


def test_activation_names_the_skill_and_both_paths():
    check_activation(_command())


def test_usage_names_the_seven_flags_and_no_wave_or_unattended_flag():
    check_usage(_command())


def test_options_name_every_usage_flag_once_with_a_default_and_a_meaning():
    check_options(_command())


def test_examples_are_built_forms_that_no_usage_stop_refuses():
    check_examples(_command())


def test_the_usage_stops_come_after_activation_and_name_every_case():
    check_stop_rules_after_activation(_command())


def test_boundaries_match_the_skill_will_do_and_will_not_do():
    check_boundaries(_command(), _skill())


def test_worker_rule_and_no_literal():
    check_text_rules(_command())


def test_the_trigger_allows_a_coordinator_on_recorded_authorization():
    triggers = _section(_command(), "Triggers")
    assert "on the person's recorded authorization" in triggers


# -- negative tests: break one thing and the check raises -----------------------------


def test_removing_the_activation_section_fails():
    text = _command()
    broken = (
        text.split("## Activation", 1)[0]
        + "## STOP rules"
        + text.split("## STOP rules", 1)[1]
    )
    with pytest.raises(AssertionError):
        check_activation(broken)


def test_a_missing_project_path_fails_the_activation_check():
    broken = _command().replace(
        " (the project `.claude/skills/sc-iteration-plan-protocol/SKILL.md` copy in a dev checkout)",
        "",
    )
    with pytest.raises(AssertionError, match="project path"):
        check_activation(broken)


def test_a_missing_installed_path_fails_the_activation_check():
    broken = _command().replace(
        "`~/.claude/skills/sc-iteration-plan-protocol/SKILL.md`", "`SKILL.md`"
    )
    with pytest.raises(AssertionError):
        check_activation(broken)


def test_swapped_sections_fail_the_order_check():
    text = _command()
    broken = text.replace("## Outputs", "## Usagex", 1)
    with pytest.raises(AssertionError, match="sections are"):
        check_section_order(broken)


def test_changing_one_boundary_bullet_fails():
    command = _command()
    will = _bullets(command, "**Will:**", "**Will Not:**")
    with pytest.raises(AssertionError, match="Will bullets"):
        check_boundaries(command.replace(will[0], will[0] + " now", 1), _skill())
    will_not = _bullets(command, "**Will Not:**", "## Activation")
    with pytest.raises(AssertionError, match="Will Not bullets"):
        check_boundaries(
            command.replace(will_not[-1], will_not[-1] + " now", 1), _skill()
        )


@pytest.mark.parametrize("flag", ["--wave 3", "--unattended"])
def test_a_wave_or_unattended_flag_fails_the_usage_check(flag):
    with pytest.raises(AssertionError):
        check_usage(
            _command().replace(
                "--status <run-id>\n```", f"--status <run-id> {flag}\n```", 1
            )
        )


def test_a_dropped_flag_fails_the_usage_check():
    with pytest.raises(AssertionError, match="seven flags"):
        head, tail = _command().split(
            "## Usage", 1
        )  # the first match is in the argument-hint
        check_usage(head + "## Usage" + tail.replace(" [--amend-config]", "", 1))


def _in_options(old: str, new: str) -> str:
    text = _command()
    head, tail = text.split("## Options", 1)
    assert old in tail.split("## Examples", 1)[0], f"the Options text lacks: {old}"
    return head + "## Options" + tail.replace(old, new, 1)


def _in_examples(old: str, new: str) -> str:
    text = _command()
    head, tail = text.split("## Examples", 1)
    assert old in tail.split("## Outputs", 1)[0], f"the Examples text lacks: {old}"
    return head + "## Examples" + tail.replace(old, new, 1)


def _row(flag: str) -> str:
    return next(
        ln for ln in _section(_command(), "Options").splitlines() if f"`{flag}`" in ln
    )


@pytest.mark.parametrize(
    ("why", "broken", "match"),
    [
        (
            "a flag dropped from Options",
            _in_options(_row("--refresh") + "\n", ""),
            "dropped from Options",
        ),
        (
            "a flag listed twice",
            _in_options(
                _row("--config") + "\n",
                _row("--config") + "\n" + _row("--config") + "\n",
            ),
            "listed twice",
        ),
        (
            "a blank Default",
            _in_options("| the install default team file |", "|  |"),
            "blank Default or Meaning",
        ),
        (
            "a blank Meaning",
            _in_options("| names the team file |", "|  |"),
            "blank Default or Meaning",
        ),
        (
            "a flag that Usage does not name",
            _in_options(
                _row("--status"),
                _row("--status") + "\n| `--wave` | a number | none | a wave | none |",
            ),
            "not in Usage",
        ),
        (
            "a renamed header cell",
            _in_options("| Needs or refuses |", "| Notes |"),
            "Options header",
        ),
        (
            "a flag that is not backticked",
            _in_options("| `--iteration` |", "| --iteration |"),
            "flag cell",
        ),
        (
            "the default run root dropped from the --resume row",
            _in_options(
                "~/.local/state/superclaude/iteration-plan/runs", "the default"
            ),
            "default run root",
        ),
        (
            "the dir= value dropped from the --status row",
            _in_options(" and printed as `dir=`", ""),
            "dir= value",
        ),
    ],
)
def test_a_broken_options_table_fails(why, broken, match):
    with pytest.raises(AssertionError, match=match):
        check_options(broken)


@pytest.mark.parametrize(
    ("why", "broken", "match"),
    [
        (
            "a --wave example",
            _in_examples(
                "/sc:iteration-plan --status <run-id>\n",
                "/sc:iteration-plan --status <run-id>\n/sc:iteration-plan --wave 3\n",
            ),
            "flags not in Usage",
        ),
        (
            "--resume with --config",
            _in_examples(
                "/sc:iteration-plan --resume <run-id>\n",
                "/sc:iteration-plan --resume <run-id> --config <path>\n",
            ),
            "--resume with --config",
        ),
        (
            "--take-over without --resume",
            _in_examples(
                "/sc:iteration-plan --resume <run-id> --take-over\n",
                "/sc:iteration-plan --take-over\n",
            ),
            "without --resume",
        ),
        (
            "--status without a run id",
            _in_examples(
                "/sc:iteration-plan --status <run-id>\n",
                "/sc:iteration-plan --status\n",
            ),
            "no run id",
        ),
        (
            "a --refresh example",
            _in_examples(
                "/sc:iteration-plan --resume <run-id> --take-over\n",
                "/sc:iteration-plan --resume <run-id> --refresh\n",
            ),
            "--refresh is not built",
        ),
        (
            "a line that is not the command",
            _in_examples(
                "/sc:iteration-plan --status <run-id>\n",
                "/sc:iteration-plan --status <run-id>\nsc:iteration-plan\n",
            ),
            "not a command line",
        ),
        (
            "no --status example",
            _in_examples("/sc:iteration-plan --status <run-id>\n", ""),
            "no --status example",
        ),
        (
            "no --resume example",
            _in_examples(
                "/sc:iteration-plan --resume <run-id>\n/sc:iteration-plan --resume <run-id> --take-over\n/sc:iteration-plan --resume <run-id> --amend-config\n",
                "",
            ),
            "no --resume example",
        ),
        (
            "no first-run example",
            _in_examples(
                '/sc:iteration-plan\n/sc:iteration-plan --iteration "<title>"\n/sc:iteration-plan --config <path> --iteration "<title>"\n',
                "",
            ),
            "no first-run example",
        ),
    ],
)
def test_a_broken_examples_block_fails(why, broken, match):
    with pytest.raises(AssertionError, match=match):
        check_examples(broken)


@pytest.mark.parametrize(
    "case",
    [
        "`--refresh` or `--status` without a run id",
        "`--resume` with `--config`",
        "`--take-over` or `--amend-config` without `--resume`",
        "E-ITER-NOT-A-PERSON-SESSION",
    ],
)
def test_dropping_a_usage_stop_fails(case):
    with pytest.raises(AssertionError, match="STOP rules lack"):
        check_stop_rules_after_activation(_command().replace(case, "x", 1))


def test_stop_rules_before_activation_fail():
    text = _command()
    head, tail = text.split("## Activation", 1)
    stop = tail.split("## STOP rules", 1)[1].split("## Related Commands", 1)[0]
    activation = tail.split("## STOP rules", 1)[0]
    broken = (
        head
        + "## STOP rules"
        + stop
        + "## Activation"
        + activation
        + "## Related Commands"
        + tail.split("## Related Commands", 1)[1]
    )
    with pytest.raises(AssertionError, match="after Activation"):
        check_stop_rules_after_activation(broken)


@pytest.mark.parametrize(
    "extra",
    [
        "\n## Unattended mode\n",
        "\nsrc/superclaude/skills/x\n",
        "\nAsk Clay first.\n",
        "\nUse `integration` as the base.\n",
        "\nrun with --repo some-org/some-repo\n",
    ],
)
def test_an_unattended_section_a_source_path_or_a_literal_fails(extra):
    with pytest.raises(AssertionError):
        check_text_rules(_command() + extra)


def test_a_missing_never_a_worker_line_fails():
    with pytest.raises(AssertionError):
        check_text_rules(
            _command().replace("never a worker", "free to run as anything")
        )


def test_a_frontmatter_that_does_not_open_with_dashes_fails():
    with pytest.raises(AssertionError, match="open with"):
        check_frontmatter(_command().replace("---\n", "--\n", 1))


# -- the sentences the I-2d drift sweep corrected: each is pinned in the command and in the user guide --------------


GUIDE = ROOT / "docs/user-guide/commands.md"
CORRECTED_SENTENCES = [
    "marks each job still started as abandoned and removes its pointer file",
    "puts the stub of each job still started back to what the driver wrote when the wave backup holds it (it starts nothing; with no `HOME` set it moves the lock and then stops with `E-ITER-WORKER-STALLED` before any stub is restored)",
    "writes a new `status/<stamp>.md` in the run folder and takes the group and other permission bits off the folder, and writes nothing to GitHub",
    "a relative `run_root` is taken from the folder the command runs in",
    "the edited team file recorded in the run (not another file; when the run was started from a pointer file, which only names the team file, it is the file the pointer names now) into the run; a change to `schema`, `organization`, `project_number`, `iteration_field` or `run_root`, or to the repositories other than a `watched` switch, is refused with `E-ITER-CONFIG-INVALID` (start a new run)",
    "a run closed with `status --final`, or stopped by an installed-file change (the worker agent, its guard, the `scripts/`, `data/` or `templates/` folder of the skill or the team file found changed at the start or the end of a worker wave, so also a change made between two waves; an `--amend-config` that takes in a changed key moves the baseline of the team file, once a worker wave has recorded one), is not continued or taken over (start a new run)",
    "one judgment card per open issue of an in-scope repository",
    "an edit that changes no value (spacing, key order) loads nothing and moves no baseline: once a worker wave has started, the baseline it recorded no longer matches the edited file, so the start of the next worker wave, or the end check of a wave already started, stops the run with `E-ITER-OVERWRITE-REFUSED`; before any worker wave has started there is no baseline, so nothing stops and the edited file becomes the baseline when the first worker wave starts; without the flag, `intake --run` refuses an edited team file with `E-ITER-CONFIG-INVALID`",
    "before any worker wave has started there is no baseline, so nothing stops and the edited file becomes the baseline when the first worker wave starts",
    "(once `config.lock.json` and `facts.json` can be read and `keys.tsv`, `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv` exist in the run folder; a failed read is written into the report and does not fail the call, but a `config.lock.json` that can be read and no longer passes the team file rules stops the call with `E-ITER-CONFIG-INVALID`)",
    "the first iteration that starts after today (today in the team file's `time_zone`)",
    "its exact, case-sensitive title among the active and completed iterations; with none that starts after today, or no title that matches, the run stops with `E-ITER-NO-ITERATION`",
    "so two sessions that give no id share one lock",
    "and a folder that already exists is refused with `E-ITER-RUN-LOCKED`",
    "a `live` read later than the approval",
    "judges the stories whose `approved` row the journal last holds as `verified` (one a repeat `apply --approved` found already set holds `already-correct`, a later repeat journals it `drift` while the issue is still approved, and a story in either state is left to a person) against what it can read of the watcher's rules and for an open blocker or a blocker list it could not read (the watcher's own settings on each owner's machine are not read)",
    "the wave 0 checks run again first: a wave 0 stop ends the call before the file is taken in, but a branch-role wait comes after it is taken in; each changed key that is taken in is recorded as a `config-change` ruling, and the first wave that reads it and every later wave become stale;",
    "every built verb that has opened a run prints the absolute run folder as `dir=`, except an `intake --run` call that stops before its live reads end and a `status` call that does not end ok (a refused `--final`, a saved team file that no longer passes its rules, or a `--stop` for a wait code or a code that prints no block)",
    "ClickUp is not called either: `status --final` records `ClickUp: not called (not built in this version)`.",
    "the run folder is found as for `--resume` and printed as `dir=` when the call ends ok",
]
COMMAND_ONLY_SENTENCES = [
    "a Status of `Backlog` counts as not set",
    "or set `Approved` other than through `apply --approved` after the approver's recorded line (its guard checks the account and the writer's role, then the approval)",
    "except a usage stop, a start as a worker and a wait",
    "(it also refuses an approval id with no row in `approvals.tsv`, a plan that holds a blocked-by write kind, a plan that changed since the approval, an unresolved Missing, Safety, Data-loss or unreadable review row as a wait, an account that is not the configured writer and a Project other than the one intake recorded)",
    "and then the conditions of the story: each other row of the story is `verified`, `already-correct` or a left-alone row that blocks nothing; the time of the trigger label's event and GitHub's own clock are both known and a whole second has passed between them; the issue is not already approved and its approval can be read; the repository's approver rule is `yes` and the owner is not the writer; the `approved` kind is on; the issue has no open blocker, no hard prerequisite is open and the blocker read worked; and the owner is the only assignee.",
    "That list is not complete: `apply --approved` also writes no `Approved` value for a closed issue, a row marked restricted, a required row that did not end well, or a story that an earlier run already approved.",
]
GUIDE_ONLY_SENTENCES = [
    "builds a work map with one task for each person and feature that holds a story",
    "which may be followed by `without <kind>[,<kind>]` (drops write kinds), `no-publish` and `accept-findings <target>:<ledger id>[,...]` (only an open Decision row of a links or plan review that is at its cap), in that order; it comes by chat or through a relay that names the coordinator. When the plan review is at its cap, the line must name every open Decision row of the plan review (with none open, `brief` and `ruling approve` stop with `E-ITER-REVIEW-STALE`, unless an unresolved Missing, Safety, Data-loss or unreadable review row makes them wait first); for a links review at its cap, only the rows the line names are checked",
    "for a links review at its cap, only the rows the line names are checked",
    "report the links between issues, and a fresh reviewer checks those links against live GitHub (up to three rounds by default; when the driver finds no pair of issues that might be linked, it records `no-pairs` and runs no link workers and no link review). The session then selects and assigns the stories",
    "(and, during a worker wave, pointer files under `~/.local/state/superclaude/iteration-plan/pointers`)",
    "(not after a usage stop, a start as a worker or a wait)",
    "or under `~/.local/state/superclaude/iteration-plan/runs` when the file names none) with the run record",
    "an unresolved Missing, Safety, Data-loss or unreadable review row (as a wait), an account that is not the configured writer and a Project other than the one intake recorded",
    "then it writes the approved rows in order and reads each back (a row of a kind that the approval line drops with `without`, or that the `writes` settings of the team file switch off, is not run; this is not the full list of rows that end without a write: a row can also end because its issue is closed, its value has drifted or is left alone, it is already at its planned value, it is restricted, or a row it needs did not end well)",
    "against what it can read of the watcher's rules and for an open blocker or a blocker list it could not read (the watcher's own settings on each owner's machine are not read)",
    "a `task-merge` ruling can fold a task that holds fewer stories than the `tasks.min_stories` setting of the team file into the host task the plan proposes for the same person, the one of that person with the most stories, and on a tie the one whose feature comes first in the `features` list of the team file, with `other` last",
    'Waves 8 (handoff files) and 12 (publication) are not built yet: the run records "wave <n> not built in this version" for each and ends `partial`. The refresh is not built either, and it only reports that.',
    "has the reviewer check the plan with those writes (up to three rounds by default)",
]


def check_corrected_sentences(command: str, guide: str) -> None:
    section = guide.split("### `/sc:iteration-plan` - Plan the Next Iteration", 1)[1]
    section = section.split("\n### ", 1)[0]
    for sentence in CORRECTED_SENTENCES:
        assert sentence in command, f"the command no longer states `{sentence}`"
        assert sentence in section, f"the user guide no longer states `{sentence}`"
    for sentence in COMMAND_ONLY_SENTENCES:
        assert sentence in command, f"the command no longer states `{sentence}`"
    for sentence in GUIDE_ONLY_SENTENCES:
        assert sentence in guide, f"the user guide no longer states `{sentence}`"
    assert "read-only report" not in command + section, (
        "a status report called read-only"
    )


def test_the_corrected_sentences_are_in_the_command_and_the_user_guide():
    check_corrected_sentences(
        COMMAND.read_text(encoding="utf-8"), GUIDE.read_text(encoding="utf-8")
    )


@pytest.mark.parametrize("sentence", CORRECTED_SENTENCES + COMMAND_ONLY_SENTENCES)
def test_a_corrected_sentence_dropped_from_the_command_fails(sentence):
    command = COMMAND.read_text(encoding="utf-8").replace(sentence, "x", 1)
    with pytest.raises(AssertionError, match="the command no longer states"):
        check_corrected_sentences(command, GUIDE.read_text(encoding="utf-8"))


@pytest.mark.parametrize("sentence", CORRECTED_SENTENCES + GUIDE_ONLY_SENTENCES)
def test_a_corrected_sentence_dropped_from_the_user_guide_fails(sentence):
    guide = GUIDE.read_text(encoding="utf-8").replace(sentence, "x", 1)
    with pytest.raises(AssertionError, match="the user guide no longer states"):
        check_corrected_sentences(COMMAND.read_text(encoding="utf-8"), guide)
