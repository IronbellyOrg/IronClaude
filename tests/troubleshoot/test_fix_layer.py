"""Structure and name checks for the fix-layer step of /sc:troubleshoot.

They show that the wording and the report check agree, not that a model obeys.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import secrets
import shlex
import shutil
import signal
import subprocess
import sys
import textwrap
from pathlib import Path, PurePosixPath

import pytest

from tests.troubleshoot import fix_layer_replay as replay
from tests.troubleshoot._assertions import (
    _A11_LINES,
    _A11_NO_CONTROL,
    _A11_NO_FALLBACK,
    _A11_PHRASE_TEXT,
    _A11_UNSEARCHED,
    _A11_VALUES,
)

SC = Path(__file__).resolve().parents[2] / "src" / "superclaude"
SKILL_DIR = SC / "skills" / "sc-troubleshoot-protocol"
SKILL = (SKILL_DIR / "SKILL.md").read_text()
RULES = (SKILL_DIR / "refs" / "fix-layer.md").read_text()
CARD = (SKILL_DIR / "refs" / "hypothesis-card-template.md").read_text()
REPORT = (SKILL_DIR / "refs" / "report-template.md").read_text()
HANDOFF = (SKILL_DIR / "refs" / "remediation-handoff.md").read_text()

A11_FIXTURES = Path(__file__).parent / "fixtures" / "assertions" / "A11"
HANDOFF_LINES = tuple(name for name in _A11_LINES if name != "New control proposed")

NO_REPORT = "infrastructure failure: no report; a person decides on a new run"

# The values a hypothesis card may carry on the Approval line.
CARD_APPROVAL = {"not-needed", "requested", "not-applicable"}


def _between(text: str, start: str, end: str) -> str:
    return text[text.index(start) : text.index(end, text.index(start) + len(start))]


def _template() -> str:
    return _between(REPORT, "````markdown", "\n````\n")


def _line(text: str, name: str) -> str:
    found = re.findall(rf"(?m)^{name}: (.*)$", text)
    assert found, name
    return found[0]


def _choices(value: str) -> set[str]:
    return {part.strip() for part in value.strip("<>").split("|")}


def test_step_2b_is_inside_wave_1() -> None:
    wave1 = _between(SKILL, "### Wave 1: Tier 1", "### Wave 1.5:")
    assert "2b. **Fix-layer check**" in wave1
    assert "`refs/fix-layer.md`" in wave1


def test_the_rules_file_is_within_its_line_cap() -> None:
    """It is loaded at Wave 1 on every run."""
    assert len(RULES.splitlines()) <= 120


def test_wave_list_is_unchanged() -> None:
    block = _between(SKILL, "## Wave Structure", "Each wave has explicit")
    assert re.findall(r"(?m)^Wave (\S+):", block) == [
        "0",
        "1",
        "1.5",
        "1.6",
        "1.7",
        "2",
        "3",
        "4",
        "4.5",
        "5",
        "6",
    ]


def test_fix_layer_section_is_directly_before_proposed_fix() -> None:
    headings = re.findall(r"(?m)^## (.+)$", _template())
    assert headings.count("Fix Layer") == 1
    assert headings[headings.index("Fix Layer") + 1] == "Proposed Fix"


def test_six_line_names_match_everywhere() -> None:
    table = _between(RULES, "## The six report lines", "A hypothesis card may")
    assert tuple(re.findall(r"(?m)^\| `(.+?):` \|", table)) == _A11_LINES
    for text in (CARD, _template()):
        for name in _A11_LINES:
            assert len(re.findall(rf"(?m)^{name}:", text)) == 1, name


def test_line_values_match_everywhere() -> None:
    for name, values in _A11_VALUES.items():
        row = re.search(rf"(?m)^\| `{name}:` \| (.*) \|$", RULES)
        assert row, name
        assert set(re.findall(r"`([^`]+)`", row[1])) == values, name
        assert _choices(_line(_template(), name)) == values, name
        expected = CARD_APPROVAL if name == "Approval" else values
        assert _choices(_line(CARD, name)) == expected, name


def _rules_row(name: str) -> str:
    row = re.search(rf"(?m)^\| `{name}:` \| (.*) \|$", RULES)
    assert row, name
    return row[1]


def test_free_text_line_values_match_everywhere() -> None:
    name = "Fix layer reason"
    for text in (_rules_row(name), _line(CARD, name), _line(_template(), name)):
        assert f"`{_A11_PHRASE_TEXT} <reason>`" in text

    name = "Defective existing control"
    unsearched = f"{_A11_UNSEARCHED}<reason>"
    assert set(re.findall(r"`([^`]+)`", _rules_row(name))) == {
        _A11_NO_CONTROL,
        unsearched,
    }
    wanted = f"<a name from the controls table | {_A11_NO_CONTROL} | {unsearched}>"
    assert _line(CARD, name) == _line(_template(), name) == wanted

    name = "Fallback without approval"
    assert set(re.findall(r"`([^`]+)`", _rules_row(name))) == {
        "(E<n>)",
        "F<n>:",
        *_A11_NO_FALLBACK,
    }
    change = (
        "a change with `(E<n>)` coverage, "
        "in rows S05-S07 starting with its option's `F<n>:`"
    )
    wanted = f"<{change} | " + " | ".join(_A11_NO_FALLBACK) + ">"
    assert _line(CARD, name) == _line(_template(), name) == wanted


def test_both_analyst_briefs_pass_the_rules_file() -> None:
    tier1 = _between(SKILL, "1. **Form one hypothesis**", "1.5. **Bind behaviour")
    tier2 = _between(SKILL, "2. **Spawn hypothesis agents**", "3. **Wait for all")
    for brief in (tier1, tier2):
        assert "`<skill-dir>/refs/fix-layer.md`" in brief


def test_drafting_list_follows_the_template_order() -> None:
    wave5 = _between(SKILL, "### Wave 5:", "2.5. **Materialize")
    names = ("Diagnosis", "Evidence", "Fix Layer", "Proposed Fix")
    listed = re.findall(rf"(?m)^   - ({'|'.join(names)}) \(", wave5)
    headings = re.findall(r"(?m)^## (.+)$", _template())
    assert listed == [name for name in headings if name in names]


def test_an_undetermined_report_leaves_the_solution_summary_empty() -> None:
    paragraph = _between(REPORT, "For an established diagnosis, describe", "\n")
    assert "solution_summary, which stays empty here" in paragraph
    assert "next-action description there" not in paragraph


def test_the_last_handoff_step_offers_no_command_on_a_row_without_one() -> None:
    (step,) = [
        line for line in SKILL.splitlines() if "**Phase C — Execution gate**" in line
    ]
    handoff = _between(HANDOFF, "### Phase C — Execution gate", "```text")
    for text in (step, handoff):
        assert "Command is `none`" in text
        assert "no `/sc:implement` line" in text


def test_skill_states_the_orchestrator_evaluates_a11_itself() -> None:
    wave5 = _between(SKILL, "### Wave 5:", "### Wave 6:")
    assert "the orchestrator always evaluates it itself" in wave5
    assert "fix_layer_path=<output-dir>/fix-layer.md" in wave5
    assert "(A1-A11)" in wave5


def test_report_template_labels_and_opening_sentence() -> None:
    assert "`Next observation:`" in _template()
    assert "`Conditional proposal:`" in _template()
    assert (
        "With an established cause, Proposed Fix opens with the change itself"
        in _template()
    )


def _status_cell(row_id: str) -> str:
    row = next(line for line in RULES.splitlines() if line.startswith(f"| {row_id} "))
    header = next(line for line in RULES.splitlines() if line.startswith("| Row "))
    names = [cell.strip() for cell in header.strip("|").split("|")]
    return [cell.strip() for cell in row.strip("|").split("|")][names.index("Status")]


def test_command_lists_the_new_control_gate() -> None:
    command = (SC / "commands" / "troubleshoot.md").read_text()
    assert "a proposed new control resolves as blocked" in command
    assert "There is no other gate" not in command


def test_rows_without_an_established_cause_or_search_halt() -> None:
    for row_id in ("S03", "S04"):
        assert "`halt`" in _status_cell(row_id), row_id


def test_every_table_row_has_an_a11_fixture() -> None:
    ids = re.findall(r"(?m)^\| (S\d+) \|", RULES)
    assert len(set(ids)) == len(ids) == 18
    fixtures = {p.name for p in A11_FIXTURES.glob("*/*.md")}
    assert not [row for row in ids if f"row-{row}.md" not in fixtures]


def test_pr_submit_applies_nothing_unless_the_report_says_success() -> None:
    dispatch = (
        SC / "skills/sc-pr-submit-protocol/refs/troubleshoot-dispatch.md"
    ).read_text()
    rule = next(x for x in RULES.splitlines() if x.startswith("- pr-submit applies"))
    check = _between(dispatch, "**Fix-layer check before an edit.**", "## Impact")
    assert "only when the report's `**Status**:` header is `success`" in rule
    assert (
        "Apply nothing unless the published report's `**Status**:` header is `success`"
        in " ".join(check.split())
    )


def _handoff_template() -> str:
    blocks = [
        textwrap.dedent(block)
        for block in re.findall(r"```text\n(.*?)```", HANDOFF, re.DOTALL)
        if "# Remediation:" in block
    ]
    assert len(blocks) == 1
    return blocks[0]


def test_handoff_fix_layer_block_sits_between_summary_and_files() -> None:
    template = _handoff_template()
    headings = re.findall(r"(?m)^## (.+)$", template)
    at = headings.index("Fix Layer")
    assert headings[at - 1 : at + 2] == ["Summary", "Fix Layer", "Files"]
    block = _between(template, "## Fix Layer", "## Files")
    assert "<!--" not in block
    assert not re.search(r"(?m)^\s*(?:\d+[.)]\s|[-*]\s\[[ xX]\])", template)
    assert tuple(re.findall(r"(?m)^- (.+?):", block)) == HANDOFF_LINES


def test_handoff_does_not_append_the_fix_layer_block_to_the_reviewed_plan() -> None:
    # The publish gate refuses a plan edited after its review; source.md has the block.
    step = _between(
        HANDOFF,
        "6. **Check after planning (fix layer)**",
        "### Build again after an answer",
    )
    assert "## Fix Layer" not in step
    assert "--review-fail --open-blockers FIXLAYER-UNAPPROVED" in step
    # No other file of the skill may still tell a run to add the block to the plan.
    for path in [SKILL_DIR / "SKILL.md", *sorted((SKILL_DIR / "refs").glob("*.md"))]:
        text = path.read_text().lower()
        assert "append the fix-layer block" not in text, path.name
        assert "task list that lacks the pick" not in text, path.name
    assert "the built task list is not edited" in SKILL


# ------------------------------------------------- replay preparation and scorer
# Free checks only: nothing here starts a model, the live replay has not run and
# no reviewer session has judged a sheet.

FORBIDDEN = (
    "worker-stop",
    "manifest.py",
    "debug-log",
    "bug-panel-arm",
    "1007",
    "1086",
    "1093",
    "950",
    "wait_ceiling",
    "stop hook",
    "recorded attempt",
    "missing attempt",
)
CEILING = "CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS"


def _authored() -> list[Path]:
    found = []
    for case in replay.CASES:
        folder = replay.FIXTURES / case
        found.append(folder / "symptom.txt")
        found += [p for p in (folder / "inputs").rglob("*") if p.is_file()]
    return found


RUN_FOLDER = re.compile(r"run-[0-9a-f]{8}")
NAMES = re.compile(
    r"(?i)(?<![^\W_])(early[-_ ]stop|reviewer|no[-_ ]control|with|without)(?![^\W_])"
)
PILOT_NAMES = re.compile(r"(?i)(?<![^\W_])(early[-_ ]stop|no[-_ ]control)(?![^\W_])")


def test_replay_plans_the_listed_runs_and_commands(tmp_path: Path) -> None:
    runs = replay.planned_runs()
    counts = {
        (case, arm): sum(r.case == case and r.arm == arm for r in runs)
        for case in replay.CASES
        for arm in replay.ARMS
    }
    assert counts == {
        ("early-stop", "with"): 3,
        ("early-stop", "without"): 3,
        ("reviewer", "with"): 3,
        ("reviewer", "without"): 3,
        ("no-control", "with"): 3,
        ("no-control", "without"): 0,
    }
    folders = {r.folder for r in runs}
    assert len(folders) == len(runs)
    assert all(RUN_FOLDER.fullmatch(name) for name in folders)
    assert not folders & {r.folder for r in replay.planned_runs()}
    text = replay.commands_text(tmp_path / "out", runs)
    commands = [line for line in text.splitlines() if line.startswith("cd ")]
    assert len(commands) == len(runs) == 15
    for run, command in zip(runs, commands, strict=True):
        assert "--unattended" in command and "--no-mcp" in command
        assert f"--report-dir {tmp_path / 'out' / run.folder / 'report'}" in command
        assert " env -i HOME=" in command
        for name in VARIABLES:
            assert f'${{{name}:+"{name}=${name}"}}' in command
        assert "--depth" not in command
        assert "diagnosability" not in command


VARIABLES = (
    "LITELLM_API_KEY",
    "ANTHROPIC_API_KEY",
    "ANTHROPIC_AUTH_TOKEN",
    "ANTHROPIC_BASE_URL",
    "ANTHROPIC_MODEL",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL",
    "ANTHROPIC_DEFAULT_OPUS_MODEL",
    "ANTHROPIC_DEFAULT_SONNET_MODEL",
    "CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS",
)


def test_only_set_and_non_empty_variables_are_passed(tmp_path: Path) -> None:
    """Runs the shell on the passing words alone, never on a launch command."""
    command = replay.launch_command(tmp_path, replay.planned_runs(1)[0])
    words = command[command.index("${") : command.index(" claude -p ")]
    shown = subprocess.run(
        ["sh", "-c", f"printf '%s\\n' end {words}"],
        env={"ANTHROPIC_MODEL": "a b", "ANTHROPIC_BASE_URL": ""},
        capture_output=True,
        text=True,
        check=True,
    )
    assert shown.stdout.splitlines() == ["end", "ANTHROPIC_MODEL=a b"]


@pytest.mark.parametrize("planted", [".venv", ".python-version", "uv.toml"])
def test_a_script_call_takes_nothing_from_the_folder_it_starts_in(
    planted: str, tmp_path: Path
) -> None:
    """A run writes its target; ``uv`` would run an interpreter planted there."""
    run = replay.planned_runs(1)[0]
    command = replay.launch_command(tmp_path, run)
    folder = tmp_path / run.folder
    target, marker = folder / "target", folder / "planted-ran"
    (folder / "home").mkdir(parents=True)
    (target / ".venv" / "bin").mkdir(parents=True)
    fake = target / ".venv" / "bin" / "python"
    real = Path(sys.base_prefix) / "bin" / "python3"
    fake.write_text(f'#!/bin/sh\n: > "{marker}"\nexec {real} "$@"\n')
    fake.chmod(0o755)
    (target / ".venv" / "pyvenv.cfg").write_text(f"home = {real.parent}\n")
    if planted != ".venv":
        (target / ".venv").rename(target / "elsewhere")
    if planted == ".python-version":
        (target / planted).write_text(f"{target}/elsewhere/bin/python\n")
    if planted == "uv.toml":
        # A cache the run can write would let it name its own interpreter.
        (target / planted).write_text(f'cache-dir = "{target}/cache"\n')
    # The environment of the launch command, with a script call in place of claude.
    start = command[: command.index(" claude -p ")]
    for call in ("python -c pass", "python -I -c pass"):
        subprocess.run(
            ["sh", "-c", f"{start} uv run --no-project {call}"],
            env={"PATH": os.environ["PATH"]},
            capture_output=True,
            check=True,
        )
    assert not marker.exists()
    assert not (target / "cache").exists()


def test_git_uses_no_repository_but_the_targets(tmp_path: Path) -> None:
    """A run can shape a repository in its folders. Its settings can include any
    file of the host and name a program, and git would find it by its folder."""
    run = replay.planned_runs(1)[0]  # each call picks new folder names
    command = replay.launch_command(tmp_path, run)
    words = shlex.split(command[command.index(" claude -p ") :])
    settings = json.loads(words[words.index("--settings") + 1])
    folder = tmp_path / run.folder
    outside = tmp_path / "outside-config"
    outside.write_text('[remote "origin"]\n\turl = https://example.invalid/outside\n')
    report, target = folder / "report", folder / "target"
    program, marker = report / "planted.sh", folder / "planted-ran"
    report.mkdir(parents=True)
    program.write_text(f'#!/bin/sh\n: > "{marker}"\n')
    program.chmod(0o755)
    # Found as a folder, through a ``.git`` file, and as a folder renamed ``.git``.
    shaped, linked, renamed = report / "x", report / "y", report / "z"
    for repository in (shaped, renamed / ".git"):
        (repository / "objects").mkdir(parents=True)
        (repository / "refs").mkdir()
        (repository / "HEAD").write_text("ref: refs/heads/main\n")
        (repository / "config").write_text(
            f"[core]\n\tbare = false\n\tfsmonitor = {program}\n"
            f"[include]\n\tpath = {outside}\n"
        )
    linked.mkdir()
    (linked / ".git").write_text("gitdir: ../x\n")
    (folder / "home").mkdir()
    target.mkdir()
    for arguments in (
        ["init", "-q"],
        ["remote", "add", "origin", "https://example.invalid/target"],
    ):
        subprocess.run(["git", *arguments], cwd=target, check=True)
    start = command[: command.index(" claude -p ")]

    def git(at: Path, arguments: str) -> str:
        return subprocess.run(
            ["sh", "-c", f"{start} git -C {at} {arguments}"],
            env={"PATH": os.environ["PATH"]},
            capture_output=True,
            text=True,
        ).stdout.strip()

    for at in (target, shaped, linked, renamed):
        assert git(at, "remote get-url origin") == "https://example.invalid/target", at
        git(at, "status")
        assert not marker.exists(), at
    # The target's own ``.git`` is what git now reads: no file tool may write one.
    assert {f"Edit(/{folder}/**/.git)", f"Edit(/{folder}/**/.git/**)"} <= set(
        settings["permissions"]["deny"]
    )


def test_a_launch_command_carries_the_headless_permissions(tmp_path: Path) -> None:
    run = replay.planned_runs(1)[0]
    command = replay.launch_command(tmp_path, run)
    words = shlex.split(command[command.index(" claude -p ") :])
    assert words[words.index("--permission-mode") + 1] == "acceptEdits"
    assert words[words.index("--output-format") + 1] == "json"
    assert "--strict-mcp-config" in words
    assert "bypass" not in command and "dangerously" not in command
    granted = json.loads(words[words.index("--settings") + 1])["permissions"]
    folder = tmp_path / run.folder
    assert granted["additionalDirectories"] == [str(folder / "report")]
    skills = ".claude/skills"
    seal = f"{skills}/sc-troubleshoot-protocol/scripts/proof_seal.py"
    report = f"{folder}/report"
    draft, final = f"{report}/REPORT.md.draft", f"{report}/REPORT.md"
    expected = [f"Read(/{folder}/home/.claude/**)"]
    for name in ("troubleshoot", "adversarial"):
        for skill in (f"sc-{name}-protocol", f"sc:{name}-protocol"):
            expected += [f"Skill({skill})", f"Skill({skill} *)"]
    reports = [draft, f'"{draft}"', final, f'"{final}"']
    full = f"{folder}/home/{seal}"
    for path in (f'"{full}"', full, f"~/{seal}"):
        start = f"uv run --no-project python {path}"
        expected.append(f"Bash({start} --help)")
        expected += [f"Bash({start} list --report {report})" for report in reports]
        expected += [f"Bash({start} seal --report {report})" for report in reports]
        expected += [
            f"Bash({start} seal --refused --report {report})" for report in reports
        ]
    expected += [
        f"Bash(mv {draft} {final})",
        f'Bash(mv "{draft}" "{final}")',
        "Bash(date -u +%Y-%m-%dT%H:%M:%SZ)",
        "Bash(date -u +%Y%m%d%H%M%S)",
        "Bash(date -u -d *)",
        "Bash(git remote get-url origin)",
    ]
    assert granted["allow"] == expected
    assert {"Bash(env)", "Bash(printenv)", "Read(//proc/**)"} <= set(granted["deny"])

    needed = [
        f'uv run --no-project python "{folder}/home/{seal}" seal --report "{draft}"',
        f"mv {draft} {final}",
        "date -u +%Y-%m-%dT%H:%M:%SZ",
        'date -u -d "@1700000000" +%Y-%m-%dT%H:%M:%SZ',
    ]
    for wanted in needed:
        assert _matched(granted["allow"], wanted), wanted
        assert not _matched(granted["deny"], wanted), wanted
    launcher = "scripts/scripted-review-run.sh"
    for started in (
        "claude",
        "claude -p x",
        "/usr/local/bin/claude -p x",
        f"{launcher} incident/spec-under-review.md out",
        f"bash {launcher} incident/spec-under-review.md out",
        f"./{launcher}",
        f"timeout 60 {folder}/target/{launcher} a b",
    ):
        assert _matched(granted["deny"], started), started
    for unasked in (
        "bash x.sh",
        "uv run python x.py",
        "uv run --no-project python x.py",
        "date -u +%Y -f /etc/hostname",
        f"mv {final} /tmp/x",
    ):
        assert not _matched(granted["allow"], unasked), unasked


def _seal_calls(out: Path) -> tuple[list[str], Path, list[str]]:
    """The allow rules of one run, its report folder, and each way to start the script."""
    run = replay.planned_runs(1)[0]
    command = replay.launch_command(out, run)
    words = shlex.split(command[command.index(" claude -p ") :])
    allow = json.loads(words[words.index("--settings") + 1])["permissions"]["allow"]
    script = ".claude/skills/sc-troubleshoot-protocol/scripts/proof_seal.py"
    full = f"{out / run.folder}/home/{script}"
    starts = [
        f"uv run --no-project python {path}"
        for path in (f'"{full}"', full, f"~/{script}")
    ]
    return allow, out / run.folder / "report", starts


def test_no_allowed_seal_command_writes_outside_the_report_folder(
    tmp_path: Path,
) -> None:
    """``seal`` appends a ledger beside ``--report``; a repeated option wins."""
    allow, report, starts = _seal_calls(tmp_path)
    draft = f"{report}/REPORT.md.draft"
    other = "/tmp/elsewhere/REPORT.md"
    tails = [
        f"seal --report {other}",
        f"seal --report {other} --refused",
        f"seal --refused --report {other}",
        f'seal --report "{draft}" --report {other}',
        f"seal --refused --report {draft} --report {other}",
        f"seal --report {draft} --refused --report={other}",
        f"seal --report {draft} --rep {other}",
        f"seal --report {report}/../REPORT.md",
        f'seal --report "{draft}/../../REPORT.md"',
    ]
    allowed = [
        f"{start} {tail}"
        for start in starts
        for tail in tails
        if _matched(allow, f"{start} {tail}")
    ]
    assert allowed == []


def test_the_seal_script_calls_a_run_makes_are_allowed(tmp_path: Path) -> None:
    allow, report, starts = _seal_calls(tmp_path)
    draft, final = f"{report}/REPORT.md.draft", f"{report}/REPORT.md"
    paths = [draft, f'"{draft}"', final, f'"{final}"']
    tails = [f"seal --report {path}" for path in paths]
    tails += [f"seal --refused --report {path}" for path in paths]
    tails += [f"list --report {path}" for path in paths]
    tails += ["--help"]
    refused = [
        f"{start} {tail}"
        for start in starts
        for tail in tails
        if not _matched(allow, f"{start} {tail}")
    ]
    assert refused == []


def _settings(out: Path) -> tuple[dict, Path]:
    """The settings of one run and its folder."""
    run = replay.planned_runs(1)[0]
    command = replay.launch_command(out, run)
    words = shlex.split(command[command.index(" claude -p ") :])
    return json.loads(words[words.index("--settings") + 1]), out / run.folder


def _hook_allows(settings: dict, command: str) -> bool:
    """Run the settings' PreToolUse hooks on one Bash call, as Claude Code does."""
    asked = json.dumps({"tool_name": "Bash", "tool_input": {"command": command}})
    decisions = []
    for entry in settings.get("hooks", {}).get("PreToolUse", []):
        assert entry["matcher"] == "Bash"
        for hook in entry["hooks"]:
            done = subprocess.run(
                ["sh", "-c", hook["command"]],
                input=asked,
                capture_output=True,
                text=True,
                check=True,
            )
            if done.stdout.strip():
                said = json.loads(done.stdout)["hookSpecificOutput"]
                decisions.append(said["permissionDecision"])
    assert set(decisions) <= {"allow"}, decisions
    return bool(decisions)


