"""Coverage and catalogue tests of the sc-release-testing-protocol skill (D5.5, D13 item 2).

``templates/catalogue.md`` lists every shipped surface in exactly one ``covers`` cell, and
each row's step file under ``docs/testing/release/`` holds one ``#### <kind>: <name>``
heading for every covered name. The shipped names come from the installer's own
functions, not from globs or a hard-coded list, so a new command, skill, agent, hook or
CLI command that is in no row fails here before the pull request can merge.

Each check is a function that takes the rows and a root folder as arguments and returns
a list of problems (empty means right). The ``test_*_catches_*`` tests run the same
functions on temporary copies of the catalogue and the step files with one thing damaged
and expect the damaged surface to be named.
"""

from __future__ import annotations

import fnmatch
import glob
import re
import shutil
import subprocess
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
PACKAGE = REPO_ROOT / "src" / "superclaude"
SKILL_DIR = PACKAGE / "skills" / "sc-release-testing-protocol"
CATALOGUE = SKILL_DIR / "templates" / "catalogue.md"
CREATE_TEMPLATE = (
    PACKAGE / "skills" / "sc-issue-protocol" / "templates" / "issue-feature-simple.md"
)
COMMAND = PACKAGE / "commands" / "release-testing.md"
STEP_DIR = "docs/testing/release"

FIX = "add it to `templates/catalogue.md` and its step file"
KINDS = ("cmd", "skill", "agent", "hook", "cli")
NOT_RUN = "[NOT RUN: 16 Nov ruling]"

# D13 item 2: a change to this set needs an owner decision, so it is pinned here.
SAFETY_ROWS = {"C1", "U1", "U2", "U3", "A1", "A2", "A3", "A4", "A5", "A6"}
# D5.7: a row is human when every step heading of its file carries [PERSON]; none today.
HUMAN_ROWS: set[str] = set()
# D4.5 complexity of the cross-cutting rows; a group row follows its Tier B steps.
CROSS_COMPLEXITY = {
    **dict.fromkeys(["C1", "A6", "P1"], "Simple"),
    **dict.fromkeys(
        ["B1", "U1", "U2", "U3", "A1", "A2", "A3", "A4", "A5", "R1"], "Medium"
    ),
}
# A folder a step names on purpose because it does not exist (G10, `cmd: validate-tests`).
ABSENT_ON_PURPOSE = {"tests/sc-task/"}

GROUP_ID = re.compile(r"G\d\d")
ROW_LINE = re.compile(r"^\| [A-Z][0-9A-Za-z]* \|")
ENTRY = re.compile(
    r"(cmd|skill|agent|hook|cli): (\S+)(?: \[(?:PERSON|NOT RUN: 16 Nov ruling)\])*"
)
TIER_HEADING = re.compile(r"### Tier ([ABC])(?:[^A-Za-z0-9]|$)")
PYTEST_PATH = re.compile(r"(?<![\w/.-])tests/[^\s`'\"<>()|;,]*")
HEADLESS = re.compile(r"(?<![\w./-])claude\s+(?:-p|--print)\b")
ROW_ID = re.compile(r"\b(G\d{2}C?|[CBUAPR]\d)\b")
ROW_RANGE = re.compile(r"\b([A-Z])(\d{1,2})`? to `?\1(\d{1,2})\b")


@dataclass
class Row:
    id: str
    name: str
    covers: list[str]
    steps: str
    paths: list[str]
    safety: str
    complexity: str


def split_cell(cell: str) -> list[str]:
    return [part.strip() for part in cell.split(",") if part.strip()]


