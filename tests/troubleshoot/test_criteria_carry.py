"""The criteria carry block of troubleshoot's remediation handoff (issue 973).

The block is a shell snippet a model runs, so these tests take it from the shipped
Markdown without removing indentation, fill the two placeholders and run it with the
real criteria helper. A model-written plan citing the IDs needs a live run and is not
covered here.
"""

from __future__ import annotations

import importlib.util
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

_SKILLS = Path(__file__).resolve().parents[2] / "src/superclaude/skills"
_HANDOFF_PATH = _SKILLS / "sc-troubleshoot-protocol/refs/remediation-handoff.md"
_HELPER_SRC = _SKILLS / "sc-issue-protocol/scripts/issue_criteria.py"
_HELPER_REL = "skills/sc-issue-protocol/scripts/issue_criteria.py"
HANDOFF = _HANDOFF_PATH.read_text(encoding="utf-8")

_BASH_BLOCK = re.compile(r"^```bash\n(.*?)^```$", re.DOTALL | re.MULTILINE)
UNCHECKED = "criteria handoff unchecked:"
SOURCE = (
    "# Remediation: crash on empty input\n\n"
    "## Summary\nThe parser crashes.\n\n"
    "## Pipeline Hardening\n"
    "pipeline_hardening_verdict: blocked\n"
    "waiver_status: latched\n"
)


def _load_helper():
    spec = importlib.util.spec_from_file_location("issue_criteria_973", _HELPER_SRC)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


HELPER = _load_helper()


def carry_blocks(text: str) -> list[re.Match[str]]:
    return [m for m in _BASH_BLOCK.finditer(text) if "issue_criteria.py" in m.group(1)]


def placement_problems(text: str) -> list[str]:
    """What is wrong with the place and layout of the carry block in the handoff."""
    blocks = carry_blocks(text)
    if len(blocks) != 1:
        return [f"expected one carry block at column 0, found {len(blocks)}"]
    block = blocks[0]
    problems = []
    flatten = text.find("**Flatten rule.**")
    invoke = text.find("2. Invoke `Skill sc:workflow-protocol`")
    if not 0 <= flatten < block.start() < block.end() < invoke:
        problems.append("the block is not between the flatten rule and step 2")
    for word in ("CONTEXT_PATH", "SOURCE_PATH"):
        if f"\n{word}\n" not in block.group(1):
            problems.append(f"the closing word {word} is not at column 0")
    return problems


def block(number: int = 9, items: tuple[str, ...] = ("first", "second")) -> str:
    return HELPER.render_block(number, "a" * 64, list(items))


def summary(criteria: str = "", size: str = "- Complexity: medium", after: str = ""):
    return (
        "# Summary: #9 crash on empty input\n\n"
        "- Type: bug\n"
        f"{size}\n\n"
        "## In plain words\n\n"
        f"{after}\n\n"
        f"{criteria}"
    )


def block_count(text: str) -> int:
    return len(HELPER.find_blocks(text.splitlines(keepends=True)))


class Run:
    """One project folder, one home folder and a `uv` stand-in on PATH."""

    def __init__(self, root: Path, installed: bool = True, project: bool = False):
        self.home = root / "home"
        self.cwd = root / "checkout"
        self.bin = root / "bin"
        for folder in (self.home, self.cwd, self.bin):
            folder.mkdir(parents=True)
        if installed:
            self.put_helper(self.home)
        if project:
            self.put_helper(self.cwd)
        uv = self.bin / "uv"
        # `uv run --no-project python <args>` becomes this interpreter on <args>.
        uv.write_text(f'#!/bin/sh\nshift 3\nexec "{sys.executable}" "$@"\n')
        uv.chmod(0o755)

    def put_helper(self, base: Path, body: str | None = None) -> None:
        target = base / ".claude" / _HELPER_REL
        target.parent.mkdir(parents=True, exist_ok=True)
        if body is None:
            shutil.copy(_HELPER_SRC, target)
        else:
            target.write_text(body)

    def carry(self, context: Path | str, out_dir: Path) -> subprocess.CompletedProcess:
        script = carry_blocks(HANDOFF)[0].group(1)
        script = script.replace("<context_path>", str(context))
        script = script.replace("<output-dir>", str(out_dir))
        return subprocess.run(
            ["bash", "-c", script],
            cwd=self.cwd,
            env={"HOME": str(self.home), "PATH": f"{self.bin}:{os.defpath}"},
            capture_output=True,
            text=True,
            timeout=60,
        )


