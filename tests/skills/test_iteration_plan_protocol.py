"""Static structure tests for the sc-iteration-plan-protocol skill and its worker agent.

Every check is a function of a skill folder (or an agent file) that raises AssertionError, so each negative test copies the
folder to a temporary directory, breaks one thing and asserts that the same checker raises. The checks compare the shape of
the skill (layout, tables, codes, names, templates), never the wording of its prose. Nothing here runs the driver or touches
the network. The tests of the driver, the library and the guard are in tests/skills/iteration_plan/ and tests/hooks/.
"""

from __future__ import annotations

import json
import os
import re
import shutil
from pathlib import Path

import pytest
import yaml

from superclaude.cli.install_retired_data import RETIRED_AGENTS
from tests.skills.test_coordinator_protocol import ORCA_START_RE, WRITE_VERB_RE

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
AGENT = REPO_ROOT / "src" / "superclaude" / "agents" / "iterplan-worker.md"
GUARD = (
    REPO_ROOT / "src" / "superclaude" / "hooks" / "scripts" / "iterplan-worker-guard.sh"
)

BUILT_REFS = {
    "intake", "snapshot", "cards", "themes", "links", "select", "assign", "map",
    "review", "approve", "apply", "return-contract",
}  # fmt: skip
GONE_REFS = ("files", "errors")  # the file table and the error table are in SKILL.md
WORKER_TOOLS = ["Read", "Grep", "Glob", "Edit"]
GUARD_COMMAND = "~/.claude/hooks/iterplan-worker-guard.sh"
SKILL_TOOLS = "Read, Write, Edit, Bash, Task, Skill"

# The deny-list fixture: the current team's names live here, never in the skill.
DENY_NAMES = (
    "ryan",
    "clay",
    "william",
    "ironbelly",
    "ironclaude",
    "ironflow",
    "superclaude-org",
)
DENY_BRANCHES = ("integration", "master", "main", "develop")
LITERAL_PATTERNS = {
    "a repository after --repo": re.compile(
        r"--repo[ =]+(?![<$\{%\"'\[])[A-Za-z0-9._-]+/[A-Za-z0-9._-]+"
    ),
    "a branch in backticks": re.compile(r"`(?:%s)`" % "|".join(DENY_BRANCHES)),
    "an origin branch": re.compile(r"\borigin/[A-Za-z][\w.-]*"),
}
FIVE_DIGITS = re.compile(r"(?<![\w.-])\d{5}(?![\w.-])")
E_TOKEN_RE = re.compile(r"\bE-ITER(?:-[A-Z]+)+\b")
SOURCE_TREE_RE = re.compile(r"src/superclaude/|(?:^|[\s`\"'(])/(?:home|Users|tmp)/")
WIDE_DASH_RE = re.compile("[" + chr(0x2013) + chr(0x2014) + "]")
PLACEHOLDER_RE = re.compile(r"\{\{RF_PLACEHOLDER:([a-z][a-z0-9_]*)\}\}")
BRACE_RE = re.compile(r"\{\{([A-Za-z_][A-Za-z0-9_]*)\}\}")
AT_RE = re.compile(r"@@([A-Z][A-Z0-9_]*)@@")
SKILL_PATH_RE = re.compile(
    r"(?:refs|templates|scripts|data)/[A-Za-z0-9_./-]*[A-Za-z0-9_]"
)


# -- helpers ---------------------------------------------------------------------


def _skill_md(skill: Path) -> str:
    return (skill / "SKILL.md").read_text(encoding="utf-8")


def _section(text: str, start: str, end: str | None = "\n## ") -> str:
    head = text.index(start)
    tail = text.index(end, head + len(start)) if end else len(text)
    return text[head:tail]


def _files(skill: Path) -> list[Path]:
    return sorted(
        p
        for p in skill.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"
    )


def _rel(skill: Path, path: Path) -> str:
    return path.relative_to(skill).as_posix()


def _prose(skill: Path) -> list[Path]:
    """SKILL.md and every ref: the text an agent reads as instructions."""
    return [skill / "SKILL.md", *sorted((skill / "refs").glob("*.md"))]


