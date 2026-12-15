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

UNBUILT_REFS = {"handoffs", "publish", "refresh"}
BUILT_REFS = {
    "intake", "snapshot", "cards", "themes", "dependencies", "links", "select", "assign", "map",
    "review", "approve", "apply", "return-contract",
}  # fmt: skip
GONE_REFS = ("files", "errors")  # the file table and the error table are in SKILL.md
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


# -- the checkers: layout, files, waves, error codes and rule tables -------------


def check_layout(skill: Path) -> None:
    for gone in GONE_REFS:
        assert not (skill / "refs" / f"{gone}.md").exists(), (
            f"refs/{gone}.md must not exist: its table is in SKILL.md"
        )
    refs = {p.stem for p in (skill / "refs").glob("*.md")}
    assert refs == BUILT_REFS | UNBUILT_REFS, (
        f"refs differ: {sorted(refs ^ (BUILT_REFS | UNBUILT_REFS))}"
    )
    for name in ("scripts/iterplan.py", "scripts/lib/__init__.py"):
        assert (skill / name).is_file(), f"{name} is missing"
    for folder in ("templates/prompts/qa-checks", "templates/build", "data"):
        assert (skill / folder).is_dir(), f"{folder}/ is missing"
    for path in sorted((skill / "refs").glob("*.md")):
        text = path.read_text(encoding="utf-8")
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
        "## Inputs",
        "## Rules",
        "## Files of this skill",
        "## Waves",
        "## The four waits",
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


SKILL_PATH_RE = re.compile(
    r"(?:refs|templates|scripts|data)/[A-Za-z0-9_./-]*[A-Za-z0-9_]"
)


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


def _error_rows(text: str) -> dict:
    body = _table_of(
        text, "## Error handling", ["Code", "Wave", "When", "Effect", "Exit"], 5
    )
    rows: dict = {}
    for cells in body:
        code = cells[0].strip("`")
        assert code not in rows, f"{code} is listed twice in the error table"
        rows[code] = [code, *cells[1:]]
    return rows