def prepare(tmp_path: Path, context_text: str, source_text: str = SOURCE):
    context = tmp_path / "issue-summary.md"
    context.write_text(context_text)
    out_dir = tmp_path / "out"
    out_dir.mkdir()
    source = out_dir / "remediation-source.md"
    source.write_text(source_text)
    return context, out_dir, source


def assert_one_block(result, source: Path, items: int, before: str = SOURCE) -> str:
    text = source.read_text()
    assert result.returncode == 0, result.stderr
    assert UNCHECKED not in result.stdout, result.stdout
    assert text.startswith(before)
    assert block_count(text) == 1
    _, fields = HELPER._single_block(source)
    assert fields["items"] == items
    return text


def test_block_sits_once_in_phase_a_step_1() -> None:
    assert placement_problems(HANDOFF) == []


@pytest.mark.parametrize("change", ["removed", "moved", "indented", "duplicated"])
def test_placement_check_fails_on_a_changed_block(change: str) -> None:
    found = carry_blocks(HANDOFF)[0].group(0)
    if change == "removed":
        mutant = HANDOFF.replace(found, "")
    elif change == "moved":
        mutant = HANDOFF.replace(found, "") + "\n" + found + "\n"
    elif change == "indented":
        indented = "\n".join("   " + line for line in found.splitlines())
        mutant = HANDOFF.replace(found, indented)
    else:
        mutant = HANDOFF.replace(found, f"{found}\n\n{found}")
    assert mutant != HANDOFF
    assert placement_problems(mutant) != []


@pytest.mark.parametrize(
    "size",
    [
        "- Complexity: medium",
        "- Complexity: complex",
        "- Complexity: medium (rubric: `refs/claim.md`)",
        "- Complexity: complex (rubric: `refs/claim.md`)",
        "- Complexity: Medium",
        "- Complexity: medium\n- Complexity: medium",
    ],
)
def test_medium_and_complex_bugs_get_one_block(tmp_path: Path, size: str) -> None:
    context, out_dir, source = prepare(tmp_path, summary(block(), size=size))
    result = Run(tmp_path / "run").carry(context, out_dir)
    assert_one_block(result, source, items=2)


def test_ten_items_are_not_read_as_zero(tmp_path: Path) -> None:
    items = tuple(f"item {i}" for i in range(10))
    context, out_dir, source = prepare(tmp_path, summary(block(items=items)))
    result = Run(tmp_path / "run").carry(context, out_dir)
    assert_one_block(result, source, items=10)


def test_rerun_leaves_identical_bytes(tmp_path: Path) -> None:
    context, out_dir, source = prepare(tmp_path, summary(block()))
    run = Run(tmp_path / "run")
    first = assert_one_block(run.carry(context, out_dir), source, items=2)
    assert assert_one_block(run.carry(context, out_dir), source, items=2) == first


def test_old_blocks_are_replaced_by_the_current_one(tmp_path: Path) -> None:
    old = block(items=("stale",))
    before = f"{SOURCE}\nkept one\n\n{old}\nkept two\n\n{old}\nkept three\n"
    context, out_dir, source = prepare(tmp_path, summary(block()), before)
    result = Run(tmp_path / "run").carry(context, out_dir)
    assert result.returncode == 0, result.stderr
    text = source.read_text()
    assert block_count(text) == 1
    assert "stale" not in text and "REQ-9001: first" in text
    for kept in ("kept one", "kept two", "kept three"):
        assert kept in text