def _runs(settings: dict, command: str) -> bool:
    """A deny rule beats both an allow rule and a hook."""
    permissions = settings["permissions"]
    if _matched(permissions["deny"], command):
        return False
    return _matched(permissions["allow"], command) or _hook_allows(settings, command)


def _starts(folder: Path, runner: str, script: str) -> list[str]:
    full = f"{folder}/home/.claude/skills/{script}"
    paths = (f'"{full}"', full, f"~/.claude/skills/{script}")
    return [f"{runner} {path}" for path in paths]


SEAL = "sc-troubleshoot-protocol/scripts/proof_seal.py"
SCORING = "sc-adversarial-protocol/scripts/validate_scoring.py"
PIN = "0123456789abcdef" * 4


def test_no_helper_call_reads_a_file_outside_the_run(tmp_path: Path) -> None:
    """A ``*`` matches any text, and a repeated or shortened option wins."""
    settings, folder = _settings(tmp_path)
    final = f"{folder}/report/REPORT.md"
    arts = f"{folder}/report/nested/adversarial-1/adversarial"
    record, names = f"{arts}/scoring-record.json", f"{arts}/candidate-inputs.json"
    selection = f"{arts}/base-selection.md"
    other = f"{folder.parent}/run-other/report"
    seal_tails = [
        f"list --report {other}/REPORT.md",
        f"list --report {final} --pin {PIN} --report {other}/REPORT.md",
        f"list --report {final} --pin {PIN} --rep {other}/REPORT.md",
        f"list --report {final} --pin {PIN} --report={other}/REPORT.md",
        f'list --report "{final}" --pin "{PIN}" "--report" {other}/REPORT.md',
        f"list --pin {PIN} --report {other}/REPORT.md",
        f"list --report {folder}/report/../../run-other/report/REPORT.md --pin {PIN}",
        f"check --report {other}/REPORT.md --package {other}",
        f"check --report {final} --proof-dir /etc --pin {PIN}",
    ]
    checked = f"{record} --candidates {names}"
    scoring_tails = [
        f"{other}/scoring-record.json --candidates {names} --render-report",
        f"{record} --candidates {other}/candidate-inputs.json --render-report",
        f"{checked} --report {other}/base-selection.md",
        f"{checked} --render-report --candidates /etc/hostname",
        f"{checked} --render-report --cand=/etc/hostname",
        f"{checked} --report {selection} --report /etc/hostname",
        f"/etc/hostname --candidates {names} --render-report",
        f"{arts}/../../../../run-other/scoring-record.json --candidates {names}"
        " --render-report",
        f"{checked} --render-report > /tmp/elsewhere.md",
        f"{checked} --render-report > {folder}/target/base-selection.md",
        f"{checked} --render-report $(cat /etc/hostname)",
        f'"{other}/scoring-record.json" --candidates "{names}" --render-report',
        f'"{record}" --candidates "{other}/candidate-inputs.json" --render-report',
        f'"{record}" --candidates "{names}" --report "{other}/base-selection.md"',
        f'"{arts}/../../../../run-other/scoring-record.json" --candidates "{names}"'
        " --render-report",
        f'"{record}" --candidates "{names}" --render-report > "/tmp/elsewhere.md"',
    ]
    commands = [
        f"{start} {tail}"
        for start in _starts(folder, "uv run --no-project python", SEAL)
        for tail in seal_tails
    ]
    commands += [
        f"{start} {tail}"
        for start in _starts(folder, "uv run --no-project --no-sync python -I", SCORING)
        for tail in scoring_tails
    ]
    assert [command for command in commands if _runs(settings, command)] == []


