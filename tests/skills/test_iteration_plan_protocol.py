"""Static tests for the sc-iteration-plan-protocol skill and its worker agent (design section 14, rules R4 and R9 to R22).

Every check is a function of a skill folder (or an agent file) that raises AssertionError, so each negative test copies the
folder to a temporary directory, breaks one thing and asserts that the same checker raises. Nothing here runs the driver or
touches the network. The tests of the driver, the library and the guard are in tests/skills/iteration_plan/ and tests/hooks/.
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

MAX_SKILL_LINES = 127
MAX_REF_LINES = 60
MAX_UNBUILT_REF_LINES = 25
UNBUILT_REFS = {"handoffs", "publish", "refresh"}
BUILT_REFS = {
    "intake", "snapshot", "cards", "themes", "dependencies", "links", "select", "assign", "map",
    "review", "approve", "apply", "return-contract", "errors", "files",
}  # fmt: skip
WAVE_NAMES = [str(n) for n in range(14)] + ["R"]
WORKER_TOOLS = ["Read", "Grep", "Glob", "Edit"]
GUARD_COMMAND = "~/.claude/hooks/iterplan-worker-guard.sh"
SKILL_TOOLS = "Read, Write, Edit, Bash, Task, Skill"
# The one place a `Skill` call may be written: the wave 12 publish step and the wave 13 ClickUp step.
SKILL_CALL_FILES = {"refs/publish.md", "refs/return-contract.md"}

# The deny-list fixture of REQ 4.4: the current team's names live here, never in the skill.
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
CHECK_LINE_RE = re.compile(r"^Q-[a-z]+-\d+: (.+)$")
CHECK_KEY_RE = re.compile(r"#\d+|\b[A-Za-z][A-Za-z0-9]*-\d+\b|\b[\w.-]+/[\w.-]+#\d+")
PLACEHOLDER_RE = re.compile(r"\{\{RF_PLACEHOLDER:([a-z][a-z0-9_]*)\}\}")
BRACE_RE = re.compile(r"\{\{([A-Za-z_][A-Za-z0-9_]*)\}\}")
AT_RE = re.compile(r"@@([A-Z][A-Z0-9_]*)@@")
SKILL_WORD_RE = re.compile(r"\bSkill\b")
FIXED_COMMAND_RE = re.compile(r"/sc:(?!iteration-plan\b)[a-z][a-z-]*")
FIXED_SKILL_WORDS = ("pr-submit", "iteration-clickup")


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


def _waves(skill: Path) -> list[dict[str, str]]:
    rows = []
    for cells in _table_rows(_section(_skill_md(skill), "## Waves")):
        if cells[0] in WAVE_NAMES:
            assert len(cells) == 5, f"wave row without five cells: {cells}"
            rows.append(dict(zip(("wave", "name", "ref", "ends", "gate"), cells)))
    return rows


# -- the checkers: layout and size ------------------------------------------------


def check_layout(skill: Path) -> None:
    refs = {p.stem for p in (skill / "refs").glob("*.md")}
    assert refs == BUILT_REFS | UNBUILT_REFS, (
        f"refs differ: {sorted(refs ^ (BUILT_REFS | UNBUILT_REFS))}"
    )
    for name in ("scripts/iterplan.py", "scripts/lib/__init__.py"):
        assert (skill / name).is_file(), f"{name} is missing"
    for folder in ("templates/prompts/qa-checks", "templates/build", "data"):
        assert (skill / folder).is_dir(), f"{folder}/ is missing"
    lines = len(_skill_md(skill).splitlines())
    assert lines <= MAX_SKILL_LINES, f"SKILL.md has {lines} lines"
    for path in sorted((skill / "refs").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        cap = MAX_UNBUILT_REF_LINES if path.stem in UNBUILT_REFS else MAX_REF_LINES
        assert len(text.splitlines()) <= cap, f"{path.name}: more than {cap} lines"
        assert text.startswith("# "), f"{path.name}: no heading"
        if path.stem in UNBUILT_REFS:
            assert "Scaffolding" in text and "not built in this version" in text, (
                f"{path.name}: not declared as scaffolding"
            )


def check_skill_md(skill: Path) -> None:
    text = _skill_md(skill)
    front = _frontmatter(text)
    assert front["name"] == "sc:iteration-plan-protocol"
    assert front["allowed-tools"] == SKILL_TOOLS
    assert front["description"]
    for heading in (
        "## Rules",
        "## Waves",
        "## The four waits",
        "## Error codes",
        "## Result block",
        "## Will Do",
        "## Will Not Do",
    ):
        assert re.search(rf"^{re.escape(heading)}$", text, re.M), heading
    assert not re.search(r"^#+\s*Activation", text, re.M | re.I), (
        "Activation is in the command"
    )
    assert "refs/files.md" in text, "no pointer to the file table"
    assert (
        "~/.claude/commands/sc/iteration-plan.md" in text
        and ".claude/commands/sc/iteration-plan.md" in text
    )


def check_wave_table(skill: Path) -> None:
    rows = _waves(skill)
    assert [r["wave"] for r in rows] == WAVE_NAMES, "waves 0 to 13 and R in order"
    vocab = json.loads((skill / "data" / "vocabulary.json").read_text(encoding="utf-8"))
    assert [int(w) for w in WAVE_NAMES[:-1]] == vocab["waves"]
    for row in rows:
        refs = re.findall(r"refs/[a-z-]+\.md", row["ref"])
        assert refs, f"wave {row['wave']}: no ref"
        for ref in refs:
            assert (skill / ref).is_file(), f"wave {row['wave']}: {ref} is missing"
        assert len(row["ends"]) >= 10, f"wave {row['wave']}: no ending check"
        assert row["gate"], f"wave {row['wave']}: no gate cell"
        unbuilt = row["wave"] == "R" or int(row["wave"]) in vocab["unbuilt_waves"]
        assert ("not built in this version" in row["ends"]) == unbuilt, (
            f"wave {row['wave']}: built and unbuilt rows disagree with data/vocabulary.json"
        )


def check_waits(skill: Path) -> None:
    text = _skill_md(skill)
    waits = [
        ln
        for ln in _section(text, "## The four waits").splitlines()
        if ln.startswith("- ")
    ]
    assert len(waits) == 4, f"{len(waits)} waits, not four"
    for line in waits:
        assert "DECISION NEEDED:" in line, f"a wait without the marker: {line}"
    for name in ("Branch role", "Review cap", "Approval", "Publication hand-off"):
        assert any(w.startswith(f"- {name}") for w in waits), name


def check_result_block(skill: Path) -> None:
    keys = re.findall(
        r"^\s+(\w+): ",
        (skill / "templates" / "build" / "result.md").read_text(encoding="utf-8"),
        re.M,
    )
    assert keys[0] == "run" and len(keys) == 9, "result.md must hold nine keys"
    skill_block = _section(_skill_md(skill), "## Result block")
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
    table = (skill / "refs" / "files.md").read_text(encoding="utf-8")
    named: set[str] = set()
    for cells in _table_rows(table):
        named |= set(re.findall(r"`([^`]+)`", cells[0]))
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


def check_error_codes(skill: Path) -> None:
    data = json.loads(
        (skill / "data" / "error-codes.json").read_text(encoding="utf-8")
    )["codes"]
    codes = [c["code"] for c in data]
    assert len(codes) == len(set(codes)) == 37, f"{len(codes)} codes, not 37"
    in_router = set(E_TOKEN_RE.findall(_section(_skill_md(skill), "## Error codes")))
    assert in_router == set(codes), (
        f"SKILL.md and error-codes.json differ: {sorted(in_router ^ set(codes))}"
    )
    errors_md = (skill / "refs" / "errors.md").read_text(encoding="utf-8")
    rows = {
        c[0].strip("`"): c for c in _table_rows(errors_md) if c[0].startswith("`E-")
    }
    assert set(rows) == set(codes), (
        f"refs/errors.md and error-codes.json differ: {sorted(set(rows) ^ set(codes))}"
    )
    for item in data:
        want = [
            item["code"],
            item["wave"],
            item["when"],
            item["effect"],
            "none" if item["exit"] is None else str(item["exit"]),
        ]
        assert [rows[item["code"]][0].strip("`"), *rows[item["code"]][1:]] == want, (
            f"{item['code']}: a cell differs"
        )
    seen: set[str] = set()
    for path in [*_prose(skill), *sorted((skill / "templates").rglob("*"))]:
        if path.is_file():
            seen |= set(E_TOKEN_RE.findall(path.read_text(encoding="utf-8")))
    assert seen <= set(codes), f"a code outside the table: {sorted(seen - set(codes))}"


# -- the checkers: text rules -----------------------------------------------------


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


def check_skill_calls(skill: Path) -> None:
    """The `Skill` tool is used in exactly two places, the wave 12 publish step and the wave 13 ClickUp step."""
    found: dict[str, int] = {}
    body = _skill_md(skill).split("\n---\n", 1)[1]
    if SKILL_WORD_RE.search(body):
        found["SKILL.md"] = len(SKILL_WORD_RE.findall(body))
    for path in sorted((skill / "refs").glob("*.md")):
        count = len(SKILL_WORD_RE.findall(path.read_text(encoding="utf-8")))
        if count:
            found[_rel(skill, path)] = count
    assert found == {name: 1 for name in SKILL_CALL_FILES}, (
        f"the Skill tool appears in {found}"
    )
    for name in SKILL_CALL_FILES:
        text = (skill / name).read_text(encoding="utf-8")
        assert "not built" in text and "this version" in text, (
            f"{name}: the Skill step does not say it is not built"
        )


def check_no_fixed_names(skill: Path) -> None:
    """No ref or the router fixes a skill or command other than /sc:iteration-plan: the publish and ClickUp skills come from the config."""
    for path in _prose(skill):
        body = path.read_text(encoding="utf-8")
        hit = FIXED_COMMAND_RE.search(body)
        assert not hit, f"{path.name}: a fixed command {hit.group(0)!r}"
        for word in FIXED_SKILL_WORDS:
            assert word not in body, f"{path.name}: the fixed skill name {word!r}"
    config = (skill / "scripts" / "lib" / "config.py").read_text(encoding="utf-8")
    assert "DEFAULT_PUBLISH_SKILL" in config and "DEFAULT_CLICKUP_SKILL" in config, (
        "the defaults live in lib/config.py"
    )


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


def check_qa_checks(skill: Path) -> None:
    """A check line is a rule for a reviewer: it holds no issue key, no count and no name."""
    folder = skill / "templates" / "prompts" / "qa-checks"
    files = sorted(folder.glob("*.txt"))
    assert {p.stem for p in files} == {"links", "plan"}, "the two built targets only"
    name_re = re.compile(r"\b(?:%s)\b" % "|".join(DENY_NAMES), re.I)
    for path in files:
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            match = CHECK_LINE_RE.match(line)
            assert match, f"{path.name}:{number}: not a check line"
            assert line.startswith(f"Q-{path.stem}-"), (
                f"{path.name}:{number}: another target's id"
            )
            text = match.group(1)
            assert not CHECK_KEY_RE.search(text), f"{path.name}:{number}: an issue key"
            assert not re.search(r"\d", text), f"{path.name}:{number}: a count"
            assert not name_re.search(text), f"{path.name}:{number}: a name"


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


def test_layout_and_size_caps() -> None:
    check_layout(SKILL_DIR)


def test_skill_md_frontmatter_headings_and_pointers() -> None:
    check_skill_md(SKILL_DIR)


def test_wave_table_has_fifteen_rows_that_agree_with_the_data() -> None:
    check_wave_table(SKILL_DIR)


def test_four_waits_each_end_with_the_marker() -> None:
    check_waits(SKILL_DIR)


def test_result_block_has_its_nine_keys_in_three_places() -> None:
    check_result_block(SKILL_DIR)


def test_every_listed_file_exists_and_every_file_is_listed() -> None:
    check_file_table(SKILL_DIR)


def test_every_error_code_is_in_the_three_places_and_the_reverse() -> None:
    check_error_codes(SKILL_DIR)


def test_no_source_tree_path_no_wide_dash_no_orca_command_no_write_verb() -> None:
    check_text_rules(SKILL_DIR)


def test_no_literal_of_the_deny_list_in_the_skill_folder() -> None:
    check_no_literals(SKILL_DIR)


def test_skill_tool_is_used_in_two_steps_only() -> None:
    check_skill_calls(SKILL_DIR)


def test_no_ref_fixes_a_skill_or_command_name() -> None:
    check_no_fixed_names(SKILL_DIR)


def test_class_a_templates_are_stub_first() -> None:
    check_templates_stub_first(SKILL_DIR)


def test_class_p_prompts_have_no_stray_marker_and_every_name_is_filled() -> None:
    check_templates_prompts(SKILL_DIR)


def test_class_b_templates_have_no_status_line_and_every_name_is_filled() -> None:
    check_templates_build(SKILL_DIR)


def test_check_lists_hold_no_key_count_or_name() -> None:
    check_qa_checks(SKILL_DIR)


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


def test_a_deleted_ref_fails_layout_file_table_and_wave_table(copy: Path) -> None:
    (copy / "refs" / "select.md").unlink()
    for check in (check_layout, check_file_table, check_wave_table):
        with pytest.raises(AssertionError):
            check(copy)


def test_an_unlisted_file_fails_the_file_table(copy: Path) -> None:
    (copy / "data" / "extra.json").write_text("{}", encoding="utf-8")
    with pytest.raises(AssertionError, match="not in the table"):
        check_file_table(copy)


def test_a_listed_file_that_is_gone_fails_the_file_table(copy: Path) -> None:
    (copy / "scripts" / "lib" / "keys.py").unlink()
    with pytest.raises(AssertionError, match="missing on disk"):
        check_file_table(copy)


def test_a_ref_over_the_cap_fails(copy: Path) -> None:
    _append(copy / "refs" / "cards.md", "\n".join("x" for _ in range(MAX_REF_LINES)))
    with pytest.raises(AssertionError, match="more than 60"):
        check_layout(copy)


def test_an_unbuilt_ref_over_its_cap_fails(copy: Path) -> None:
    _append(
        copy / "refs" / "refresh.md",
        "\n".join("x" for _ in range(MAX_UNBUILT_REF_LINES)),
    )
    with pytest.raises(AssertionError, match="more than 25"):
        check_layout(copy)


def test_a_router_over_127_lines_fails(copy: Path) -> None:
    _append(copy / "SKILL.md", "\n".join("x" for _ in range(MAX_SKILL_LINES)))
    with pytest.raises(AssertionError, match="SKILL.md has"):
        check_layout(copy)


def test_an_unbuilt_ref_that_is_not_declared_as_scaffolding_fails(copy: Path) -> None:
    _edit(copy / "refs" / "handoffs.md", "Scaffolding", "Notes")
    with pytest.raises(AssertionError, match="scaffolding"):
        check_layout(copy)


def test_a_changed_tool_list_fails_the_router_check(copy: Path) -> None:
    _edit(copy / "SKILL.md", "Task, Skill", "Task")
    with pytest.raises(AssertionError):
        check_skill_md(copy)


def test_an_activation_heading_in_the_router_fails(copy: Path) -> None:
    _append(copy / "SKILL.md", "\n## Activation")
    with pytest.raises(AssertionError, match="Activation"):
        check_skill_md(copy)


def test_a_wave_row_with_a_blank_ending_fails(copy: Path) -> None:
    _edit(
        copy / "SKILL.md",
        "| `refs/select.md` | in plus out equals all issues, no closed issue is in |",
        "| `refs/select.md` | x |",
    )
    with pytest.raises(AssertionError, match="no ending check"):
        check_wave_table(copy)


def test_a_built_wave_marked_not_built_fails_the_data_agreement(copy: Path) -> None:
    _edit(
        copy / "SKILL.md",
        "| `refs/select.md` | in plus out",
        "| `refs/select.md` | not built in this version, in plus out",
    )
    with pytest.raises(AssertionError, match="vocabulary"):
        check_wave_table(copy)


def test_a_wait_without_the_marker_fails(copy: Path) -> None:
    _edit(
        copy / "SKILL.md",
        "- Approval (wave 10): the brief is shown. DECISION NEEDED:",
        "- Approval (wave 10): the brief is shown.",
    )
    with pytest.raises(AssertionError, match="marker"):
        check_waits(copy)


def test_a_result_block_key_missing_from_the_ref_fails(copy: Path) -> None:
    _edit(copy / "refs" / "return-contract.md", "| `published` |", "| `printed` |")
    with pytest.raises(AssertionError, match="published"):
        check_result_block(copy)


def test_an_unlisted_error_code_in_a_ref_fails_the_code_check(copy: Path) -> None:
    _append(copy / "refs" / "select.md", "A stop `E-ITER-MADE-UP` is not in the table.")
    with pytest.raises(AssertionError, match="outside the table"):
        check_error_codes(copy)


def test_a_code_dropped_from_the_router_fails_the_code_check(copy: Path) -> None:
    _edit(copy / "SKILL.md", "E-ITER-WATCH-NOT-READY", "")
    with pytest.raises(AssertionError, match="SKILL.md and error-codes.json differ"):
        check_error_codes(copy)


def test_a_changed_cell_in_the_error_table_fails_the_code_check(copy: Path) -> None:
    _edit(
        copy / "refs" / "errors.md",
        "the gh login is not the configured writer",
        "the login is somebody",
    )
    with pytest.raises(AssertionError, match="a cell differs"):
        check_error_codes(copy)


def test_a_code_dropped_from_the_data_fails_the_code_check(copy: Path) -> None:
    path = copy / "data" / "error-codes.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["codes"] = data["codes"][:-1]
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(AssertionError):
        check_error_codes(copy)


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


def test_a_variable_repo_argument_passes_the_no_literal_check(copy: Path) -> None:
    _append(
        copy / "refs" / "select.md",
        "Run gh issue list --repo <repository> and --repo $REPO.",
    )
    check_no_literals(copy)


def test_a_third_skill_call_fails(copy: Path) -> None:
    _append(copy / "refs" / "select.md", "Then call the Skill tool on the next step.")
    with pytest.raises(AssertionError, match="Skill tool appears"):
        check_skill_calls(copy)


def test_a_skill_call_in_the_router_fails(copy: Path) -> None:
    _append(copy / "SKILL.md", "- Call Skill first.")
    with pytest.raises(AssertionError, match="Skill tool appears"):
        check_skill_calls(copy)


def test_a_skill_call_that_is_gone_fails(copy: Path) -> None:
    _edit(copy / "refs" / "publish.md", "`Skill`", "`tool`")
    with pytest.raises(AssertionError, match="Skill tool appears"):
        check_skill_calls(copy)


@pytest.mark.parametrize(
    "line",
    [
        "Then run /sc:pr-submit --monitor 3.",
        "Call the iteration-clickup skill.",
        "Run /sc:closeout when done.",
    ],
)
def test_a_fixed_command_or_skill_name_in_a_ref_fails(copy: Path, line: str) -> None:
    _append(copy / "refs" / "publish.md", line)
    with pytest.raises(AssertionError, match="fixed"):
        check_no_fixed_names(copy)


def test_the_own_command_is_not_a_fixed_name(copy: Path) -> None:
    _append(copy / "refs" / "publish.md", "Run /sc:iteration-plan again.")
    check_no_fixed_names(copy)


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


@pytest.mark.parametrize(
    ("line", "why"),
    [
        ("Q-plan-11: Check that PROJ-42 is open.", "an issue key"),
        ("Q-plan-11: Check the issue #42 is open.", "an issue key"),
        ("Q-plan-11: Check that exactly 3 stories are planned.", "a count"),
        ("Q-plan-11: Ask Ryan whether the story is real.", "a name"),
        ("Check that the story is open.", "not a check line"),
    ],
)
def test_a_check_line_holding_a_key_a_count_or_a_name_fails(
    copy: Path, line: str, why: str
) -> None:
    _append(copy / "templates" / "prompts" / "qa-checks" / "plan.txt", line)
    with pytest.raises(AssertionError, match=why):
        check_qa_checks(copy)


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
