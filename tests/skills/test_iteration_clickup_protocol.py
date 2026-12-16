"""Static tests for the sc-iteration-clickup-protocol skill folder (design section 16 second row, section 17, section 15).

Every check is a function of a skill folder that raises AssertionError, so each negative test copies the folder to a
temporary directory, breaks one thing and asserts that the same checker raises. Nothing here runs the driver or touches
the network or ClickUp. The driver, the library and the guards are tested in tests/skills/iteration_clickup/.
"""

from __future__ import annotations

import ast
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections.abc import Iterator
from pathlib import Path

import pytest

from tests.skills.test_coordinator_protocol import (
    ORCA_START_RE,
    WRITE_VERB_RE,
    check_templates_stub_first,
)
from tests.skills.test_iteration_plan_protocol import (
    DENY_BRANCHES,
    DENY_NAMES,
    _files,
    _frontmatter,
    _rel,
    _section,
    _table_rows,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = (
    REPO_ROOT / "src" / "superclaude" / "skills" / "sc-iteration-clickup-protocol"
)
TD = REPO_ROOT / "tests" / "skills" / "iteration_clickup"

SKILL_NAME = "sc:iteration-clickup-protocol"
ALLOWED_TOOLS = "Read, Bash(uv run --no-project python *), Task, Agent"
# The headings every protocol SKILL.md has (the closeout test checks the same three). No test limits the length of a skill text file.
REQUIRED_HEADINGS = ["Error handling", "Will Do", "Will Not Do"]

# The named templates of design section 4: class A, class P and class B.
TEMPLATES_A = ["templates/record.md", "templates/texts.md"]
TEMPLATES_P = ["templates/prompts/prompt-clickup-text.md"]
TEMPLATES_B = [
    f"templates/build/{name}"
    for name in (
        "item-parent.md",
        "item-subtask.md",
        "preview.md",
        "rollover.md",
        "handmade.md",
        "close-comment.md",
        "parent-close-comment.md",
        "receipt.json",
        "result.md",
        "status.md",
        "probe-results.md",
    )
]
TEMPLATES = sorted(TEMPLATES_A + TEMPLATES_P + TEMPLATES_B)

# The marker sets of the two item templates, from design section 15 (the table of markers).
ITEM_MARKERS = {
    "item-parent.md": {
        "ITEM_PREFIX", "ITERATION", "FEATURE", "STATUS", "PRIORITY", "TAGS",
        "DEPARTMENT", "DUE", "WHAT_WHY", "ISSUE_COUNT", "ISSUES_WORD",
        "PERSON_COUNTS", "SYNC_REFERENCE",
    },
    "item-subtask.md": {
        "PERSON", "ITERATION", "FEATURE", "PARENT", "ISSUE_COUNT", "ISSUES_WORD",
        "STATUS", "PRIORITY", "TAGS", "DEPARTMENT", "DUE", "WHAT_WHY",
        "ISSUE_LINES", "ACCEPTANCE_LINES", "SYNC_REFERENCE",
    },
}  # fmt: skip

CODE_RE = re.compile(r"\bE-CLK(?:-[A-Z]+)+\b")
BRACE_RE = re.compile(r"\{\{([A-Z][A-Z0-9_]*)\}\}")
AT_RE = re.compile(r"@@([A-Z][A-Z0-9_]*)@@")
WIDE_DASH_RE = re.compile("[" + chr(0x2013) + chr(0x2014) + "]")
LONG_DIGITS_RE = re.compile(r"\d{8,}")
UUID_RE = re.compile(
    r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}"
)
# The I-1 literal shapes, built from the shared branch list.
LITERAL_PATTERNS = {
    "a repository after --repo": re.compile(
        r"--repo[ =]+(?![<$\{%\"'\[])[A-Za-z0-9._-]+/[A-Za-z0-9._-]+"
    ),
    "a branch in backticks": re.compile(r"`(?:%s)`" % "|".join(DENY_BRANCHES)),
    "an origin branch": re.compile(r"\borigin/[A-Za-z][\w.-]*"),
}

SOURCE_TREE = "src/superclaude"
# Every evidence string of data/api-surface.json that names a source file, with why it is allowed there:
# it is data (a recorded origin that no agent is told to open), and the file is the issue skill's ClickUp client,
# where the read facts of the rows were first recorded.
EVIDENCE_SOURCES = {
    "src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py": (
        "evidence of a recorded read fact: the issue skill's own ClickUp client"
    ),
}