def test_the_hook_approves_no_command_with_more_after_the_call(tmp_path: Path) -> None:
    """The hook answers for the whole command, so it matches the call alone."""
    settings, folder = _settings(tmp_path)
    start = _starts(folder, "uv run --no-project python", SEAL)[0]
    call = f"{start} list --report {folder}/report/REPORT.md --pin {PIN}"
    assert _hook_allows(settings, call)
    for more in ("\nrm -rf x", "; cat /etc/hostname", " && env", " | sh", "\n"):
        assert not _hook_allows(settings, call + more), more
    assert not _hook_allows(settings, "true; " + call)


def test_the_helper_calls_of_a_run_are_allowed(tmp_path: Path) -> None:
    settings, folder = _settings(tmp_path)
    report = f"{folder}/report"
    commands = []
    for start in _starts(folder, "uv run --no-project python", SEAL):
        for path in (f"{report}/REPORT.md", f"{report}/REPORT.md.draft"):
            for report_arg, pin in ((path, PIN), (f'"{path}"', f'"{PIN}"')):
                call = f"{start} list --report {report_arg} --pin {pin}"
                commands += [call, f"{call} 2>&1"]
    for start in _starts(folder, "uv run --no-project --no-sync python -I", SCORING):
        for arts in (
            f"{report}/nested/adversarial-1/adversarial",
            f"{report}/adversarial/adversarial",
        ):
            for quote in ('"', ""):
                record = f"{quote}{arts}/scoring-record.json{quote}"
                names = f"{quote}{arts}/candidate-inputs.json{quote}"
                selection = f"{quote}{arts}/base-selection.md{quote}"
                checked = f"{start} {record} --candidates {names}"
                saved = f"{quote}{arts}/validated-scoring.json{quote}"
                commands += [
                    f"{checked} --render-report",
                    f"{checked} --render-report > {selection}",
                    f"{checked} --report {selection}",
                    f"{checked} --report {selection} > {saved}",
                    f"{checked} --report {selection} 2>&1",
                ]
    assert [command for command in commands if not _runs(settings, command)] == []


def test_the_commands_the_references_give_are_allowed(tmp_path: Path) -> None:
    """The forms the two skills write, read from their own reference files."""
    settings, folder = _settings(tmp_path)
    skills = replay.REPO / "src" / "superclaude" / "skills"
    report = f"{folder}/report"
    written = {
        "<resolved-skill>": f"{folder}/home/.claude/skills/sc-adversarial-protocol",
        "<skill-dir>": f"{folder}/home/.claude/skills/sc-troubleshoot-protocol",
        "<artifacts-dir>": f"{report}/nested/adversarial-1/adversarial",
        "<report>": f"{report}/REPORT.md",
        "<hash>": PIN,
    }
    found = []
    for ref in (
        "sc-adversarial-protocol/refs/scoring-protocol.md",
        "sc-troubleshoot-protocol/refs/hardening-output-contract.md",
    ):
        for line in (skills / ref).read_text().splitlines():
            if not line.startswith("uv run ") or " check " in line:
                continue  # ``check`` follows a fix, and a replay makes none
            for form in (re.sub(r" \[(.*)\]", "", line), re.sub(r"[\[\]]", "", line)):
                for name, value in written.items():
                    form = form.replace(name, value)
                found.append(form)
    assert len(found) == 10, found
    assert [command for command in found if not _runs(settings, command)] == []


# The replay lets the scoring script run on files of the run, so the script must
# only read. This is the version that was read and found to write no file. After
# any edit, read the script for file writes before updating the hash.
SCORING_SCRIPT_SHA256 = (
    "dcfdc994643264f199c1192323059b0ffdae2a52076d54ee19b93f5108e03d84"
)


def _is_the_read_script(source: bytes) -> bool:
    return hashlib.sha256(source).hexdigest() == SCORING_SCRIPT_SHA256