def _frontmatter(text: str) -> dict[str, str]:
    assert text.startswith("---\n"), "no frontmatter"
    head = text[4:].split("\n---\n", 1)[0]
    return {
        k.strip(): v.strip()
        for k, _, v in (ln.partition(":") for ln in head.splitlines())
    }


def _table_rows(text: str) -> list[list[str]]:
    rows = []
    for line in text.splitlines():
        if line.startswith("|") and not re.match(r"^\|[\s:|-]+\|$", line):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows


def _table_of(
    text: str, heading: str, header: list[str], width: int
) -> list[list[str]]:
    """The body rows of the one table under `heading`: the header row must be `header`, every row has `width` nonblank cells."""
    rows = _table_rows(_section(text, heading))
    assert rows, f"no table under {heading}"
    assert rows[0] == header, f"the table under {heading} has the header {rows[0]}"
    body = rows[1:]
    assert body, f"the table under {heading} is empty"
    for cells in body:
        assert len(cells) == width, f"a malformed row under {heading}: {cells}"
        assert all(cells), f"a blank cell under {heading}: {cells}"
    return body


# -- the checkers: layout, SKILL.md and the result block -------------------------


def check_layout(skill: Path) -> None:
    for gone in GONE_REFS:
        assert not (skill / "refs" / f"{gone}.md").exists(), (
            f"refs/{gone}.md must not exist: its table is in SKILL.md"
        )
    refs = {p.stem for p in (skill / "refs").glob("*.md")}
    assert refs == BUILT_REFS, f"refs differ: {sorted(refs ^ BUILT_REFS)}"
    for name in ("scripts/iterplan.py", "scripts/lib/__init__.py"):
        assert (skill / name).is_file(), f"{name} is missing"
    for folder in ("templates/prompts/qa-checks", "templates/build", "data"):
        assert (skill / folder).is_dir(), f"{folder}/ is missing"
    for path in sorted((skill / "refs").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        assert text.startswith("# "), f"{path.name}: no heading"


def check_skill_md(skill: Path) -> None:
    text = _skill_md(skill)
    front = _frontmatter(text)
    assert front["name"] == "sc:iteration-plan-protocol"
    assert front["allowed-tools"] == SKILL_TOOLS
    assert front["description"]
    for heading in (
        "## Inputs",
        "## Rules",
        "## Files of this skill",
        "## Waves",
        "## Return contract",
        "## Error handling",
        "## Will Do",
        "## Will Not Do",
    ):
        assert re.search(rf"^{re.escape(heading)}$", text, re.M), heading
    assert not re.search(r"^#+\s*Activation", text, re.M | re.I), (
        "Activation is in the command"
    )
    installed = "~/.claude/commands/sc/iteration-plan.md"
    assert installed in text, "SKILL.md does not name the installed command path"
    # the installed path holds the project path as a substring, so it is taken out before the project path is looked for
    assert ".claude/commands/sc/iteration-plan.md" in text.replace(installed, ""), (
        "SKILL.md does not name the project command path"
    )


def check_result_block(skill: Path) -> None:
    keys = re.findall(
        r"^\s+(\w+): ",
        (skill / "templates" / "build" / "result.md").read_text(encoding="utf-8"),
        re.M,
    )
    assert keys[0] == "run" and len(keys) == 9, "result.md must hold nine keys"
    skill_block = _section(_skill_md(skill), "## Return contract")
    contract = (skill / "refs" / "return-contract.md").read_text(encoding="utf-8")
    for key in keys:
        assert f"`{key}`" in skill_block, f"SKILL.md does not name the key {key}"
        assert f"| `{key}` |" in contract, (
            f"return-contract.md does not describe the key {key}"
        )
    assert (
        "iteration_plan_return" in skill_block and "iteration_plan_return" in contract
    )


# -- the checkers: tables equal the folder and the data ---------------------------


def check_file_table(skill: Path) -> None:
    text = _skill_md(skill)
    body = _table_of(
        text, "## Files of this skill", ["Path (skill-relative)", "Loaded or used"], 2
    )
    listed = [p for cells in body for p in re.findall(r"`([^`]+)`", cells[0])]
    dup = sorted({p for p in listed if listed.count(p) > 1})
    assert not dup, f"a path is listed twice in the file table: {dup}"
    named = set(listed)
    on_disk = {_rel(skill, p) for p in _files(skill)}
    assert sorted(n for n in named if n not in on_disk) == [], (
        "a file of the table is missing on disk"
    )
    assert sorted(on_disk - named) == [], "a file on disk is not in the table"
    for path in _prose(skill):
        for ref in re.findall(
            r"refs/[A-Za-z0-9_.-]+\.md", path.read_text(encoding="utf-8")
        ):
            assert ref in on_disk, f"{path.name}: names {ref}, which does not exist"
    for path_named in SKILL_PATH_RE.findall(text):
        assert path_named in named, (
            f"SKILL.md names {path_named}, which is not a row of the file table"
        )


def check_error_codes(skill: Path) -> None:
    """The codes of the SKILL.md table and of data/error-codes.json are the same set; no other file names another code."""
    data = json.loads(
        (skill / "data" / "error-codes.json").read_text(encoding="utf-8")
    )["codes"]
    codes = [c["code"] for c in data]
    assert len(codes) == len(set(codes)), "a code is listed twice in error-codes.json"
    body = _table_of(
        _skill_md(skill), "## Error handling", ["Code", "Scenario", "Behavior"], 3
    )
    rows = [cells[0].strip("`") for cells in body]
    assert len(rows) == len(set(rows)), "a code is listed twice in the error table"
    assert set(rows) == set(codes), (
        f"the SKILL.md table and error-codes.json differ: {sorted(set(rows) ^ set(codes))}"
    )
    seen: set[str] = set()
    for path in [*_prose(skill), *sorted((skill / "templates").rglob("*"))]:
        if path.is_file():
            seen |= set(E_TOKEN_RE.findall(path.read_text(encoding="utf-8")))
    assert seen <= set(codes), f"a code outside the table: {sorted(seen - set(codes))}"


# -- the checkers: text rules and names -------------------------------------------


def check_text_rules(skill: Path) -> None:
    for path in _files(skill):
        body = path.read_text(encoding="utf-8")
        rel = _rel(skill, path)
        assert not SOURCE_TREE_RE.search(body), (
            f"{rel}: a source-tree, home or temporary path"
        )
        assert not WIDE_DASH_RE.search(body), f"{rel}: a wide dash"
        assert not ORCA_START_RE.search(body), f"{rel}: an orca command"
    for path in _prose(skill):
        assert not WRITE_VERB_RE.search(path.read_text(encoding="utf-8")), (
            f"{path.name}: a git or gh write verb"
        )


def check_no_literals(skill: Path, names: tuple[str, ...] = DENY_NAMES) -> None:
    name_re = re.compile(r"\b(?:%s)\b" % "|".join(re.escape(n) for n in names), re.I)
    for path in _files(skill):
        rel, body = _rel(skill, path), path.read_text(encoding="utf-8")
        hit = name_re.search(body)
        assert not hit, f"{rel}: the name {hit.group(0)!r} of the deny list"
        for label, pattern in LITERAL_PATTERNS.items():
            hit = pattern.search(body)
            assert not hit, f"{rel}: {label}: {hit.group(0)!r}"
        # Code holds numeric limits (a run of five digits is one); every other file may not hold one.
        if path.suffix != ".py":
            hit = FIVE_DIGITS.search(body)
            assert not hit, f"{rel}: a run of five digits: {hit.group(0)!r}"


# -- the checkers: templates ------------------------------------------------------


def _script_text(skill: Path) -> str:
    return "\n".join(
        p.read_text(encoding="utf-8") for p in sorted((skill / "scripts").rglob("*.py"))
    )


def _filled_by_scripts(name: str, scripts: str) -> bool:
    if f'"{name}"' in scripts:
        return True
    numbered = re.fullmatch(r"([A-Z][A-Z0-9]*)_\d+", name)
    return bool(numbered and f'f"{numbered.group(1)}_{{' in scripts)


def check_templates_stub_first(skill: Path) -> None:
    """Class A (templates/*.md): copied as a stub and filled in place."""
    for path in sorted((skill / "templates").glob("*.md")):
        lines = path.read_text(encoding="utf-8").splitlines()
        body = "\n".join(lines)
        assert lines[0] == "Status: incomplete", f"{path.name}: first line"
        assert PLACEHOLDER_RE.search(body), f"{path.name}: no fill marker"
        assert not AT_RE.search(body) and not BRACE_RE.search(body), (
            f"{path.name}: a marker of another class"
        )
        assert not WIDE_DASH_RE.search(body), f"{path.name}: a dash"
        assert not SOURCE_TREE_RE.search(body), f"{path.name}: abs path"


def check_templates_prompts(skill: Path) -> None:
    """Class P (templates/prompts/*.md): every @@NAME@@ is filled by a script, and no stray @@ is left."""
    scripts = _script_text(skill)
    for path in sorted((skill / "templates" / "prompts").glob("*.md")):
        body = path.read_text(encoding="utf-8")
        assert "@@" not in AT_RE.sub("", body), f"{path.name}: a stray @@"
        assert not PLACEHOLDER_RE.search(body) and not BRACE_RE.search(body), (
            f"{path.name}: a marker of another class"
        )
        for name in set(AT_RE.findall(body)):
            assert _filled_by_scripts(name, scripts), (
                f"{path.name}: nothing fills @@{name}@@"
            )


def check_templates_build(skill: Path) -> None:
    """Class B (templates/build/*.md): no Status line, and every {{NAME}} is a name a script fills."""
    scripts = _script_text(skill)
    for path in sorted((skill / "templates" / "build").glob("*.md")):
        body = path.read_text(encoding="utf-8")
        assert not re.search(r"^Status: ", body, re.M), f"{path.name}: a Status line"
        assert not PLACEHOLDER_RE.search(body) and "@@" not in body, (
            f"{path.name}: a marker of another class"
        )
        for name in set(BRACE_RE.findall(body)):
            assert re.fullmatch(r"[A-Z][A-Z0-9_]*", name), (
                f"{path.name}: {{{{{name}}}}} is not an upper case name"
            )
            assert _filled_by_scripts(name, scripts), (
                f"{path.name}: nothing fills {{{{{name}}}}}"
            )


# -- the checkers: the worker agent -----------------------------------------------


def check_agent(agent: Path, guard: Path = GUARD) -> None:
    text = agent.read_text(encoding="utf-8")
    assert text.startswith("---\n")
    head = text[4:].split("\n---\n", 1)[0]
    front = yaml.safe_load(head)
    assert front["name"] == "iterplan-worker" and front["description"]
    tools = [t.strip() for t in str(front["tools"]).split(",")]
    assert tools == WORKER_TOOLS, f"tools are {tools}"
    assert "permissionMode" not in text, "a permissionMode line"
    assert "model" in front, "no model line"
    declared = front.get("hooks") or {}
    assert list(declared) == ["PreToolUse"], "the guard hook is the only hook"
    (entry,) = declared["PreToolUse"]
    assert entry["matcher"].split("|") == tools, "the matcher must equal the tools"
    (hook,) = entry["hooks"]
    assert hook["type"] == "command" and hook["command"] == GUARD_COMMAND, (
        "the guard command"
    )
    assert hook.get("onFailure") == "block", "the guard must fail closed"
    assert guard.is_file() and os.access(guard, os.X_OK), (
        "the guard script exists and is executable"
    )
    assert "iterplan-worker" not in RETIRED_AGENTS, (
        "the agent is in the installer's retired list"
    )


# -- positive tests ---------------------------------------------------------------


def test_layout() -> None:
    check_layout(SKILL_DIR)


def test_skill_md_frontmatter_headings_and_command_paths() -> None:
    check_skill_md(SKILL_DIR)


def test_result_block_has_its_nine_keys_in_three_places() -> None:
    check_result_block(SKILL_DIR)


def test_every_listed_file_exists_and_every_file_is_listed() -> None:
    check_file_table(SKILL_DIR)


def test_every_error_code_is_in_the_skill_table_and_the_data_and_the_reverse() -> None:
    check_error_codes(SKILL_DIR)


def test_no_source_tree_path_no_wide_dash_no_orca_command_no_write_verb() -> None:
    check_text_rules(SKILL_DIR)


def test_no_literal_of_the_deny_list_in_the_skill_folder() -> None:
    check_no_literals(SKILL_DIR)


def test_class_a_templates_are_stub_first() -> None:
    check_templates_stub_first(SKILL_DIR)


def test_class_p_prompts_have_no_stray_marker_and_every_name_is_filled() -> None:
    check_templates_prompts(SKILL_DIR)


def test_class_b_templates_have_no_status_line_and_every_name_is_filled() -> None:
    check_templates_build(SKILL_DIR)


def test_the_worker_agent_is_confined_by_its_guard() -> None:
    check_agent(AGENT)


# -- paired negatives: break one thing in a copy, the same checker must raise -------


@pytest.fixture
def copy(tmp_path: Path) -> Path:
    target = tmp_path / "skill"
    shutil.copytree(
        SKILL_DIR, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc")
    )
    return target


@pytest.fixture
def agent_copy(tmp_path: Path) -> Path:
    target = tmp_path / "iterplan-worker.md"
    shutil.copy2(AGENT, target)
    return target


def _edit(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text, f"{old!r} is not in {path.name}"
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def _append(path: Path, line: str) -> None:
    path.write_text(
        path.read_text(encoding="utf-8").rstrip("\n") + "\n" + line + "\n",
        encoding="utf-8",
    )


def _drop_row(path: Path, first_cell: str) -> None:
    """Remove the one table row of `path` that starts with `first_cell`."""
    lines = path.read_text(encoding="utf-8").splitlines()
    kept = [ln for ln in lines if not ln.startswith(f"| {first_cell} |")]
    assert len(kept) == len(lines) - 1, f"{first_cell!r} is not exactly one row"
    path.write_text("\n".join(kept) + "\n", encoding="utf-8")


def _row_of(path: Path, first_cell: str) -> str:
    return next(
        ln
        for ln in path.read_text(encoding="utf-8").splitlines()
        if ln.startswith(f"| {first_cell} |")
    )


def _edit_codes(path: Path, keep) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    data["codes"] = [c for c in data["codes"] if keep(c)]
    path.write_text(json.dumps(data), encoding="utf-8")


# layout, SKILL.md, result block


def test_a_deleted_ref_fails_the_layout_and_the_file_table(copy: Path) -> None:
    (copy / "refs" / "select.md").unlink()
    for check in (check_layout, check_file_table):
        with pytest.raises(AssertionError):
            check(copy)


@pytest.mark.parametrize("name", ["handoffs", "publish", "refresh", "dependencies"])
def test_a_ref_that_is_not_built_fails_the_layout(copy: Path, name: str) -> None:
    (copy / "refs" / f"{name}.md").write_text("# back\n", encoding="utf-8")
    with pytest.raises(AssertionError, match="refs differ"):
        check_layout(copy)


@pytest.mark.parametrize("gone", GONE_REFS)
def test_a_ref_that_holds_a_table_again_fails_the_layout(copy: Path, gone: str) -> None:
    (copy / "refs" / f"{gone}.md").write_text("# back\n", encoding="utf-8")
    with pytest.raises(AssertionError, match="must not exist"):
        check_layout(copy)


def test_a_ref_without_a_heading_fails_the_layout(copy: Path) -> None:
    path = copy / "refs" / "select.md"
    path.write_text(
        "No heading.\n" + path.read_text(encoding="utf-8"), encoding="utf-8"
    )
    with pytest.raises(AssertionError, match="no heading"):
        check_layout(copy)


def test_a_missing_driver_fails_the_layout(copy: Path) -> None:
    (copy / "scripts" / "iterplan.py").unlink()
    with pytest.raises(AssertionError, match="is missing"):
        check_layout(copy)


def test_a_changed_tool_list_fails_the_skill_file_check(copy: Path) -> None:
    _edit(copy / "SKILL.md", "Task, Skill", "Task")
    with pytest.raises(AssertionError):
        check_skill_md(copy)


def test_a_missing_heading_fails_the_skill_file_check(copy: Path) -> None:
    _edit(copy / "SKILL.md", "\n## Will Not Do\n", "\n## Will Never Do\n")
    with pytest.raises(AssertionError, match="Will Not Do"):
        check_skill_md(copy)


def test_an_activation_heading_in_the_skill_file_fails(copy: Path) -> None:
    _append(copy / "SKILL.md", "\n## Activation")
    with pytest.raises(AssertionError, match="Activation"):
        check_skill_md(copy)


def test_a_result_template_with_another_key_count_fails(copy: Path) -> None:
    _append(copy / "templates" / "build" / "result.md", "  extra: {{EXTRA}}")
    with pytest.raises(AssertionError, match="nine keys"):
        check_result_block(copy)


# file table


def test_an_unlisted_file_fails_the_file_table(copy: Path) -> None:
    (copy / "data" / "extra.json").write_text("{}", encoding="utf-8")
    with pytest.raises(AssertionError, match="not in the table"):
        check_file_table(copy)


def test_a_listed_file_that_is_gone_fails_the_file_table(copy: Path) -> None:
    (copy / "scripts" / "lib" / "keys.py").unlink()
    with pytest.raises(AssertionError, match="missing on disk"):
        check_file_table(copy)


def test_a_duplicate_file_row_fails_the_file_table(copy: Path) -> None:
    row = _row_of(copy / "SKILL.md", "`templates/team.example.json`")
    _edit(copy / "SKILL.md", row, row + "\n" + row)
    with pytest.raises(AssertionError, match="listed twice"):
        check_file_table(copy)


def test_a_malformed_file_row_fails_the_file_table(copy: Path) -> None:
    row = _row_of(copy / "SKILL.md", "`templates/team.example.json`")
    _edit(copy / "SKILL.md", row, "| `templates/team.example.json` |")
    with pytest.raises(AssertionError, match="malformed row"):
        check_file_table(copy)


def test_a_blank_file_cell_fails_the_file_table(copy: Path) -> None:
    row = _row_of(copy / "SKILL.md", "`templates/team.example.json`")
    _edit(copy / "SKILL.md", row, "| `templates/team.example.json` |  |")
    with pytest.raises(AssertionError, match="blank cell"):
        check_file_table(copy)


def test_a_path_named_in_the_text_that_is_not_a_row_fails_the_file_table(
    copy: Path,
) -> None:
    _append(copy / "SKILL.md", "\nRead data/ghost.json next.")
    with pytest.raises(AssertionError, match="not a row of the file table"):
        check_file_table(copy)


def test_a_ref_named_in_a_ref_that_does_not_exist_fails_the_file_table(
    copy: Path,
) -> None:
    _append(copy / "refs" / "select.md", "See refs/ghost.md for more.")
    with pytest.raises(AssertionError, match="does not exist"):
        check_file_table(copy)


# error codes


def test_an_unlisted_error_code_in_a_ref_fails_the_code_check(copy: Path) -> None:
    _append(copy / "refs" / "select.md", "A stop `E-ITER-MADE-UP` is not in the table.")
    with pytest.raises(AssertionError, match="outside the table"):
        check_error_codes(copy)


def test_an_unlisted_error_code_in_a_template_fails_the_code_check(copy: Path) -> None:
    _append(copy / "templates" / "build" / "status.md", "E-ITER-MADE-UP")
    with pytest.raises(AssertionError, match="outside the table"):
        check_error_codes(copy)


def test_a_code_dropped_from_the_skill_table_fails_the_code_check(copy: Path) -> None:
    _drop_row(copy / "SKILL.md", "`E-ITER-WATCH-NOT-READY`")
    with pytest.raises(AssertionError, match="SKILL.md table and error-codes.json"):
        check_error_codes(copy)


def test_a_code_dropped_from_the_data_fails_the_code_check(copy: Path) -> None:
    _edit_codes(
        copy / "data" / "error-codes.json",
        lambda c: c["code"] != "E-ITER-WATCH-NOT-READY",
    )
    with pytest.raises(AssertionError, match="SKILL.md table and error-codes.json"):
        check_error_codes(copy)


def test_the_usage_code_dropped_from_the_skill_table_fails_the_code_check(
    copy: Path,
) -> None:
    """`E-ITER-USAGE` is raised by the driver on every usage error; it must stay in both places."""
    _drop_row(copy / "SKILL.md", "`E-ITER-USAGE`")
    with pytest.raises(AssertionError, match="SKILL.md table and error-codes.json"):
        check_error_codes(copy)


def test_the_usage_code_dropped_from_the_data_fails_the_code_check(copy: Path) -> None:
    _edit_codes(
        copy / "data" / "error-codes.json", lambda c: c["code"] != "E-ITER-USAGE"
    )
    with pytest.raises(AssertionError, match="SKILL.md table and error-codes.json"):
        check_error_codes(copy)


def test_a_duplicate_error_row_fails_the_code_check(copy: Path) -> None:
    row = _row_of(copy / "SKILL.md", "`E-ITER-WRITER`")
    _edit(copy / "SKILL.md", row, row + "\n" + row)
    with pytest.raises(AssertionError, match="listed twice in the error table"):
        check_error_codes(copy)


def test_a_malformed_error_row_fails_the_code_check(copy: Path) -> None:
    row = _row_of(copy / "SKILL.md", "`E-ITER-WRITER`")
    _edit(copy / "SKILL.md", row, row.rsplit(" | ", 1)[0] + " |")
    with pytest.raises(AssertionError, match="malformed row"):
        check_error_codes(copy)


def test_a_blank_error_cell_fails_the_code_check(copy: Path) -> None:
    row = _row_of(copy / "SKILL.md", "`E-ITER-WRITER`")
    _edit(copy / "SKILL.md", row, row.rsplit(" | ", 1)[0] + " |  |")
    with pytest.raises(AssertionError, match="blank cell"):
        check_error_codes(copy)


def test_an_error_table_with_another_header_fails_the_code_check(copy: Path) -> None:
    _edit(
        copy / "SKILL.md", "| Code | Scenario | Behavior |", "| Code | Why | Effect |"
    )
    with pytest.raises(AssertionError, match="header"):
        check_error_codes(copy)


def test_a_duplicate_code_in_the_data_fails_the_code_check(copy: Path) -> None:
    path = copy / "data" / "error-codes.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["codes"].append(dict(data["codes"][0]))
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(AssertionError, match="listed twice in error-codes.json"):
        check_error_codes(copy)


# text rules and names


@pytest.mark.parametrize(
    "line",
    [
        "Read src/superclaude/skills/x.md first.",
        "Open /home/someone/file.",
        "Write to /tmp/out.",
        "Run orca terminal list now.",
        "Then git push the branch.",
    ],
)
def test_a_forbidden_text_in_a_ref_fails_the_text_rules(copy: Path, line: str) -> None:
    _append(copy / "refs" / "select.md", line)
    with pytest.raises(AssertionError):
        check_text_rules(copy)


def test_a_wide_dash_in_a_ref_fails_the_text_rules(copy: Path) -> None:
    _append(copy / "refs" / "select.md", "A pause " + chr(0x2014) + " here.")
    with pytest.raises(AssertionError, match="wide dash"):
        check_text_rules(copy)


def test_a_wide_dash_in_the_skill_file_fails_the_text_rules(copy: Path) -> None:
    _append(copy / "SKILL.md", "A range 1" + chr(0x2013) + "2 here.")
    with pytest.raises(AssertionError, match="wide dash"):
        check_text_rules(copy)


def test_an_orca_command_in_a_script_fails_the_text_rules(copy: Path) -> None:
    _append(copy / "scripts" / "lib" / "keys.py", "# orca worktree list")
    with pytest.raises(AssertionError, match="orca command"):
        check_text_rules(copy)


@pytest.mark.parametrize(
    "line",
    [
        "Ask Ryan.",
        "Use `integration` as the base.",
        "Fetch origin/main first.",
        "Run gh issue list --repo some-org/some-repo now.",
        "Project 12345 is the board.",
    ],
)
def test_a_literal_in_a_ref_fails_the_no_literal_check(copy: Path, line: str) -> None:
    _append(copy / "refs" / "select.md", line)
    with pytest.raises(AssertionError):
        check_no_literals(copy)


def test_a_deny_listed_name_in_a_template_fails_the_no_literal_check(
    copy: Path,
) -> None:
    _append(copy / "templates" / "prompts" / "prompt-card.md", "Ask William.")
    with pytest.raises(AssertionError, match="deny list"):
        check_no_literals(copy)


def test_a_variable_repo_argument_passes_the_no_literal_check(copy: Path) -> None:
    _append(
        copy / "refs" / "select.md",
        "Run gh issue list --repo <repository> and --repo $REPO.",
    )
    check_no_literals(copy)


# templates


def test_a_class_a_template_that_is_not_stub_first_fails(copy: Path) -> None:
    _edit(copy / "templates" / "record.md", "Status: incomplete", "Status: complete")
    with pytest.raises(AssertionError, match="first line"):
        check_templates_stub_first(copy)


def test_a_class_a_template_with_no_fill_marker_fails(copy: Path) -> None:
    path = copy / "templates" / "record.md"
    path.write_text(
        PLACEHOLDER_RE.sub("text", path.read_text(encoding="utf-8")), encoding="utf-8"
    )
    with pytest.raises(AssertionError, match="no fill marker"):
        check_templates_stub_first(copy)


def test_a_class_p_prompt_with_a_stray_marker_fails(copy: Path) -> None:
    _append(copy / "templates" / "prompts" / "prompt-card.md", "A stray @@ is left.")
    with pytest.raises(AssertionError, match="stray"):
        check_templates_prompts(copy)


def test_a_class_p_prompt_with_a_name_no_script_fills_fails(copy: Path) -> None:
    _append(
        copy / "templates" / "prompts" / "prompt-card.md", "Fill @@GHOST_NAME@@ here."
    )
    with pytest.raises(AssertionError, match="nothing fills"):
        check_templates_prompts(copy)


def test_a_class_b_template_with_a_status_line_fails(copy: Path) -> None:
    path = copy / "templates" / "build" / "status.md"
    path.write_text(
        "Status: incomplete\n" + path.read_text(encoding="utf-8"), encoding="utf-8"
    )
    with pytest.raises(AssertionError, match="Status line"):
        check_templates_build(copy)


def test_a_class_b_template_with_an_unfilled_name_fails(copy: Path) -> None:
    _append(copy / "templates" / "build" / "result.md", "{{GHOST_NAME}}")
    with pytest.raises(AssertionError, match="nothing fills"):
        check_templates_build(copy)


# the worker agent


def test_an_agent_copy_with_bash_added_fails(agent_copy: Path) -> None:
    _edit(
        agent_copy,
        "tools: Read, Grep, Glob, Edit",
        "tools: Read, Grep, Glob, Edit, Bash",
    )
    with pytest.raises(AssertionError, match="tools are"):
        check_agent(agent_copy)


def test_an_agent_copy_with_a_permission_mode_fails(agent_copy: Path) -> None:
    _edit(agent_copy, "maxTurns: 40", "maxTurns: 40\npermissionMode: bypassPermissions")
    with pytest.raises(AssertionError, match="permissionMode"):
        check_agent(agent_copy)


def test_an_agent_copy_without_the_hook_fails(agent_copy: Path) -> None:
    text = agent_copy.read_text(encoding="utf-8")
    head, rest = text[4:].split("\n---\n", 1)
    kept = head.split("hooks:")[0].rstrip("\n")
    agent_copy.write_text(f"---\n{kept}\n---\n{rest}", encoding="utf-8")
    with pytest.raises(AssertionError, match="guard hook"):
        check_agent(agent_copy)


def test_an_agent_copy_without_on_failure_block_fails(agent_copy: Path) -> None:
    _edit(agent_copy, "          onFailure: block\n", "")
    with pytest.raises(AssertionError, match="fail closed"):
        check_agent(agent_copy)


def test_an_agent_copy_with_another_matcher_fails(agent_copy: Path) -> None:
    _edit(agent_copy, 'matcher: "Read|Grep|Glob|Edit"', 'matcher: "Read|Edit"')
    with pytest.raises(AssertionError, match="matcher"):
        check_agent(agent_copy)


def test_an_agent_copy_with_another_guard_command_fails(agent_copy: Path) -> None:
    _edit(agent_copy, "iterplan-worker-guard.sh", "other-guard.sh")
    with pytest.raises(AssertionError, match="guard command"):
        check_agent(agent_copy)


def test_a_missing_guard_script_fails(tmp_path: Path) -> None:
    with pytest.raises(AssertionError, match="guard script"):
        check_agent(AGENT, tmp_path / "absent.sh")


def test_a_guard_script_that_is_not_executable_fails(tmp_path: Path) -> None:
    guard = tmp_path / "guard.sh"
    shutil.copy2(GUARD, guard)
    guard.chmod(0o644)
    with pytest.raises(AssertionError, match="guard script"):
        check_agent(AGENT, guard)