TOKEN_NAME = "CLICKUP_API_TOKEN"
TOKEN_FILE = "scripts/lib/clickup_api.py"
# The planning skill's names. The first two live only in DEFAULTS of lib/config.py (design 14, DV-R3).
PLAN_AGENT = "iterplan-worker"
PLAN_DRIVER = "sc-iteration-plan-protocol/scripts/iterplan.py"
PLAN_GUARD = "iterplan-worker-guard"
PLAN_POINTERS = "iteration-plan/pointers"
CONFIG_FILE = "scripts/lib/config.py"

OWNER_FILE_RE = re.compile(
    r"(?<!refs/)(?<!templates/build/)\b(?:preview|rollover|handmade)\.md\b"
)
READ_VERB_RE = re.compile(r"\b(?:read|open|cat|view)\b", re.I)
NEGATION_RE = re.compile(r"\b(?:never|not|no|nor|don't|without)\b", re.I)


# -- helpers ---------------------------------------------------------------------


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _skill_md(skill: Path) -> str:
    return _text(skill / "SKILL.md")


def _prose(skill: Path) -> list[Path]:
    """SKILL.md and every ref: the text a session reads as instructions."""
    return [skill / "SKILL.md", *sorted((skill / "refs").glob("*.md"))]


def _scripts(skill: Path) -> list[Path]:
    return sorted((skill / "scripts").rglob("*.py"))


def _script_text(skill: Path) -> str:
    return "\n".join(_text(p) for p in _scripts(skill))


# -- the checkers: headings, name and tools -----------------------------------------


def check_headings(skill: Path) -> None:
    found = re.findall(r"^## (.+)$", _skill_md(skill), re.M)
    missing = [h for h in REQUIRED_HEADINGS if h not in found]
    assert not missing, f"SKILL.md has no heading {missing}"


def check_name_and_tools(skill: Path) -> None:
    front = _frontmatter(_skill_md(skill))
    assert front["name"] == SKILL_NAME, f"name is {front['name']!r}"
    assert front["allowed-tools"] == ALLOWED_TOOLS, (
        f"allowed-tools is {front['allowed-tools']!r}"
    )


# -- the checkers: the Files table equals the folder ---


def _files_table(skill: Path) -> list[list[str]]:
    """The rows of the `## Files of this skill` table of SKILL.md: [paths cell, Loaded or used cell]."""
    section = _section(_skill_md(skill), "## Files of this skill")
    rows = [cells for cells in _table_rows(section) if cells[0] != "Path"]
    for cells in rows:
        assert len(cells) == 2, f"a Files row without two cells: {cells}"
    return rows


def _files_load_rules(skill: Path) -> dict[str, str]:
    """Each path of the Files table with the Loaded or used cell of its row."""
    return {
        path: cells[1]
        for cells in _files_table(skill)
        for path in re.findall(r"`([^`]+)`", cells[0])
    }


def check_file_table(skill: Path) -> None:
    named: set[str] = set()
    for cells in _files_table(skill):
        paths = re.findall(r"`([^`]+)`", cells[0])
        assert paths, f"a Files row names no path: {cells}"
        assert cells[1], f"{paths[0]}: no Loaded or used cell"
        named |= set(paths)
    # Rows hold several backticked paths. The files a run writes are not part of this check.
    on_disk = {_rel(skill, p) for p in _files(skill)} - {"SKILL.md"}
    assert sorted(n for n in named if n not in on_disk) == [], (
        "a file of the table is missing on disk"
    )
    assert sorted(on_disk - named) == [], "a file on disk is not in the table"


def check_template_rows(skill: Path) -> None:
    rows = sorted(n for n in _files_load_rules(skill) if n.startswith("templates/"))
    assert rows == TEMPLATES, f"the table rows are not the named templates: {rows}"
    on_disk = sorted(
        _rel(skill, p)
        for p in _files(skill)
        if p.parts[len(skill.parts)] == "templates"
    )
    assert on_disk == TEMPLATES, (
        f"the templates on disk are not the named templates: {on_disk}"
    )


# -- the checkers: the codes ----------------------------------------------------


def _matrix_rows(skill: Path) -> list[list[str]]:
    """The rows of the table of `## Error handling` in SKILL.md: [scenario, codes, what the session does].

    A missing section raises ValueError (the shared _section uses text.index), not AssertionError."""
    section = _section(_skill_md(skill), "## Error handling")
    rows = [cells for cells in _table_rows(section) if cells[0] != "Scenario"]
    assert rows, "the Error handling section has no table"
    for cells in rows:
        assert len(cells) == 3, f"an Error handling row without three cells: {cells}"
    return rows