def test_review_rebuild_keeps_feedback_and_gets_one_block(tmp_path: Path) -> None:
    context, out_dir, source = prepare(tmp_path, summary(block()))
    run = Run(tmp_path / "run")
    assert_one_block(run.carry(context, out_dir), source, items=2)
    rebuilt = f"{SOURCE}\n## Review Feedback\nSplit the second task.\n"
    source.write_text(rebuilt)
    assert_one_block(run.carry(context, out_dir), source, items=2, before=rebuilt)


def _tampered() -> str:
    return block().replace("first", "changed")


SILENT = {
    "no-block": summary(),
    "simple": summary(block(), size="- Complexity: simple"),
    "simple-damaged-block": summary(_tampered(), size="- Complexity: simple"),
    "zero-items": summary(block(items=())),
    "zero-items-no-size": summary(block(items=()), size=""),
    "zero-items-two-sizes": summary(
        block(items=()), size="- Complexity: medium\n- Complexity: simple"
    ),
    "block-only-inside-a-fence": summary(f"```text\n{block()}```\n"),
}


@pytest.mark.parametrize("name", sorted(SILENT))
def test_source_is_unchanged_and_silent(tmp_path: Path, name: str) -> None:
    context, out_dir, source = prepare(tmp_path, SILENT[name])
    before = source.read_bytes()
    result = Run(tmp_path / "run").carry(context, out_dir)
    assert (result.returncode, result.stdout) == (0, ""), result.stderr
    assert source.read_bytes() == before


def test_no_context_is_silent(tmp_path: Path) -> None:
    _, out_dir, source = prepare(tmp_path, summary(block()))
    result = Run(tmp_path / "run").carry("none", out_dir)
    assert (result.returncode, result.stdout, result.stderr) == (0, "", "")
    assert source.read_bytes() == SOURCE.encode()


def test_simple_bug_without_a_helper_is_silent(tmp_path: Path) -> None:
    context, out_dir, source = prepare(
        tmp_path, summary(block(), size="- Complexity: simple")
    )
    result = Run(tmp_path / "run", installed=False).carry(context, out_dir)
    assert (result.returncode, result.stdout) == (0, "")
    assert source.read_bytes() == SOURCE.encode()


def assert_warned(result, source: Path, before: bytes) -> None:
    assert result.returncode == 0, result.stderr
    assert UNCHECKED in result.stdout, result.stdout
    assert source.read_bytes() == before


WARN = {
    "no-size": summary(block(), size=""),
    "size-only-below-a-heading": summary(
        block(), size="", after="- Complexity: medium"
    ),
    "medium-then-simple": summary(
        block(), size="- Complexity: medium\n- Complexity: simple"
    ),
    "simple-then-medium": summary(
        block(), size="- Complexity: simple\n- Complexity: medium"
    ),
    "damaged-block": summary(_tampered()),
}


@pytest.mark.parametrize("name", sorted(WARN))
def test_source_is_unchanged_with_a_warning(tmp_path: Path, name: str) -> None:
    context, out_dir, source = prepare(tmp_path, WARN[name])
    result = Run(tmp_path / "run").carry(context, out_dir)
    assert_warned(result, source, SOURCE.encode())


def test_missing_context_file_warns(tmp_path: Path) -> None:
    context, out_dir, source = prepare(tmp_path, summary(block()))
    context.unlink()
    result = Run(tmp_path / "run").carry(context, out_dir)
    assert_warned(result, source, SOURCE.encode())


def test_missing_helper_warns(tmp_path: Path) -> None:
    context, out_dir, source = prepare(tmp_path, summary(block()))
    result = Run(tmp_path / "run", installed=False).carry(context, out_dir)
    assert_warned(result, source, SOURCE.encode())


