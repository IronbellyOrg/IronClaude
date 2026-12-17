"""Ties between the release-prep skill, its ref, the command, the release page and the script.

Each test reads the texts as they are on disk and the script's own tables (LEGS, SHAPE) and
the fake world of tests/release_prep, so a text that promises what the script does not do,
or a page that loses an item the skill names, fails here.
"""

import ast
import re
from pathlib import Path

import pytest

from tests.release_prep.conftest import DEV, World, rp
from tests.release_prep.test_check import FIVE, prep
from tests.release_prep.test_script_rules import SHAPE

ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = ROOT / "src" / "superclaude" / "skills" / "sc-release-prep-protocol"
SKILL = SKILL_DIR / "SKILL.md"
REF = SKILL_DIR / "refs" / "prep-items.md"
COMMAND = ROOT / "src" / "superclaude" / "commands" / "release-prep.md"
PAGE = ROOT / "docs" / "developer-guide" / "release-procedure.md"
WORKER_CONTRACT = ROOT / "tests" / "skills" / "test_worker_contract.py"

CODE = re.compile(r"E-[A-Z]+(?:-[A-Z]+)*")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def flat(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def section(text: str, heading: str, level: str = "##") -> str:
    found = re.search(
        rf"^{level} {re.escape(heading)}[^\n]*\n(.*?)(?=^{level} |\Z)",
        text,
        re.S | re.M,
    )
    assert found, f"no section {heading}"
    return found.group(1)


def wave_line(number: int) -> str:
    waves = section(read(SKILL), "Waves")
    return next(ln for ln in waves.splitlines() if f"**Wave {number}," in ln)


def table_codes() -> set[str]:
    return set(CODE.findall(section(read(SKILL), "Error handling")))


# -- the page and the item titles (R-01) -----------------------------------------------------


def page_item_titles() -> list[str]:
    """The bold run that opens each numbered item of Step 2 of the page."""
    step2 = section(read(PAGE), "Step 2")
    return re.findall(r"^\d+\. \*\*(.+?)\*\*", step2, re.M)


def skill_item_titles() -> list[str]:
    found = re.search(r"by their titles: ([^.]+)\.", wave_line(2))
    assert found, "Wave 2 of the skill does not name the prep items by their titles"
    return [title.strip() for title in found.group(1).split(",")]


def ref_item_titles() -> list[str]:
    part1 = section(read(REF), "Part 1: the items of Step 2")
    return re.findall(r"^### (.+)$", part1, re.M)


def test_every_item_title_of_the_skill_and_the_ref_is_a_bold_item_title_of_step_2():
    skill_titles, ref_titles = skill_item_titles(), ref_item_titles()
    assert skill_titles, "the skill names no prep item"
    assert (
        ref_titles == skill_titles
    )  # the ref has one entry per item, in the same order
    bold = page_item_titles()
    for title in skill_titles:
        assert any(re.match(rf"{re.escape(title)}[.:]", run) for run in bold), (
            f"Step 2 of the page has no bold item titled {title!r}"
        )


# -- the legs of the script (R-01) -----------------------------------------------------------


def test_the_legs_named_in_the_ref_equal_the_legs_of_the_script():
    part2 = section(read(REF), "Part 2: the nine legs of the check")
    assert re.findall(r"^### `(\w+)`$", part2, re.M) == [name for name, _ in rp.LEGS]


# -- the STOPPED line (R-03) -----------------------------------------------------------------


def stopped_shape() -> re.Pattern:
    """The script's own last-line shape, with the word STOPPED and one code field."""
    pattern = SHAPE.pattern
    head = "^RELEASE_PREP "
    assert pattern.startswith(head + "(?P<word>[A-Z_]+)")
    tail = pattern[pattern.rindex(" next: ") :]
    return re.compile(head + "STOPPED code=(?P<code>E-[A-Z]+(?:-[A-Z]+)*)" + tail)


def test_the_stopped_line_of_the_skill_matches_the_script_shape_for_every_code():
    skill = read(SKILL)
    contract = section(skill, "Return contract")
    template = re.search(
        r"`(RELEASE_PREP STOPPED code=<E-\.\.\.> next: [^`]+)`", contract
    )
    assert template, "the Return contract does not give the STOPPED form"
    codes = table_codes()
    assert len(codes) >= 8
    shape = stopped_shape()
    for code in sorted(codes):
        line = re.sub(r"<E-\.\.\.>", code, template.group(1))
        line = re.sub(r"<one sentence>", "stop here and tell the owner", line)
        found = shape.match(line)
        assert found and found.group("code") == code, line
    assert not shape.match("RELEASE_PREP STOPPED code=e-check next: x")
    assert not shape.match("RELEASE_PREP STOPPED next: x")
    # the form is for every code of the table, not for a named few of them
    named = set(CODE.findall(contract))
    assert named in (set(), codes), f"the Return contract names only {sorted(named)}"
    assert "table" in contract
    # and every code of the table is a STOP of the text
    for code in codes:
        assert f"STOP `{code}`" in section(skill, "Error handling"), code


# -- the typed lines and the pins of the worker contract (N-11) ------------------------------


def pinned_lines() -> list[tuple[str, str]]:
    """(verb, line) of every pin of the release-prep skill in test_worker_contract.py."""
    tree = ast.parse(read(WORKER_CONTRACT))
    return [
        (ast.literal_eval(node.elts[1]), ast.literal_eval(node.elts[2]))
        for node in ast.walk(tree)
        if isinstance(node, ast.Tuple)
        and len(node.elts) == 3
        and isinstance(node.elts[0], ast.Name)
        and node.elts[0].id == "_RELEASE_PREP_SKILL"
    ]


def pin_problems(skill_text: str, pins: list[tuple[str, str]]) -> list[str]:
    """What differs between the typed bullets of the skill and the pinned strings."""
    if [verb for verb, _ in pins] != [
        "git add",
        "git commit",
        "git commit",
        "git add",
        "git commit",
    ]:
        return [
            "the pins are not stage, commit, pathspec commit, docs stage, docs commit: "
            f"{pins}"
        ]
    stage, commit, pathspec, docs_stage, docs_commit = (line for _, line in pins)
    lines = [ln.strip() for ln in skill_text.splitlines()]
    problems = [
        f"{name} bullet is not in the skill"
        for name, bullet in (
            ("stage", stage),
            ("commit", commit),
            ("pathspec commit", pathspec),
            ("docs stage", docs_stage),
            ("docs commit", docs_commit),
        )
        if bullet not in lines
    ]
    first_add = next((ln for ln in lines if "git add " in ln), None)
    first_commit = next((ln for ln in lines if "git commit -m" in ln), None)
    if first_add != stage:
        problems.append(
            "the first git add line of the skill is not the pinned stage bullet"
        )
    if first_commit != commit:
        problems.append(
            "the first git commit line of the skill is not the pinned commit bullet"
        )
    if not problems and not (
        lines.index(stage)
        < lines.index(commit)
        < lines.index(pathspec)
        < lines.index(docs_stage)
        < lines.index(docs_commit)
    ):
        problems.append(
            "the stage, commit, pathspec, docs stage and docs commit bullets are out of order"
        )
    return problems


def test_the_stage_commit_and_pathspec_bullets_equal_the_pinned_strings():
    pins, skill = pinned_lines(), read(SKILL)
    assert pin_problems(skill, pins) == []
    # the guard must see a changed bullet: change each one in a copy of the skill
    for _, bullet in pins:
        changed = skill.replace(bullet[2:], bullet[2:] + " --no-verify")
        assert changed != skill
        assert pin_problems(changed, pins), bullet
    # and it must see a changed pin
    moved = [(verb, line.replace("X.Y.Z", "A.B.C")) for verb, line in pins]
    assert pin_problems(skill, moved)


# -- the error table and the command (N-06, R-03) --------------------------------------------

SCENARIOS = {
    "no script line": (r"printed no line", "E-NO-LINE"),
    "refused commit": (r"^The commit exits", "E-COMMIT"),
    "refused docs commit": (r"^The docs commit exits", "E-DOCS-COMMIT"),
    "a docs update that did not finish": (r"^The docs update did not finish", "E-SYNC"),
    "a docs update that changed a protected file": (
        r"^The docs update changed a file prep owns",
        "E-PROTECT",
    ),
    "pr-submit not starting": (r"^pr-submit does not start", "E-SUBMIT"),
    "a failed leg after two repairs": (r"after 2 repairs", "E-CHECK"),
    "bad arguments": (r"^Bad arguments", "E-BAD-ARGS"),
}


def test_the_error_table_has_a_row_for_each_scenario():
    rows = [
        [cell.strip() for cell in ln.strip().strip("|").split("|", 1)]
        for ln in section(read(SKILL), "Error handling").splitlines()
        if ln.startswith("| ") and not ln.startswith("| Scenario")
    ]
    missing = [
        name
        for name, (pattern, code) in SCENARIOS.items()
        if not any(
            re.search(pattern, scenario) and f"STOP `{code}`" in behavior
            for scenario, behavior in rows
        )
    ]
    assert missing == []


def test_the_command_lists_the_same_stop_codes_as_the_skill():
    outputs = section(read(COMMAND), "Outputs")
    assert "RELEASE_PREP STOPPED code=<code> next: <text>" in outputs
    assert set(CODE.findall(outputs)) == table_codes()


# -- what the texts promise and what the script does (N-06, R-01) -----------------------------


@pytest.fixture
def run(monkeypatch, capsys):
    """Run the script against a fake world; return (last line, all output)."""
    world = World()
    monkeypatch.setattr(rp, "_run", world.run)
    monkeypatch.setattr(rp, "_read", lambda path: world.working.get(path))

    def go(*argv):
        rp.main(list(argv))
        out = capsys.readouterr().out
        return out.strip().splitlines()[-1], out

    go.world = world
    return go


def test_the_rerun_sentences_agree_with_the_script(run):
    world = run.world
    # no version, after the merge: the version and the pull request, and no commit sha
    world.at_ref[f"origin/{DEV}"]["CHANGELOG.md"] = (
        "## [Unreleased]\n\n## [6.2.0] - x\n- a\n## [6.1.0]\n"
    )
    world.pr(5, "6.2.0", "MERGED")
    last, _ = run("propose")
    assert last.startswith("RELEASE_PREP PREP_PR_MERGED version=6.2.0 ")
    assert " pr=5" in last and " commit=" not in last
    # a typed version after the merge: the merge commit is checked and its sha printed
    prep(world)
    last, _ = run("check", "6.2.0", "--pr", "7")
    assert last.startswith("RELEASE_PREP PREP_MERGED ") and " commit=" in last
    # the command and the skill say exactly that
    command = flat(read(COMMAND)).lower()
    assert (
        "with the version typed, the rerun after the merge checks the merge commit "
        "and prints the next command with its commit sha"
    ) in command
    assert "with no version it prints the version and pull request number" in command
    waves = section(read(SKILL), "Waves")
    wave1 = flat(waves[waves.index("**Wave 1,") : waves.index("**Wave 2,")])
    assert "the rerun after the merge needs the version typed" in wave1
    assert (
        "only a typed version gets the merge-commit check and the commit sha" in wave1
    )
    assert "give its `version=` and `pr=` values" in wave1


def test_the_skill_routes_a_committed_prep_to_the_docs_update_and_a_synced_one_to_wave_3(
    run,
):
    world = run.world
    changelog = "## [Unreleased]\n\n## [6.2.0] - x\n- a\n"
    world.working["pyproject.toml"] = 'version = "6.2.0"\n'
    world.working["CHANGELOG.md"] = changelog
    world.at_ref["HEAD"] = {
        "pyproject.toml": 'version = "6.2.0"\n',
        "CHANGELOG.md": changelog,
        "docs/releases/v6.2.0.md": "notes\n",
    }
    last, _ = run("propose", "6.2.0")
    assert (
        last.startswith("RELEASE_PREP PREP_IN_PROGRESS ")
        and " state=committed " in last
    )
    wave1 = flat(wave_line(1))
    assert (
        "`PREP_IN_PROGRESS` with `state=committed` (the prep commit exists and the "
        "docs commit does not) and with `state=synced` (both exist): run the check "
        "first"
    ) in wave1
    assert "a failed leg is STOP `E-CHECK`" in wave1
    assert (
        "a pass with `state=committed` goes to the docs update of Wave 2, without a "
        "second prep commit"
    ) in wave1
    assert (
        "a pass with `state=synced` goes to Wave 3, with no second docs update" in wave1
    )
    table = section(read(SKILL), "Error handling")
    row = next(
        ln
        for ln in table.splitlines()
        if ln.startswith("| `PREP_IN_PROGRESS` with `state=committed`")
    )
    assert "run the check" in row and "docs update" in row and "`E-CHECK`" in row
    synced = next(
        ln
        for ln in table.splitlines()
        if ln.startswith("| `PREP_IN_PROGRESS` with `state=synced`")
    )
    assert "Not a stop" in synced and "Wave 3" in synced


def test_the_scope_leg_decides_the_pathspec_commit(run):
    world = run.world
    prep(world)
    world.staged = [".dev/tasks/to-do/x/x.md", *FIVE]
    last, out = run("check", "6.2.0", "--base", f"origin/{DEV}")
    scope = next(ln for ln in out.splitlines() if ln.startswith("CHECK scope"))
    assert scope.startswith("CHECK scope pass")
    assert "task path(s) are staged and must stay out of the prep commit" in scope
    skill = read(SKILL)
    pathspec = pinned_lines()[2][1]
    assert (
        "when `git diff --cached --name-only` lists a path outside those five"
        in pathspec
    )
    assert pathspec[2:] in skill
    table = section(skill, "Error handling")
    assert re.search(
        r"^\| The scope leg says task paths are staged \| .*pathspec line", table, re.M
    )
    assert "pathspec" in section(read(REF), "Part 2: the nine legs of the check")


# -- text-only fixes of the skill and the ref (N-03, N-05, N-09, R-07) ------------------------


def test_the_skill_has_the_extended_metadata_comment_and_no_unused_placeholder():
    skill = read(SKILL)
    comment = re.search(r"<!--(.*?)-->", skill, re.S)
    assert comment, "the skill has no HTML comment"
    assert comment.start() < skill.index("\n# "), "the comment is not before the title"
    for key in ("category:", "complexity:", "mcp-servers:"):
        assert key in comment.group(1), key
    assert "<R>" not in skill  # a placeholder that is defined and never used


def test_wave_3_takes_the_head_branch_from_git_and_stops_on_an_empty_answer():
    wave3 = flat(wave_line(3))
    assert "`<branch>` from `git branch --show-current`" in wave3
    assert re.search(r"empty answer.*STOP `E-SUBMIT`", wave3)


def test_wave_4_says_check_pr_is_the_first_check_of_the_final_content():
    wave4 = flat(wave_line(4))
    assert "check X.Y.Z --pr" in wave4
    assert "is the first check of the final pull request content" in wave4


def test_the_retire_data_repair_runs_the_generator_and_is_never_a_hand_edit():
    leg = flat(section(read(REF), "`source_tags`", "###"))
    assert "run the generator" in leg and "previous release tag" in leg
    assert re.search(r"never edit the tuple or a hash by hand", leg)
    # and the skill itself never tells the model to edit the tuple or a hash
    assert not re.search(
        r"(?i)\b(edit|change|type|write)\b[^.\n]*\b(SOURCE_TAGS|tuple|hash)",
        read(SKILL),
    )


# one distinctive instruction phrase per leg whose repair or stop text has no other content pin
_UNPINNED_LEGS = (
    ("version_format", ("Not repairable by an edit", "type a higher version")),
    ("version_files", ("set the one that differs",)),
    (
        "unreleased_empty",
        ("move every line under it into the", "leave the heading in place"),
    ),
    ("section_ok", ("never copy the older date to pass the leg",)),
    (
        "entries_kept",
        (
            "git show origin/<base>:CHANGELOG.md",
            "Never reword an entry to make the leg pass",
        ),
    ),
    ("tag_absent", ("Not repairable by an edit", "type the next version")),
)


@pytest.mark.parametrize(
    ("leg", "phrases"), _UNPINNED_LEGS, ids=[leg for leg, _ in _UNPINNED_LEGS]
)
def test_each_leg_without_a_content_pin_keeps_its_repair_or_stop_instruction(
    leg, phrases
):
    text = flat(section(read(REF), f"`{leg}`", "###"))
    for phrase in phrases:
        assert phrase in text, f"{leg}: {phrase}"


# -- review round 1 of the part 2 pull request ------------------------------------------------


def test_the_notes_repair_wording_does_not_call_a_subscript_a_placeholder():
    # the script lets `table[key]` pass; the ref must not tell the skill to rewrite it
    assert not rp._NOTES_TOKEN.search("the table[key] and a[b][c]")
    ref = flat(read(REF))
    assert "does not follow a word character or a closing bracket" in ref
    assert "`table[key]` is not a placeholder" in ref


def test_the_page_tells_a_by_hand_reader_the_path_limited_commit():
    page = read(PAGE)
    paths = "pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py"
    after_fence = page.split(
        'git commit -m "chore(release): prepare X.Y.Z"\n   ```', 1
    )[1]
    paragraph = flat(after_fence.split("\n7. ", 1)[0])
    assert "run `git diff --cached --name-only` first" in paragraph
    assert f'`git commit -m "chore(release): prepare X.Y.Z" -- {paths}`' in paragraph


# -- the docs update (issue 1374) --------------------------------------------------------------


def _error_row(start: str) -> str:
    return next(
        ln
        for ln in section(read(SKILL), "Error handling").splitlines()
        if ln.startswith(start)
    )


def test_the_commit_row_says_no_prep_commit_exists_and_the_submit_row_says_both_commits_stay():
    assert "no prep commit exists, so a rerun starts at Wave 2" in _error_row(
        "| The commit exits"
    )
    assert "both commits stay" in _error_row("| pr-submit does not start")


def test_the_ref_scope_paragraph_names_the_docs_check_and_the_docs_commit_paths():
    scope = flat(section(read(REF), "`scope`", "###"))
    assert "the staged paths of the `--docs` check" in scope
    assert "the paths a docs commit of the pull request changed" in scope
    assert "Not repairable by an edit" in scope


def test_the_ref_says_a_failing_docs_check_is_never_repaired_by_prep():
    part2 = flat(section(read(REF), "Part 2: the nine legs of the check"))
    assert (
        "In Wave 2, a failing leg of the `--docs` check is never repaired by prep: it "
        "stops with `E-PROTECT`"
    ) in part2
    # Wave 1 runs the same check on a rerun with docs staged, and there a failed leg is E-CHECK
    assert "a failed leg is `E-CHECK`" in part2
    skill = flat(read(SKILL))
    assert "or the docs check of Wave 2 failed a leg" in skill