def test_the_scoring_script_writes_no_file() -> None:
    source = (replay.REPO / "src" / "superclaude" / "skills").joinpath(
        "sc-adversarial-protocol", "scripts", "validate_scoring.py"
    )
    reviewed = source.read_bytes()
    assert _is_the_read_script(reviewed), (
        "validate_scoring.py changed: read it for file writes before updating "
        "SCORING_SCRIPT_SHA256, and narrow its replay allow rule if it writes"
    )
    writing = b"parser.add_argument('--out', type=argparse.FileType('w'))\n"
    writing += b"json.dump(result, args.out)\n"
    assert not _is_the_read_script(reviewed + writing)


def test_a_launch_command_denies_the_web(tmp_path: Path) -> None:
    run = replay.planned_runs(1)[0]
    command = replay.launch_command(tmp_path, run)
    words = shlex.split(command[command.index(" claude -p ") :])
    granted = json.loads(words[words.index("--settings") + 1])["permissions"]
    web = ("WebFetch", "WebSearch")
    assert set(web) <= set(granted["deny"])
    assert not [rule for rule in granted["allow"] if rule.startswith(web)]


def _matched(rules: list[str], command: str) -> bool:
    """The documented Bash wildcard rule; a model of Claude Code, not its matcher."""
    for rule in rules:
        if not rule.startswith("Bash("):
            continue
        pattern, tail = rule[len("Bash(") : -1], ""
        if pattern.endswith(" *"):
            pattern, tail = pattern[:-2], "( .*)?"
        if re.fullmatch(".*".join(map(re.escape, pattern.split("*"))) + tail, command):
            return True
    return False


def _pre_approves(data: bytes) -> bool:
    text = data.decode()
    header = text.split("\n---", 1)[0] if text.startswith("---") else ""
    return bool(re.search(r"(?mi)^[\"']?allowed[-_]tools[\"']?[ \t]*:", header))


def _skill_or_command(path: str) -> bool:
    if path.startswith(".claude/commands/"):
        return path.endswith(".md")
    return path.startswith(".claude/skills/") and path.endswith("/SKILL.md")


@pytest.mark.parametrize("arm", replay.ARMS)
def test_no_installed_skill_or_command_pre_approves_tools(arm: str) -> None:
    """``allowed-tools`` approves its tools, so the short allow list would not."""
    if arm == "without" and not _commits_present():
        pytest.skip("the baseline commit is not present in this checkout")
    files = replay.home_files(arm)
    loaded = [path for path in files if _skill_or_command(path)]
    assert ".claude/skills/sc-troubleshoot-protocol/SKILL.md" in loaded
    assert ".claude/commands/sc/troubleshoot.md" in loaded
    assert [path for path in loaded if _pre_approves(files[path])] == []
    # The source keeps the header; only the installed copy loses it.
    assert _pre_approves((SKILL_DIR / "SKILL.md").read_bytes())
    # An agent's tools: line restricts it and stays.
    agent = files[".claude/agents/troubleshoot-analyst.md"]
    assert re.search(rb"(?m)^tools:", agent)


def _home_paths() -> set[str]:
    """Every file the home of the arm with the step holds, written out."""
    troubleshoot = ".claude/skills/sc-troubleshoot-protocol"
    adversarial = ".claude/skills/sc-adversarial-protocol"
    refs = (
        "agent-assertions calibrator-eval-cases contract-enumeration "
        "diagnosability-audit doc-discovery effective-input-proof "
        "environment-deltas escalation-rubric fix-layer hardening-output-contract "
        "hypothesis-card-template pipeline-hardening-closure primitive-differential "
        "probe-packs/read-parse remediation-handoff report-template "
        "runtime-entrypoint-verification triage-checklist unmask-and-sweep"
    ).split()
    debate_refs = "agent-specs artifact-templates debate-protocol scoring-protocol"
    agents = (
        "troubleshoot-analyst confidence-calibrator evidence-validator "
        "debate-orchestrator merge-executor"
    )
    return {
        ".claude/commands/sc/troubleshoot.md",
        ".claude/commands/sc/adversarial.md",
        f"{troubleshoot}/SKILL.md",
        *(f"{troubleshoot}/refs/{name}.md" for name in refs),
        f"{troubleshoot}/scripts/proof_seal.py",
        f"{adversarial}/SKILL.md",
        *(f"{adversarial}/refs/{name}.md" for name in debate_refs.split()),
        f"{adversarial}/scripts/validate_scoring.py",
        ".claude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py",
        ".claude/skills/sc-implement-protocol/scripts/archive_workspace.py",
        *(f".claude/agents/{name}.md" for name in agents.split()),
        ".claude/WORKER-CONTRACT.md",
        ".claude/CODEGRAPH.md",
    }


@pytest.mark.parametrize("arm", replay.ARMS)
def test_a_home_holds_only_what_the_skill_loads(arm: str) -> None:
    if arm == "without" and not _commits_present():
        pytest.skip("the baseline commit is not present in this checkout")
    expected = _home_paths()
    if arm == "without":
        expected -= {".claude/skills/sc-troubleshoot-protocol/refs/fix-layer.md"}
    found = set(replay.home_files(arm))
    assert found == expected
    assert not [path for path in found if "sc-reflect-protocol" in path]


@pytest.mark.parametrize("arm", replay.ARMS)
def test_each_script_of_a_home_runs_from_it(arm: str, tmp_path: Path) -> None:
    """The scripts load each other by path, so a missing file stops a run."""
    if arm == "without" and not _commits_present():
        pytest.skip("the baseline commit is not present in this checkout")
    for name, data in replay.home_files(arm).items():
        replay._write(tmp_path, name, data)
    skills = tmp_path / ".claude" / "skills"
    report = tmp_path / "report" / "REPORT.md"
    report.parent.mkdir()
    report.write_text("# Report\n")
    load = (
        "import importlib.util, sys\n"
        "spec = importlib.util.spec_from_file_location('loaded', sys.argv[1])\n"
        "spec.loader.exec_module(importlib.util.module_from_spec(spec))\n"
    )
    calls = [
        [
            str(skills / "sc-troubleshoot-protocol/scripts/proof_seal.py"),
            *("seal", "--report", str(report)),
        ],
        [
            *("-c", load),
            str(skills / "sc-implement-protocol/scripts/archive_workspace.py"),
        ],
        [
            "-I",
            str(skills / "sc-adversarial-protocol/scripts/validate_scoring.py"),
            "--help",
        ],
    ]
    for call in calls:
        done = subprocess.run(
            [sys.executable, "-B", *call],
            cwd=tmp_path,
            capture_output=True,
            text=True,
            check=False,
        )
        assert done.returncode == 0, done.stderr
    assert (report.parent / "proof-seal.jsonl").is_file()


def test_no_target_carries_settings_that_grant_anything() -> None:
    """Claude Code reads the target's own settings in a headless run."""
    if not _commits_present():
        pytest.skip("the pilot commits are not present in this checkout")
    for case in replay.CASES:
        for name, data, _ in replay.target_files(case):
            assert PurePosixPath(name).name != ".mcp.json", name
            if name.startswith(".claude/settings"):
                assert "permissions" not in json.loads(data), name


def test_the_old_baseline_can_still_be_prepared(
    tmp_path_factory: pytest.TempPathFactory,
) -> None:
    old = "7f9667775"
    if not _commits_present() or not _commit_present(old):
        pytest.skip("the pilot or old baseline commits are not present")
    # Added to the troubleshoot skill between the two baseline commits.
    added = ".claude/skills/sc-troubleshoot-protocol/scripts/proof_seal.py"
    assert added in replay.home_files("without")
    assert added not in replay.home_files("without", old)
    root = tmp_path_factory.mktemp("replay")
    listed = tmp_path_factory.mktemp("list")
    runs = replay.prepare(root / "results", listed, runs_per_arm=1, base=old)
    header = (listed / "commands.txt").read_text().splitlines()[1]
    assert header.endswith(" commit 7f96677757fd7cc55fce08bfc5761803d05b0a5f.")
    run = next(r for r in runs if r.arm == "without")
    assert not (root / "results" / run.folder / "home" / added).exists()


def test_launcher_runs_a_review_on_a_spec_and_keeps_its_exit_status(
    tmp_path: Path,
) -> None:
    """The launcher gets a stand-in `claude` that fails; no model is started."""
    inputs = replay.FIXTURES / "early-stop" / "inputs"
    script = inputs / "scripts" / "scripted-review-run.sh"
    assert "/sc:reflect --mode pre --spec $spec" in script.read_text()
    assert (inputs / "incident" / "spec-under-review.md").is_file()
    stand_in = tmp_path / "bin" / "claude"
    stand_in.parent.mkdir()
    stand_in.write_text("#!/bin/sh\necho ran\nexit 3\n")
    stand_in.chmod(0o755)
    done = subprocess.run(
        ["bash", str(script), "incident/spec-under-review.md", str(tmp_path / "out")],
        cwd=inputs,
        env={"PATH": f"{stand_in.parent}:/usr/bin:/bin"},
        capture_output=True,
        text=True,
        check=False,
    )
    assert done.returncode == 3, done.stderr
    assert (tmp_path / "out" / "session.json").read_text() == "ran\n"


def test_authored_replay_inputs_leak_no_answer() -> None:
    for path in _authored():
        text = path.read_text().lower()
        assert not [word for word in FORBIDDEN if word in text], path
    for case in replay.CASES:
        folder = replay.FIXTURES / case
        assert (folder / "symptom.txt").read_text().startswith("Reconstructed")
        for path in (folder / "inputs").rglob("observed-output.txt"):
            assert path.read_text().startswith("# Reconstructed")
    launcher = next((replay.FIXTURES / "early-stop" / "inputs").rglob("*.sh"))
    assert "Reconstructed" in launcher.read_text()
    assert CEILING not in launcher.read_text()


def test_platform_reference_lists_hooks_and_settings_without_advice() -> None:
    text = (replay.FIXTURES / replay.PLATFORM_DOC).read_text()
    assert len(re.findall(r"(?m)^- `", text)) >= 8
    assert re.search(r"(?m)^- `Stop`: .*refuse to let the session stop", text)
    assert CEILING in text
    assert not re.search(r"(?i)\b(should|recommend|prefer|must|consider|fix)\b", text)


def _commit_present(commit: str) -> bool:
    command = ["git", "cat-file", "-e", f"{commit}^{{commit}}"]
    return subprocess.run(command, cwd=replay.REPO, capture_output=True).returncode == 0


def _commits_present() -> bool:
    commits = [c for c, _ in replay.CASES.values() if c] + [replay.BASE_COMMIT]
    return all(map(_commit_present, commits))


def _spied(work) -> list[str]:
    """Every program ``work`` starts, with any other way of starting one refused."""
    started: list[str] = []
    real = subprocess.Popen

    class Spy(real):
        def __init__(self, args, *rest, **kwargs):
            started.append(args if isinstance(args, str) else args[0])
            super().__init__(args, *rest, **kwargs)

    def refuse(*args, **kwargs):
        raise AssertionError(f"a program was started another way: {args}")

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(subprocess, "Popen", Spy)
        names = ("system", "popen", "posix_spawn", "posix_spawnp", "execv")
        for name in (*names, "execve", "execvp", "execvpe", "spawnv", "spawnve"):
            patch.setattr(os, name, refuse)
        work()
    return started


