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
LATER_WAVE_RULE = "Waves 1 to 9 start only after Wave 0 succeeded."
WAVE_0_REF = "orca-guide.md"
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
    # Waves 1 to 9 are rows of the wave table; only Wave 0 has a step heading of its own.
    numbers = [n for n, _ in sections]
    if numbers != [0]:
        raise AssertionError(
            f"SKILL.md must have one wave step heading, Wave 0: {numbers}"
        )
    wave_0 = sections[0][1].split("\n## ", 1)[0]
    for verb in DISPATCH_VERBS:
        if verb in before:
            raise AssertionError(f"{verb} appears before the Wave 0 heading")
    fence = re.search(r"```bash\n(.*?)```", wave_0, re.DOTALL)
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
    if LATER_WAVE_RULE not in wave_0:
        raise AssertionError(f"the Wave 0 step must say: {LATER_WAVE_RULE}")


def check_refusal(skill_dir: Path) -> None:
    ref = (skill_dir / "refs" / WAVE_0_REF).read_text()
    for needle in ("E-COORD-NO-GUIDE", "Exit 3 or 4", "dispatches nothing"):
        if needle not in ref:
            raise AssertionError(f"the Wave 0 reference lacks: {needle}")


def check_precedence(skill_dir: Path, contract: Path) -> None:
    ref = (skill_dir / "refs" / WAVE_0_REF).read_text()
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
    installed = "bash ~/.claude/skills/sc-coordinator-protocol/scripts/load-guide.sh"
    # The loader may be named only as the installed command or as the skill's own file.
    rest = text.replace(installed, "").replace("`scripts/load-guide.sh`", "")
    # The pattern also covers checkout paths that do not spell the loader's file name.
    if re.search(r"bash\s+\S*(?<!~/)\.claude/", text) or "load-guide.sh" in rest:
        raise AssertionError(
            "SKILL.md allows or tells the coordinator to run a checkout copy"
        )
    if installed not in text:
        raise AssertionError("SKILL.md must run the installed loader")


RUN_RULE_HEADING = "\n## Run rule step\n"
RESUME_SENTENCE = (
    "After every restart or resume, run `orca orchestration run-use` on the project's"
    " existing Run, also when `run-current` shows a Run bound."
)


def check_run_rule_step(skill_dir: Path) -> None:
    text = (skill_dir / "SKILL.md").read_text()
    if text.count(RUN_RULE_HEADING) != 1:
        raise AssertionError("SKILL.md must have exactly one Run rule step")
    start = text.index(RUN_RULE_HEADING)
    end = text.find("\n## ", start + len(RUN_RULE_HEADING))
    step = text[start:end]
    if not text.find("\n## Wave 0") < start < text.find("\n## Waves\n"):
        raise AssertionError("the Run rule step must sit between Wave 0 and the waves")
    order = [step.find(v) for v in ("run-current", "run-list", "run-use")]
    if -1 in order or order != sorted(order):
        raise AssertionError(
            "the step must name run-current, run-list, run-use in order"
        )
    for needle in (
        RESUME_SENTENCE,
        "Always run both",
        "repeated on every restart or resume",
        "never creates a Run on its own judgement",
        "stores no Run id",
        "coordinator-standing decide",
        "orca terminal list --json",
        "orca worktree list --json",
        "coordinator-standing owned",
        "~/.claude/WORKER-CONTRACT.md",
    ):
        if needle not in step:
            raise AssertionError(f"the Run rule step lacks: {needle}")
    for verb in ("worker-start", "task-create", "dispatch"):
        if verb in text[:start]:
            raise AssertionError(f"{verb} appears before the Run rule step")
    for verb in ("task-create", "worker-start"):
        if verb not in step:
            raise AssertionError(f"the Run rule step does not name {verb}")
    wave_0 = text[text.find("\n## Wave 0") : start]
    if "Run rule step" not in wave_0 or "go to Wave 1" in text:
        raise AssertionError("the Wave 0 exit 0 text must send to the Run rule step")
    ref = (skill_dir / "refs" / WAVE_0_REF).read_text()
    rows = [line for line in ref.splitlines() if line.startswith("| 0 |")]
    if len(rows) != 1 or "Run rule step" not in rows[0] or "go to Wave 1" in ref:
        raise AssertionError("the exit 0 row must send to the Run rule step")


