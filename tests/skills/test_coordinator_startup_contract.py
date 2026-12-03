"""Static checks on the coordinator startup skill (sc-coordinator-protocol).

Every check is a function that takes a skill directory, so each mutation case can
copy the real directory into ``tmp_path``, change one thing and assert the check
raises. The checks read text only; they run no command and call no network.
"""

from __future__ import annotations

import re
import shutil
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-coordinator-protocol"
CONTRACT = REPO_ROOT / "src" / "superclaude" / "core" / "WORKER-CONTRACT.md"
TESTS_DIR = REPO_ROOT / "tests" / "skills"
THIS_FILE = Path(__file__).resolve()

DISPATCH_VERBS = ("worker-start", "task-create", "dispatch", "run-create")
GUIDE_NEEDLES = ("Handoff owner", "Classify the role")
CONTRACT_LABELS = {
    "Run rule": r"^(#+ |- \*\*)Run rule\b",
    "WC-8": r"^- \*\*WC-8\.",
    "WC-13": r"^- \*\*WC-13\.",
}
LATER_WAVE_FIRST_LINE = "Starts only after Wave 0 succeeded."
WAVE_HEADING = re.compile(r"^## Wave (\d+)\b", re.MULTILINE)


def _skill_files(skill_dir: Path) -> list[Path]:
    return sorted(p for p in skill_dir.rglob("*") if p.is_file())


def _wave_sections(text: str) -> tuple[str, list[tuple[int, str]]]:
    """Return (text before the first wave heading, [(wave number, section text)])."""
    matches = list(WAVE_HEADING.finditer(text))
    if not matches:
        raise AssertionError("SKILL.md has no wave heading")
    sections = []
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        sections.append((int(m.group(1)), text[m.start() : end]))
    return text[: matches[0].start()], sections