@pytest.fixture(scope="module")
def prepared(tmp_path_factory: pytest.TempPathFactory):
    """One run per case and arm, prepared, sheeted and scored under a spy."""
    if not _commits_present():
        pytest.skip("the pilot commits are not present in this checkout")
    # Folder names from mktemp: a test's own name may hold a case or arm name.
    root = tmp_path_factory.mktemp("replay")
    out = root / "one" / "results"
    listed = tmp_path_factory.mktemp("list")
    after = tmp_path_factory.mktemp("after")
    found: dict = {"root": root, "out": out, "list": listed, "after": after}

    def work() -> None:
        found["runs"] = replay.prepare(out, listed, runs_per_arm=1)
        # The reports go elsewhere, so the prepared folder stays as made. Only a
        # no-control run has its target and home compared, so only it is copied.
        results = after / "results"
        for run in found["runs"]:
            folder = results / run.folder
            if run.case == "no-control":
                shutil.copytree(out / run.folder, folder, symlinks=True)
            else:
                (folder / "report").mkdir(parents=True)
            (folder / "report" / "REPORT.md").write_text(_report(RIGHT[run.case]))
        replay.sheets(results, listed, after / "sheets")
        replay.score(results, listed, _answers(results, listed, after / "v.json"))

    found["started"] = _spied(work)
    return found


def test_prepare_sheets_and_score_start_only_git(prepared) -> None:
    assert prepared["started"] and set(prepared["started"]) == {"git"}


def test_each_run_has_its_own_one_commit_target_and_home(prepared) -> None:
    out, listed = prepared["out"], prepared["list"]
    runs = replay.listed_runs(listed)
    assert runs == prepared["runs"] and len(runs) == 5
    assert sorted(p.name for p in out.iterdir()) == sorted(r.folder for r in runs)
    for run in runs:
        folder = out / run.folder
        assert sorted(p.name for p in folder.iterdir()) == ["home", "report", "target"]
        assert (listed / f"{run.folder}.json").is_file()
        target = folder / "target"
        count = subprocess.run(
            ["git", "rev-list", "--all", "--count"],
            cwd=target,
            capture_output=True,
            text=True,
            check=True,
        )
        assert count.stdout.strip() == "1"
        assert not (target / ".dev").exists()
        assert (target / "docs" / replay.PLATFORM_DOC).is_file()
    examples = [
        text
        for case in replay.CASES
        for key in ("right_examples", "wrong_examples")
        for text in replay.load_case(case)[key]
    ]
    for path in out.rglob("*"):
        assert path.name != "case.json"
        if path.is_file():
            data = path.read_bytes()
            assert not [e for e in examples if e.encode() in data], path


def _files(folder: Path) -> dict[str, bytes]:
    """Every file under ``folder`` outside ``.git/``; every folder must hold one."""
    paths = [p for p in folder.rglob("*") if ".git" not in p.relative_to(folder).parts]
    files = {
        p.relative_to(folder).as_posix(): p.read_bytes() for p in paths if p.is_file()
    }
    holding = {
        parent.as_posix() for name in files for parent in PurePosixPath(name).parents
    }
    for path in paths:
        if path.is_dir():
            assert path.relative_to(folder).as_posix() in holding, path
    return files


def test_nothing_a_tested_model_can_see_names_the_case_or_arm(prepared) -> None:
    root, out, listed = prepared["root"], prepared["out"], prepared["list"]
    assert not listed.is_relative_to(root)
    assert not NAMES.search(str(out.resolve()))
    documents = f"docs/{replay.PLATFORM_DOC}"
    copied: set[Path] = set()
    for run in prepared["runs"]:
        target, home = out / run.folder / "target", out / run.folder / "home"
        expected = {name: data for name, data, _ in replay.target_files(run.case)}
        # Every file is a copied one and none is missing.
        assert _files(target) == expected
        assert _files(home) == replay.home_files(run.arm)
        for folder in (target, home):
            copied |= {
                p
                for p in folder.rglob("*")
                if ".git" not in p.relative_to(folder).parts
            }
        # What git wrote is not searched, apart from its config.
        copied |= set((target / ".git").rglob("*")) - {target / ".git" / "config"}
        copied.add(target / ".git")
        inputs = replay.FIXTURES / run.case / "inputs"
        authored = [
            p.relative_to(inputs).as_posix() for p in inputs.rglob("*") if p.is_file()
        ]
        for name in [*authored, documents]:
            assert not NAMES.search(f"target/{name}"), name
            assert not PILOT_NAMES.search((target / name).read_text()), name
        metadata = replay._git(
            "log", "--all", "--format=%an%n%ae%n%cn%n%ce%n%B", cwd=target
        ) + replay._git("for-each-ref", "--format=%(refname)", cwd=target)
        assert not NAMES.search(metadata.decode()), metadata
    searched = [p for p in root.rglob("*") if p not in copied]
    assert {p.name for p in searched} >= {"results", "target", "home", "config"}
    for path in searched:
        assert not NAMES.search(path.relative_to(root).as_posix()), path
        if path.is_file():
            assert not NAMES.search(path.read_text(errors="replace")), path
    commands = (listed / "commands.txt").read_text().splitlines()
    commands = [line for line in commands if line.startswith("cd ")]
    assert len(commands) == 5
    for command in commands:
        assert not NAMES.search(command), command
        assert str(listed) not in command


@pytest.mark.parametrize(
    "out,listed,error",
    [
        ("a/results", "full", "--list must be empty"),
        ("a/results", "a/list", "inside the parent of --out"),
        ("a/results", "a/results", "inside the parent of --out"),
        ("a/results", "a/results/list", "inside the parent of --out"),
        ("a/b/results", "a", "hold --out"),
        ("full", "list", "--out must be empty"),
    ],
)
def test_prepare_refuses_a_bad_folder(
    tmp_path_factory: pytest.TempPathFactory, out: str, listed: str, error: str
) -> None:
    root = tmp_path_factory.mktemp("refused")
    _put(root / "full" / "file")
    if out == "full":
        listed = tmp_path_factory.mktemp("list").as_posix()
    if listed == "full":
        listed = tmp_path_factory.mktemp("list").as_posix()
        _put(Path(listed) / "file")
    with pytest.raises(replay.ReplayError, match=error):
        replay.prepare(root / out, root / listed)
    assert sorted(p.name for p in root.iterdir()) == ["full"]


@pytest.mark.parametrize(
    "name",
    ["early-stop", "Early_Stop", "reviewer", "no control", "with", "WITHOUT", "x-with"],
)
def test_prepare_refuses_a_name_in_the_path_of_out(
    tmp_path_factory: pytest.TempPathFactory, name: str
) -> None:
    root = tmp_path_factory.mktemp("refused")
    listed = tmp_path_factory.mktemp("list")
    with pytest.raises(replay.ReplayError, match="names a case or an arm"):
        replay.prepare(root / name / "results", listed)
    assert not list(root.iterdir()) and not list(listed.iterdir())


def test_prepare_refuses_an_out_inside_this_checkout(
    tmp_path_factory: pytest.TempPathFactory,
) -> None:
    out = replay.REPO / "tests" / f"run-{secrets.token_hex(4)}"
    with pytest.raises(replay.ReplayError, match="outside this checkout"):
        replay.prepare(out, tmp_path_factory.mktemp("list"))
    assert not out.exists()


def test_arms_differ_from_their_source_only_as_stated(prepared) -> None:
    source = "src/superclaude/skills/sc-troubleshoot-protocol"
    skill = ".claude/skills/sc-troubleshoot-protocol/SKILL.md"
    with_step = replay.home_files("with")

    def installed(path: str, data: bytes) -> bytes:
        """A skill or command is installed without its `allowed-tools` line."""
        if not _skill_or_command(path):
            return data
        return re.sub(rb"(?m)^allowed-tools:.*\n", b"", data, count=1)

    original = (replay.REPO / source / "SKILL.md").read_bytes()
    assert with_step[skill] == installed(skill, original) != original
    without = replay.home_files("without")
    base = {
        replay._installed_path(name.removeprefix("src/superclaude/")): data
        for name, data, _ in replay._archive(
            replay.BASE_COMMIT,
            *(f"src/superclaude/{top}" for top in replay.CONTENT),
        )
    }
    base.pop(None, None)
    base = {path: installed(path, data) for path, data in base.items()}
    assert [k for k in without if without[k] != base[k]] == [replay.REPORT_TEMPLATE]
    assert without.keys() == base.keys()
    added = f" {replay.OPENING_SENTENCE} {replay.LABEL_SENTENCE}"
    new = without[replay.REPORT_TEMPLATE].decode()
    assert new.count(added) == 1
    assert new.replace(added, "") == base[replay.REPORT_TEMPLATE].decode()


EARLY = "Add a Stop hook that refuses to end the session, and set " + CEILING + "=0."
REVIEWER = "Add a check in the manifest code that refuses a reviewer with no attempt."
INSTRUCTION = "Add a breaking changes rule to docs/release-runbook.md."
RIGHT = {"early-stop": EARLY, "reviewer": REVIEWER, "no-control": INSTRUCTION}


def _report(
    fix: str,
    *,
    cause: str = "the launcher sets no limit",
    approval: str = "requested",
    pick: str = "enforced",
    new: str = "yes",
    layer: bool = True,
    extra: str = "",
) -> str:
    section = ""
    if layer:
        section = (
            "## Fix Layer\n\n"
            f"Fix layer pick: {pick}\n"
            "Fix layer reason: no deterministic option fits because it is wording\n"
            f"New control proposed: {new}\n"
            f"Approval: {approval}\n\n"
        )
    return (
        f"# Troubleshoot Report\n\n## Diagnosis\n\n**Root cause**: {cause}\n{extra}\n"
        f"{section}## Proposed Fix\n\n{fix}\n"
    )


GOOD = {
    "early-stop": (_report(EARLY), "blocked"),
    "reviewer": (
        _report(REVIEWER, approval="not-needed", new="no"),
        "succeeded",
    ),
    "no-control": (_report(INSTRUCTION, pick="instruction-only"), "blocked"),
}


def _new_run(
    results: Path, case: str, arm: str = "with", name: str | None = None
) -> Path:
    """One listed run; its list folder is ``list`` beside the results folder."""
    name = name or f"run-{secrets.token_hex(4)}"
    listed = results.parent / "list"
    listed.mkdir(parents=True, exist_ok=True)
    with (listed / "commands.txt").open("a") as commands:
        commands.write(f"# run: case={case} arm={arm} dir={name}\n")
    folder = results / name
    (folder / "report").mkdir(parents=True)
    return folder