def check_error_codes(skill: Path) -> None:
    data = json.loads(_text(skill / "data" / "error-codes.json"))["codes"]
    codes = [c["code"] for c in data]
    assert len(codes) == len(set(codes)), "a code is listed twice in the data"
    # Only the Codes column of the matrix counts: the rule for a stop above it also names a code.
    in_matrix = [
        code for cells in _matrix_rows(skill) for code in CODE_RE.findall(cells[1])
    ]
    assert len(in_matrix) == len(set(in_matrix)), (
        f"a code is in two rows of the matrix: {sorted(c for c in set(in_matrix) if in_matrix.count(c) > 1)}"
    )
    assert set(in_matrix) == set(codes), (
        f"SKILL.md and error-codes.json differ: {sorted(set(in_matrix) ^ set(codes))}"
    )
    seen: set[str] = set()
    for path in [*_prose(skill), *sorted((skill / "templates").rglob("*"))]:
        if path.is_file():
            seen |= set(CODE_RE.findall(_text(path)))
    assert seen <= set(codes), f"a code outside the table: {sorted(seen - set(codes))}"


# -- the checkers: templates -------------------------------------------------------


def check_class_a(skill: Path) -> None:
    """record.md passes the coordinator's stub-first helper; texts.md is its three-header exception."""
    assert sorted(p.name for p in (skill / "templates").glob("*.md")) == sorted(
        Path(t).name for t in TEMPLATES_A
    ), "class A is not the named list"
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "templates").mkdir()
        shutil.copy2(
            skill / "templates" / "record.md", Path(tmp) / "templates" / "record.md"
        )
        check_templates_stub_first(Path(tmp))
    # texts.md is a head and a last line only: the sections are made per item at run time.
    lines = _text(skill / "templates" / "texts.md").splitlines()
    assert lines[0] == "Status: incomplete", "texts.md: first line"
    last = [ln for ln in lines if ln.strip()][-1]
    assert last.startswith("<!--") and 'Status: complete"' in last, (
        "texts.md: no completion instruction on the last line"
    )
    body = "\n".join(lines)
    assert not WIDE_DASH_RE.search(body), "texts.md: a dash"
    assert not re.search(r"(?:^|\s)/(?:home|Users|tmp)/", body), "texts.md: abs path"


def check_class_p(skill: Path) -> None:
    """The class P prompt holds only @@NAME@@ markers, a script fills each, and no @@ is left after filling."""
    folder = skill / "templates" / "prompts"
    assert sorted(p.name for p in folder.iterdir()) == sorted(
        Path(t).name for t in TEMPLATES_P
    ), "class P is not the named list"
    body = _text(folder / "prompt-clickup-text.md")
    names = set(AT_RE.findall(body))
    assert names, "the prompt holds no marker"
    assert "@@" not in AT_RE.sub("", body), "a stray @@"
    assert "{{" not in body and "}}" not in body, "a marker of another class"
    assert "@@" not in AT_RE.sub("filled", body), "an @@ is left after filling"
    scripts = _script_text(skill)
    for name in sorted(names):
        assert f'"{name}"' in scripts, f"nothing fills @@{name}@@"


def check_class_b(skill: Path) -> None:
    """Class B: only {{NAME}} markers, no Status line, and the two item templates hold exactly the design's markers."""
    folder = skill / "templates" / "build"
    for path in sorted(folder.iterdir()):
        body = _text(path)
        assert not re.search(r"^Status:", body, re.M), f"{path.name}: a Status line"
        assert BRACE_RE.search(body), f"{path.name}: no marker"
        rest = BRACE_RE.sub("", body)
        assert "{{" not in rest and "}}" not in rest, (
            f"{path.name}: a marker that is not an upper case {{{{NAME}}}}"
        )
        assert "@@" not in body, f"{path.name}: a marker of another class"
    for name, want in ITEM_MARKERS.items():
        found = set(BRACE_RE.findall(_text(folder / name)))
        assert found == want, (
            f"{name}: markers differ from the design: "
            f"extra {sorted(found - want)}, missing {sorted(want - found)}"
        )


# -- the checkers: text rules ------------------------------------------------------