def check_error_codes(skill: Path) -> None:
    data = json.loads(
        (skill / "data" / "error-codes.json").read_text(encoding="utf-8")
    )["codes"]
    codes = [c["code"] for c in data]
    assert len(codes) == len(set(codes)), "a code is listed twice in error-codes.json"
    assert len(codes) == 38, f"{len(codes)} codes, not 38"
    rows = _error_rows(_skill_md(skill))
    assert set(rows) == set(codes), (
        f"the SKILL.md table and error-codes.json differ: {sorted(set(rows) ^ set(codes))}"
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


# -- the checkers: rule tables of the refs equal the code and the data ------------


def _ids_both_ways(found, expected, label: str) -> None:
    """The ids of a ref table and the ids of the code are the same set; the message names the side that has the extra ones."""
    found, expected = list(found), list(expected)
    only_code = sorted(set(expected) - set(found))
    only_ref = sorted(set(found) - set(expected))
    assert not only_code, f"{label}: in the code or data, not in the ref: {only_code}"
    assert not only_ref, f"{label}: in the ref, not in the code or data: {only_ref}"


def _vocab(skill: Path) -> dict:
    return json.loads((skill / "data" / "vocabulary.json").read_text(encoding="utf-8"))


# One key phrase per condition the code of a selection rule enforces, and per ruling kind the sentence under
# "Rulings that change it" names with who may record it. The rule numbers and reason words below cannot see a changed condition.
SELECT_CONDITIONS = {
    "15": ["A person ruling leaves only the person it names"],
    "16": [
        "a row of the selection that is out and is not closed",
        "a prerequisite that is no selection row, or is closed, never puts a story out",
        "owner-added or carried-over",
    ],
}
SELECT_RULING_PHRASES = [
    "`include` and `move` (the approver only",
    "`exclude`, `umbrella-real-work`, `gate`, `card` and `person` (the approver, or the session with a cited source)",
    "`dependency` (the session)",
    "A `person` ruling is read by rule 15",
    "An `answer` ruling (the approver, or the session with a cited source) marks this wave stale, but `select` reads no value from it",
]
# the guarantees list restates rule 16, so it is pinned too
SELECT_TEXT_PHRASES = [
    "hard prerequisite is a selection row that is out (and not closed)",
]


def check_select_rules(skill: Path) -> None:
    ref = (skill / "refs" / "select.md").read_text(encoding="utf-8")
    rows = [
        c for c in _table_rows(_section(ref, "## The sixteen rules")) if c[0].isdigit()
    ]
    nums = [int(c[0]) for c in rows]
    assert nums == list(range(1, 17)), f"the rule numbers are {nums}, not 1 to 16"
    assert all(len(c) == 3 and all(c) for c in rows), "a malformed selection row"
    said = {c[0]: c[1] for c in rows}
    for num, phrases in SELECT_CONDITIONS.items():
        for phrase in phrases:
            assert phrase in said[num], (
                f"rule {num}: the row no longer states `{phrase}`"
            )
    for phrase in SELECT_TEXT_PHRASES:
        assert phrase in ref, f"the guarantees list no longer states `{phrase}`"
    rulings_text = _section(ref, "## Rulings that change it")
    for phrase in SELECT_RULING_PHRASES:
        assert phrase in rulings_text, (
            f"the ruling sentence no longer states `{phrase}`"
        )
    code = (skill / "scripts" / "lib" / "selection.py").read_text(encoding="utf-8")
    _ids_both_ways(
        nums, {int(n) for n in re.findall(r"#\s*(\d+)\b", code)}, "selection rule"
    )
    vocab = _vocab(skill)
    words = [w for c in rows for w in re.findall(r"`([^`]+)`", c[2])]
    _ids_both_ways(
        words, vocab["select_reasons_in"] + vocab["select_reasons_out"], "reason word"
    )


# One key phrase per condition the code of that check enforces. A row that drops a condition fails the map check, because the
# id comparison below cannot see a changed condition that keeps its id.
MAP_CONDITIONS = {
    "MAP-13": [
        "is active",
        "has write access to its repository",
        "has every capability the card needs",
        "the story fits the light profile",
    ],
    "MAP-23": [
        "a known kind",
        "a reason, a source",
        "a known person (or the session) as author",
        "is recorded by the approver",
        "its source carries the approver's quoted words",
    ],
    "MAP-25": [
        "ids are unique",
        "each id is `<feature id>-<person id>`",
        "each task's person has a story in the plan",
        "is named by one host",
        "is not also a task",
        "no merge across people",
        "has a task or a host that merged it",
        "every story sits in its own person's task",
        "the stories of the tasks are the stories of the plan",
        "every story's task one of the plan's tasks",
        "matches the host's list",
        "has a task-merge ruling",
    ],
    "MAP-26": [
        "each theme appears once",
        "in a configured feature or in `other`",
        "with the reason `listed`",
        "unless a `feature` ruling moved it",
        "has the reason `none` or `approver-choice`",
        "the reason `none` belongs to `other` only",
        "every story's feature is its theme's feature",
    ],
}


def check_map_table(skill: Path) -> None:
    ref = (skill / "refs" / "map.md").read_text(encoding="utf-8")
    rows = _table_rows(_section(ref, "## The 26 checks"))
    assert rows and rows[0] == ["MAP check", "What it checks"], "no map check table"
    ids = []
    for cells in rows[1:]:
        assert len(cells) == 2 and all(cells), f"a malformed map row: {cells}"
        ids.append(cells[0].strip("`"))
    assert len(ids) == len(set(ids)), "a map check is listed twice"
    said = {cells[0].strip("`"): cells[1] for cells in rows[1:]}
    for cid, phrases in MAP_CONDITIONS.items():
        for phrase in phrases:
            assert phrase in said[cid], f"{cid}: the row no longer states `{phrase}`"
    code = (skill / "scripts" / "lib" / "mapcheck.py").read_text(encoding="utf-8")
    defined = {f"MAP-{n}" for n in re.findall(r"^def map_(\d+)\(", code, re.M)}
    bound = re.search(r"range\(1, (\d+)\)", code)
    assert bound, "mapcheck.py builds no CHECKS range"
    built = {f"MAP-{i}" for i in range(1, int(bound.group(1)))}
    _ids_both_ways(defined, built, "map check (the functions and the CHECKS range)")
    _ids_both_ways(ids, defined, "map check")


# One key phrase per condition of `assign` that the slug comparison below cannot see: who may record a `person` ruling, how the
# same-owner rule follows a placed partner, and that a ruling is not stopped by the light ceiling.
ASSIGN_PHRASES = [
    "a `person` ruling names (recorded by the approver, or by the session with a cited source)",
    "(by rules 1 to 4, or by this rule for another partner)",
    "`person` (one story, one owner) is recorded with `ruling add` by the approver, or by the session with a cited source",
    "`theme-owner` (one theme, one owner) is recorded by the approver only",
    "a `person` ruling gave it to someone else",
    "is not stopped by the ceiling",
    "none of the exclusions that the profile's `exclude` list names applies",
    "Any other tag the list names is read as a capability tag too",
]


def check_assign_rules(skill: Path) -> None:
    ref = (skill / "refs" / "assign.md").read_text(encoding="utf-8")
    rows = [
        c for c in _table_rows(_section(ref, "## The seven rules")) if c[0].isdigit()
    ]
    slugs = [re.findall(r"`([^`]+)`", c[1]) for c in rows]
    assert all(len(s) == 1 for s in slugs), "an assign row without exactly one slug"
    assert [s[0] for s in slugs] == _vocab(skill)["assign_rules"], (
        "the assign rules of the ref are not assign_rules of the data, in order"
    )
    for phrase in ASSIGN_PHRASES:
        assert phrase in ref, f"assign.md no longer states `{phrase}`"
    light = _section(ref, "## The light profile")
    for tag in _vocab(skill)["light_exclude_tags"]:
        assert tag in light, f"the light profile no longer names the exclusion `{tag}`"


def check_split_rules(skill: Path) -> None:
    ref = (skill / "refs" / "assign.md").read_text(encoding="utf-8")
    rows = _table_rows(_section(ref, "## Split stories"))
    assert rows and rows[0] == ["Split rule", "When"], "no split rule table"
    assert all(len(c) == 2 and all(c) for c in rows[1:]), "a malformed split row"
    assert [c[0].strip("`") for c in rows[1:]] == _vocab(skill)["split_rules"], (
        "the split rules of the ref are not split_rules of the data, in order"
    )


CITATION_RE = re.compile(r"REQ [0-9]|\bDV[0-9]+\b|\bD[0-9]{2}\b|design section")
TERMS = ("<run dir>", "<run-id>", "--session <id>", "<checkout>")


def check_no_unshipped_citation(skill: Path) -> None:
    """SKILL.md and the refs are installed alone: a design id or a requirement id names a file the install does not hold."""
    for path in _prose(skill):
        hit = CITATION_RE.search(path.read_text(encoding="utf-8"))
        assert not hit, f"{path.name}: cites {hit.group()!r}, which is not installed"


def check_loop_pointers(skill: Path) -> None:
    cards = (skill / "refs" / "cards.md").read_text(encoding="utf-8")
    headings = set(re.findall(r"^## (.+)$", cards, re.M))
    for name in ("themes", "links", "review"):
        text = (skill / "refs" / f"{name}.md").read_text(encoding="utf-8")
        found = re.search(r"section `([^`]+)` of `refs/cards\.md`", text)
        assert found, f"refs/{name}.md points to no section of refs/cards.md"
        assert found.group(1) in headings, (
            f"refs/{name}.md points to `{found.group(1)}`, which refs/cards.md lacks"
        )


def _default_run_root(skill: Path) -> str:
    """The default run root, read from the config loader's constant so the text cannot drift from the code."""
    code = (skill / "scripts" / "lib" / "config.py").read_text(encoding="utf-8")
    found = re.search(r'^DEFAULT_RUN_ROOT = "([^"]+)"', code, re.M)
    assert found, "config.py holds no DEFAULT_RUN_ROOT"
    return found.group(1)


def check_terms_defined(skill: Path) -> None:
    rows = _table_rows(_section(_skill_md(skill), "## Inputs"))
    assert ["Term", "Meaning"] in rows, "## Inputs holds no Term table"
    terms = {c[0].strip("`"): c for c in rows if len(c) == 2}
    for term in TERMS:
        assert term in terms and terms[term][1], (
            f"the Term table does not define {term}"
        )
    run_dir = terms["<run dir>"][1]
    assert (
        run_dir.startswith("The absolute path of the run folder") and "~" in run_dir
    ), "the <run dir> row does not say it is an absolute path with ~ expanded"
    root = _default_run_root(skill)
    assert root in run_dir, "the <run dir> row does not name the default run root"
    assert "`dir=<absolute path>`" in run_dir, "the <run dir> row does not name dir="
    resume = next(c for c in rows if c[0] == "`--resume <run-id>`")
    assert root in resume[1], "the --resume row does not name the default run root"
    status = next(c for c in rows if c[0] == "`--status <run-id>`")
    assert "found as for `--resume`" in status[1], (
        "the --status row does not say the run folder is found as for --resume"
    )


def check_copied_values(skill: Path) -> None:
    """Only where refs/approve.md copies a value of data/release-pieces.json (a Pipeline level, a Status word and its option)."""
    ref = (skill / "refs" / "approve.md").read_text(encoding="utf-8")
    pieces = json.loads(
        (skill / "data" / "release-pieces.json").read_text(encoding="utf-8")
    )
    levels, statuses = set(pieces["level_words"].values()), pieces["status_words"]
    mode, seen_levels, seen_statuses = None, 0, 0
    section = _section(ref, "## The write plan")
    route_bullet = next(
        (ln for ln in section.splitlines() if ln.startswith("- The route is")), ""
    )
    routes = re.findall(r"`([^`]+)`", route_bullet.split(". ", 1)[0])
    assert routes, "the write plan names no route"
    assert set(routes) == set(pieces["launch_routes"]), (
        f"the routes {routes} are not launch_routes of the data"
    )
    for cells in _table_rows(section):
        if cells == ["Pipeline reason", "Level"]:
            mode = "level"
        elif cells == ["Status word", "Status option"]:
            mode = "status"
        elif mode == "level":
            for word in re.findall(r"`([^`]+)`", cells[1]):
                assert word in levels, f"{word!r} is not a Pipeline level of the data"
                seen_levels += 1
        elif mode == "status":
            assert cells[0] in statuses, (
                f"{cells[0]!r} is not a Status word of the data"
            )
            assert cells[1].strip("`") == statuses[cells[0]], (
                f"the Status option of {cells[0]} is not {statuses[cells[0]]!r}"
            )
            seen_statuses += 1
    assert seen_levels and seen_statuses, "the write plan copies no level and no Status"


# -- the checkers: conditions of the refs that the drift sweep read against the code -------------------------


# One key phrase per sentence a ref states about what the code enforces (a condition, a default, a stop). Each is a sentence
# the sweep of I-2c corrected, so a revert or a later edit that drops it fails the ref check. A phrase that is not in its ref
# fails with the ref name, so the phrase list cannot drift from the text either.
REF_PHRASES: dict[str, list[str]] = {
    "intake.md": [
        "The owner must be the configured organization",
        "(a repository with both is `E-ITER-CONFIG-INVALID`)",
        "A role that neither gives is resolved by an approver `branch-role` ruling",
        "plain `intake --run` on a changed file is `E-ITER-CONFIG-INVALID`",
        "and every repository key other than `watched` cannot change in a run",
    ],
    "snapshot.md": [
        "On a mismatch `pull` reads everything once more by itself",
        "`keys.tsv`, `issues.tsv`, `board.tsv`, `fields.tsv`, `parents.tsv`, `blocked-by.tsv` and `known.tsv`",
        "The newest comment that holds the closeout marker with the verdict `not_done`",
        "a pull request of the snapshot closes or names it by exact number",
        "`E-ITER-RUN-NOT-FOUND` (the run has no `facts.json`: run intake first)",
    ],
    "cards.md": [
        "needs the wave 1 snapshot",
        "`jq`, `realpath`, `find` or `timeout` missing from the `PATH`",
        "the text outside the markers must equal the recorded stub",
        "A file that still holds a fill marker fails as still a stub",
        "it starts nothing, so restart those jobs",
        "a file that appeared during the wave is reported",
        "the stub must still start with `Status: incomplete`",
        "a filled stub that changed outside its fill markers is not this stop",
    ],
    "themes.md": [
        "refuses (exit 1) until wave 2 has ended",
        "the rank is a whole number of 1 or more and the note is not empty",
        "each of at most the slice size and each with the same feature and the same `feature_reason`",
        "no story waits for itself",
        "a `conditional` line has a condition other than `-`",
    ],
    "links.md": [
        "needs wave 3 ended (exit 1 otherwise)",
        "A stub a worker started is refused unless `--rebuild` is given",
        "a pair of type `none` carries only the adjustment `none` or `confirmed`",
        "the adjustment forms are fixed in `lib/links.py`",
        "`plan/link-dependencies.tsv`, `plan/overlaps.tsv`, `plan/same-owner.tsv`, `plan/connected.tsv` and `plan/questions.tsv`",
        "once the real apply has run, the dry run must report no changed file",
        "and there is no `plan/links/slices.tsv`",
    ],
    "review.md": [
        "it needs every link report to read `Status: complete`",
        "a non-blocking `safety`, `data-loss` or `missing-requirement` finding",
        "`brief` and `ruling approve` raise `E-ITER-REVIEW-CAP` when a",
        "the ledger file itself keeps the first member's category",
        "the approver names each open Decision row as `accept-findings plan:<id>`",
        "a ledger with deferred Decision rows counts as accepted at the cap",
        "`apply --approved` refuse",
        "can never be accepted (category `unreadable`, ranked below `safety`",
        "up to wave 4 (links loop) or wave 10 (plan loop)",
    ],
    "approve.md": [
        "it needs the snapshot (`keys.tsv`) and the manifest, selection, assignment and themes files",
        "each `live` keeps the rows it read as the new projection, so a changed value is reported once",
        "is listed on every `live` until the snapshot is rebuilt",
        "ruling other than a `config-change` ruling also changes the plan code",
        "the number of start-left lines (one for each reason a story is left to a person)",
        "when no live read exists, or when the map or the rulings changed after the last one",
        "a changed rewrite after an approval makes the approval stale",
        "`E-ITER-REVIEW-CAP` (exit 5, a wait that can never be accepted at the cap)",
        "when `iteration` is switched off, a story with a `move` ruling gets no row at all",
        "a `move` to an iteration title (not to a person)",
        "`--relayed-by` on the chat channel, an `--at` that is not an ISO 8601 time",
        "`without <kind>[,<kind>]` (each a write kind), then `no-publish`, then `accept-findings",
        "so the old line gets `E-ITER-APPROVAL-STALE`, which is checked first",
        "one watcher paragraph for the plan with a Pipeline line for each watcher story",
    ],
    "apply.md": [
        "at least one whole second has passed since the trigger label was added",
        "the assignees are exactly the owner",
        "the plan holds no blocked-by kind (`E-ITER-KIND-NOT-APPROVED`)",
        "no unresolved blocking review row (`E-ITER-REVIEW-CAP`, exit 5)",
        "is not written and is journaled `failed`",
        "a closed issue gives `skipped-closed`, and an issue approved since planning gives `drift`",
        "the plan-time value leaves it open to be attempted again",
        "`status --final` does not require it",
        "an `iteration` kind that the approval dropped or the config switched off",
    ],
    "return-contract.md": [
        "Another session's run lock refuses it (`E-ITER-RUN-LOCKED`, exit 4, and nothing is written) unless the run is stopped",
        "When no stop is recorded, the first wave that is stale or has not ended by its end check",
        "`--final` checks no wave and closes the run in whatever state it is",
        "so a run closed with `--final` cannot be resumed or taken over",
        "or null until `plan/map.json` exists",
        "`stop` holds the code and `escalations` is empty",
    ],
    "refresh.md": [
        "`pull --refresh` and `pairs --new` need `--run`",
        "A run closed with `status --final` has no run lock, and the verbs that work on the plan need it (`status` does not)",
    ],
    "handoffs.md": [
        "`prepare qa --target handoffs` and `check qa --target handoffs` also print the not-built line and exit 2",
        "the fenced bodies of its files join the hash, so the plan code then changes",
    ],
    "publish.md": [
        "(0 to 3, default 3)",
        "`published` in the result block is null while the run has no `publish/` sub-folder",
    ],
    "dependencies.md": [
        "a `partial` line needs its scope and a `conditional` line needs its condition",
        "after any `card` ruling for that field has replaced it",
        "a value that is not a single key is read as nothing and gives no error",
        "Edges from cards, link rows, blocked-by links and rulings are not in that check",
        "is a row of the selection that is out and is not closed",
        "the message `<person>: a cycle among <keys>`, with no `E-ITER-CYCLE` code",
        "the `merge-scope` pairs of `plan/overlaps.tsv`",
    ],
    "map.md": [
        "fewer stories than `tasks.min_stories` in the config (none when it is 0 or unset)",
        "the build refuses a task id that two different pairs of feature and person would share",
        "then the size (smallest first)",
        "`PLAN.md` has no count block",
        "every problem, one per line with its check id, is in the `errors` list",
        "It refuses with exit 1 when `plan/map.json` or `PLAN.md` is missing",
        "the dependent story is named in section 4 or 5 of `PLAN.md`",
        "except that the `shared-scope` exclusion of the light profile is not tested here",
        "an `apply links` dry run changes no file",
        "No number with a time unit",
        "that the run knows (the role branches of the repositories in the facts and the branches in `ongoing.tsv`)",
        "Every ruling in force has",
        "`task-merge` ruling names the small task and the host proposed by the last `build map`",
        "with no error code; no code of this wave raises `E-ITER-ROUTE-MISSING`",
        "for a merge-scope pair across two owners only the later story waits",
    ],
    "select.md": [
        "It refuses (exit 1, nothing written) unless wave 4 ended, and when an issue has no card",
        "When a live read exists, its state and board iteration of an issue replace the snapshot's",
        "every issue of `manifest.tsv` that `keys.tsv` knows has exactly one row",
        "(active, with write access to its repository and the capabilities its card needs)",
        "all problems are in the `errors` list of the receipt for that call",
    ],
    "assign.md": [
        "the receipt of the call lists such owner and repository pairs",
        "the first login that is a candidate wins, and a conventional prefix such as fix is not a login",
        "a theme in parts such as `name/2` counts as one theme",
        "measured over those stories only",
        "holding the theme's unplaced stories would not take them past the ceiling",
        "also records each theme's feature, feature reason and how its owner was chosen",
        "Whether that person holds access is not checked when it is recorded",
        "no end check tests it",
    ],
}


SKILL_PHRASES: list[str] = [
    "the driver does not check this",
    "(and `status --final` flips `record.md`)",
    "a project copy is used only if it is byte-identical to the user-level copy or to the shipped copy",
    "or a verb or flag that is not built in this version",
    "waves 0 to 7, 10 and 11 record input and output hashes in receipts",
    "so a run closed with `--final` is not resumed",
    "`select` ended ok (its accounting held) and `plan/selection.tsv` exists",
    "(deferred Decision rows count as accepted at the cap)",
    "`approvals.tsv` holds a row with the current plan hash",
    "`record.md` starts with `Status: complete` and `result.md` exists",
    "raise it while a `safety`, `data-loss`, `missing-requirement` or unreadable row is unresolved",
    "a verb that stops prints only its `ITERPLAN` line",
    "the two waits (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) print no block",
]


def check_ref_phrases(skill: Path) -> None:
    for name, phrases in REF_PHRASES.items():
        text = (skill / "refs" / name).read_text(encoding="utf-8")
        for phrase in phrases:
            assert phrase in text, f"refs/{name} no longer states `{phrase}`"
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    for phrase in SKILL_PHRASES:
        assert phrase in text, f"SKILL.md no longer states `{phrase}`"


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
    """No ref or the skill file fixes a skill or command other than /sc:iteration-plan: the publish and ClickUp skills come from the config."""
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


def test_layout() -> None:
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


def test_every_error_code_is_in_the_skill_table_and_the_data_and_the_reverse() -> None:
    check_error_codes(SKILL_DIR)


def test_the_selection_rules_of_the_ref_are_the_rules_and_reasons_of_the_code() -> None:
    check_select_rules(SKILL_DIR)


def test_the_map_checks_of_the_ref_are_the_checks_of_the_code() -> None:
    check_map_table(SKILL_DIR)


def test_the_assign_rules_of_the_ref_are_the_assign_rules_of_the_data() -> None:
    check_assign_rules(SKILL_DIR)


def test_the_split_rules_of_the_ref_are_the_split_rules_of_the_data() -> None:
    check_split_rules(SKILL_DIR)


def test_no_ref_cites_a_design_id_or_a_requirement_id() -> None:
    check_no_unshipped_citation(SKILL_DIR)


def test_the_three_loop_pointers_name_a_section_of_the_cards_ref() -> None:
    check_loop_pointers(SKILL_DIR)


def test_the_four_terms_are_defined_in_the_inputs_table() -> None:
    check_terms_defined(SKILL_DIR)


def test_the_levels_and_status_words_the_ref_copies_are_in_the_data() -> None:
    check_copied_values(SKILL_DIR)


def test_the_sentences_the_drift_sweep_corrected_are_still_in_their_refs() -> None:
    check_ref_phrases(SKILL_DIR)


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


def test_an_unbuilt_ref_that_is_not_declared_as_scaffolding_fails(copy: Path) -> None:
    _edit(copy / "refs" / "handoffs.md", "Scaffolding", "Notes")
    with pytest.raises(AssertionError, match="scaffolding"):
        check_layout(copy)


def test_a_changed_tool_list_fails_the_skill_file_check(copy: Path) -> None:
    _edit(copy / "SKILL.md", "Task, Skill", "Task")
    with pytest.raises(AssertionError):
        check_skill_md(copy)


def test_an_activation_heading_in_the_skill_file_fails(copy: Path) -> None:
    _append(copy / "SKILL.md", "\n## Activation")
    with pytest.raises(AssertionError, match="Activation"):
        check_skill_md(copy)


def test_a_skill_file_without_the_project_command_path_fails_the_skill_check(
    copy: Path,
) -> None:
    _edit(
        copy / "SKILL.md",
        "; the project `.claude/commands/sc/iteration-plan.md` copy serves a dev checkout",
        "",
    )
    with pytest.raises(AssertionError, match="project command path"):
        check_skill_md(copy)


def test_a_wave_row_with_a_blank_ending_fails(copy: Path) -> None:
    _edit(
        copy / "SKILL.md",
        "| `refs/select.md` | `select` ended ok (its accounting held) and `plan/selection.tsv` exists |",
        "| `refs/select.md` | x |",
    )
    with pytest.raises(AssertionError, match="no ending check"):
        check_wave_table(copy)


def test_a_built_wave_marked_not_built_fails_the_data_agreement(copy: Path) -> None:
    _edit(
        copy / "SKILL.md",
        "| `refs/select.md` | `select` ended ok",
        "| `refs/select.md` | not built in this version, `select` ended ok",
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


def test_a_code_dropped_from_the_skill_table_fails_the_code_check(copy: Path) -> None:
    _drop_row(copy / "SKILL.md", "`E-ITER-WATCH-NOT-READY`")
    with pytest.raises(AssertionError, match="SKILL.md table and error-codes.json"):
        check_error_codes(copy)


def test_the_usage_code_dropped_from_the_skill_table_or_the_data_fails_the_code_check(
    copy: Path,
) -> None:
    """`E-ITER-USAGE` is raised by the driver on every usage error; it must stay in both places."""
    _drop_row(copy / "SKILL.md", "`E-ITER-USAGE`")
    with pytest.raises(AssertionError, match="SKILL.md table and error-codes.json"):
        check_error_codes(copy)
    path = copy / "data" / "error-codes.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["codes"] = [c for c in data["codes"] if c["code"] != "E-ITER-USAGE"]
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(AssertionError):
        check_error_codes(copy)


def test_a_changed_cell_in_the_error_table_fails_the_code_check(copy: Path) -> None:
    _edit(
        copy / "SKILL.md",
        "the gh login is not the configured writer",
        "the login is somebody",
    )
    with pytest.raises(AssertionError, match="a cell differs"):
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
    _edit(copy / "SKILL.md", row, row.replace("| stop |", "|  |", 1))
    with pytest.raises(AssertionError, match="blank cell"):
        check_error_codes(copy)


def test_a_duplicate_code_in_the_data_fails_the_code_check(copy: Path) -> None:
    path = copy / "data" / "error-codes.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["codes"].append(dict(data["codes"][0]))
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(AssertionError, match="listed twice in error-codes.json"):
        check_error_codes(copy)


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


@pytest.mark.parametrize("gone", GONE_REFS)
def test_a_ref_that_holds_a_table_again_fails_the_layout(copy: Path, gone: str) -> None:
    (copy / "refs" / f"{gone}.md").write_text("# back\n", encoding="utf-8")
    with pytest.raises(AssertionError, match="must not exist"):
        check_layout(copy)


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


def test_a_skill_call_in_the_skill_file_fails(copy: Path) -> None:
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


# -- paired negatives of the rule tables: break one thing, the same checker must raise ---


def test_a_selection_rule_dropped_from_the_ref_fails_the_rule_check(copy: Path) -> None:
    _drop_row(copy / "refs" / "select.md", "16")
    with pytest.raises(AssertionError, match="not 1 to 16"):
        check_select_rules(copy)


@pytest.mark.parametrize(
    "num,phrase",
    [(n, p) for n, ps in SELECT_CONDITIONS.items() for p in ps],
)
def test_a_condition_dropped_from_a_selection_row_fails_the_rule_check(
    copy: Path, num: str, phrase: str
) -> None:
    path = copy / "refs" / "select.md"
    row = _row_of(path, num)
    assert phrase in row, (num, phrase)
    _edit(path, row, row.replace(phrase, "", 1))
    with pytest.raises(AssertionError, match=f"rule {num}: the row no longer states"):
        check_select_rules(copy)


@pytest.mark.parametrize("phrase", SELECT_TEXT_PHRASES)
def test_a_corrected_guarantee_dropped_from_the_selection_ref_fails_the_rule_check(
    copy: Path, phrase: str
) -> None:
    _edit(copy / "refs" / "select.md", phrase, "")
    with pytest.raises(AssertionError, match="the guarantees list no longer states"):
        check_select_rules(copy)


@pytest.mark.parametrize("phrase", SELECT_RULING_PHRASES)
def test_a_ruling_dropped_from_the_selection_ruling_sentence_fails_the_rule_check(
    copy: Path, phrase: str
) -> None:
    _edit(copy / "refs" / "select.md", phrase, "")
    with pytest.raises(AssertionError, match="the ruling sentence no longer states"):
        check_select_rules(copy)


def test_a_reason_word_changed_in_the_ref_fails_the_rule_check(copy: Path) -> None:
    path = copy / "refs" / "select.md"
    row = _row_of(path, "16")
    _edit(path, row, row.replace("`behind-left-out`", "`behind-left-in`"))
    with pytest.raises(AssertionError, match="reason word"):
        check_select_rules(copy)


def test_a_rule_marker_changed_in_the_code_fails_the_rule_check(copy: Path) -> None:
    _edit(copy / "scripts" / "lib" / "selection.py", "# 16", "# 17")
    with pytest.raises(AssertionError, match="selection rule"):
        check_select_rules(copy)


def test_a_map_check_dropped_from_the_ref_fails_the_map_check(copy: Path) -> None:
    _drop_row(copy / "refs" / "map.md", "`MAP-12`")
    with pytest.raises(AssertionError, match="in the code or data, not in the ref"):
        check_map_table(copy)


def test_a_made_up_map_check_in_the_ref_fails_the_map_check(copy: Path) -> None:
    path = copy / "refs" / "map.md"
    row = _row_of(path, "`MAP-26`")
    _edit(path, row, row + "\n| `MAP-27` | A check the code does not have. |")
    with pytest.raises(AssertionError, match="in the ref, not in the code or data"):
        check_map_table(copy)


def test_a_map_check_listed_twice_fails_the_map_check(copy: Path) -> None:
    path = copy / "refs" / "map.md"
    row = _row_of(path, "`MAP-3`")
    _edit(path, row, row + "\n" + row)
    with pytest.raises(AssertionError, match="listed twice"):
        check_map_table(copy)


def test_a_changed_check_range_in_the_code_fails_the_map_check(copy: Path) -> None:
    _edit(copy / "scripts" / "lib" / "mapcheck.py", "range(1, 27)", "range(1, 28)")
    with pytest.raises(AssertionError, match="CHECKS range"):
        check_map_table(copy)


@pytest.mark.parametrize(
    "name,phrase",
    [(n, p) for n, ps in REF_PHRASES.items() for p in ps],
)
def test_a_corrected_sentence_dropped_from_a_ref_fails_the_ref_check(
    copy: Path, name: str, phrase: str
) -> None:
    _edit(copy / "refs" / name, phrase, "")
    with pytest.raises(AssertionError, match=f"refs/{name} no longer states"):
        check_ref_phrases(copy)


@pytest.mark.parametrize("phrase", SKILL_PHRASES)
def test_a_corrected_sentence_dropped_from_the_skill_file_fails_the_check(
    copy: Path, phrase: str
) -> None:
    _edit(copy / "SKILL.md", phrase, "")
    with pytest.raises(AssertionError, match="SKILL.md no longer states"):
        check_ref_phrases(copy)


@pytest.mark.parametrize(
    "cid,phrase",
    [(c, p) for c, ps in MAP_CONDITIONS.items() for p in ps],
)
def test_a_condition_dropped_from_a_map_row_fails_the_map_check(
    copy: Path, cid: str, phrase: str
) -> None:
    ref = copy / "refs" / "map.md"
    rows = [
        ln
        for ln in ref.read_text(encoding="utf-8").splitlines()
        if ln.startswith(f"| `{cid}` |")
    ]
    assert len(rows) == 1 and phrase in rows[0], (cid, phrase)
    _edit(ref, rows[0], rows[0].replace(phrase, "", 1))
    with pytest.raises(AssertionError, match=f"{cid}: the row no longer states"):
        check_map_table(copy)


def test_a_renamed_assign_slug_fails_the_assign_check(copy: Path) -> None:
    _edit(copy / "refs" / "assign.md", "| 7 | `light-rule` |", "| 7 | `light-rules` |")
    with pytest.raises(AssertionError, match="assign_rules"):
        check_assign_rules(copy)


@pytest.mark.parametrize("phrase", ASSIGN_PHRASES)
def test_a_dropped_assign_condition_fails_the_assign_check(
    copy: Path, phrase: str
) -> None:
    _edit(copy / "refs" / "assign.md", phrase, "")
    with pytest.raises(AssertionError, match="assign.md no longer states"):
        check_assign_rules(copy)


@pytest.mark.parametrize(
    "tag",
    ["architecture-change", "owned-by-other", "design-shaping", "worker-contract"],
)
def test_a_light_profile_exclusion_dropped_from_the_ref_fails_the_assign_check(
    copy: Path, tag: str
) -> None:
    path = copy / "refs" / "assign.md"
    text = path.read_text(encoding="utf-8")
    start = text.index("## The light profile")
    end = text.index("## The seven rules")
    path.write_text(
        text[:start] + text[start:end].replace(tag, "removed") + text[end:],
        encoding="utf-8",
    )
    with pytest.raises(AssertionError, match="the light profile no longer names"):
        check_assign_rules(copy)


def test_a_dropped_assign_rule_fails_the_assign_check(copy: Path) -> None:
    _drop_row(copy / "refs" / "assign.md", "7")
    with pytest.raises(AssertionError, match="assign_rules"):
        check_assign_rules(copy)


def test_a_dropped_split_rule_fails_the_split_check(copy: Path) -> None:
    _drop_row(copy / "refs" / "assign.md", "`no-capability`")
    with pytest.raises(AssertionError, match="split_rules"):
        check_split_rules(copy)


def test_a_split_rule_renamed_to_an_assign_slug_fails_the_split_check(
    copy: Path,
) -> None:
    _edit(copy / "refs" / "assign.md", "| `no-access` |", "| `theme-owner` |")
    with pytest.raises(AssertionError, match="split_rules"):
        check_split_rules(copy)


@pytest.mark.parametrize(
    "line",
    [
        "See REQ 7.8 for this.",
        "A departure (DV15) here.",
        "Decision D13 says so.",
        "See the design section 4.",
    ],
)
def test_a_design_or_requirement_citation_in_a_ref_fails_the_citation_check(
    copy: Path, line: str
) -> None:
    _append(copy / "refs" / "select.md", line)
    with pytest.raises(AssertionError, match="which is not installed"):
        check_no_unshipped_citation(copy)


def test_a_citation_in_the_skill_file_fails_the_citation_check(copy: Path) -> None:
    _append(copy / "SKILL.md", "\nSee REQ 7.8.")
    with pytest.raises(AssertionError, match="SKILL.md"):
        check_no_unshipped_citation(copy)


def test_a_renamed_loop_heading_fails_the_pointer_check(copy: Path) -> None:
    _edit(copy / "refs" / "cards.md", "## The worker loop", "## The loop")
    with pytest.raises(AssertionError, match="which refs/cards.md lacks"):
        check_loop_pointers(copy)


def test_a_missing_loop_pointer_fails_the_pointer_check(copy: Path) -> None:
    _edit(
        copy / "refs" / "themes.md",
        "the section `The worker loop` of `refs/cards.md`",
        "the cards ref",
    )
    with pytest.raises(AssertionError, match="points to no section"):
        check_loop_pointers(copy)


def test_a_blank_term_row_fails_the_term_check(copy: Path) -> None:
    path = copy / "SKILL.md"
    row = _row_of(path, "`<checkout>`")
    _edit(path, row, "| `<checkout>` |  |")
    with pytest.raises(AssertionError, match="does not define <checkout>"):
        check_terms_defined(copy)


def test_a_run_dir_row_that_is_not_an_absolute_path_fails_the_term_check(
    copy: Path,
) -> None:
    _edit(
        copy / "SKILL.md",
        "The absolute path of the run folder",
        "The path of the run folder",
    )
    with pytest.raises(AssertionError, match="absolute path with ~ expanded"):
        check_terms_defined(copy)


@pytest.mark.parametrize(
    ("first_cell", "match"),
    [
        ("| `<run dir>` |", "the <run dir> row does not name the default run root"),
        (
            "| `--resume <run-id>` |",
            "the --resume row does not name the default run root",
        ),
    ],
)
def test_the_default_run_root_dropped_from_a_run_folder_row_fails_the_term_check(
    copy: Path, first_cell: str, match: str
) -> None:
    root = _default_run_root(copy)
    row = next(
        ln
        for ln in (copy / "SKILL.md").read_text(encoding="utf-8").splitlines()
        if ln.startswith(first_cell)
    )
    assert root in row
    _edit(copy / "SKILL.md", row, row.replace(root, "the default run root"))
    with pytest.raises(AssertionError, match=match):
        check_terms_defined(copy)


def test_a_changed_status_option_fails_the_copied_value_check(copy: Path) -> None:
    path = copy / "refs" / "approve.md"
    row = _row_of(path, "backlog")
    _edit(path, row, row.replace("`Backlog`", "`Backlogged`"))
    with pytest.raises(AssertionError, match="Status option"):
        check_copied_values(copy)


def test_a_changed_pipeline_level_fails_the_copied_value_check(copy: Path) -> None:
    path = copy / "refs" / "approve.md"
    row = _row_of(path, "the card's kind is bug-fix (bug)")
    _edit(path, row, row.replace("`Full`", "`Fully`"))
    with pytest.raises(AssertionError, match="is not a Pipeline level"):
        check_copied_values(copy)


def test_a_renamed_route_word_fails_the_copied_value_check(copy: Path) -> None:
    _edit(
        copy / "refs" / "approve.md",
        "The route is `watcher` or `manual`.",
        "The route is `watcher` or `manually`.",
    )
    with pytest.raises(AssertionError, match="are not launch_routes"):
        check_copied_values(copy)


def test_a_write_plan_that_names_no_route_fails_the_copied_value_check(
    copy: Path,
) -> None:
    _edit(
        copy / "refs" / "approve.md",
        "The route is `watcher` or `manual`.",
        "The route is chosen.",
    )
    with pytest.raises(AssertionError, match="names no route"):
        check_copied_values(copy)


def test_a_changed_status_word_fails_the_copied_value_check(copy: Path) -> None:
    path = copy / "refs" / "approve.md"
    row = _row_of(path, "backlog")
    _edit(path, row, row.replace("| backlog |", "| backlogg |"))
    with pytest.raises(AssertionError, match="is not a Status word"):
        check_copied_values(copy)