def load_rows(path: Path) -> list[Row]:
    """Rows of the catalogue table, read the way file-tests.sh reads them."""
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not ROW_LINE.match(line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        assert len(cells) == 7, f"catalogue row with {len(cells)} cells: {line[:60]}"
        rows.append(
            Row(
                cells[0],
                cells[1],
                split_cell(cells[2]),
                cells[3],
                split_cell(cells[4]),
                cells[5],
                cells[6],
            )
        )
    return rows


def scan_steps(text: str) -> list[tuple[str | None, str]]:
    """(tier letter or None, heading text) of every `#### ` line outside a fenced block."""
    out, tier, fence = [], None, False
    for line in text.splitlines():
        if line.startswith("```"):
            fence = not fence
        elif fence:
            continue
        elif line.startswith("### "):
            m = TIER_HEADING.match(line)
            tier = m.group(1) if m else None
        elif line.startswith(("# ", "## ")):
            tier = None
        elif line.startswith("#### "):
            out.append((tier, line[5:].strip()))
    return out


def step_text(root: Path, row: Row) -> str | None:
    path = root / row.steps
    return path.read_text(encoding="utf-8") if path.is_file() else None


def is_group(row: Row) -> bool:
    return bool(GROUP_ID.fullmatch(row.id))


def shipped_names() -> dict[str, str]:
    """Every shipped name (written as in the catalogue) and where the installer lists it."""
    from superclaude.cli.install_agents import list_available_agents
    from superclaude.cli.install_commands import list_available_commands
    from superclaude.cli.install_hooks import _FRESHNESS_SCRIPTS, _LEGACY_SCRIPTS
    from superclaude.cli.install_skill import list_available_skills
    from superclaude.cli.main import main

    names: dict[str, str] = {}
    for kind, source, found in (
        ("cmd", "list_available_commands()", list_available_commands()),
        ("agent", "list_available_agents()", list_available_agents()),
        ("skill", "list_available_skills()", list_available_skills()),
        ("hook", "_FRESHNESS_SCRIPTS", _FRESHNESS_SCRIPTS),
        ("hook", "_LEGACY_SCRIPTS", _LEGACY_SCRIPTS),
        ("cli", "main.commands", sorted(main.commands)),
    ):
        for name in found:
            names[f"{kind}:{name}"] = source
    # The two ccsession hooks are installed from the skill, with the skill's name as prefix.
    hooks = PACKAGE / "skills" / "ccsession-tag" / "hooks"
    for path in sorted(p for p in hooks.iterdir() if p.is_file()):
        names[f"hook:ccsession-{path.name}"] = "skills/ccsession-tag/hooks/"
    return names


def tracked_files() -> list[str]:
    git = shutil.which("git")
    if git is None:
        pytest.skip("git is not installed")
    out = subprocess.run(
        [git, "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=REPO_ROOT,
        capture_output=True,
        check=True,
    ).stdout.decode("utf-8", "surrogateescape")
    return [f for f in out.split("\0") if f]


# --- the checks --------------------------------------------------------------------------


def coverage_problems(rows: list[Row], shipped: dict[str, str]) -> list[str]:
    """Every shipped name in exactly one `covers` cell; every covered name is shipped."""
    owners: dict[str, list[str]] = {}
    for row in rows:
        for name in row.covers:
            owners.setdefault(name, []).append(row.id)
    problems = []
    for name, source in sorted(shipped.items()):
        ids = owners.get(name, [])
        if not ids:
            problems.append(
                f"{name} is shipped ({source}) but is in no `covers` cell: {FIX}"
            )
        elif len(ids) > 1:
            problems.append(
                f"{name} is in the `covers` cells of {', '.join(ids)}: keep it in one row"
            )
    for name, ids in sorted(owners.items()):
        if name not in shipped:
            problems.append(
                f"{name} in the `covers` cell of {ids[0]} is not shipped (renamed or "
                f"removed): fix the name in `templates/catalogue.md` and its step file"
            )
    return problems


def step_file_problems(rows: list[Row], root: Path) -> list[str]:
    problems = []
    for row in rows:
        if not row.steps.startswith(f"{STEP_DIR}/"):
            problems.append(f"row {row.id}: `steps` is not under {STEP_DIR}/")
        elif not (root / row.steps).is_file():
            problems.append(f"row {row.id}: the step file {row.steps} does not exist")
    return problems


def heading_problems(rows: list[Row], root: Path) -> list[str]:
    """One `#### <kind>: <name>` heading for each covered name, in the row's step file."""
    problems = []
    for row in rows:
        text = step_text(root, row)
        if text is None or not row.covers:
            continue
        found: Counter[str] = Counter()
        for _tier, heading in scan_steps(text):
            m = ENTRY.fullmatch(heading)
            if m:
                found[f"{m.group(1)}:{m.group(2)}"] += 1
        for name in row.covers:
            kind, _, short = name.partition(":")
            if found[name] != 1:
                problems.append(
                    f"{name} (row {row.id}) has {found[name]} headings "
                    f"`#### {kind}: {short}` in {row.steps}, expected one: {FIX}"
                )
        for name in sorted(found):
            if name not in row.covers:
                problems.append(
                    f"{row.steps} has a heading for {name}, which is not in the "
                    f"`covers` cell of row {row.id}: {FIX}"
                )
    return problems


def path_problems(rows: list[Row], files: list[str]) -> list[str]:
    """Every `paths` glob matches a real file; the matcher is the one of record.sh."""
    problems = []
    for row in rows:
        for glob_ in row.paths:
            # record.sh tests `$f == $g || $f == $g/*`: `*` crosses `/`, as in fnmatch.
            exact = re.compile(fnmatch.translate(glob_))
            below = re.compile(fnmatch.translate(glob_ + "/*"))
            if not any(exact.match(f) or below.match(f) for f in files):
                problems.append(
                    f"row {row.id}: the `paths` glob {glob_} matches no file of the repository"
                )
    return problems


def pytest_path_problems(rows: list[Row], root: Path) -> list[str]:
    problems = []
    for steps in sorted({row.steps for row in rows}):
        path = root / steps
        if not path.is_file():
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for m in PYTEST_PATH.finditer(line):
                named = m.group(0).rstrip(".:")
                target = named.split("::")[0]
                if named in ABSENT_ON_PURPOSE or glob.glob(str(root / target)):
                    continue
                problems.append(f"{steps}:{number} names {named}, which does not exist")
    return problems


def catalogue_problems(rows: list[Row]) -> list[str]:
    problems = []
    for row_id, count in Counter(r.id for r in rows).items():
        if count > 1:
            problems.append(f"the row id {row_id} appears {count} times")
    for row in rows:
        if row.safety not in ("yes", "no"):
            problems.append(f"row {row.id}: safety is '{row.safety}', not yes or no")
        if row.complexity not in ("Simple", "Medium", "Complex"):
            problems.append(
                f"row {row.id}: complexity is '{row.complexity}', not Simple, Medium or Complex"
            )
    safety = {r.id for r in rows if r.safety == "yes"}
    if safety != SAFETY_ROWS:
        problems.append(
            f"the safety set is {sorted(safety)}, not {sorted(SAFETY_ROWS)}: "
            f"added {sorted(safety - SAFETY_ROWS)}, removed {sorted(SAFETY_ROWS - safety)} "
            f"(a change needs an owner decision)"
        )
    return problems


def human_rows(rows: list[Row], root: Path) -> set[str]:
    """Group rows whose step headings all carry [PERSON] (the rule of file-tests.sh)."""
    out = set()
    for row in rows:
        text = step_text(root, row)
        if text is None or not is_group(row):
            continue
        heads = [ln for ln in text.splitlines() if ln.startswith("#### ")]
        if heads and all("[PERSON]" in h for h in heads):
            out.add(row.id)
    return out


def complexity_problems(rows: list[Row], root: Path) -> list[str]:
    """D4.5: Simple for C1, A6, P1 and a group with no Tier B step; Medium for the other
    cross-cutting rows and a group with Tier B steps; Complex for a human row."""
    humans = human_rows(rows, root)
    problems = []
    for row in rows:
        if row.id in humans:
            want, why = "Complex", "a human row"
        elif is_group(row):
            text = step_text(root, row) or ""
            has_b = any(tier == "B" for tier, _ in scan_steps(text))
            want = "Medium" if has_b else "Simple"
            why = "its step file has " + ("a" if has_b else "no") + " Tier B step"
        elif row.id in CROSS_COMPLEXITY:
            want, why = CROSS_COMPLEXITY[row.id], "the D4.5 value of this row"
        else:
            problems.append(f"row {row.id} is not in the D4.5 complexity table")
            continue
        if row.complexity != want:
            problems.append(
                f"row {row.id}: complexity is {row.complexity}, D4.5 gives {want} ({why})"
            )
    return problems


def row_counts(rows: list[Row], root: Path) -> tuple[int, int, int]:
    """(group rows, cross-cutting rows, expanded rows): a group with a Tier C step adds GnnC."""
    groups = [r for r in rows if is_group(r)]
    with_c = sum(
        any(t == "C" for t, _ in scan_steps(step_text(root, r) or "")) for r in groups
    )
    return len(groups), len(rows) - len(groups), len(rows) + with_c


def named_row_problems(rows: list[Row], texts: dict[str, str]) -> list[str]:
    """Every row id a skill text names (a range such as `U1 to U3` included) exists."""
    known = {r.id for r in rows}
    problems = []
    for name, text in texts.items():
        named = {m.group(1).removesuffix("C") for m in ROW_ID.finditer(text)}
        for m in ROW_RANGE.finditer(text):
            width = len(m.group(2))
            named |= {
                f"{m.group(1)}{n:0{width}d}"
                for n in range(int(m.group(2)), int(m.group(3)) + 1)
            }
        problems += [
            f"{name} names the row {i}, which is not in the catalogue"
            for i in sorted(named - known)
        ]
    return problems


def headless_problems(name: str, text: str) -> list[str]:
    """`claude -p` and `claude --print` only on a step marked [NOT RUN: 16 Nov ruling].

    The expected-output lines of a step (D12 Steps 7 and 8 print such a command in a
    Tier B stub step) are excluded: only the prose and the Do block are checked.
    """
    problems, heading, block, fence = [], "", "", False
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("```"):
            fence = not fence
        elif not fence and line.startswith("#"):
            block = ""
            if line.startswith("#### "):
                heading = line
        elif not fence and line.startswith("**Do:**"):
            block = "do"
        elif not fence and line.startswith("**Expected result:**"):
            block = "expected"
        elif not fence and line.startswith("**Result:**"):
            block = "result"
        if HEADLESS.search(line) and NOT_RUN not in heading and block != "expected":
            problems.append(
                f"{name}:{number} has a headless claude command outside a step marked {NOT_RUN}"
            )
    return problems


def headings_of(text: str) -> list[str]:
    return [line for line in text.splitlines() if line.startswith("## ")]


def body_heading_problems(create_text: str, bodies: dict[str, str]) -> list[str]:
    """D12 item 15: both body templates keep the headings of the create template."""
    expected = headings_of(create_text)
    problems = []
    if len(expected) != 11:
        problems.append(f"the create template has {len(expected)} headings, not 11")
    for name, text in bodies.items():
        if headings_of(text) != expected:
            problems.append(f"{name} does not hold the headings of the create template")
    return problems


# --- the real catalogue ------------------------------------------------------------------


@pytest.fixture(scope="module")
def rows() -> list[Row]:
    return load_rows(CATALOGUE)


@pytest.fixture(scope="module")
def shipped() -> dict[str, str]:
    return shipped_names()


def assert_clean(problems: list[str]) -> None:
    assert not problems, "\n" + "\n".join(problems)


def test_every_shipped_name_is_in_exactly_one_covers_cell_and_exists(rows, shipped):
    assert len(shipped) >= 150, "the installer functions returned too few names"
    assert_clean(coverage_problems(rows, shipped))


def test_every_steps_file_exists(rows):
    assert_clean(step_file_problems(rows, REPO_ROOT))


def test_every_covered_name_has_one_heading_in_its_step_file(rows):
    assert_clean(heading_problems(rows, REPO_ROOT))


def test_every_paths_glob_matches_a_real_path(rows):
    assert_clean(path_problems(rows, tracked_files()))


def test_every_pytest_path_named_in_a_step_file_exists(rows):
    assert_clean(pytest_path_problems(rows, REPO_ROOT))


def test_the_catalogue_expands_to_the_expected_row_count(rows):
    groups, cross, expanded = row_counts(rows, REPO_ROOT)
    assert (groups, cross) == (18, 13)
    # a parent holds at most as many sub-issues as file-tests.sh allows (GitHub's own limit)
    script = (SKILL_DIR / "scripts" / "file-tests.sh").read_text()
    limit = int(re.search(r"^ROW_CAP=(\d+)", script, re.M).group(1))
    assert expanded <= limit
    assert expanded == 13 + 18 + sum(
        any(t == "C" for t, _ in scan_steps(step_text(REPO_ROOT, r) or ""))
        for r in rows
        if is_group(r)
    )


def test_ids_are_unique_and_safety_and_complexity_hold_their_values(rows):
    assert_clean(catalogue_problems(rows))


def test_the_safety_set_is_pinned(rows):
    assert {r.id for r in rows if r.safety == "yes"} == SAFETY_ROWS


def test_complexity_follows_d4_5(rows):
    assert_clean(complexity_problems(rows, REPO_ROOT))


def test_no_group_row_is_a_human_row_unless_pinned(rows):
    assert human_rows(rows, REPO_ROOT) == HUMAN_ROWS


def test_every_row_id_named_in_the_skill_text_exists(rows):
    files = [SKILL_DIR / "SKILL.md", *sorted((SKILL_DIR / "refs").glob("*.md"))]
    texts = {f.name: f.read_text(encoding="utf-8") for f in files}
    texts[COMMAND.name] = COMMAND.read_text(encoding="utf-8")
    assert sum(len(ROW_ID.findall(t)) for t in texts.values()) > 0
    assert_clean(named_row_problems(rows, texts))


def test_headless_claude_runs_appear_only_on_not_run_steps(rows):
    problems = []
    for steps in sorted({r.steps for r in rows}):
        path = REPO_ROOT / steps
        problems += headless_problems(steps, path.read_text(encoding="utf-8"))
    assert_clean(problems)


def test_body_templates_keep_the_headings_of_the_create_template():
    templates = SKILL_DIR / "templates"
    bodies = {
        name: (templates / name).read_text(encoding="utf-8")
        for name in ("test-body.md", "parent-body.md")
    }
    assert_clean(
        body_heading_problems(CREATE_TEMPLATE.read_text(encoding="utf-8"), bodies)
    )


# --- the checks fail on damaged copies ---------------------------------------------------


@pytest.fixture
def copy(tmp_path) -> tuple[Path, Path]:
    """A temporary copy of the catalogue and of the step files: (root, catalogue)."""
    root = tmp_path / "repo"
    (root / STEP_DIR).mkdir(parents=True)
    for md in (REPO_ROOT / STEP_DIR).glob("*.md"):
        shutil.copy(md, root / STEP_DIR / md.name)
    catalogue = root / "catalogue.md"
    shutil.copy(CATALOGUE, catalogue)
    return root, catalogue


def edit(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert text.count(old) >= 1, f"{old!r} is not in {path.name}"
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def test_removing_a_covers_name_fails_and_names_the_surface(copy, shipped):
    root, catalogue = copy
    assert_clean(coverage_problems(load_rows(catalogue), shipped))
    edit(catalogue, "cmd:help, ", "")
    problems = coverage_problems(load_rows(catalogue), shipped)
    assert len(problems) == 1
    assert "cmd:help" in problems[0] and FIX in problems[0]


def test_a_covers_name_that_is_not_shipped_or_is_in_two_rows_fails(copy, shipped):
    root, catalogue = copy
    edit(catalogue, "cmd:help, ", "cmd:help, agent:ghost, cmd:swarm-wizard, ")
    text = "\n".join(coverage_problems(load_rows(catalogue), shipped))
    assert "agent:ghost" in text and "cmd:swarm-wizard" in text


def test_removing_a_heading_fails_and_names_the_surface(copy):
    root, catalogue = copy
    rows = load_rows(catalogue)
    assert_clean(heading_problems(rows, root))
    edit(root / STEP_DIR / "G01-routing-help.md", "#### cmd: help\n", "")
    problems = heading_problems(rows, root)
    assert len(problems) == 1
    assert "cmd:help" in problems[0] and "G01" in problems[0] and FIX in problems[0]


def test_a_heading_with_a_trailing_marker_counts_and_a_stray_heading_fails(copy):
    root, catalogue = copy
    rows = load_rows(catalogue)
    step = root / STEP_DIR / "G01-routing-help.md"
    edit(step, "#### cmd: help\n", "#### cmd: help [PERSON]\n")
    assert_clean(heading_problems(rows, root))
    edit(step, "#### cmd: help [PERSON]\n", "#### cmd: help\n\n#### cmd: stray\n")
    assert "cmd:stray" in "\n".join(heading_problems(rows, root))


def test_a_missing_step_file_fails(copy):
    root, catalogue = copy
    (root / STEP_DIR / "G13-research.md").unlink()
    problems = step_file_problems(load_rows(catalogue), root)
    assert problems and "G13-research.md" in problems[0]


def test_a_glob_that_matches_nothing_fails():
    row = Row(
        "G99", "x", [], f"{STEP_DIR}/x.md", ["src/*/nothing-here/**"], "no", "Medium"
    )
    ok = Row("G98", "x", [], f"{STEP_DIR}/x.md", [], "no", "Medium")
    assert path_problems([ok], ["a.py"]) == []
    problems = path_problems([row], ["src/superclaude/cli/main.py"])
    assert problems and "src/*/nothing-here/**" in problems[0]
    assert (
        path_problems(
            [Row("G97", "x", [], "s", ["src/*/cli/m?in.py", "**"], "no", "Medium")],
            ["src/superclaude/cli/main.py"],
        )
        == []
    )


def test_a_pytest_path_that_does_not_exist_fails(copy):
    root, catalogue = copy
    step = root / STEP_DIR / "G13-research.md"
    step.write_text(
        step.read_text(encoding="utf-8")
        + "\nCovered by C1: `tests/skills/test_gone.py`.\n",
        encoding="utf-8",
    )
    problems = pytest_path_problems(load_rows(catalogue), root)
    assert any("tests/skills/test_gone.py" in p for p in problems)


@pytest.mark.parametrize("damage", ["add", "remove", "bad_value"])
def test_the_safety_set_check_fails_when_a_row_is_added_or_removed(copy, damage):
    root, catalogue = copy
    assert_clean(catalogue_problems(load_rows(catalogue)))
    if damage == "add":
        text = catalogue.read_text(encoding="utf-8")
        line = next(ln for ln in text.splitlines() if ln.startswith("| G09 |"))
        catalogue.write_text(
            text.replace(line, line.replace("| no | Medium |", "| yes | Medium |")),
            encoding="utf-8",
        )
        needle = "G09"
    elif damage == "remove":
        text = catalogue.read_text(encoding="utf-8")
        line = next(ln for ln in text.splitlines() if ln.startswith("| U2 |"))
        catalogue.write_text(
            text.replace(line, line.replace("| yes |", "| no |")), encoding="utf-8"
        )
        needle = "U2"
    else:
        edit(catalogue, "| yes | Simple |", "| maybe | Huge |")
        needle = "maybe"
    assert needle in "\n".join(catalogue_problems(load_rows(catalogue)))


def test_a_repeated_row_id_fails(copy):
    root, catalogue = copy
    line = next(
        ln
        for ln in catalogue.read_text(encoding="utf-8").splitlines()
        if ln.startswith("| C1 |")
    )
    with catalogue.open("a", encoding="utf-8") as handle:
        handle.write(line + "\n")
    assert "C1 appears 2 times" in "\n".join(catalogue_problems(load_rows(catalogue)))


def test_a_wrong_complexity_fails(copy):
    root, catalogue = copy
    assert_clean(complexity_problems(load_rows(catalogue), root))
    text = catalogue.read_text(encoding="utf-8")
    line = next(ln for ln in text.splitlines() if ln.startswith("| G13 |"))
    catalogue.write_text(
        text.replace(line, line.replace("| Simple |", "| Complex |")), encoding="utf-8"
    )
    problems = complexity_problems(load_rows(catalogue), root)
    assert problems and "G13" in problems[0]


def test_a_row_id_the_skill_text_names_but_the_catalogue_lacks_fails(rows):
    texts = {"SKILL.md": "Rows `C1`, `U1` to `U3`, `G05C` and `A1` to `A9`."}
    assert named_row_problems(rows, texts) == [
        "SKILL.md names the row A7, which is not in the catalogue",
        "SKILL.md names the row A8, which is not in the catalogue",
        "SKILL.md names the row A9, which is not in the catalogue",
    ]


def test_headless_claude_is_refused_outside_a_not_run_step():
    step = "#### Step 1\n\n**Do:**\n\n```bash\nclaude -p 'x'\n```\n"
    assert headless_problems("f.md", step)
    assert headless_problems("f.md", "#### Step 1\n\nRun claude --print here.\n")
    assert not headless_problems("f.md", step.replace("Step 1", f"Step 1 {NOT_RUN}"))
    stub = "#### Step 7\n\n**Do:**\n\n```bash\nrun\n```\n\n**Expected result:** it prints claude -p x\n"
    assert not headless_problems("f.md", stub)
    assert not headless_problems("f.md", "Use `cp -p` or ~/.claude -p here.\n")


def test_the_body_heading_check_fails_when_a_heading_is_removed(tmp_path):
    create = CREATE_TEMPLATE.read_text(encoding="utf-8")
    body = SKILL_DIR / "templates" / "test-body.md"
    text = body.read_text(encoding="utf-8")
    assert body_heading_problems(create, {"test-body.md": text}) == []
    damaged = tmp_path / "test-body.md"
    damaged.write_text(
        text.replace(headings_of(create)[3] + "\n", ""), encoding="utf-8"
    )
    problems = body_heading_problems(
        create, {"test-body.md": damaged.read_text("utf-8")}
    )
    assert problems and "test-body.md" in problems[0]