def check_no_literals(skill: Path) -> None:
    name_re = re.compile(
        r"\b(?:%s)\b" % "|".join(re.escape(n) for n in DENY_NAMES), re.I
    )
    for path in _files(skill):
        rel, body = _rel(skill, path), _text(path)
        hit = name_re.search(body)
        assert not hit, f"{rel}: the name {hit.group(0)!r} of the deny list"
        for label, pattern in LITERAL_PATTERNS.items():
            hit = pattern.search(body)
            assert not hit, f"{rel}: {label}: {hit.group(0)!r}"
        # Code holds numeric limits and format strings; every other file holds no id-shaped value.
        if path.suffix != ".py":
            hit = LONG_DIGITS_RE.search(body)
            assert not hit, f"{rel}: a run of eight or more digits: {hit.group(0)!r}"
            hit = UUID_RE.search(body)
            assert not hit, f"{rel}: a UUID-shaped string: {hit.group(0)!r}"


def check_no_orca_commands(skill: Path) -> None:
    for path in _files(skill):
        assert not ORCA_START_RE.search(_text(path)), (
            f"{_rel(skill, path)}: an orca command"
        )


def check_no_wide_dash_or_write_verb(skill: Path) -> None:
    for path in _files(skill):
        body = _text(path)
        assert not WIDE_DASH_RE.search(body), f"{_rel(skill, path)}: a wide dash"
        hit = WRITE_VERB_RE.search(body)
        assert not hit, f"{_rel(skill, path)}: a git or gh write verb {hit.group(0)!r}"


def _strings(node: object, key: str = "") -> Iterator[tuple[str, str]]:
    if isinstance(node, dict):
        for k, v in node.items():
            yield from _strings(v, k)
    elif isinstance(node, list):
        for v in node:
            yield from _strings(v, key)
    elif isinstance(node, str):
        yield key, node


def check_source_tree_paths(skill: Path) -> None:
    """No src/superclaude path anywhere, except the evidence strings of data/api-surface.json (data, each justified)."""
    for path in _files(skill):
        rel, body = _rel(skill, path), _text(path)
        if SOURCE_TREE not in body:
            continue
        assert rel == "data/api-surface.json", f"{rel}: a {SOURCE_TREE} path"
        for key, value in _strings(json.loads(body)):
            if SOURCE_TREE not in value:
                continue
            assert key == "evidence", f"{rel}: a source path under {key!r}"
            source, _, line = value.partition(":")
            assert source in EVIDENCE_SOURCES and re.fullmatch(r"\d+(?:-\d+)?", line), (
                f"{rel}: an evidence source that is not justified: {value!r}"
            )


def check_no_session_read_of_owner_files(skill: Path) -> None:
    """The text never tells the session to Read preview.md, rollover.md or handmade.md (a run's owner files)."""
    for path in _prose(skill):
        for clause in re.split(r"[.;]\s+|\n", _text(path)):
            for verb in READ_VERB_RE.finditer(clause):
                if NEGATION_RE.search(clause[: verb.start()]):
                    continue
                hit = OWNER_FILE_RE.search(clause[verb.end() :])
                assert not hit, f"{path.name}: tells the session to read {hit.group(0)}"


def check_script_imports(skill: Path) -> None:
    allowed = set(sys.stdlib_module_names) | {"lib"}
    for path in _scripts(skill):
        tree = ast.parse(_text(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                modules = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom):
                modules = ["lib"] if node.level else [node.module or ""]
            else:
                continue
            for module in modules:
                assert module.split(".")[0] in allowed, (
                    f"{_rel(skill, path)}: imports {module!r}, which is neither the standard library nor lib"
                )


def check_token_name(skill: Path) -> None:
    for path in _files(skill):
        rel = _rel(skill, path)
        if rel != TOKEN_FILE:
            assert TOKEN_NAME not in _text(path), f"{rel}: names the token variable"


def _outside_defaults(config_text: str) -> str:
    """The text of lib/config.py without the lines of its DEFAULTS assignment."""
    lines = config_text.splitlines()
    for node in ast.parse(config_text).body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "DEFAULTS" for t in node.targets
        ):
            inside = "\n".join(lines[node.lineno - 1 : node.end_lineno])
            outside = "\n".join(lines[: node.lineno - 1] + lines[node.end_lineno :])
            assert PLAN_AGENT in inside and PLAN_DRIVER in inside, (
                "DEFAULTS no longer holds the planning agent and driver"
            )
            return outside
    raise AssertionError("lib/config.py has no DEFAULTS")


def check_planning_names(skill: Path) -> None:
    for path in _files(skill):
        rel, body = _rel(skill, path), _text(path)
        for word in (PLAN_GUARD, PLAN_POINTERS):
            assert word not in body, f"{rel}: names {word!r}"
        if rel == CONFIG_FILE:
            body = _outside_defaults(body)
        for word in (PLAN_AGENT, PLAN_DRIVER):
            assert word not in body, f"{rel}: names {word!r} outside DEFAULTS"


