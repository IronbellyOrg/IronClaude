"""Static structure tests for the sc-iteration-plan-protocol skill and its worker agent.

The tests read the real skill folder and compare its shape (frontmatter and headings, files, error codes, names, templates),
never the wording of its prose. Nothing here runs the driver or touches the network. The tests of the driver, the library and
the guard are in tests/skills/iteration_plan/ and tests/hooks/.
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

import yaml

from superclaude.cli.install_retired_data import RETIRED_AGENTS
from tests.skills.test_coordinator_protocol import ORCA_START_RE, WRITE_VERB_RE

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
AGENT = REPO_ROOT / "src" / "superclaude" / "agents" / "iterplan-worker.md"
GUARD = (
    REPO_ROOT / "src" / "superclaude" / "hooks" / "scripts" / "iterplan-worker-guard.sh"
)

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


def _script_text(skill: Path) -> str:
    return "\n".join(
        p.read_text(encoding="utf-8") for p in sorted((skill / "scripts").rglob("*.py"))
    )


def _filled_by_scripts(name: str, scripts: str) -> bool:
    if f'"{name}"' in scripts:
        return True
    numbered = re.fullmatch(r"([A-Z][A-Z0-9]*)_\d+", name)
    return bool(numbered and f'f"{numbered.group(1)}_{{' in scripts)


# -- SKILL.md and the result block ------------------------------------------------


def test_skill_md_frontmatter_headings_and_command_paths() -> None:
    text = _skill_md(SKILL_DIR)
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


def test_result_block_has_its_nine_keys_in_three_places() -> None:
    keys = re.findall(
        r"^\s+(\w+): ",
        (SKILL_DIR / "templates" / "build" / "result.md").read_text(encoding="utf-8"),
        re.M,
    )
    assert keys[0] == "run" and len(keys) == 9, "result.md must hold nine keys"
    skill_block = _section(_skill_md(SKILL_DIR), "## Return contract")
    contract = (SKILL_DIR / "refs" / "return-contract.md").read_text(encoding="utf-8")
    for key in keys:
        assert f"`{key}`" in skill_block, f"SKILL.md does not name the key {key}"
        assert f"| `{key}` |" in contract, (
            f"return-contract.md does not describe the key {key}"
        )
    assert (
        "iteration_plan_return" in skill_block and "iteration_plan_return" in contract
    )


# -- the tables equal the folder and the data -------------------------------------


def test_every_listed_file_exists_and_every_file_is_listed() -> None:
    text = _skill_md(SKILL_DIR)
    body = _table_of(
        text, "## Files of this skill", ["Path (skill-relative)", "Loaded or used"], 2
    )
    listed = [p for cells in body for p in re.findall(r"`([^`]+)`", cells[0])]
    dup = sorted({p for p in listed if listed.count(p) > 1})
    assert not dup, f"a path is listed twice in the file table: {dup}"
    named = set(listed)
    on_disk = {_rel(SKILL_DIR, p) for p in _files(SKILL_DIR)}
    assert sorted(n for n in named if n not in on_disk) == [], (
        "a file of the table is missing on disk"
    )
    assert sorted(on_disk - named) == [], "a file on disk is not in the table"
    for path in _prose(SKILL_DIR):
        for ref in re.findall(
            r"refs/[A-Za-z0-9_.-]+\.md", path.read_text(encoding="utf-8")
        ):
            assert ref in on_disk, f"{path.name}: names {ref}, which does not exist"
    for path_named in SKILL_PATH_RE.findall(text):
        assert path_named in named, (
            f"SKILL.md names {path_named}, which is not a row of the file table"
        )


def test_every_error_code_is_in_the_skill_table_and_the_data_and_the_reverse() -> None:
    """The codes of the SKILL.md table and of data/error-codes.json are the same set; no other file names another code."""
    data = json.loads(
        (SKILL_DIR / "data" / "error-codes.json").read_text(encoding="utf-8")
    )["codes"]
    codes = [c["code"] for c in data]
    assert len(codes) == len(set(codes)), "a code is listed twice in error-codes.json"
    body = _table_of(
        _skill_md(SKILL_DIR), "## Error handling", ["Code", "Scenario", "Behavior"], 3
    )
    rows = [cells[0].strip("`") for cells in body]
    assert len(rows) == len(set(rows)), "a code is listed twice in the error table"
    assert set(rows) == set(codes), (
        f"the SKILL.md table and error-codes.json differ: {sorted(set(rows) ^ set(codes))}"
    )
    seen: set[str] = set()
    for path in [*_prose(SKILL_DIR), *sorted((SKILL_DIR / "templates").rglob("*"))]:
        if path.is_file():
            seen |= set(E_TOKEN_RE.findall(path.read_text(encoding="utf-8")))
    assert seen <= set(codes), f"a code outside the table: {sorted(seen - set(codes))}"


LIVE_CODES = ("E-ITER-LIVE-DRIFT", "E-ITER-LIVE-STALE")
WHAT_ANSWERS_A_DRIFT = (
    "a rebuild of the map that changes the file",
    "a ruling for a story of the drift",
)


def test_the_data_file_names_the_drift_that_nothing_has_answered_for_both_live_codes() -> (
    None
):
    data = json.loads(
        (SKILL_DIR / "data" / "error-codes.json").read_text(encoding="utf-8")
    )["codes"]
    when = {c["code"]: c["when"] for c in data}
    for code in LIVE_CODES:
        assert "drift that nothing has answered" in when[code], code
        for phrase in WHAT_ANSWERS_A_DRIFT:
            assert phrase in when[code], f"{code}: {phrase}"


def test_the_skill_table_says_a_rebuild_must_change_the_map_file_to_answer_a_drift() -> (
    None
):
    body = _table_of(
        _skill_md(SKILL_DIR), "## Error handling", ["Code", "Scenario", "Behavior"], 3
    )
    rows = {cells[0].strip("`"): " ".join(cells) for cells in body}
    for code in LIVE_CODES:
        for phrase in WHAT_ANSWERS_A_DRIFT:
            assert phrase in rows[code], f"{code}: {phrase}"


def test_the_design_page_does_not_tell_what_the_code_no_longer_does() -> None:
    # DV15 lists where the code differs from the requirements; two of its items described behaviour that later fixes removed
    page = (REPO_ROOT / "docs" / "designs" / "sc-iteration-plan.md").read_text(
        encoding="utf-8"
    )
    assert "its candidate check never runs" not in page  # `ruling add` runs it
    assert "from `ongoing.tsv` only" not in page  # a rebuild reads the live projection
    # a story that left the plan after a live read keeps its last row, so "the stories the last live read covers" is not the rule
    assert "the stories the last live read covers" not in page
    assert (
        "a rebuild reads the picked-up mark of `live/plan-facts.tsv` for every story "
        "that has a row there (a story that left the plan after a live read keeps its "
        "last row), and the one of `ongoing.tsv` for the rest" in page
    )


# -- text rules and names ---------------------------------------------------------


def test_no_source_tree_path_no_wide_dash_no_orca_command_no_write_verb() -> None:
    for path in _files(SKILL_DIR):
        body = path.read_text(encoding="utf-8")
        rel = _rel(SKILL_DIR, path)
        assert not SOURCE_TREE_RE.search(body), (
            f"{rel}: a source-tree, home or temporary path"
        )
        assert not WIDE_DASH_RE.search(body), f"{rel}: a wide dash"
        assert not ORCA_START_RE.search(body), f"{rel}: an orca command"
    for path in _prose(SKILL_DIR):
        assert not WRITE_VERB_RE.search(path.read_text(encoding="utf-8")), (
            f"{path.name}: a git or gh write verb"
        )


def test_no_literal_of_the_deny_list_in_the_skill_folder() -> None:
    name_re = re.compile(
        r"\b(?:%s)\b" % "|".join(re.escape(n) for n in DENY_NAMES), re.I
    )
    for path in _files(SKILL_DIR):
        rel, body = _rel(SKILL_DIR, path), path.read_text(encoding="utf-8")
        hit = name_re.search(body)
        assert not hit, f"{rel}: the name {hit.group(0)!r} of the deny list"
        for label, pattern in LITERAL_PATTERNS.items():
            hit = pattern.search(body)
            assert not hit, f"{rel}: {label}: {hit.group(0)!r}"
        # Code holds numeric limits (a run of five digits is one); every other file may not hold one.
        if path.suffix != ".py":
            hit = FIVE_DIGITS.search(body)
            assert not hit, f"{rel}: a run of five digits: {hit.group(0)!r}"


# -- templates --------------------------------------------------------------------


def test_class_a_templates_are_stub_first() -> None:
    """Class A (templates/*.md): copied as a stub and filled in place."""
    for path in sorted((SKILL_DIR / "templates").glob("*.md")):
        lines = path.read_text(encoding="utf-8").splitlines()
        body = "\n".join(lines)
        assert lines[0] == "Status: incomplete", f"{path.name}: first line"
        assert PLACEHOLDER_RE.search(body), f"{path.name}: no fill marker"
        assert not AT_RE.search(body) and not BRACE_RE.search(body), (
            f"{path.name}: a marker of another class"
        )
        assert not WIDE_DASH_RE.search(body), f"{path.name}: a dash"
        assert not SOURCE_TREE_RE.search(body), f"{path.name}: abs path"


def test_class_p_prompts_have_no_stray_marker_and_every_name_is_filled() -> None:
    """Class P (templates/prompts/*.md): every @@NAME@@ is filled by a script, and no stray @@ is left."""
    scripts = _script_text(SKILL_DIR)
    for path in sorted((SKILL_DIR / "templates" / "prompts").glob("*.md")):
        body = path.read_text(encoding="utf-8")
        assert "@@" not in AT_RE.sub("", body), f"{path.name}: a stray @@"
        assert not PLACEHOLDER_RE.search(body) and not BRACE_RE.search(body), (
            f"{path.name}: a marker of another class"
        )
        for name in set(AT_RE.findall(body)):
            assert _filled_by_scripts(name, scripts), (
                f"{path.name}: nothing fills @@{name}@@"
            )


def test_class_b_templates_have_no_status_line_and_every_name_is_filled() -> None:
    """Class B (templates/build/*.md): no Status line, and every {{NAME}} is a name a script fills."""
    scripts = _script_text(SKILL_DIR)
    for path in sorted((SKILL_DIR / "templates" / "build").glob("*.md")):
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


# -- the worker agent -------------------------------------------------------------


def test_the_worker_agent_is_confined_by_its_guard() -> None:
    text = AGENT.read_text(encoding="utf-8")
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
    assert GUARD.is_file() and os.access(GUARD, os.X_OK), (
        "the guard script exists and is executable"
    )
    assert "iterplan-worker" not in RETIRED_AGENTS, (
        "the agent is in the installer's retired list"
    )