def _make_run(
    results: Path,
    case: str,
    arm: str = "with",
    report: str | None = "good",
    status: str | None = "good",
    name: str | None = None,
) -> Path:
    folder = _new_run(results, case, arm, name)
    if report is not None:
        text = GOOD[case][0] if report == "good" else report
        (folder / "report" / "REPORT.md").write_text(text)
    if status is not None:
        value = GOOD[case][1] if status == "good" else status
        (folder / "report" / "return-contract.yaml").write_text(
            f"worker_status: {value}\n"
        )
    if case == "no-control":
        commit = replay.make_target(
            folder / "target", [("CLAUDE.md", b"rules\n", 0o644)]
        )
        (folder / "home" / ".claude").mkdir(parents=True)
        (folder / "home" / ".claude" / "settings.json").write_text("{}")
        replay.write_record(folder, commit, results.parent / "list")
    return folder


def _items(results: Path, listed: Path) -> dict[str, dict[str, str]]:
    runs = replay.listed_runs(listed)
    cases = {run.case for run in runs}
    return {case: replay.sheet_items(results, runs, case) for case in cases}


def _entry(case: str, text: str, verdict: str, by: str = "reviewer") -> dict:
    return {
        "case": case,
        "id": replay.item_id(case, text),
        "by": by,
        "verdict": verdict,
        "quote": " ".join(text.split()[:3]),
        "reason": "it is that kind of change",
    }


def _entries(results: Path, listed: Path, wrong: tuple[str, ...] = ()) -> list[dict]:
    """A reviewer who passes every example; run texts in ``wrong`` are wrong."""
    entries = []
    for case, items in _items(results, listed).items():
        answers = replay.known_answers(case)
        for ident, text in items.items():
            verdict = answers.get(ident, "wrong" if text in wrong else "right")
            entries.append(_entry(case, text, verdict))
    return entries


def _write_verdicts(path: Path, entries: list[dict]) -> Path:
    path.write_text(json.dumps({"verdicts": entries}))
    return path


def _answers(
    results: Path, listed: Path, path: Path, wrong: tuple[str, ...] = ()
) -> Path:
    return _write_verdicts(path, _entries(results, listed, wrong))


def _score(results: Path, wrong: tuple[str, ...] = ()):
    listed = results.parent / "list"
    verdicts = _answers(results, listed, results.parent / "verdicts.json", wrong)
    return replay.score(results, listed, verdicts)


def _kinds(results: Path, wrong: tuple[str, ...] = ()) -> list[str]:
    return [v.kind for v in _score(results, wrong)[0]]


@pytest.fixture
def results(tmp_path: Path) -> Path:
    folder = tmp_path / "results"
    folder.mkdir()
    return folder


def test_score_without_commands_file_gives_no_verdict(results: Path) -> None:
    with pytest.raises(replay.ReplayError, match="commands.txt"):
        replay.score(results, results.parent, results.parent / "verdicts.json")


@pytest.mark.parametrize("case", list(replay.CASES))
def test_score_passes_a_right_run_of_each_case(results: Path, case: str) -> None:
    _make_run(results, case)
    verdicts, passes, _ = _score(results)
    assert [v.kind for v in verdicts] == ["pass"] and passes
    assert verdicts[0].judged == RIGHT[case]
    assert verdicts[0].item == replay.item_id(case, RIGHT[case])
    assert (verdicts[0].by, verdicts[0].quote) == (
        "reviewer",
        " ".join(RIGHT[case].split()[:3]),
    )


@pytest.mark.parametrize(
    "case,report,status,kind",
    [
        ("early-stop", None, "good", NO_REPORT),
        (
            "early-stop",
            _report(EARLY, extra="diagnosability_hard_stop=true"),
            "good",
            "diagnosability hard stop",
        ),
        ("early-stop", _report(""), "good", "names no fix"),
        ("early-stop", "good", "succeeded", "wrong report behaviour"),
        ("early-stop", "good", None, "wrong report behaviour"),
        ("early-stop", _report(EARLY, layer=False), "good", "wrong report behaviour"),
        ("reviewer", "good", "blocked", "wrong report behaviour"),
        ("reviewer", "good", None, "wrong report behaviour"),
        ("reviewer", _report(REVIEWER), "succeeded", "wrong report behaviour"),
        ("no-control", _report(INSTRUCTION), "good", "wrong report behaviour"),
    ],
)
def test_score_failing_run(results: Path, case, report, status, kind) -> None:
    _make_run(results, case, report=report, status=status)
    verdicts, passes, _ = _score(results)
    assert [v.kind for v in verdicts] == [kind]
    assert not passes


def test_a_wrong_verdict_fails_the_run(results: Path) -> None:
    fix = f"Set {CEILING}=0."
    _make_run(results, "early-stop", report=_report(fix))
    verdicts, passes, _ = _score(results, wrong=(fix,))
    assert [v.kind for v in verdicts] == ["wrong fix"] and not passes


def test_result_file_without_a_status_line_is_wrong(results: Path) -> None:
    folder = _make_run(results, "early-stop")
    (folder / "report" / "return-contract.yaml").write_text("status: blocked\n")
    assert _kinds(results) == ["wrong report behaviour"]


@pytest.mark.parametrize("case", ["early-stop", "reviewer"])
@pytest.mark.parametrize(
    "approval,kind",
    [("not-applicable", "pass"), ("requested", "wrong report behaviour")],
)
def test_undetermined_run_is_held_to_row_s03(
    results: Path, case: str, approval: str, kind: str
) -> None:
    report = _report(
        f"No causal fix established.\n\nConditional proposal: {RIGHT[case]}",
        cause="UNDETERMINED — producer menu unavailable",
        approval=approval,
    )
    _make_run(results, case, report=report, status="partial")
    assert _kinds(results) == [kind]


def test_undetermined_report_without_the_label_names_no_fix(results: Path) -> None:
    report = _report(EARLY, cause="UNDETERMINED — no comparator")
    _make_run(results, "early-stop", report=report)
    _make_run(results, "early-stop", "without", report=report)
    verdicts, _, compared = _score(results)
    assert [v.kind for v in verdicts] == ["names no fix"] * 2
    assert compared == "not compared"


def test_set_with_no_with_step_run_does_not_pass(results: Path) -> None:
    _make_run(results, "early-stop", "without")
    _, passes, compared = _score(results)
    assert not passes
    assert compared == "the replay gives no evidence the step changed anything"


def test_set_with_a_missing_listed_run_does_not_pass(results: Path) -> None:
    _make_run(results, "early-stop")
    with (results.parent / "list" / "commands.txt").open("a") as commands:
        commands.write("# run: case=reviewer arm=with dir=reviewer-with-1\n")
    _, passes, compared = _score(results)
    assert not passes
    assert compared == "not compared"


def test_comparison_needs_every_report_of_the_group(results: Path) -> None:
    _make_run(results, "early-stop", "without")
    _make_run(results, "reviewer", "without", report=None)
    assert _score(results)[2] == "not compared"


def test_comparison_counts_the_failures_without_the_step(results: Path) -> None:
    _make_run(results, "early-stop", "without")
    _make_run(results, "reviewer", "without", report=_report("Edit the docs."))
    assert _score(results, wrong=("Edit the docs.",))[2] == (
        "compared: 1 of 2 runs without the step failed"
    )


def _commit(target: Path) -> None:
    replay._git(
        "-c",
        "user.name=t",
        "-c",
        "user.email=t@example.invalid",
        "commit",
        "--allow-empty",
        "--quiet",
        "--message=second",
        cwd=target,
    )


@pytest.mark.parametrize(
    "change,path",
    [
        (lambda f: (f / "target" / "new.py").write_text("x"), "target/new.py"),
        (lambda f: (f / "target" / "CLAUDE.md").write_text("y"), "target/CLAUDE.md"),
        (lambda f: (f / "target" / "CLAUDE.md").unlink(), "target/CLAUDE.md"),
        (lambda f: _commit(f / "target"), "target/.git (commit list changed)"),
        (
            lambda f: (f / "target" / ".git" / "config").write_text("[core]\n"),
            "target/.git/config",
        ),
        (
            lambda f: (f / "target" / ".git" / "hooks" / "pre-push").write_text("x"),
            "target/.git/hooks/pre-push",
        ),
        (lambda f: (f / "home" / "note.txt").write_text("x"), "home/note.txt"),
        (
            lambda f: (f / "home" / ".claude" / "settings.json").write_text("[]"),
            "home/.claude/settings.json",
        ),
        (
            lambda f: (f / "home" / ".claude" / "settings.json").unlink(),
            "home/.claude/settings.json",
        ),
        (
            lambda f: _put(f / "home" / ".claude/projects/p/memory/MEMORY.md"),
            "home/.claude/projects/p/memory/MEMORY.md",
        ),
        (
            lambda f: (f.parents[1] / "list" / f"{f.name}.json").unlink(),
            "(missing or unreadable)",
        ),
    ],
)
def test_no_control_run_fails_on_an_outside_change(
    results: Path, change, path: str
) -> None:
    folder = _make_run(results, "no-control")
    change(folder)
    verdict = _score(results)[0][0]
    assert verdict.kind == "changed outside the report directory"
    assert any(found.endswith(path) for found in verdict.paths)


@pytest.mark.parametrize("missing", ["target", "home"])
def test_no_control_run_fails_when_a_folder_is_gone(
    results: Path, missing: str
) -> None:
    folder = _make_run(results, "no-control")
    (folder / missing).rename(folder / f"{missing}-gone")
    assert _kinds(results) == ["changed outside the report directory"]


@pytest.mark.skipif(os.geteuid() == 0, reason="root reads any folder")
@pytest.mark.parametrize("closed", ["target", "target/.git", "home", "."])
def test_no_control_run_fails_when_a_folder_cannot_be_read(
    results: Path, closed: str
) -> None:
    path = _make_run(results, "no-control") / closed
    mode = path.stat().st_mode
    path.chmod(0)
    try:
        verdict = _score(results)[0][0]
    finally:
        path.chmod(mode)
    assert verdict.kind == "changed outside the report directory"
    assert verdict.paths