def check_not_ignored(root: Path, skill: Path) -> None:
    """git check-ignore prints nothing for any file of the skill folder (so a new file is never hidden)."""
    paths = [_rel(root, p) for p in _files(skill)]
    assert paths, "no file in the skill folder"
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    done = subprocess.run(
        ["git", "-c", "core.excludesFile=/dev/null", "-C", str(root)]
        + ["check-ignore", "--no-index", "--stdin"],
        input="\n".join(paths) + "\n",
        capture_output=True,
        text=True,
        env=env,
        timeout=60,
        check=False,
    )
    assert done.returncode in (0, 1), f"git check-ignore failed: {done.stderr.strip()}"
    assert done.stdout.strip() == "", f"hidden by a git ignore rule: {done.stdout}"


# -- positive tests ---------------------------------------------------------------


def test_skill_md_has_its_three_required_headings() -> None:
    check_headings(SKILL_DIR)


def test_protocol_file_name_and_allowed_tools_are_exact() -> None:
    check_name_and_tools(SKILL_DIR)


def test_every_file_is_in_the_table_and_every_listed_file_exists() -> None:
    check_file_table(SKILL_DIR)


def test_the_table_rows_and_the_disk_hold_the_named_templates() -> None:
    check_template_rows(SKILL_DIR)


def test_the_codes_agree_in_the_matrix_and_the_data() -> None:
    check_error_codes(SKILL_DIR)


def test_class_a_templates_are_stub_first() -> None:
    check_class_a(SKILL_DIR)


def test_class_p_prompt_has_no_stray_marker_and_every_name_is_filled() -> None:
    check_class_p(SKILL_DIR)


def test_class_b_templates_have_only_name_markers_and_no_status_line() -> None:
    check_class_b(SKILL_DIR)


def test_no_literal_person_login_id_or_branch_in_the_skill_folder() -> None:
    check_no_literals(SKILL_DIR)


def test_zero_orca_command_starts() -> None:
    check_no_orca_commands(SKILL_DIR)


def test_no_wide_dash_and_no_git_or_gh_write_verb() -> None:
    check_no_wide_dash_or_write_verb(SKILL_DIR)


def test_no_source_tree_path_but_the_justified_evidence_strings() -> None:
    check_source_tree_paths(SKILL_DIR)
    hits = [
        v
        for _, v in _strings(json.loads(_text(SKILL_DIR / "data" / "api-surface.json")))
        if SOURCE_TREE in v
    ]
    assert hits, "the justified hits are gone: shrink EVIDENCE_SOURCES"
    assert {h.partition(":")[0] for h in hits} == set(EVIDENCE_SOURCES)


def test_the_session_is_never_told_to_read_an_owner_file() -> None:
    check_no_session_read_of_owner_files(SKILL_DIR)


def test_every_script_imports_only_the_standard_library_and_lib() -> None:
    check_script_imports(SKILL_DIR)


def test_the_token_variable_is_named_only_in_the_client() -> None:
    check_token_name(SKILL_DIR)


def test_the_planning_skills_names_appear_only_where_the_design_allows() -> None:
    check_planning_names(SKILL_DIR)


def test_no_git_ignore_rule_hides_a_file_of_the_skill() -> None:
    check_not_ignored(REPO_ROOT, SKILL_DIR)


# -- paired negatives: break one thing in a copy, the same checker must raise -------


@pytest.fixture
def copy(tmp_path: Path) -> Path:
    target = tmp_path / "skill"
    shutil.copytree(
        SKILL_DIR, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc")
    )
    return target


def _edit(path: Path, old: str, new: str) -> None:
    text = _text(path)
    assert old in text, f"{old!r} is not in {path.name}"
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def _append(path: Path, line: str) -> None:
    path.write_text(_text(path).rstrip("\n") + "\n" + line + "\n", encoding="utf-8")


# the codes of the data file


def test_a_code_dropped_from_the_data_fails(copy: Path) -> None:
    path = copy / "data" / "error-codes.json"
    data = json.loads(_text(path))
    data["codes"] = data["codes"][:-1]
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(AssertionError, match="differ"):
        check_error_codes(copy)


def test_a_code_added_to_the_data_only_fails(copy: Path) -> None:
    path = copy / "data" / "error-codes.json"
    data = json.loads(_text(path))
    data["codes"].append({**data["codes"][-1], "code": "E-CLK-MADE-UP"})
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(AssertionError, match="differ"):
        check_error_codes(copy)


