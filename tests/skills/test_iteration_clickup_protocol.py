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
# The headings of SKILL.md, once each and in this order. No test limits the length of a skill text file.
HEADINGS = [
    "Files of this skill",
    "Rules",
    "Steps",
    "The three waits",
    "Result block",
    "Error handling",
    "Will Do",
    "Will Not Do",
]
# The two refs whose steps are not built in this version; each keeps saying so and tells the session to run nothing.
NOT_BUILT_REFS = ["approve", "apply"]
NOT_BUILT_WORDS = "not built in this version"
# The opening words of the rule for a stop, the first paragraph of `## Error handling`.
LEAD_OPENING = "When a block's `stop` is a code of kind `stop`"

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
    assert found == HEADINGS, f"the headings of SKILL.md are {found}, not {HEADINGS}"


def check_name_and_tools(skill: Path) -> None:
    front = _frontmatter(_skill_md(skill))
    assert front["name"] == SKILL_NAME, f"name is {front['name']!r}"
    assert front["allowed-tools"] == ALLOWED_TOOLS, (
        f"allowed-tools is {front['allowed-tools']!r}"
    )


# -- the checkers: the Files table equals the folder, and the Steps table equals the Files table ---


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
    # Rows hold several backticked paths. The run and state files are in refs/files.md and are not part of this check.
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


def _steps_of(text: str) -> set[int]:
    """The step numbers a text names: S4 is {4}, `S6 to S8` is {6, 7, 8}."""
    steps: set[int] = set()
    for found in re.finditer(r"\bS(\d)(?: to S(\d))?", text):
        low = int(found.group(1))
        steps |= set(range(low, int(found.group(2) or low) + 1))
    return steps


def check_steps_refs(skill: Path) -> None:
    """Every ref the Steps table names is a Files row with the same steps; every other ref has its load rule."""
    loads = _files_load_rules(skill)
    by_ref: dict[str, set[int]] = {}
    for cells in _table_rows(_section(_skill_md(skill), "## Steps")):
        if re.fullmatch(r"S\d", cells[0]):
            for ref in re.findall(r"`(refs/[^`]+)`", cells[2]):
                by_ref.setdefault(ref, set()).add(int(cells[0][1:]))
    for ref, steps in sorted(by_ref.items()):
        assert (skill / ref).is_file(), f"{ref}: named in the Steps table, not on disk"
        assert ref in loads, f"{ref}: in the Steps table, not in the Files table"
        assert _steps_of(loads[ref]) == steps, (
            f"{ref}: the steps of the Steps table {sorted(steps)} differ from its Files row {loads[ref]!r}"
        )
    for path in sorted((skill / "refs").glob("*.md")):
        ref = f"refs/{path.name}"
        assert ref in loads, f"{ref}: not in the Files table"
        named = _steps_of(_text(path).splitlines()[0])
        if ref in by_ref:
            assert not named or named == by_ref[ref], (
                f"{ref}: its first line names steps {sorted(named)}, not {sorted(by_ref[ref])}"
            )
        else:
            assert loads[ref].strip(), f"{ref}: no load rule in the Files table"


def check_lead_sentence(skill: Path) -> None:
    """The rule for a stop opens `## Error handling`; the Rules and the Files table name refs/errors.md at any stop."""
    text = _skill_md(skill)
    assert LEAD_OPENING in _section(text, "## Error handling"), "no rule for a stop"
    bullet = next(
        (
            line
            for line in _section(text, "## Rules").splitlines()
            if line.startswith("- Read a ref only when its step starts")
        ),
        "",
    )
    assert "`refs/errors.md` at any stop" in bullet, (
        "the Rules do not name refs/errors.md at any stop"
    )
    assert "any stop" in _files_load_rules(skill).get("refs/errors.md", ""), (
        "the Files row of refs/errors.md does not say any stop"
    )