def _move_step_after_waves(text: str) -> str:
    start, end = text.index("## Run rule step"), text.index("## Waves")
    rest = text[:start] + text[end:]
    marker = "## Stub-first output files"
    return rest.replace(marker, text[start:end] + marker, 1)


@pytest.mark.parametrize(
    ("name", "mutate"),
    [
        ("SKILL.md", _move_step_after_waves),
        ("SKILL.md", lambda t: t.replace("run-use", "bind")),
        ("SKILL.md", lambda t: t.replace(RESUME_SENTENCE, "")),
        ("SKILL.md", lambda t: t.replace("stores no Run id", "stores the Run id")),
        (
            "SKILL.md",
            lambda t: t.replace(
                "continue with the Run rule step below", "go to Wave 1"
            ),
        ),
        (
            f"refs/{WAVE_0_REF}",
            lambda t: t.replace(
                "continue with the Run rule step of `SKILL.md`", "go to Wave 1"
            ),
        ),
        ("SKILL.md", lambda t: t.replace("before any `task-create` or", "before any")),
    ],
    ids=[
        "step-moved",
        "run-use-removed",
        "resume-sentence-removed",
        "stores-run-id",
        "wave-0-goes-to-wave-1",
        "guide-row-goes-to-wave-1",
        "task-create-removed",
    ],
)
def test_run_rule_step_check_fails_on_a_broken_copy(tmp_path, name, mutate):
    skill = _copy(tmp_path)
    path = skill / name
    before = path.read_text()
    after = mutate(before)
    assert after != before
    path.write_text(after)
    with pytest.raises(AssertionError):
        check_run_rule_step(skill)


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
    check_run_rule_step(SKILL_DIR)


def test_moving_the_wave_0_step_after_the_wave_table_fails_ordering(tmp_path):
    skill = _copy(tmp_path)
    path = skill / "SKILL.md"
    text = path.read_text()
    start = text.index("## Wave 0")
    end = text.index("## Waves")
    step = text[start:end]
    rest = text[:start] + text[end:]
    marker = "## Stub-first output files"
    path.write_text(rest.replace(marker, step + marker, 1))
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
    path.write_text(path.read_text().replace(LATER_WAVE_RULE, "Runs any time."))
    with pytest.raises(AssertionError):
        check_ordering(skill)


def test_removing_the_refusal_code_fails_the_refusal_check(tmp_path):
    skill = _copy(tmp_path)
    ref = skill / "refs" / WAVE_0_REF
    ref.write_text(ref.read_text().replace("E-COORD-NO-GUIDE", "E-REMOVED"))
    with pytest.raises(AssertionError):
        check_refusal(skill)


def test_removing_a_precedence_label_fails_the_precedence_check(tmp_path):
    skill = _copy(tmp_path)
    ref = skill / "refs" / WAVE_0_REF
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
    ref = skill / "refs" / WAVE_0_REF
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
            "Edit, Bash\n---",
            "Edit, Bash(bash .claude/skills/sc-coordinator-protocol/scripts/load-guide.sh:*)\n---",
            1,
        )
        + "\nIn a development checkout, run `bash .claude/skills/x/load-guide.sh`.\n"
    )
    with pytest.raises(AssertionError):
        check_loader_is_installed_only(skill)


_LOADER_TAIL = "skills/sc-coordinator-protocol/scripts/load-guide.sh"


@pytest.mark.parametrize(
    "line",
    [
        f"bash ./.claude/{_LOADER_TAIL}",
        f"bash .//.claude/{_LOADER_TAIL}",
        f"bash ././.claude/{_LOADER_TAIL}",
        f"bash ../project/.claude/{_LOADER_TAIL}",
        f'bash ".claude/{_LOADER_TAIL}"',
        f'bash "$PWD/.claude/{_LOADER_TAIL}"',
        f"./.claude/{_LOADER_TAIL}",
        "cd .claude/skills/sc-coordinator-protocol && bash scripts/load-guide.sh",
        "bash ./.claude/skills/sc-coordinator-protocol/scripts/*.sh",
    ],
)
def test_a_relative_checkout_loader_path_fails_the_installed_only_check(tmp_path, line):
    skill = _copy(tmp_path)
    with (skill / "SKILL.md").open("a") as handle:
        handle.write(f"\n{line}\n")
    with pytest.raises(AssertionError):
        check_loader_is_installed_only(skill)