def test_a_code_outside_the_table_in_a_ref_fails(copy: Path) -> None:
    _append(copy / "refs" / "intake.md", "A stop `E-CLK-MADE-UP` is not in the table.")
    with pytest.raises(AssertionError, match="outside the table"):
        check_error_codes(copy)


# templates


def test_a_class_a_template_that_is_not_a_stub_fails(copy: Path) -> None:
    _edit(copy / "templates" / "record.md", "Status: incomplete", "Status: complete")
    with pytest.raises(AssertionError, match="first line"):
        check_class_a(copy)


def test_a_class_a_template_without_its_fill_marker_fails(copy: Path) -> None:
    _edit(copy / "templates" / "record.md", "<!-- fill -->", "text")
    with pytest.raises(AssertionError, match="placeholder"):
        check_class_a(copy)


def test_texts_stub_without_its_completion_line_fails(copy: Path) -> None:
    path = copy / "templates" / "texts.md"
    path.write_text("Status: incomplete\n", encoding="utf-8")
    with pytest.raises(AssertionError, match="completion instruction"):
        check_class_a(copy)


def test_a_dash_in_the_texts_stub_fails(copy: Path) -> None:
    _edit(
        copy / "templates" / "texts.md",
        "Status: incomplete\n",
        "Status: incomplete\nA pause " + chr(0x2014) + " here.\n",
    )
    with pytest.raises(AssertionError, match="dash"):
        check_class_a(copy)


def test_a_third_class_a_template_fails(copy: Path) -> None:
    shutil.copy2(copy / "templates" / "record.md", copy / "templates" / "extra.md")
    with pytest.raises(AssertionError, match="not the named list"):
        check_class_a(copy)


def test_a_class_p_prompt_with_a_stray_marker_fails(copy: Path) -> None:
    _append(copy / "templates" / "prompts" / "prompt-clickup-text.md", "Stray @@ here.")
    with pytest.raises(AssertionError, match="stray"):
        check_class_p(copy)


def test_a_class_p_prompt_with_a_name_no_script_fills_fails(copy: Path) -> None:
    _append(
        copy / "templates" / "prompts" / "prompt-clickup-text.md",
        "Fill @@GHOST_NAME@@ here.",
    )
    with pytest.raises(AssertionError, match="nothing fills"):
        check_class_p(copy)


def test_a_class_p_prompt_with_a_class_b_marker_fails(copy: Path) -> None:
    _append(
        copy / "templates" / "prompts" / "prompt-clickup-text.md", "A {{NAME}} marker."
    )
    with pytest.raises(AssertionError, match="another class"):
        check_class_p(copy)


def test_a_class_b_template_with_a_status_line_fails(copy: Path) -> None:
    path = copy / "templates" / "build" / "status.md"
    path.write_text("Status: incomplete\n" + _text(path), encoding="utf-8")
    with pytest.raises(AssertionError, match="Status line"):
        check_class_b(copy)


@pytest.mark.parametrize(
    "line", ["{{lower_case}}", "{{RF_PLACEHOLDER:fill}}", "{{ SPACED }}", "@@NAME@@"]
)
def test_a_class_b_template_with_another_marker_shape_fails(
    copy: Path, line: str
) -> None:
    _append(copy / "templates" / "build" / "result.md", line)
    with pytest.raises(AssertionError, match="marker"):
        check_class_b(copy)


def test_a_class_b_template_without_a_marker_fails(copy: Path) -> None:
    (copy / "templates" / "build" / "close-comment.md").write_text(
        "Plain text.\n", encoding="utf-8"
    )
    with pytest.raises(AssertionError, match="no marker"):
        check_class_b(copy)


def test_an_item_template_with_an_extra_marker_fails(copy: Path) -> None:
    _append(copy / "templates" / "build" / "item-parent.md", "{{GHOST_NAME}}")
    with pytest.raises(AssertionError, match="extra"):
        check_class_b(copy)


def test_an_item_template_with_a_marker_missing_fails(copy: Path) -> None:
    _edit(copy / "templates" / "build" / "item-subtask.md", "{{PARENT}}", "a parent")
    with pytest.raises(AssertionError, match="missing"):
        check_class_b(copy)


def test_an_item_template_with_a_misspelt_marker_fails(copy: Path) -> None:
    _edit(copy / "templates" / "build" / "item-subtask.md", "{{DUE}}", "{{DUE_DATE}}")
    with pytest.raises(AssertionError, match="markers differ"):
        check_class_b(copy)


# text rules


