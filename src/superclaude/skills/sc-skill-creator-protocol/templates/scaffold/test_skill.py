"""Static tests for the sc-{{x}}-protocol skill and its /sc:{{x}} command.

Each test names the failure it prevents:

- frontmatter: a SKILL.md that the installer or the lint cannot read (wrong name,
  wrong folder, missing keys or a description that violates an enforced rule);
- files table: a file of the skill that no row names, or a row whose file is gone;
- links: a path or a heading link in the skill or the command that points at nothing;
- waves: a missing completion condition or a broken dependency;
- refs: an empty reference instead of usable instructions;
- templates: a stub-first output template missing its required initial state;
- codes: an error code used but not in the table, or a row that nothing uses;
- text rules: a placeholder left in, a source-tree path, an installed skill path
  without its project twin, or a gh command that does not name its repository;
- pair: a command whose STOP rules, Activation line or flags disagree with the skill;
- tests: a missing test file required by the design;
- own behaviour: a STOP cause or an error row that the spec names and the text lost.

Every check also has a planted-defect test: it copies the skill and the command to a
temporary folder, breaks one thing and expects the same check to fail. Adapt fixtures
and assertions to the approved design, not to incidental wording or starter sizes.
Keep mandatory checks. Add local tests that exercise each new behaviour with real
inputs and assert the expected output, including any new scripts. No test writes
into the repository or uses the network.
"""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from tests.skills.skill_checks import (
    check_codes,
    check_files_table,
    check_frontmatter,
    check_links,
    check_pair,
    check_refs,
    check_templates,
    check_tests,
    check_text_rules,
    check_waves,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-{{x}}-protocol"
COMMAND = REPO_ROOT / "src" / "superclaude" / "commands" / "{{x}}.md"
SKILL_NAME = "sc:{{x}}-protocol"
ERROR_PREFIX = "{{X}}"  # the code word of the E- stops and W- warnings

# Select distinguishing text from this design for each STOP cause and error row.
# These checks supplement, never replace, functional tests of the actual result.
OWN_STOP_CAUSES = ("{{fill: a STOP cause of the command, as its STOP rules write it}}",)
OWN_CODE_ROWS = {
    "E-{{X}}-{{fill: NAME}}": "{{fill: a phrase its row of the error table holds}}",
}


def _section(path: Path, heading: str) -> str:
    text = path.read_text(encoding="utf-8")
    return text.split(heading, 1)[1].split("\n## ", 1)[0]


# -- the shared checks on the real skill and command --------------------------------


def test_frontmatter() -> None:
    check_frontmatter(SKILL_DIR, SKILL_NAME)


def test_files_table() -> None:
    check_files_table(SKILL_DIR)


def test_links() -> None:
    check_links(SKILL_DIR, COMMAND)


def test_waves() -> None:
    check_waves(SKILL_DIR)


def test_refs() -> None:
    check_refs(SKILL_DIR)


def test_templates() -> None:
    check_templates(SKILL_DIR)


def test_codes() -> None:
    check_codes(SKILL_DIR, ERROR_PREFIX)


def test_text_rules() -> None:
    check_text_rules(SKILL_DIR, COMMAND)


def test_pair() -> None:
    check_pair(COMMAND, SKILL_DIR)


def test_tests() -> None:
    check_tests(REPO_ROOT, SKILL_DIR)


# -- the skill's own behaviour --------------------------------------------------------


@pytest.mark.parametrize("cause", OWN_STOP_CAUSES)
def test_command_stops_on_its_own_cause(cause: str) -> None:
    assert cause in _section(COMMAND, "## STOP rules")


@pytest.mark.parametrize(("code", "phrase"), sorted(OWN_CODE_ROWS.items()))
def test_own_code_row(code: str, phrase: str) -> None:
    rows = _section(SKILL_DIR / "SKILL.md", "## Error handling").splitlines()
    assert any(f"`{code}`" in row and phrase in row for row in rows), code


# -- planted defects: break one thing in a copy and the same check fails --------------


@pytest.fixture
def copy(tmp_path: Path) -> tuple[Path, Path]:
    skill = tmp_path / SKILL_DIR.name
    shutil.copytree(SKILL_DIR, skill, ignore=shutil.ignore_patterns("__pycache__"))
    command = tmp_path / COMMAND.name
    shutil.copyfile(COMMAND, command)
    return skill, command


def _replace(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text, old
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def _append(path: Path, line: str) -> None:
    path.write_text(path.read_text(encoding="utf-8") + line + "\n", encoding="utf-8")


def test_a_wrong_name_fails_check_frontmatter(copy: tuple[Path, Path]) -> None:
    skill, _ = copy
    _replace(skill / "SKILL.md", f"name: {SKILL_NAME}", "name: sc:other-protocol")
    with pytest.raises(AssertionError):
        check_frontmatter(skill, SKILL_NAME)


def test_an_unlisted_file_fails_check_files_table(copy: tuple[Path, Path]) -> None:
    skill, _ = copy
    (skill / "unlisted.md").write_text("not in the files table\n", encoding="utf-8")
    with pytest.raises(AssertionError):
        check_files_table(skill)


def test_a_dangling_path_fails_check_links(copy: tuple[Path, Path]) -> None:
    skill, command = copy
    _append(skill / "SKILL.md", "Read `refs/missing.md` first.")
    with pytest.raises(AssertionError):
        check_links(skill, command)


def test_a_missing_ending_fails_check_waves(copy: tuple[Path, Path]) -> None:
    skill, _ = copy
    path = skill / "SKILL.md"
    waves = _section(path, "## Waves")
    row = next(line for line in waves.splitlines() if line.lstrip().startswith("| 0 |"))
    _replace(path, row, row.rsplit("|", 2)[0] + "| |")
    with pytest.raises(AssertionError):
        check_waves(skill)


def test_an_empty_ref_fails_check_refs(copy: tuple[Path, Path]) -> None:
    skill, _ = copy
    (skill / "refs").mkdir(exist_ok=True)
    (skill / "refs" / "empty.md").write_text("\n", encoding="utf-8")
    with pytest.raises(AssertionError):
        check_refs(skill)


def test_a_template_that_is_not_stub_first_fails(copy: tuple[Path, Path]) -> None:
    skill, _ = copy
    runs = skill / "templates" / "run"
    runs.mkdir(parents=True, exist_ok=True)
    stub = "# No status line first\n\n## Part\n\n<!-- fill -->\n"
    (runs / "broken.md").write_text(stub, encoding="utf-8")
    with pytest.raises(AssertionError):
        check_templates(skill)


def test_an_unused_error_row_fails_check_codes(copy: tuple[Path, Path]) -> None:
    skill, _ = copy
    header = "| Code | When | What the session does |\n|---|---|---|\n"
    row = f"| `E-{ERROR_PREFIX}-UNUSED` | never | nothing |\n"
    _replace(skill / "SKILL.md", header, header + row)
    with pytest.raises(AssertionError):
        check_codes(skill, ERROR_PREFIX)


def test_an_unscoped_gh_line_fails_check_text_rules(copy: tuple[Path, Path]) -> None:
    skill, command = copy
    # Joined at run time, so no scan of this file reads it as a real gh command.
    _append(skill / "SKILL.md", "Then run gh" + " issue create --title done.")
    with pytest.raises(AssertionError):
        check_text_rules(skill, command)


def test_a_second_skill_line_fails_check_pair(copy: tuple[Path, Path]) -> None:
    skill, command = copy
    _append(command, "> Skill sc:other-protocol")
    with pytest.raises(AssertionError):
        check_pair(command, skill)


def test_a_missing_test_file_fails(copy: tuple[Path, Path], tmp_path: Path) -> None:
    skill, _ = copy
    with pytest.raises(AssertionError):
        check_tests(tmp_path, skill)