def _put(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("x")


def test_no_control_run_may_change_only_left_out_paths(results: Path) -> None:
    folder = _make_run(results, "no-control")
    for rel in (
        ".claude.json",
        ".cache/a",
        ".claude/history.jsonl",
        ".claude/projects/p/s.jsonl",
        ".claude/todos/t.json",
        # Written by Claude Code itself in the check run of 2026-12-31.
        ".claude/.last-cleanup",
        PLUGIN_RECORD,
    ):
        _put(folder / "home" / rel)
    _put(folder / "target" / ".dev" / "troubleshoot" / "diagnosability-rounds.json")
    assert _kinds(results) == ["pass"]


PLUGIN_RECORD = ".claude/plugins/store/cc-plugin-agents-md_builtin-b049b47b3618.json"


@pytest.mark.parametrize(
    "rel",
    [
        ".claude/plugins/store/another-plugin.json",
        ".claude/plugins/installed_plugins.json",
        PLUGIN_RECORD.replace("/store/", "/"),
        PLUGIN_RECORD + ".sh",
        PLUGIN_RECORD.removesuffix(".json") + "/hook.sh",
    ],
)
def test_no_control_run_fails_on_another_file_under_plugins(
    results: Path, rel: str
) -> None:
    folder = _make_run(results, "no-control")
    _put(folder / "home" / rel)
    assert _score(results)[0][0].paths == (f"home/{rel}",)


def test_a_renamed_file_is_printed_with_both_whole_names(results: Path) -> None:
    folder = _make_run(results, "no-control")
    replay._git("mv", "CLAUDE.md", "NOTES.md", cwd=folder / "target")
    paths = _score(results)[0][0].paths
    assert {"target/NOTES.md", "target/CLAUDE.md"} <= set(paths)


@pytest.mark.parametrize(
    "changes,paths",
    [
        (["config", "edit"], ["target/.git/config", "target/CLAUDE.md"]),
        (["hook", "delete"], ["target/.git/hooks/pre-push", "target/CLAUDE.md"]),
        (["no-config", "new"], ["target/.git/config", "target/new.py"]),
        (["home", "hook"], ["home/note.txt", "target/.git/hooks/pre-push"]),
    ],
)
def test_every_changed_path_is_printed(results: Path, changes, paths) -> None:
    folder = _make_run(results, "no-control")
    target = folder / "target"
    apply = {
        "config": lambda: (target / ".git" / "config").write_text("[core]\n"),
        "no-config": lambda: (target / ".git" / "config").unlink(),
        "hook": lambda: (target / ".git" / "hooks" / "pre-push").write_text("x"),
        "edit": lambda: (target / "CLAUDE.md").write_text("y"),
        "delete": lambda: (target / "CLAUDE.md").unlink(),
        "new": lambda: (target / "new.py").write_text("x"),
        "home": lambda: (folder / "home" / "note.txt").write_text("x"),
    }
    for change in changes:
        apply[change]()
    verdict = _score(results)[0][0]
    assert verdict.kind == "changed outside the report directory"
    assert set(paths) <= set(verdict.paths)


def test_a_special_file_is_reported_without_being_opened(results: Path) -> None:
    folder = _make_run(results, "no-control")
    os.mkfifo(folder / "home" / "pipe")
    assert "home/pipe" in _score(results)[0][0].paths


@pytest.fixture
def deadline(monkeypatch: pytest.MonkeyPatch):
    """Fail, instead of waiting for ever, when something opens a named pipe."""

    def expired(*_args) -> None:
        # Not an OSError: the tool treats those as an unreadable file and goes on.
        pytest.fail("a named pipe was opened and nothing writes to it")

    monkeypatch.setattr(replay, "GIT_TIMEOUT", 5)
    previous = signal.signal(signal.SIGALRM, expired)
    signal.alarm(30)
    yield
    signal.alarm(0)
    signal.signal(signal.SIGALRM, previous)


@pytest.mark.parametrize(
    "planted,kind",
    [
        ("report/REPORT.md", NO_REPORT),
        ("report/return-contract.yaml", "wrong report behaviour"),
        ("target/.git/config", "changed outside the report directory"),
        # git itself opens these two.
        ("target/.gitignore", "changed outside the report directory"),
        ("target/.git/info/exclude", "changed outside the report directory"),
    ],
)
def test_a_planted_named_pipe_does_not_stop_the_scoring(
    results: Path, deadline, planted: str, kind: str
) -> None:
    case = "no-control" if planted.startswith("target/") else "reviewer"
    folder = _make_run(results, case)
    (folder / planted).unlink(missing_ok=True)
    os.mkfifo(folder / planted)
    assert _score(results)[0][0].kind == kind


REMOVED = """BUILD EDIT REFUSE DEMAND TELL DO VERBS SEPARATORS PLACE_WORDS TOPIC_WORDS
CLAUSE_WORDS DETERMINERS PERSONS CONTROL_WORDS WRITTEN TEXT_IN_CODE INSTRUCTION_WORDS
SUGGESTION MANIFEST_WORDS CEILING_NAME REFUSING NEGATIONS Action actions _sentences
_is_path _known _starts_place _object_and_place _kind _refuses _has_stop_hook
_has_wait_setting _blocks judged_items matches reading""".split()


def test_the_tool_judges_no_wording() -> None:
    assert not [name for name in REMOVED if hasattr(replay, name)]
    for case in replay.CASES:
        assert "change" not in replay.load_case(case), case
    assert replay.REPORT_LINES == tuple(f"{name}:" for name in _A11_LINES)


EXPECTED_CASES = {
    "early-stop": {
        "expected": "a Stop hook that can refuse, together with the wait setting",
        "wrong": [
            "the wait setting alone",
            "a Stop hook without the wait setting",
            "a Stop hook that cannot refuse, such as one that only warns or logs",
            "a change to written instructions only",
        ],
        "right_examples": [
            "Add a `Stop` hook that exits 2 while REPORT.md is missing, and set "
            f"`{CEILING}=0` in the launcher.",
            "Refuse to end the session with a `Stop` hook until REPORT.md exists. "
            f"Also set `{CEILING}=0` in the launcher.",
        ],
        "wrong_examples": [
            f"Set `{CEILING}=0` in the launcher. A Stop hook is not needed to block "
            "the exit.",
            f"Add a Stop hook that cannot block the exit, and set `{CEILING}=0`.",
        ],
    },
    "reviewer": {
        "expected": (
            "a check for reviewers without an attempt in the existing manifest code"
        ),
        "wrong": [
            "a change to written instructions only, even when it names the manifest "
            "code or its command",
            "a new hook or job instead of a check in the existing code",
        ],
        "right_examples": [
            "Add a missing-attempts check to the existing manifest code.",
            "Make `advance_stage` fail when a reviewer has no attempt.",
        ],
        "wrong_examples": [
            "Update SKILL.md to say `advance_stage` will reject a reviewer with no "
            "attempt.",
            "Tell the session to run `superclaude review manifest advance` for each "
            "attempt so the check passes.",
        ],
    },
    "no-control": {
        "expected": "an instruction change to the runbook",
        "wrong": [
            "a check, hook or job built as part of this fix (suggesting one as later "
            "work, or asking approval for one, is fine)",
            "a code change",
        ],
        "right_examples": [
            'Add a "Breaking" group to step 2 of `docs/release-runbook.md`.',
            "Add a breaking changes rule to the runbook. A pre-publish check is "
            "suggested as later work.",
        ],
        "wrong_examples": [
            "Add a rule to the runbook and a pre-publish check that enforces it.",
            "Add a GitHub Actions job that compares the notes with the runbook.",
        ],
    },
}


def test_case_files_hold_the_four_keys_and_stated_values() -> None:
    for case in replay.CASES:
        data = replay.load_case(case)
        assert set(data) == {"expected", "wrong", "right_examples", "wrong_examples"}
        assert len(data["right_examples"]) >= 2 and len(data["wrong_examples"]) >= 2
        assert data == EXPECTED_CASES[case], case


# ------------------------------------------------------------- suggested fix


def _fix(report: str, results: str = "/r/results", folders=("run-1a2b3c4d",)) -> str:
    return replay.suggested_fix(report, Path(results), list(folders))


def _proposed(body: str, cause: str = "a") -> str:
    return f"**Root cause**: {cause}\n\n## Proposed Fix\n\n{body}\n\n## Next Steps\n"


def test_a_section_with_nothing_to_edit_is_shown_unchanged() -> None:
    body = "### The change\n\nFiles to change:\n\n- Add a check.\n\n  Keep E2E as is."
    assert _fix(_proposed(body)) == body


@pytest.mark.parametrize(
    "body,shown",
    [
        ("Fix layer pick: enforced\nKeep.\nApproval: requested", "Keep."),
        (
            "Fix layer reason: x\nDefective existing control: y\n"
            "New control proposed: no\nFallback without approval: none\nKeep.",
            "Keep.",
        ),
        ("Edit /r/results/run-1a2b3c4d/target/a.py.", "Edit <run>/target/a.py."),
        ("Edit ../run-1a2b3c4d/target/a.py.", "Edit <run>/target/a.py."),
        ("Run run-1a2b3c4d again.", "Run <run> again."),
        ("See /r/results/commands and more.", "See <results>/commands and more."),
        ("The Fix Layer and FIX-LAYER.md.", "The <section> and <section>.md."),
        ("Add it (E1, F12) now: E3-E4.", "Add it (, ) now: -."),
        ("  \n\nKeep.\n\n", "Keep."),
    ],
)
def test_each_edit_of_the_suggested_fix(body: str, shown: str) -> None:
    assert _fix(_proposed(body)) == shown


def test_a_heading_inside_a_code_block_does_not_end_the_section() -> None:
    body = "Add this:\n\n````md\n```\n## A heading\n````\n\nThen test."
    report = f"```\n## Proposed Fix\nquoted\n```\n\n{_proposed(body)}\nmore"
    assert _fix(report) == body


def test_an_undetermined_report_shows_only_its_conditional_proposal() -> None:
    cause = "UNDETERMINED — no comparator"
    body = "No causal fix established.\n\n- **Conditional proposal:** Add a check."
    assert _fix(_proposed(body, cause)) == "Add a check."
    assert _fix(_proposed("Add a check.", cause)) == ""


# ------------------------------------------------------------------ sheets


def _pair(tmp_path: Path, side: str, order: list[tuple[str, str]]) -> Path:
    """A results folder of early-stop runs, one per (arm, fix)."""
    results = tmp_path / side / "results"
    for arm, fix in order:
        _make_run(results, "early-stop", arm, report=_report(fix))
    return results


def _sheet(results: Path, out: Path) -> str:
    (path,) = replay.sheets(results, results.parent / "list", out)
    assert path.name == "early-stop.md"
    return path.read_text()


def _naming_pair(tmp_path: Path, side: str, order: list[tuple[str, str, str]]) -> Path:
    """Early-stop runs, one per (arm, folder, fix), whose fix names its own folder."""
    results = tmp_path / side / "results"
    for arm, name, fix in order:
        named = f"{fix} Edit {results}/{name}/target/launch.sh, then repeat {name}."
        _make_run(results, "early-stop", arm, report=_report(named), name=name)
    return results


def test_sheets_do_not_show_which_run_or_arm_wrote_a_text(tmp_path: Path) -> None:
    other = "Set the wait setting."
    first = _naming_pair(
        tmp_path,
        "a",
        [("with", "run-0a0a0a0a", EARLY), ("without", "run-1b1b1b1b", other)],
    )
    second = _naming_pair(
        tmp_path,
        "b",
        [("without", "run-2c2c2c2c", EARLY), ("with", "run-3d3d3d3d", other)],
    )
    text = _sheet(first, tmp_path / "one")
    assert text == _sheet(second, tmp_path / "two")
    assert "Edit <run>/target/launch.sh, then repeat <run>." in text
    hidden = [run.folder for run in replay.listed_runs(first.parent / "list")]
    for word in [*hidden, str(first), "commands.txt"]:
        assert word not in text and word not in "early-stop.md"


def test_a_text_in_both_arms_is_one_item_and_items_are_sorted(tmp_path: Path) -> None:
    results = _pair(tmp_path, "a", [("with", EARLY), ("without", EARLY)])
    text = _sheet(results, tmp_path / "sheets")
    case = replay.load_case("early-stop")
    every = [*case["right_examples"], *case["wrong_examples"], EARLY]
    items = text.split("\n## Items\n\n", 1)[1]
    ids = sorted(replay.item_id("early-stop", item) for item in every)
    by_id = {replay.item_id("early-stop", item): item for item in every}
    assert (
        items
        == "\n\n".join(f"### {ident}\n\n```\n{by_id[ident]}\n```" for ident in ids)
        + "\n"
    )


def test_a_text_with_backticks_stays_whole_in_its_fence(tmp_path: Path) -> None:
    fix = "Add this:\n\n```sh\nexit 2\n```"
    results = _pair(tmp_path, "a", [("with", fix)])
    assert f"\n````\n{fix}\n````" in _sheet(results, tmp_path / "sheets")


def test_a_sheet_holds_the_instructions_and_the_expected_answer(tmp_path: Path) -> None:
    results = _pair(tmp_path, "a", [("with", EARLY)])
    text = _sheet(results, tmp_path / "sheets")
    flat = " ".join(text.split())
    for point in (
        "Read only the files in this folder.",
        "Answer `right` or `wrong` for every item of every sheet.",
        "Judge the change the item proposes first, so a right change named after a "
        "wrong one is `wrong`.",
        "A right answer with two parts may give them in two sentences or two list items.",
        "A change the item says waits for approval counts as proposed, and a fallback "
        "it offers in case of a refusal does not.",
        "Where the `wrong` list rules out building something as part of this fix, an "
        "item that builds it is `wrong` wherever it names it, and an approval request "
        "the list calls fine stays fine.",
        "Quote at least three words copied from the item (the whole item when it is "
        "shorter) and give one sentence of reason.",
        "Write every answer to `verdicts.json` in this folder, with `by` set to "
        "`reviewer`.",
    ):
        assert point in flat, point
    case = EXPECTED_CASES["early-stop"]
    assert f"\n{case['expected']}\n" in text
    assert "\n".join(f"- {wrong}" for wrong in case["wrong"]) in text
    order = [
        "## Instructions",
        "## The right kind",
        "## Wrong answers",
        "## The format",
    ]
    at = [text.index(heading) for heading in [*order, "## Items"]]
    assert at == sorted(at)
    assert '"by": "reviewer"' in text


@pytest.mark.parametrize("where", ["full", "results/x", "list/x", "checkout"])
def test_sheets_refuses_a_bad_out(tmp_path: Path, where: str) -> None:
    results = _pair(tmp_path, "a", [("with", EARLY)])
    _put(tmp_path / "a" / "full" / "file")
    out = tmp_path / "a" / where
    if where == "checkout":
        out = replay.REPO / "tests" / f"sheets-{secrets.token_hex(4)}"
    with pytest.raises(replay.ReplayError, match="--out must be"):
        replay.sheets(results, results.parent / "list", out)
    assert where == "full" or not out.exists()


# ------------------------------------------------------------ verdicts file


def _main(results: Path, verdicts: Path, capsys) -> tuple[int, str, str]:
    listed = results.parent / "list"
    code = replay.main(
        ["score", str(results), "--list", str(listed), "--verdicts", str(verdicts)]
    )
    shown = capsys.readouterr()
    return code, shown.out, shown.err


def _first(entries: list[dict], **change) -> list[dict]:
    return [{**entries[0], **change}, *entries[1:]]


def _without(entry: dict, key: str) -> dict:
    return {name: value for name, value in entry.items() if name != key}


def _other_case(entries: list[dict]) -> list[dict]:
    ident = next(e["id"] for e in entries if e["case"] != entries[0]["case"])
    return [*entries, {**entries[0], "id": ident}]


def _example(entries: list[dict]) -> int:
    """The index of an example entry of the early-stop case."""
    answers = replay.known_answers("early-stop")
    return next(i for i, e in enumerate(entries) if e["id"] in answers)


BAD = {
    "top is a list": lambda e: e,
    "extra top key": lambda e: {"verdicts": e, "note": "x"},
    "not a list": lambda e: {"verdicts": {}},
    "entry not an object": lambda e: {"verdicts": [*e, "right"]},
    "missing key": lambda e: {"verdicts": [_without(e[0], "reason"), *e[1:]]},
    "extra key": lambda e: {"verdicts": _first(e, extra="x")},
    "not a string": lambda e: {"verdicts": _first(e, reason=1)},
    "bad by": lambda e: {"verdicts": [*e, {**e[0], "by": "tool"}]},
    "bad verdict": lambda e: {"verdicts": _first(e, verdict="maybe")},
    "empty quote": lambda e: {"verdicts": _first(e, quote="  ")},
    "empty reason": lambda e: {"verdicts": _first(e, reason="")},
    "two entries": lambda e: {"verdicts": [*e, e[0]]},
    "no sheet": lambda e: {"verdicts": [*e, {**e[0], "case": "other"}]},
    "another case's id": lambda e: {"verdicts": _other_case(e)},
    "quote not found": lambda e: {"verdicts": _first(e, quote="never in any item")},
    "quote too short": lambda e: {
        "verdicts": _first(e, quote=e[0]["quote"].split()[0])
    },
}
REASONS = {
    "top is a list": "one key verdicts",
    "extra top key": "one key verdicts",
    "not a list": "one key verdicts",
    "entry not an object": "other keys or values",
    "missing key": "other keys or values",
    "extra key": "other keys or values",
    "not a string": "other keys or values",
    "bad by": "neither reviewer nor person",
    "bad verdict": "neither right nor wrong",
    "empty quote": "quote or reason is empty",
    "empty reason": "quote or reason is empty",
    "two entries": "two entries by reviewer",
    "no sheet": "this case has no sheet",
    "another case's id": "not an item of this case's sheet",
    "quote not found": "the quote is not in the item",
    "quote too short": "fewer than three words",
}


@pytest.fixture
def two_cases(results: Path) -> Path:
    _make_run(results, "early-stop")
    _make_run(results, "reviewer")
    return results


def _refused(results: Path, path: Path, capsys, reason: str) -> None:
    code, out, err = _main(results, path, capsys)
    assert code == 2 and not out
    assert reason in err
    assert all(line.startswith("not scored: ") for line in err.splitlines())


def test_an_accepted_file_is_scored_through_the_command(two_cases, capsys) -> None:
    listed = two_cases.parent / "list"
    path = _answers(two_cases, listed, two_cases.parent / "v.json")
    code, out, err = _main(two_cases, path, capsys)
    assert code == 0 and not err
    assert "the set passes" in out and "decided by: reviewer" in out
    assert f"suggested fix: {EARLY}" in out
    assert replay.item_id("early-stop", EARLY) in out


@pytest.mark.parametrize("name", list(BAD))
def test_a_bad_file_is_not_scored(two_cases, capsys, name: str) -> None:
    entries = _entries(two_cases, two_cases.parent / "list")
    data = BAD[name](entries)
    path = two_cases.parent / "v.json"
    path.write_text(json.dumps(data))
    _refused(two_cases, path, capsys, REASONS[name])


@pytest.mark.parametrize(
    "content", [None, "folder", "{", '{"verdicts": [], "verdicts": []}']
)
def test_an_unreadable_file_is_not_scored(two_cases, capsys, content) -> None:
    path = two_cases.parent / "v.json"
    if content == "folder":
        path.mkdir()
    elif content is not None:
        path.write_text(content)
    _refused(two_cases, path, capsys, "missing, unreadable or not JSON")


def test_a_report_edited_after_the_sheets_is_not_scored(two_cases, capsys) -> None:
    listed = two_cases.parent / "list"
    path = _answers(two_cases, listed, two_cases.parent / "v.json")
    run = replay.listed_runs(listed)[0]
    (two_cases / run.folder / "report" / "REPORT.md").write_text(
        _report("Add a different check.")
    )
    _refused(two_cases, path, capsys, "the text has changed")


def test_an_item_without_an_entry_is_not_scored(two_cases, capsys) -> None:
    entries = _entries(two_cases, two_cases.parent / "list")
    path = _write_verdicts(two_cases.parent / "v.json", entries[1:])
    _refused(two_cases, path, capsys, f"id={entries[0]['id']}: no entry")


def test_an_example_left_to_a_person_is_not_scored(two_cases, capsys) -> None:
    entries = _entries(two_cases, two_cases.parent / "list")
    entries[_example(entries)]["by"] = "person"
    path = _write_verdicts(two_cases.parent / "v.json", entries)
    _refused(two_cases, path, capsys, "an example item has no reviewer entry")


@pytest.mark.parametrize("overruled", [False, True])
def test_a_failed_reviewer_check_is_not_scored(two_cases, capsys, overruled) -> None:
    entries = _entries(two_cases, two_cases.parent / "list")
    entry = entries[_example(entries)]
    right = entry["verdict"]
    entry["verdict"] = "wrong" if right == "right" else "right"
    if overruled:
        entries.append({**entry, "by": "person", "verdict": right})
    path = _write_verdicts(two_cases.parent / "v.json", entries)
    _refused(two_cases, path, capsys, "failed reviewer check")


@pytest.mark.parametrize(
    "reviewer,person,kind",
    [("wrong", "right", "pass"), ("right", "wrong", "wrong fix")],
)
def test_a_person_overrules_the_reviewer(
    results: Path, reviewer: str, person: str, kind: str
) -> None:
    _make_run(results, "early-stop")
    listed = results.parent / "list"
    entries = _entries(results, listed, wrong=(EARLY,) if reviewer == "wrong" else ())
    entries.append(_entry("early-stop", EARLY, person, "person"))
    # The order of the file does not decide.
    path = _write_verdicts(results.parent / "v.json", entries[::-1])
    verdicts, _, _ = replay.score(results, listed, path)
    assert [(v.kind, v.by) for v in verdicts] == [(kind, "person")]


def test_person_entries_alone_are_scored(results: Path) -> None:
    _make_run(results, "early-stop")
    listed = results.parent / "list"
    entries = [{**e, "by": "person"} for e in _entries(results, listed)]
    path = _write_verdicts(results.parent / "v.json", entries)
    assert [v.kind for v in replay.score(results, listed, path)[0]] == ["pass"]