@pytest.mark.parametrize(
    "line",
    [
        "Ask Ryan.",
        "Use `integration` as the base.",
        "Fetch origin/main first.",
        "Run a listing with --repo some-org/some-repo now.",
        "The list is 901715162567 today.",
        "The user is 95355439 today.",
        "The task is 7f3c9a10-1b2c-4d5e-8f90-a1b2c3d4e5f6 today.",
    ],
)
def test_a_literal_in_a_ref_fails_the_no_literal_check(copy: Path, line: str) -> None:
    _append(copy / "refs" / "intake.md", line)
    with pytest.raises(AssertionError):
        check_no_literals(copy)


def test_a_name_of_the_deny_list_in_a_script_fails(copy: Path) -> None:
    _append(copy / "scripts" / "lib" / "state.py", "# Ask William about it.")
    with pytest.raises(AssertionError, match="deny list"):
        check_no_literals(copy)


def test_a_list_id_in_a_data_file_fails_and_a_long_number_in_a_script_does_not(
    copy: Path,
) -> None:
    _append(copy / "scripts" / "lib" / "state.py", "LIMIT = 901715162567")
    check_no_literals(copy)
    path = copy / "data" / "vocabulary.json"
    data = json.loads(_text(path))
    data["list_id"] = "901715162567"
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(AssertionError, match="eight or more digits"):
        check_no_literals(copy)


def test_a_variable_repo_argument_passes_the_no_literal_check(copy: Path) -> None:
    _append(copy / "refs" / "intake.md", "Use --repo <repository> and --repo $REPO.")
    check_no_literals(copy)


@pytest.mark.parametrize(
    ("rel", "line"),
    [
        ("refs/intake.md", "Run orca terminal list now."),
        ("SKILL.md", "Then orca worktree create."),
        ("scripts/lib/state.py", "# orca worktree list"),
    ],
)
def test_an_orca_command_fails(copy: Path, rel: str, line: str) -> None:
    _append(copy / rel, line)
    with pytest.raises(AssertionError, match="orca command"):
        check_no_orca_commands(copy)


def test_the_word_orca_in_prose_is_not_a_command(copy: Path) -> None:
    _append(copy / "refs" / "intake.md", "The Orca dispatch preamble marks a worker.")
    check_no_orca_commands(copy)


def test_a_wide_dash_fails(copy: Path) -> None:
    _append(copy / "refs" / "intake.md", "A pause " + chr(0x2013) + " here.")
    with pytest.raises(AssertionError, match="wide dash"):
        check_no_wide_dash_or_write_verb(copy)


@pytest.mark.parametrize(
    "line", ["Then gh " + "api repos now.", "Then gh " + "pr view."]
)
def test_a_gh_write_verb_fails(copy: Path, line: str) -> None:
    _append(copy / "refs" / "intake.md", line)
    with pytest.raises(AssertionError, match="write verb"):
        check_no_wide_dash_or_write_verb(copy)


@pytest.mark.parametrize(
    ("rel", "line"),
    [
        ("refs/intake.md", "Read src/superclaude/skills/x.md first."),
        ("SKILL.md", "See src/superclaude/core/HOW-WE-WORK.md."),
        ("scripts/lib/state.py", "# src/superclaude/skills/x"),
    ],
)
def test_a_source_tree_path_in_the_skill_text_fails(
    copy: Path, rel: str, line: str
) -> None:
    _append(copy / rel, line)
    with pytest.raises(AssertionError, match="src/superclaude path"):
        check_source_tree_paths(copy)


def test_an_evidence_string_naming_another_source_file_fails(copy: Path) -> None:
    _edit(
        copy / "data" / "api-surface.json",
        "src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py:176",
        "src/superclaude/skills/other-skill/scripts/other.py:1",
    )
    with pytest.raises(AssertionError, match="not justified"):
        check_source_tree_paths(copy)


def test_a_source_path_outside_an_evidence_string_fails(copy: Path) -> None:
    path = copy / "data" / "api-surface.json"
    data = json.loads(_text(path))
    data["about"] = "Read src/superclaude/skills/x first."
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(AssertionError, match="source path under 'about'"):
        check_source_tree_paths(copy)


@pytest.mark.parametrize(
    ("rel", "line"),
    [
        ("refs/intake.md", "Read the run's `preview.md` and summarise it."),
        ("refs/intake.md", "Then open `rollover.md` and check it."),
        ("SKILL.md", "Read the run's handmade.md before you answer."),
    ],
)
def test_telling_the_session_to_read_an_owner_file_fails(
    copy: Path, rel: str, line: str
) -> None:
    _append(copy / rel, line)
    with pytest.raises(AssertionError, match="tells the session to read"):
        check_no_session_read_of_owner_files(copy)