def test_open_code_fence_in_the_source_warns(tmp_path: Path) -> None:
    unclosed = f"{SOURCE}\n```text\nnever closed\n"
    context, out_dir, source = prepare(tmp_path, summary(block()), unclosed)
    result = Run(tmp_path / "run").carry(context, out_dir)
    assert_warned(result, source, unclosed.encode())


def test_installed_helper_wins_over_the_project_copy(tmp_path: Path) -> None:
    context, out_dir, source = prepare(tmp_path, summary(block()))
    run = Run(tmp_path / "run")
    run.put_helper(run.cwd, "raise SystemExit('project copy used')\n")
    assert_one_block(run.carry(context, out_dir), source, items=2)


def test_project_copy_is_used_when_it_is_the_only_one(tmp_path: Path) -> None:
    context, out_dir, source = prepare(tmp_path, summary(block()))
    run = Run(tmp_path / "run", installed=False, project=True)
    assert_one_block(run.carry(context, out_dir), source, items=2)


def test_failing_installed_helper_warns_and_does_not_switch(tmp_path: Path) -> None:
    context, out_dir, source = prepare(tmp_path, summary(block()))
    run = Run(tmp_path / "run", project=True)
    run.put_helper(run.home, "raise SystemExit('installed copy is broken')\n")
    result = run.carry(context, out_dir)
    assert_warned(result, source, SOURCE.encode())
    assert "installed copy is broken" in result.stdout


HOSTILE = "a b'c\"d$(touch pwned1)`touch pwned2`;touch pwned3&e*f\\g"


def test_hostile_path_names_and_criteria_are_only_data(tmp_path: Path) -> None:
    root = tmp_path / HOSTILE
    root.mkdir()
    items = ("run $(touch pwned4) now", "`touch pwned5`; touch pwned6")
    context, out_dir, source = prepare(root, summary(block(items=items)))
    run = Run(tmp_path / "run")
    assert_one_block(run.carry(context, out_dir), source, items=2)
    assert not list(tmp_path.rglob("pwned*"))


# --- the neighbouring text -------------------------------------------------------

BOUNDARY = "ends before the `<!-- sc:issue:criteria` line"


def boundary_problems(text: str) -> list[str]:
    step = text.split("\n4. The `## Pipeline Hardening`", 1)[-1].split("\n### ", 1)[0]
    return [] if BOUNDARY in step else ["step 4 does not end the block at the marker"]


def test_hardening_block_ends_before_the_criteria_marker() -> None:
    assert boundary_problems(HANDOFF) == []
    assert boundary_problems(HANDOFF.replace(BOUNDARY, "ends at the end")) != []


def test_cut_hardening_section_holds_no_criterion(tmp_path: Path) -> None:
    context, out_dir, source = prepare(tmp_path, summary(block()))
    result = Run(tmp_path / "run").carry(context, out_dir)
    text = assert_one_block(result, source, items=2)
    section = text[text.index("## Pipeline Hardening") :]
    cut = section.split("<!-- sc:issue:criteria", 1)[0]
    assert "pipeline_hardening_verdict: blocked" in cut
    assert "waiver_status: latched" in cut
    assert "REQ-" not in cut


SKILL = (_SKILLS / "sc-troubleshoot-protocol/SKILL.md").read_text(encoding="utf-8")


def summary_problems(skill: str) -> list[str]:
    lines = skill.splitlines()
    at = [i for i, x in enumerate(lines) if "**Phase A — Build the plan**" in x]
    if len(at) != 1:
        return ["the Phase A line is not there exactly once"]
    after = lines[at[0] + 1]
    needles = ("criteria carry", "refs/remediation-handoff.md", "before", "workflow")
    return [f"the next bullet does not say {n!r}" for n in needles if n not in after]


def test_wave_6_summary_names_the_carry() -> None:
    assert summary_problems(SKILL) == []
    line = next(x for x in SKILL.splitlines() if "criteria carry" in x)
    assert summary_problems(SKILL.replace(line + "\n", "")) != []
