"""Static pins for the ``--worktree`` option text (issue 1366).

The behaviour is tested in ``test_worktree_binding.py`` and ``test_worktree_scripts.py``;
this file pins the protocol text that tells the model to use them: the command file, the
``## Worktree binding`` section of SKILL.md, the preamble that opens each conflict ref and
the ``Usage`` header of each script. Removing any of those makes a test here fail.
"""

from __future__ import annotations

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
COMMAND = REPO_ROOT / "src" / "superclaude" / "commands" / "pr-submit.md"
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-pr-submit-protocol"
SKILL = SKILL_DIR / "SKILL.md"
MECHANICAL = SKILL_DIR / "refs" / "conflict-mechanical.md"
INTENT = SKILL_DIR / "refs" / "conflict-intent.md"
SCRIPTS = ("probe-merge.sh", "finish-merge.sh", "collect-conflict-evidence.sh")

BINDING_TOKENS = (
    "worktree_same_repo",
    "worktree_invalid",
    'git -C "${WT:?}"',
    'make -C "${WT:?}"',
    'uv --directory "${WT:?}"',
    'uv --directory "${WT:?}" lock',
    '--root "${WT:?}"',
    '--worktree "${WT:?}"',
    "scripts/probe-merge.sh",  # SKILL.md's own script starts rest on this sentence
    "scripts/finish-merge.sh",
    "evidence script",
    "pr_head_ok",
    "pr_head_mismatch",
    "OPERATOR_PENDING",
    "context calls (Wave 3, the impact warning before a fix in Wave 4, and VG-1)",
    "`/sc:auggie-review` has no folder option",
)


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _binding_section() -> str:
    match = re.search(r"^## Worktree binding.*?(?=^## )", _text(SKILL), re.S | re.M)
    assert match, "SKILL.md lost its '## Worktree binding' section"
    return match.group(0)


def _preamble(ref: Path) -> tuple[int, str]:
    """The blockquote that opens the ref: its line number and text."""
    lines = _text(ref).splitlines()
    for number, line in enumerate(lines[:6]):
        if line.startswith("> With `--worktree <path>`"):
            return number, line
    raise AssertionError(f"{ref.name} lost its --worktree preamble")


def test_command_file_documents_the_option() -> None:
    text = _text(COMMAND)
    hint = next(line for line in text.splitlines() if line.startswith("argument-hint:"))
    assert "[--worktree <path>]" in hint
    assert "| `--worktree <path>` |" in text
    assert re.search(r"^- `--worktree <path>`", text, re.M), (
        "Activation list item missing"
    )
    will_not = next(
        line for line in text.splitlines() if line.startswith("**Will Not:**")
    )
    assert "--worktree" in will_not


def test_skill_has_required_input_row_and_binding_section() -> None:
    assert "| `--worktree <path>` |" in _text(SKILL)
    section = _binding_section()
    for token in BINDING_TOKENS:
        assert token in section, f"Worktree binding section lost {token!r}"
    assert 'git -C "${WT:?}" status --porcelain=v1 -z --untracked-files=all' in section
    assert "OPERATOR_PENDING" in section and "adds no new rule" in section


def test_skill_error_row_and_head_binding_bullet_use_the_bound_folder() -> None:
    lines = _text(SKILL).splitlines()
    rows = [
        line
        for line in lines
        if line.startswith("| `--worktree <path>` is not a worktree")
    ]
    assert rows and "worktree_invalid" in rows[0], "Error Handling row missing"
    bullet = next(line for line in lines if line.startswith("- **Wave 0 head binding"))
    assert 'git -C "${WT:?}" branch --show-current' in bullet and "pr_head_ok" in bullet


def test_conflict_refs_open_with_a_preamble_before_any_git_line() -> None:
    for ref in (MECHANICAL, INTENT):
        number, preamble = _preamble(ref)
        for token in (
            'git -C "${WT:?}"',
            'make -C "${WT:?}"',
            'uv --directory "${WT:?}"',
            "lock_trust_findings",
        ):
            assert token in preamble, f"{ref.name} preamble lost {token!r}"
        assert "linked worktree" in preamble
        first_git = next(
            i
            for i, line in enumerate(_text(ref).splitlines())
            if line.startswith("git ")
        )
        assert number < first_git, (
            f"{ref.name}: a git line precedes the binding preamble"
        )


def test_each_script_start_sits_under_a_preamble_that_names_the_option() -> None:
    mechanical = _preamble(MECHANICAL)[1]
    assert (
        "scripts/probe-merge.sh" in mechanical
        and "scripts/finish-merge.sh" in mechanical
    )
    assert (
        "collect-conflict-evidence" not in mechanical
        and "the evidence script" in mechanical
    )
    assert '--worktree "${WT:?}"' in mechanical
    assert "scripts/collect-conflict-evidence.sh" in _preamble(INTENT)[1]
    # every start of one of the three scripts in a ref is named by that ref's preamble
    git_scripts = (
        r"^scripts/((?:probe-merge|finish-merge|collect-conflict-evidence)\.sh)"
    )
    for ref in (MECHANICAL, INTENT):
        starts = re.findall(git_scripts, "\n".join(_text(ref).splitlines()[4:]), re.M)
        assert starts, f"{ref.name} has no script start"
        for name in starts:
            assert f"scripts/{name}" in _preamble(ref)[1], f"{ref.name}: {name}"


def test_script_usage_headers_name_the_option() -> None:
    for name in SCRIPTS:
        header = re.search(
            r"^# Usage.*?(?=^# Output)",
            _text(SKILL_DIR / "scripts" / name),
            re.S | re.M,
        )
        assert header and "--worktree" in header.group(0), (
            f"{name} Usage header lost --worktree"
        )