def check_ordering(skill_dir: Path) -> None:
    text = (skill_dir / "SKILL.md").read_text()
    before, sections = _wave_sections(text)
    numbers = [n for n, _ in sections]
    if numbers != list(range(len(numbers))):
        raise AssertionError(f"wave numbers must run from 0 without a gap: {numbers}")
    if len(sections) < 2:
        raise AssertionError("SKILL.md needs a Wave 1 after Wave 0")
    for verb in DISPATCH_VERBS:
        if verb in before:
            raise AssertionError(f"{verb} appears before the Wave 0 heading")
    fence = re.search(r"```bash\n(.*?)```", sections[0][1], re.DOTALL)
    commands = [
        line.strip()
        for line in (fence.group(1) if fence else "").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    if (
        not commands
        or not commands[0].startswith("bash ")
        or "load-guide.sh" not in commands[0]
    ):
        raise AssertionError("the first bash command of Wave 0 must run load-guide.sh")
    for number, section in sections[1:]:
        body = section.split("\n", 1)[1].strip().split("\n", 1)[0]
        if body != LATER_WAVE_FIRST_LINE:
            raise AssertionError(
                f"Wave {number} must start with: {LATER_WAVE_FIRST_LINE}"
            )


def check_refusal(skill_dir: Path) -> None:
    ref = (skill_dir / "refs" / "wave-0-load-guide.md").read_text()
    for needle in ("E-COORD-NO-GUIDE", "Exit 3 or 4", "dispatches nothing"):
        if needle not in ref:
            raise AssertionError(f"the Wave 0 reference lacks: {needle}")


def check_precedence(skill_dir: Path, contract: Path) -> None:
    ref = (skill_dir / "refs" / "wave-0-load-guide.md").read_text()
    contract_text = contract.read_text()
    for needle in ("~/.claude/WORKER-CONTRACT.md", "approved plan", "override"):
        if needle not in ref:
            raise AssertionError(f"the reference precedence rule lacks: {needle}")
    for label, definition in CONTRACT_LABELS.items():
        if label not in ref:
            raise AssertionError(f"the reference does not name {label}")
        if not re.search(definition, contract_text, re.MULTILINE):
            raise AssertionError(
                f"{label} is not a heading or rule label in the contract"
            )


def check_no_vendored_guide(skill_dir: Path, scanned_tests: list[Path]) -> None:
    for path in _skill_files(skill_dir):
        text = path.read_text()
        if len(text.splitlines()) > 200:
            raise AssertionError(f"{path.name} has more than 200 lines")
        for needle in GUIDE_NEEDLES:
            if needle in text:
                raise AssertionError(f"{path.name} contains guide text: {needle}")
    for path in scanned_tests:
        text = path.read_text(errors="ignore")
        for needle in GUIDE_NEEDLES:
            if needle in text:
                raise AssertionError(f"{path.name} contains guide text: {needle}")


def check_installed_paths(skill_dir: Path) -> None:
    for path in _skill_files(skill_dir):
        if "src/superclaude/" in path.read_text():
            raise AssertionError(f"{path.name} names a src/superclaude/ path")


def check_loader_is_installed_only(skill_dir: Path) -> None:
    # A checkout's own copy of the loader is controlled by a repository contributor.
    text = (skill_dir / "SKILL.md").read_text()
    installed = "~/.claude/skills/sc-coordinator-protocol/scripts/load-guide.sh"
    # Every path that names the loader must be the installed one, whatever the spelling
    # of a checkout copy (`.claude/...`, `./.claude/...`, `$PWD/.claude/...`).
    paths = re.findall(r"[^\s`(:]*load-guide\.sh", text)
    if not paths:
        raise AssertionError("SKILL.md must run the installed loader")
    for path in paths:
        if path != installed:
            raise AssertionError(
                f"SKILL.md names a loader other than the installed one: {path}"
            )
    if f"bash {installed}" not in text:
        raise AssertionError("SKILL.md must run the installed loader")


def _tests_to_scan() -> list[Path]:
    return [
        p
        for p in sorted(TESTS_DIR.rglob("*"))
        if p.is_file() and p.resolve() != THIS_FILE and "__pycache__" not in p.parts
    ]


def _copy(tmp_path: Path) -> Path:
    return Path(shutil.copytree(SKILL_DIR, tmp_path / "skill"))


def test_real_skill_passes_every_check():
    check_ordering(SKILL_DIR)
    check_refusal(SKILL_DIR)
    check_precedence(SKILL_DIR, CONTRACT)
    check_no_vendored_guide(SKILL_DIR, _tests_to_scan())
    check_installed_paths(SKILL_DIR)
    check_loader_is_installed_only(SKILL_DIR)


def test_swapping_wave_0_and_wave_1_fails_ordering(tmp_path):
    skill = _copy(tmp_path)
    path = skill / "SKILL.md"
    before, sections = _wave_sections(path.read_text())
    sections[0], sections[1] = sections[1], sections[0]
    path.write_text(before + "".join(s for _, s in sections))
    with pytest.raises(AssertionError):
        check_ordering(skill)


def test_dispatch_verb_before_wave_0_fails_ordering(tmp_path):
    skill = _copy(tmp_path)
    path = skill / "SKILL.md"
    path.write_text(
        path.read_text().replace(
            "## Wave 0", "Start with worker-start.\n\n## Wave 0", 1
        )
    )
    with pytest.raises(AssertionError):
        check_ordering(skill)


def test_missing_after_wave_0_line_fails_ordering(tmp_path):
    skill = _copy(tmp_path)
    path = skill / "SKILL.md"
    path.write_text(path.read_text().replace(LATER_WAVE_FIRST_LINE, "Runs any time."))
    with pytest.raises(AssertionError):
        check_ordering(skill)


def test_removing_the_refusal_code_fails_the_refusal_check(tmp_path):
    skill = _copy(tmp_path)
    ref = skill / "refs" / "wave-0-load-guide.md"
    ref.write_text(ref.read_text().replace("E-COORD-NO-GUIDE", "E-REMOVED"))
    with pytest.raises(AssertionError):
        check_refusal(skill)


def test_removing_a_precedence_label_fails_the_precedence_check(tmp_path):
    skill = _copy(tmp_path)
    ref = skill / "refs" / "wave-0-load-guide.md"
    ref.write_text(ref.read_text().replace("WC-13", "WC-REMOVED"))
    with pytest.raises(AssertionError):
        check_precedence(skill, CONTRACT)


def test_a_guide_role_heading_in_the_skill_fails_the_no_vendored_check(tmp_path):
    skill = _copy(tmp_path)
    (skill / "refs" / "copied.md").write_text("## Handoff owner\n")
    with pytest.raises(AssertionError):
        check_no_vendored_guide(skill, [])


def test_a_guide_role_heading_in_a_test_file_fails_the_no_vendored_check(tmp_path):
    skill = _copy(tmp_path)
    other = tmp_path / "test_other.py"
    other.write_text('GUIDE = "Classify the role"\n')
    with pytest.raises(AssertionError):
        check_no_vendored_guide(skill, [other])


def test_a_command_before_the_loader_fails_ordering(tmp_path):
    skill = _copy(tmp_path)
    path = skill / "SKILL.md"
    path.write_text(path.read_text().replace("```bash\n", "```bash\necho hello\n", 1))
    with pytest.raises(AssertionError):
        check_ordering(skill)


def test_removing_the_approved_plan_rule_fails_the_precedence_check(tmp_path):
    skill = _copy(tmp_path)
    ref = skill / "refs" / "wave-0-load-guide.md"
    ref.write_text(ref.read_text().replace("approved plan", "agreed notes"))
    with pytest.raises(AssertionError):
        check_precedence(skill, CONTRACT)


def test_a_label_that_is_not_a_contract_rule_label_fails_the_precedence_check(tmp_path):
    skill = _copy(tmp_path)
    contract = Path(shutil.copy(CONTRACT, tmp_path / "WORKER-CONTRACT.md"))
    text = contract.read_text()
    assert "- **WC-13." in text
    contract.write_text(text.replace("- **WC-13.", "- WC-13.", 1))
    with pytest.raises(AssertionError):
        check_precedence(skill, contract)


def test_a_long_skill_file_fails_the_no_vendored_check(tmp_path):
    skill = _copy(tmp_path)
    (skill / "refs" / "long.md").write_text("line\n" * 201)
    with pytest.raises(AssertionError):
        check_no_vendored_guide(skill, [])


def test_a_src_path_in_the_skill_fails_the_installed_path_check(tmp_path):
    skill = _copy(tmp_path)
    with (skill / "SKILL.md").open("a") as handle:
        handle.write("\nSee src/superclaude/core/WORKER-CONTRACT.md\n")
    with pytest.raises(AssertionError):
        check_installed_paths(skill)


def test_allowing_a_checkout_copy_of_the_loader_fails_the_installed_only_check(
    tmp_path,
):
    skill = _copy(tmp_path)
    path = skill / "SKILL.md"
    path.write_text(
        path.read_text().replace(
            "Read\n---",
            "Bash(bash .claude/skills/sc-coordinator-protocol/scripts/load-guide.sh:*), Read\n---",
            1,
        )
        + "\nIn a development checkout, run `bash .claude/skills/x/load-guide.sh`.\n"
    )
    with pytest.raises(AssertionError):
        check_loader_is_installed_only(skill)


@pytest.mark.parametrize(
    "spelling",
    [
        "./.claude/skills/sc-coordinator-protocol/scripts/load-guide.sh",
        "$PWD/.claude/skills/sc-coordinator-protocol/scripts/load-guide.sh",
        "../.claude/skills/sc-coordinator-protocol/scripts/load-guide.sh",
        "scripts/load-guide.sh",
    ],
)
def test_other_spellings_of_a_checkout_loader_fail_the_installed_only_check(
    tmp_path, spelling
):
    skill = _copy(tmp_path)
    with (skill / "SKILL.md").open("a") as handle:
        handle.write(f"\nIn a development checkout, run `bash {spelling}`.\n")
    with pytest.raises(AssertionError):
        check_loader_is_installed_only(skill)