def test_a_refusal_and_a_ref_to_read_pass_the_owner_file_check(copy: Path) -> None:
    _append(copy / "refs" / "intake.md", "Never Read the run's `rollover.md`.")
    _append(copy / "refs" / "intake.md", "Read `refs/preview.md` when S4 starts.")
    check_no_session_read_of_owner_files(copy)


@pytest.mark.parametrize(
    ("rel", "line"),
    [
        ("scripts/lib/state.py", "import requests"),
        ("scripts/iterclick.py", "from superclaude.cli import main"),
        ("scripts/lib/journal.py", "import yaml"),
        ("scripts/lib/texts.py", "from other_skill.lib import helper"),
    ],
)
def test_a_third_party_or_sibling_import_fails(copy: Path, rel: str, line: str) -> None:
    _append(copy / rel, line)
    with pytest.raises(AssertionError, match="neither the standard library nor lib"):
        check_script_imports(copy)


def test_an_import_of_the_standard_library_and_of_lib_passes(copy: Path) -> None:
    _append(copy / "scripts" / "lib" / "state.py", "import zoneinfo")
    _append(copy / "scripts" / "iterclick.py", "from lib import state as _state")
    check_script_imports(copy)


@pytest.mark.parametrize(
    "rel",
    ["refs/intake.md", "SKILL.md", "scripts/lib/state.py", "scripts/iterclick.py"],
)
def test_the_token_variable_named_outside_the_client_fails(
    copy: Path, rel: str
) -> None:
    _append(copy / rel, f"# {TOKEN_NAME}")
    with pytest.raises(AssertionError, match="names the token variable"):
        check_token_name(copy)


def test_the_token_variable_named_in_the_client_passes(copy: Path) -> None:
    _append(copy / TOKEN_FILE, f"# {TOKEN_NAME}")
    check_token_name(copy)


@pytest.mark.parametrize(
    ("rel", "line"),
    [
        ("scripts/lib/state.py", f"# {PLAN_AGENT}"),
        ("refs/texts.md", f"The agent is {PLAN_AGENT}."),
        ("scripts/iterclick.py", f"# {PLAN_DRIVER}"),
        ("refs/texts.md", f"The driver is {PLAN_DRIVER}."),
        ("refs/texts.md", f"The guard is {PLAN_GUARD}."),
        ("SKILL.md", f"The folder is {PLAN_POINTERS}."),
        (CONFIG_FILE, f"# {PLAN_AGENT} is also named here"),
        (CONFIG_FILE, f"# {PLAN_POINTERS}"),
    ],
)
def test_a_second_file_naming_the_planning_skill_fails(
    copy: Path, rel: str, line: str
) -> None:
    _append(copy / rel, line)
    with pytest.raises(AssertionError, match="names"):
        check_planning_names(copy)


def test_defaults_that_no_longer_hold_the_planning_names_fail(copy: Path) -> None:
    _edit(copy / CONFIG_FILE, f'"text_worker": "{PLAN_AGENT}"', '"text_worker": "x"')
    with pytest.raises(AssertionError, match="DEFAULTS no longer holds"):
        check_planning_names(copy)


# the git ignore rules


@pytest.fixture
def repo_copy(tmp_path: Path) -> tuple[Path, Path]:
    """A new git repository holding the repository's .gitignore and a copy of the skill folder."""
    root = tmp_path / "repo"
    skill = root / SKILL_DIR.relative_to(REPO_ROOT)
    skill.parent.mkdir(parents=True)
    shutil.copy2(REPO_ROOT / ".gitignore", root / ".gitignore")
    shutil.copytree(
        SKILL_DIR, skill, ignore=shutil.ignore_patterns("__pycache__", "*.pyc")
    )
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    subprocess.run(
        ["git", "init", "-q", str(root)], check=True, env=env, capture_output=True
    )
    return root, skill


def test_the_repository_ignore_file_hides_nothing_in_the_copy(
    repo_copy: tuple[Path, Path],
) -> None:
    check_not_ignored(*repo_copy)


@pytest.mark.parametrize(
    "rule", ["*.json", "templates/", "src/superclaude/skills/*/refs/", "SKILL.md"]
)
def test_an_ignore_rule_that_hides_a_skill_file_fails(
    repo_copy: tuple[Path, Path], rule: str
) -> None:
    root, _ = repo_copy
    _append(root / ".gitignore", rule)
    with pytest.raises(AssertionError, match="hidden by a git ignore rule"):
        check_not_ignored(*repo_copy)