def check_not_built(skill: Path) -> None:
    """The two scaffold refs keep saying their steps are not built, and tell the session to run no verb."""
    for name in NOT_BUILT_REFS:
        body = _text(skill / "refs" / f"{name}.md")
        assert NOT_BUILT_WORDS in body.splitlines()[0], (
            f"{name}.md: the first line lost the wording {NOT_BUILT_WORDS!r}"
        )
        assert "uv run" not in body and "iterclick.py" not in body, (
            f"{name}.md: tells the session to run a verb"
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
    rows = [
        cells
        for cells in _table_rows(_text(skill / "refs" / "errors.md"))
        if cells[0].startswith("`E-CLK-")
    ]
    in_table = sorted(c[0].strip("`") for c in rows)
    assert in_table == sorted(codes), (
        f"refs/errors.md and error-codes.json differ: {sorted(set(in_table) ^ set(codes))}"
    )
    by_code = {c[0].strip("`"): c for c in rows}
    for item in data:
        want = [
            item["code"],
            "none" if item["exit"] is None else str(item["exit"]),
            item["kind"],
            ", ".join(item["steps"]),
            item["told"],
        ]
        got = [by_code[item["code"]][0].strip("`"), *by_code[item["code"]][1:]]
        assert got == want, f"{item['code']}: a cell differs ({got} against {want})"
    seen: set[str] = set()
    for path in [*_prose(skill), *sorted((skill / "templates").rglob("*"))]:
        if path.is_file():
            seen |= set(CODE_RE.findall(_text(path)))
    assert seen <= set(codes), f"a code outside the table: {sorted(seen - set(codes))}"


def check_codes_named_in_tests(skill: Path, td: Path = TD) -> None:
    codes = [
        c["code"]
        for c in json.loads(_text(skill / "data" / "error-codes.json"))["codes"]
    ]
    bodies = [_text(p) for p in sorted(td.rglob("*.py"))]
    assert bodies, f"no test file under {td.name}"
    # A whole name: E-CLK-WRITE would not count as E-CLK-WRITER.
    unnamed = [
        c
        for c in codes
        if not any(re.search(rf"(?<![\w-]){re.escape(c)}(?![\w-])", b) for b in bodies)
    ]
    assert unnamed == [], f"a code no test file names: {unnamed}"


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


def test_skill_md_has_its_headings_once_each_and_in_order() -> None:
    check_headings(SKILL_DIR)


def test_protocol_file_name_and_allowed_tools_are_exact() -> None:
    check_name_and_tools(SKILL_DIR)


def test_every_file_is_in_the_table_and_every_listed_file_exists() -> None:
    check_file_table(SKILL_DIR)


def test_the_table_rows_and_the_disk_hold_the_named_templates() -> None:
    check_template_rows(SKILL_DIR)


def test_the_steps_table_and_the_files_table_name_the_same_steps() -> None:
    check_steps_refs(SKILL_DIR)


def test_the_codes_agree_in_the_matrix_the_ref_and_the_data() -> None:
    check_error_codes(SKILL_DIR)


def test_the_rule_for_a_stop_and_the_any_stop_load_rule_are_there() -> None:
    check_lead_sentence(SKILL_DIR)


def test_the_two_scaffold_refs_keep_their_not_built_wording() -> None:
    check_not_built(SKILL_DIR)


def test_every_code_is_named_in_a_test_file_of_the_skill_tests() -> None:
    check_codes_named_in_tests(SKILL_DIR)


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


# headings, name and tools


def test_a_long_skill_md_and_long_refs_are_not_a_failure(copy: Path) -> None:
    """No check limits the length of a skill text file."""
    _append(
        copy / "SKILL.md", "\n".join("A sentence that adds length." for _ in range(400))
    )
    _append(copy / "refs" / "read.md", "\n".join("More length." for _ in range(400)))
    check_headings(copy)
    check_file_table(copy)
    check_steps_refs(copy)
    check_error_codes(copy)
    check_lead_sentence(copy)


def test_a_missing_heading_fails(copy: Path) -> None:
    _edit(copy / "SKILL.md", "## The three waits", "The three waits")
    with pytest.raises(AssertionError, match="the headings of SKILL.md"):
        check_headings(copy)


def test_a_second_error_handling_heading_fails(copy: Path) -> None:
    _append(copy / "SKILL.md", "## Error handling")
    with pytest.raises(AssertionError, match="the headings of SKILL.md"):
        check_headings(copy)


def test_two_swapped_headings_fail(copy: Path) -> None:
    _edit(copy / "SKILL.md", "## Rules", "## Temporary")
    _edit(copy / "SKILL.md", "## Steps", "## Rules")
    _edit(copy / "SKILL.md", "## Temporary", "## Steps")
    with pytest.raises(AssertionError, match="the headings of SKILL.md"):
        check_headings(copy)


def test_another_skill_name_fails(copy: Path) -> None:
    _edit(copy / "SKILL.md", f"name: {SKILL_NAME}", "name: sc:iteration-plan-protocol")
    with pytest.raises(AssertionError, match="name is"):
        check_name_and_tools(copy)


@pytest.mark.parametrize(
    "new", ["Read, Bash(uv run --no-project python *), Task", "Read, Bash, Task, Agent"]
)
def test_a_changed_tool_list_fails(copy: Path, new: str) -> None:
    _edit(copy / "SKILL.md", f"allowed-tools: {ALLOWED_TOOLS}", f"allowed-tools: {new}")
    with pytest.raises(AssertionError, match="allowed-tools"):
        check_name_and_tools(copy)


# the file table


def test_an_unlisted_file_fails_the_file_table(copy: Path) -> None:
    (copy / "data" / "extra.json").write_text("{}", encoding="utf-8")
    with pytest.raises(AssertionError, match="not in the table"):
        check_file_table(copy)


def test_a_listed_file_that_is_gone_fails_the_file_table(copy: Path) -> None:
    (copy / "scripts" / "lib" / "journal.py").unlink()
    with pytest.raises(AssertionError, match="missing on disk"):
        check_file_table(copy)


def test_a_file_named_only_in_the_run_file_table_is_not_a_skill_file(
    copy: Path,
) -> None:
    _append(copy / "refs" / "files.md", "| `<run>/extra-run-file.md` | `finish` | x |")
    check_file_table(copy)


def test_an_empty_loaded_or_used_cell_fails_the_file_table(copy: Path) -> None:
    _edit(copy / "SKILL.md", "| `refs/intake.md` | S0 |", "| `refs/intake.md` |  |")
    with pytest.raises(AssertionError, match="no Loaded or used cell"):
        check_file_table(copy)


def test_a_template_not_on_the_named_list_fails_the_template_rows(
    copy: Path,
) -> None:
    (copy / "templates" / "build" / "extra.md").write_text("{{X}}\n", encoding="utf-8")
    _edit(
        copy / "SKILL.md",
        "| `templates/build/probe-results.md` |",
        "| `templates/build/probe-results.md`, `templates/build/extra.md` |",
    )
    check_file_table(copy)
    with pytest.raises(AssertionError, match="not the named templates"):
        check_template_rows(copy)


def test_a_template_row_dropped_from_the_table_fails(copy: Path) -> None:
    _edit(copy / "SKILL.md", "`templates/build/status.md`", "status")
    with pytest.raises(AssertionError):
        check_template_rows(copy)
    with pytest.raises(AssertionError, match="not in the table"):
        check_file_table(copy)


def test_a_template_file_that_is_gone_fails_the_template_rows(copy: Path) -> None:
    (copy / "templates" / "build" / "probe-results.md").unlink()
    with pytest.raises(AssertionError):
        check_template_rows(copy)


# the Steps table against the Files table


def test_a_step_that_names_a_missing_ref_fails(copy: Path) -> None:
    _edit(
        copy / "SKILL.md",
        "| `read` | `refs/read.md` |",
        "| `read` | `refs/missing.md` |",
    )
    with pytest.raises(AssertionError, match="not on disk"):
        check_steps_refs(copy)


def test_a_step_changed_in_one_files_row_fails(copy: Path) -> None:
    _edit(copy / "SKILL.md", "| `refs/read.md` | S1 |", "| `refs/read.md` | S2 |")
    with pytest.raises(AssertionError, match="differ from its Files row"):
        check_steps_refs(copy)


def test_a_step_changed_in_the_first_line_of_a_ref_fails(copy: Path) -> None:
    _edit(copy / "refs" / "read.md", "# S1: read", "# S2: read")
    with pytest.raises(AssertionError, match="its first line names steps"):
        check_steps_refs(copy)


def test_a_ref_without_a_step_row_and_without_a_load_rule_fails(copy: Path) -> None:
    _edit(
        copy / "SKILL.md", "| `refs/errors.md` | any stop |", "| `refs/errors.md` |  |"
    )
    with pytest.raises(AssertionError, match="no load rule"):
        check_steps_refs(copy)


def test_a_ref_missing_from_the_files_table_fails(copy: Path) -> None:
    (copy / "refs" / "extra.md").write_text("# Extra\n", encoding="utf-8")
    with pytest.raises(AssertionError, match="not in the Files table"):
        check_steps_refs(copy)


# the rule for a stop and the scaffold wording


def test_a_missing_rule_for_a_stop_fails(copy: Path) -> None:
    _edit(copy / "SKILL.md", LEAD_OPENING, "When something stops")
    with pytest.raises(AssertionError, match="no rule for a stop"):
        check_lead_sentence(copy)


def test_the_any_stop_words_dropped_from_the_rules_fail(copy: Path) -> None:
    _edit(copy / "SKILL.md", ", and `refs/errors.md` at any stop", "")
    with pytest.raises(AssertionError, match="the Rules do not name"):
        check_lead_sentence(copy)


def test_the_any_stop_words_moved_to_another_rule_fail(copy: Path) -> None:
    _edit(copy / "SKILL.md", ", and `refs/errors.md` at any stop", "")
    _edit(
        copy / "SKILL.md",
        "- Never print, store or pass",
        "- Read `refs/errors.md` at any stop. Never print, store or pass",
    )
    with pytest.raises(AssertionError, match="the Rules do not name"):
        check_lead_sentence(copy)


def test_the_any_stop_words_dropped_from_the_files_row_fail(copy: Path) -> None:
    _edit(
        copy / "SKILL.md",
        "| `refs/errors.md` | any stop |",
        "| `refs/errors.md` | when needed |",
    )
    with pytest.raises(AssertionError, match="does not say any stop"):
        check_lead_sentence(copy)


@pytest.mark.parametrize("name", NOT_BUILT_REFS)
def test_a_scaffold_ref_that_loses_its_not_built_wording_fails(
    copy: Path, name: str
) -> None:
    path = copy / "refs" / f"{name}.md"
    first, _, rest = _text(path).partition("\n")
    path.write_text(
        first.replace(f" ({NOT_BUILT_WORDS})", "") + "\n" + rest, encoding="utf-8"
    )
    with pytest.raises(AssertionError, match="first line lost the wording"):
        check_not_built(copy)


def test_a_scaffold_ref_that_tells_the_session_to_run_a_verb_fails(copy: Path) -> None:
    _append(copy / "refs" / "apply.md", "Run `uv run python iterclick.py apply` now.")
    with pytest.raises(AssertionError, match="tells the session to run a verb"):
        check_not_built(copy)


# the codes


def test_a_code_dropped_from_the_matrix_fails(copy: Path) -> None:
    _edit(copy / "SKILL.md", "E-CLK-DRIFT", "")
    with pytest.raises(AssertionError, match="SKILL.md and error-codes.json differ"):
        check_error_codes(copy)


def test_a_code_listed_in_two_rows_of_the_matrix_fails(copy: Path) -> None:
    _edit(
        copy / "SKILL.md", "`E-CLK-PLAN-SHAPE`,", "`E-CLK-PLAN-SHAPE`, `E-CLK-DRIFT`,"
    )
    with pytest.raises(AssertionError, match="in two rows"):
        check_error_codes(copy)


def test_a_code_named_only_in_the_rule_for_a_stop_does_not_count(copy: Path) -> None:
    # The rule for a stop above the table names E-CLK-NOT-A-PERSON-SESSION; only the Codes column is read.
    _edit(
        copy / "SKILL.md",
        "| The session is a worker run | `E-CLK-NOT-A-PERSON-SESSION` |",
        "| The session is a worker run | none |",
    )
    with pytest.raises(AssertionError, match="SKILL.md and error-codes.json differ"):
        check_error_codes(copy)


def test_a_missing_error_handling_section_raises_value_error(copy: Path) -> None:
    _edit(copy / "SKILL.md", "## Error handling", "## Error notes")
    with pytest.raises(ValueError):
        check_error_codes(copy)


def test_a_code_dropped_from_the_error_table_fails(copy: Path) -> None:
    path = copy / "refs" / "errors.md"
    kept = [ln for ln in _text(path).splitlines() if "`E-CLK-DRIFT`" not in ln]
    path.write_text("\n".join(kept) + "\n", encoding="utf-8")
    with pytest.raises(AssertionError, match="refs/errors.md and error-codes.json"):
        check_error_codes(copy)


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


@pytest.mark.parametrize(
    ("old", "new"),
    [
        ("Another run holds the lock;", "Another run holds a lock;"),
        ("`E-CLK-AUTH` | 4 |", "`E-CLK-AUTH` | 3 |"),
        ("`E-CLK-AUTH` | 4 | stop |", "`E-CLK-AUTH` | 4 | wait |"),
        ("| `E-CLK-AMBIGUOUS` | 5 | wait | S2, S6 |", "| `E-CLK-AMBIGUOUS` | 5 | wait | S2 |"),
        ("`E-CLK-NOT-A-PERSON-SESSION` | none |", "`E-CLK-NOT-A-PERSON-SESSION` | 2 |"),
    ],
)  # fmt: skip
def test_a_changed_cell_in_the_error_table_fails(
    copy: Path, old: str, new: str
) -> None:
    _edit(copy / "refs" / "errors.md", old, new)
    with pytest.raises(AssertionError, match="a cell differs"):
        check_error_codes(copy)


def test_a_code_outside_the_table_in_a_ref_fails(copy: Path) -> None:
    _append(copy / "refs" / "read.md", "A stop `E-CLK-MADE-UP` is not in the table.")
    with pytest.raises(AssertionError, match="outside the table"):
        check_error_codes(copy)


def test_a_code_no_test_file_names_fails(tmp_path: Path) -> None:
    codes = [
        c["code"]
        for c in json.loads(_text(SKILL_DIR / "data" / "error-codes.json"))["codes"]
    ]
    (tmp_path / "test_all.py").write_text(" ".join(codes), encoding="utf-8")
    check_codes_named_in_tests(SKILL_DIR, tmp_path)
    (tmp_path / "test_all.py").write_text(" ".join(codes[1:]), encoding="utf-8")
    with pytest.raises(AssertionError, match=re.escape(codes[0])):
        check_codes_named_in_tests(SKILL_DIR, tmp_path)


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
    _append(copy / "refs" / "read.md", line)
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
    _append(copy / "refs" / "read.md", "Use --repo <repository> and --repo $REPO.")
    check_no_literals(copy)


@pytest.mark.parametrize(
    ("rel", "line"),
    [
        ("refs/read.md", "Run orca terminal list now."),
        ("SKILL.md", "Then orca worktree create."),
        ("scripts/lib/state.py", "# orca worktree list"),
    ],
)
def test_an_orca_command_fails(copy: Path, rel: str, line: str) -> None:
    _append(copy / rel, line)
    with pytest.raises(AssertionError, match="orca command"):
        check_no_orca_commands(copy)


def test_the_word_orca_in_prose_is_not_a_command(copy: Path) -> None:
    _append(copy / "refs" / "read.md", "The Orca dispatch preamble marks a worker.")
    check_no_orca_commands(copy)


def test_a_wide_dash_fails(copy: Path) -> None:
    _append(copy / "refs" / "read.md", "A pause " + chr(0x2013) + " here.")
    with pytest.raises(AssertionError, match="wide dash"):
        check_no_wide_dash_or_write_verb(copy)


@pytest.mark.parametrize(
    "line", ["Then gh " + "api repos now.", "Then gh " + "pr view."]
)
def test_a_gh_write_verb_fails(copy: Path, line: str) -> None:
    _append(copy / "refs" / "read.md", line)
    with pytest.raises(AssertionError, match="write verb"):
        check_no_wide_dash_or_write_verb(copy)


@pytest.mark.parametrize(
    ("rel", "line"),
    [
        ("refs/read.md", "Read src/superclaude/skills/x.md first."),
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
        ("refs/read.md", "Read the run's `preview.md` and summarise it."),
        ("refs/derive.md", "Then open `rollover.md` and check it."),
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
    _append(copy / "refs" / "read.md", "Never Read the run's `rollover.md`.")
    _append(copy / "refs" / "read.md", "Read `refs/preview.md` when S4 starts.")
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
    "rel", ["refs/read.md", "SKILL.md", "scripts/lib/state.py", "scripts/iterclick.py"]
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
