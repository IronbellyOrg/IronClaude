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
    "3": [
        "an include skips rules 4 to 14",
        "only rule 15 can still put it out (rule 16 leaves an owner-added issue in)",
        "(other iteration, carried over, milestone, held outside the team",
    ],
    "12": [
        "a line of `open-questions` with exactly three parts separated by a vertical bar"
    ],
    "7": [
        "the pull requests that `ongoing.tsv` lists as closing or naming it",
        "so with no current snapshot there are none",
        "a branch with no slash adds no login",
    ],
    "15": [
        "A person ruling leaves only the person it names",
        "a live read that is unknown or missing leaves the config value",
        "a repository that is not in the person's access map counts as none",
    ],
    "16": [
        "a row of the selection that is out and is not closed",
        "a prerequisite that is no selection row, or is closed, never puts a story out",
        "owner-added or carried-over",
        "with several such prerequisites its detail names the last of them in sorted order",
        "which is plain string order, so `X-10` comes before `X-9`",
    ],
}
SELECT_RULING_PHRASES = [
    "it marks wave 6 stale and does not mark this wave stale (the data lists the kind under wave 6 only)",
    "`include` and `move` (the approver only",
    "`exclude`, `umbrella-real-work`, `gate`, `card` and `person` (the approver, or the session with a cited source)",
    "`dependency` (the session)",
    "A `person` ruling is read by rule 15",
    "An `answer` ruling (the approver, or the session with a cited source) marks this wave stale, but `select` reads no value from it",
    "the approver's quoted words are required as its source too (`ruling add` exits 4 without them)",
    "It is one of the two writes over a set value, the other being a ruled `assignee-remove` login",
    "the Status is also written when it holds `Backlog`, which the code counts as not set",
    "a `board-add` row is planned first when the `board-add` write is on as well, as a re-read row when the issue is already on the board",
]
# the guarantees list restates rule 16, so it is pinned too
SELECT_TEXT_PHRASES = [
    "hard prerequisite is a selection row that is out (and not closed)",
    "Rules 15 and 16 act only on issues that are still in, so an issue that is already out keeps its earlier reason",
    "An issue that is still in and has no person who can own it",
    "An issue that is still in and whose hard prerequisite",
    "every row carries a reason from the closed list of its side (in or out)",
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
    "MAP-2": [
        "Every story is open (by `keys.tsv`)",
        "is exempt from this iteration test, not from the open test",
    ],
    "MAP-6": [
        "The test is a plain substring match of every other configured person's name over the whole start text"
    ],
    "MAP-7": [
        "on any `PLAN.md` line that holds the story's reference (not only its row)",
        "Only `PLAN.md` is tested, not the overviews",
    ],
    "MAP-10": [
        "(tested only when the story's gate is not `none`)",
        "(tested for every story in the map)",
    ],
    "MAP-13": [
        "is active",
        "has write access to its repository",
        "has every capability the card needs",
        "the story fits the light profile",
    ],
    "MAP-16": [
        "the number of table rows equals the owner's story count",
        "so extra text after the expected counts passes",
        "(the rows are counted, not compared)",
        "and every owner of a story has an overview",
    ],
    "MAP-17": [
        "a repository the config names",
        "a fenced worker text that ends in `...` before its closing sign",
    ],
    "MAP-20": [
        "or `2026-12-12T05:56`",
        "is followed at once by its zone label, a short name and the zone in brackets",
    ],
    "MAP-21": [
        "minutes or min, hours or hr",
        "a decimal such as 1.5 hours counts",
        "the detail of each assignment row",
        "the reason of each ruling in force",
        "and the answer of each question",
        "the `fit-reason` field of the card of each story in the map (no other card field)",
    ],
    "MAP-22": [
        "a `PLAN.md` line of the form `- <text> is <text> (from <text>)`, which the generated branch-role lines have",
        "and an overview has no allowed place",
        "The test is a plain substring match, so a short branch name fails on any word that contains it",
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
    "a hard prerequisite of the story is not closed: any state but `closed` counts, a prerequisite with no known state included; the hard prerequisites are those named in `refs/select.md`",
    "the pairs of `plan/same-owner.tsv` are swept in file order, and a story takes the owner of the first partner that is already placed when its pair is met and whose owner is a candidate",
    "themes are taken largest first by their number of selected stories, ties by theme name",
    "the approver's quoted words are required as its source too (`ruling add` exits 4 without them)",
    "The key of a `theme-owner` ruling is the theme's name without a part suffix, and `assign` ignores a ruling whose person is not active",
    "come in plain sorted order (upper case before lower case), not in GitHub's order: the assignees and the authors of several pull requests by login, the matching branches by full branch name",
    "the authors are read from the current snapshot, as in `refs/select.md` (with no current snapshot there are none); login matching ignores case",
    "`select` puts the story out as `no-writer` when the named person is not active, cannot write or lacks a capability the card needs",
    "the config's people, or the light profile; a `person` ruling does not make anyone a candidate",
    "both only when every story has a candidate (on `E-ITER-NO-OWNER` it writes neither)",
    "the receipt lists every story",
    "(a partner placed only later in the same repeat does not count for an earlier pair)",
    "(the light profile is not tested there)",
    "A missing run folder or `state.json`, a missing `config.lock.json` or one that is not valid JSON",
    "These are checked before wave 5; wave 5 not ended is exit 1 with no code",
    "and its maximum number of stories (the config requires both)",
    "`E-ITER-OVERWRITE-REFUSED` appears only when the run already holds a stop, because `assign` checks no file it writes and has no `--rebuild`",
    "`E-ITER-RULING-INVALID` is raised by `ruling add`, not by `assign`",
    "a run without `facts.json` are each `E-ITER-RUN-NOT-FOUND`, and a missing `--run` is `E-ITER-USAGE` (both exit 2)",
    "a `config.lock.json` that parses but fails the config rules is `E-ITER-CONFIG-INVALID` (exit 2)",
    "The result line gives `stories` (the count) and `first` (the first story key)",
    "the first candidate, in plain sorted order of login (upper case before lower case; the snapshot keeps the assignees sorted, not in GitHub's order)",
    "only for the owner a story was finally given",
    "so a name no theme has is ignored by `assign`",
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
        "(`--amend` without `--run`, or any other argument the parser refuses)",
        "The owner must be the configured organization",
        "(a repository with both is `E-ITER-CONFIG-INVALID`)",
        "A role that neither gives is resolved by an approver `branch-role` ruling",
        "plain `intake --run` on a changed file is `E-ITER-CONFIG-INVALID`",
        "and every repository key other than `watched` cannot change in a run",
        "and a `--config` on the command line wins over it",
        "a branch role that no source gives is a wait, not a stop (see Waits and changes), and the run folder is made then",
        "A missing file is `E-ITER-CONFIG-MISSING`; every other refusal is `E-ITER-CONFIG-INVALID` whose message states the rule broken (the printed message does not carry the key path)",
        "a value that is a leftover placeholder",
        "a `schema` that is not the supported one",
        "not exactly one person with the role `approver`, or an approver who is not active, or a `writer` who is not that approver",
        "a person whose `access` map does not name every repository key",
        "a person with the load `light` when there is no `light_profile`",
        "a watched repository when there is no `release` object",
        "a `handoff.folder` without `{iteration}`",
        "a link write switched on (not allowed before a later increment)",
        "a `config_path` that is not absolute or `~/`, and a pointer that names another pointer",
        "Check that `gh auth status` succeeds (`E-ITER-GH-AUTH`, exit 4, which also covers `gh` missing or timing out; no token scope is checked here, so a missing scope shows up later as an unreadable repository or a failed read) and that its account is the configured writer, compared without regard to case (`E-ITER-WRITER`, exit 4)",
        "naming each repository and role that is open (after one explanatory line for each)",
        "Each repository is checked in the order unreadable, owner, rename, node id; the fork-parent check runs once every repository is read",
        "`E-ITER-OVERWRITE-REFUSED` (`intake --run` on a run an earlier stop marked stopped)",
        "A repository that cannot be read is `E-ITER-REPO-UNREADABLE` (exit 3)",
        "a Project that does not resolve, or an Iteration field that is not an iteration field, is `E-ITER-PROJECT-FIELD`",
        "an identity file without a `branch_roles` object is `E-ITER-CONFIG-INVALID`, exit 2, and in it only the words `daily`, `staging` and `release` with a non-empty branch name count",
        "the Pipeline field with all three levels the plan writes",
        "`no` when the writer's account is not a user, or every list was read and the id is on none; `unknown` when there is no daily branch, no list file exists there, or a list could not be read and the id is on none of the others",
        "The driver runs with umask 077, so the folder is closed to other local users",
        "(and `config_changes` after `--amend`, `unresolved_roles` on a wait)",
        "(a relative `run_root` is taken from the folder the command runs in), or `~/.local/state/superclaude/iteration-plan/runs` when the file names none, and `--config` is refused with `--resume`",
        "The `intake` verb prints only its `ITERPLAN` line for a stop (`code=` and `message=`) and never the result block",
        "the session gets the block of `refs/return-contract.md` by calling `status --stop <code>`",
        "`E-ITER-USAGE` has no block even from `status --stop`",
        "an unknown or a missing key",
        "a time zone that is not an IANA zone",
        "a repository key, person id or login, capability tag or feature id that is not unique",
        "a repository owner that is not the organization",
        "not exactly one repository that is the handoff home, or a handoff home that is not in scope",
        "a `branch_issue_pattern` without `{number}`",
        "for a pointer file, any key besides `schema` and `config_path`",
        "(the pointer file when the run was made through one)",
        "(both are `E-ITER-REPO-REFUSED`, exit 4)",
        "the Status field with an option for the planned Status word",
        "the organization's Approved field with the configured option",
        "`yes` when the writer's account is a user and its id is on a list read there",
        "a verb that opens a run takes the group and other permission bits off an older, wider folder",
        "(adding or removing a repository entry is refused too)",
        "(leave `--run` out when the stop came before any run)",
        "a name that does not resolve only makes a watched repository not watcher-ready",
        "so the folder is closed to other local users and every file in it is private to the owner",
        "`intake --run <run dir>` (after a branch-role ruling, or with `--amend`) reads every live fact again and rewrites `facts.json`; the repository node ids must still equal the ones the run recorded",
    ],
    "snapshot.md": [
        "except the blocked-by read, which is recorded as `unknown` and does not stop the run",
        "On a mismatch `pull` reads everything once more by itself",
        "`keys.tsv`, `issues.tsv`, `board.tsv`, `fields.tsv`, `parents.tsv`, `blocked-by.tsv` and `known.tsv`",
        "The newest comment that holds the closeout marker with the verdict `not_done`",
        "a pull request of the snapshot, from the issue's own repository only, closes or names it by exact number",
        "yes when a merged pull request of the issue's own repository closes or names the issue by number, or has a head branch that holds the repository's branch pattern with the number put in",
        "`E-ITER-RUN-NOT-FOUND` (the `--run` folder is not a run, so check the path; or the run has no readable `config.lock.json` or no `facts.json`: run intake first)",
        "the latest `pull` receipt that carries wave 1 is `ok` with the two counts equal (a `pull` that stopped with exit 3 or 4 carries no wave, so the end check does not see it)",
        "followed by `-` or the end of the name (with the pattern `feature/{number}`, a head branch `feature/123-x` does not count for issue 12)",
        "a board item that is an issue of a configured repository and whose field values spill onto a second page also gives this code, with exit 1; pull request items and items of other repositories are skipped before that check",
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
        "without one it refuses with `E-ITER-SNAPSHOT-COUNT`, exit 1",
        "a group is cut into batches of at most `card_batch_size` of `data/thresholds.json`; a batch never mixes repositories",
        'With no open in-scope issue it writes nothing and ends there, before the preflight (no `manifest.tsv` exists then, so `check cards` fails with "run prepare first" and wave 2 never ends)',
        "a stub whose worker row is `started` or `filled` refuses with `E-ITER-OVERWRITE-REFUSED`, exit 4, unless `--rebuild` is given; `prepare` itself registers every worker as `started` before any is launched, so a second plain `prepare` is refused at once, while a stub whose workers are all `abandoned` or `replaced` is overwritten without `--rebuild`",
        "the body and the comments are cut at the fixed lengths `BODY_CHARS` and `COMMENT_CHARS` of `lib/cards.py`, the comments oldest first with a note where they are cut, so a worker never sees the rest and `check cards` does not check that a linked comment exists",
        "the part of `gate` before the colon must be a word of `card_gate_kinds` in the vocabulary",
        "`open-questions` is `none` or each open question must read `- question | kind | answer` (the leading dash is optional)",
        "the four machine lines (`Title`, `Repository`, `Input`, `Input hash`) must be present and every card field must be present and not empty",
        "has not changed since its current worker was registered (by `prepare`, or by `worker` for a replacement) and `worker_deadline_minutes` have passed since then (a stub with no `started` or `filled` worker row has no deadline), exits 1",
        "(only the stop for an installed file marks the run stopped)",
        "a replacement refused for its arguments (exit 2) changes nothing, and a stub that was already replaced once is refused with `E-ITER-WORKER-STALLED` (exit 4)",
        "A restart after `--take-over` does not use up the one replacement a stub is allowed, because that job stays `abandoned`",
        "it first resets the wave 2 worker records when any exist, in any state",
        "only a plugin copy of the agent (a plugin copy ignores the guard hook) or no installed copy at all",
        "that has an extra or a repeated front matter key",
        "judges every batch file named in `manifest.tsv` (a missing or empty manifest is a problem: run `prepare` first)",
        "the file must exist; no fill marker may be left; a stub must have been recorded for it (a worker wave was started)",
        "A file that fails one of these five gets no card check",
        "(a card with one missing or empty gets no further check)",
        "or a copy whose front matter is not wrapped by an opening and a closing `---` line, whose tools are not exactly Read, Grep, Glob and Edit",
        "that lacks the `hooks` key, or whose hooks block is not the guard hook; or a copy that cannot be read",
        "use only letters, digits, dot, underscore and hyphen and be no longer than `register_worker` of `lib/workers.py` allows",
        "`overlap-candidates` must be `none` or a comma list of `<key>:<type>` with a key the snapshot knows and a type of the vocabulary",
        "a kind of the vocabulary, and an answer that starts with `answered`",
        "each group in issue number order",
        "(the first-line status flip is the one difference allowed)",
        "the repository on the card must be the one its key belongs to",
        "the closed-list fields (`review-check`, `kind`, `still-relevant`, `size`, `architecture-change`, `priority-proposal`, `priority-change`, `iteration-fit`)",
        "must be `none` or a comma list of keys the snapshot knows (`keys.tsv` or `known.tsv`), none of them the card's own key",
        "(the card's own key is not refused there)",
        "a gate other than `none` must carry its text after a colon",
        "`area` must be `none` or an area of the team file, and `needs` `none` or a comma list of capability tags of the team file",
        "with three parts, none empty",
        "`answered` plus the link of a comment on this card's own issue (`https://github.com/<repository>/issues/<number>#issuecomment-<id>`)",
        "a question of the kind `gate` is never answered inside the work, so its answer is `issue-owner-decides`, `not-now` or an `answered` link",
        "exits 1 and prints `waiting`, `why` and `file`",
        "a line it set itself is put back to `Status: incomplete` (`why` then says a worker flipped the status itself), but only on a call where every file already passed these checks",
        "A failed check prints the number of problems and the first one (`problems`, `first`); every problem is in the `errors` list of that call's receipt",
        "puts the stub of each job still `started` back to what the driver wrote and marks that job abandoned",
        "It first checks the installed files against what the run recorded, then the run folder",
        "either stops the wave with `E-ITER-OVERWRITE-REFUSED` (exit 4) before any job is judged",
        "(`filled`, `failed`, `worker`, `why`)",
        "start with a letter or a digit",
        "that no earlier worker of that stub used",
        "(it must also be one the wave started with)",
        "The replacement puts the stub back to what the driver wrote and marks the earlier job `replaced`",
        "The newest `check cards` call exited 0 and every `cards/batch-*.md` reads `Status: complete`",
    ],
    "themes.md": [
        "refuses (exit 1) until wave 2 has ended",
        "the rank is a whole number of 1 or more and the note is not empty",
        "each of at most the slice size and each with the same feature and the same `feature_reason`",
        "no story waits for itself",
        "a `conditional` line has a condition other than `-`",
        "at least one `### Theme: <name>` block",
        "exits 1 until then: while the file is still changing (it must stay unchanged for `quiet_seconds` of `data/thresholds.json`)",
        "and when the file has not changed since the worker started and `worker_deadline_minutes` have passed since the worker started (a file the worker never touched never flips)",
        "but only on a call where every content check above already passed (a call that fails a content check exits 1 on that problem and leaves the first line as it is)",
        "`prepare merge` resets the wave 3 worker records itself whenever any wave 3 record exists, in any state, with or without `--rebuild`",
        "(the reset marks its `started` and `filled` records abandoned and comes after the wave 2 check and the preflight)",
        "A first line of `Status: complete` is trusted only when the file is byte for byte what the checker flipped: any other file with that first line (a worker's own flip, or a flipped file edited afterwards) is put back to `Status: incomplete`",
        "the overwrite check comes first: if a worker already started `plan/buckets.md` it refuses with `E-ITER-OVERWRITE-REFUSED` (exit 4) unless `--rebuild` is given, which backs the started file up (the refusal looks only at worker records that are `started` or `filled`;",
        "so does the same key listed twice in one theme",
        "a loop made only of `conditional` or `after-state` lines passes",
        "there is no cycle over the kinds `hard`, `partial`, `completion` and `planned-order`",
        "the rank has no leading zero, the row starts with `- ` at the start of the line (an indented row is ignored and its key then counts as in no theme) and has exactly three parts separated by a vertical bar, so the note holds no bar",
        "A failed check prints the number of problems and the first one (`problems`, `first`, and `code` when a problem starts with an `E-ITER-` code)",
        "is in the `errors` list of that call's receipt",
        "(an issue in two themes, or in none, fails;",
        "and at most one `evidence` line (a second line of any of the three fails when the first one held text: a second line that follows an empty one is not counted)",
        "A call that is only waiting for quiet time, or that put back a first line, prints `waiting`, `why` and `file` instead",
        "and carries the reason `listed`; the reason `listed` is refused for a theme that no feature lists",
        "A theme is in `other` exactly when its reason is `none`",
        "keys of the form of a story key that the snapshot knows (`manifest.tsv`, `keys.tsv` or `known.tsv`)",
        "when the file is missing, when a fill marker is left (still a stub), when no stub was recorded for it (no worker wave was started), and when the text outside the fill markers differs from the recorded stub (the first-line status flip is the one difference allowed)",
    ],
    "links.md": [
        "needs wave 3 ended (exit 1 otherwise)",
        "A stub whose worker row is `started` or `filled` is refused (`E-ITER-OVERWRITE-REFUSED`) unless `--rebuild` is given",
        "a links review round (`prepare qa --target links`) marks the wave 4 worker rows abandoned, so after one `pairs` no longer refuses and overwrites the filled reports",
        "a pair of type `none` carries only the adjustment `none` or `confirmed`",
        "the adjustment forms are fixed in `lib/links.py`",
        "`plan/link-dependencies.tsv`, `plan/overlaps.tsv`, `plan/same-owner.tsv`, `plan/connected.tsv` and `plan/questions.tsv`",
        "once the real apply has run, the dry run must report no changed file",
        "and there is no `plan/links/slices.tsv`",
        "a card names the other issue in `hard-depends-on`, `blocks`, `soft-related` or `overlap-candidates`",
        "the text of one issue (its body and its comments, not its title, each cut at the character limits `BODY_CHARS` and `COMMENT_CHARS` of `lib/cards.py`, so a key, path or identifier past the cut is not seen) holds the other's key, or `#<number>` for an issue of the same repository",
        "writes an empty `plan/pairs.tsv`, skips the guard preflight",
        "when a pair exists the guard preflight runs first (a failure is `E-ITER-WORKER-STALLED`, exit 4, and no plan file is written)",
        "With no pair, `check links` and `apply links` return ok and write none of the five files, `plan/questions.tsv` included",
        "(letters or digits, at least the minimum length `title_words` of `lib/links.py` sets, not all digits, not stop words)",
        "they name the same path text (one with a directory part and an extension, written the same way: `./src/a.py` is not `src/a.py`, and a path that follows a slash, dot, hyphen or word character, such as an absolute path or the path inside a URL, is not seen)",
        "the same backtick-quoted identifier (letters, digits and underscore, starting with a letter or underscore, at least the minimum length `IDENT` of `lib/links.py` sets)",
        "a pair belongs to the slice that holds its first key (the smaller one)",
        "A report fails when the file is missing, still a stub, has no recorded stub or has text outside the fill markers changed (the recorded stub is the file as the wave 4 snapshot saved it: once a links review round has started, that is the filled, flipped report, so any later edit of it fails here), and when its ISSUE blocks are not exactly the slice's issues or its PAIR blocks are not exactly the slice's pairs (a PAIR-block mismatch also skips the judging of that file's pairs; an ISSUE-block mismatch does not)",
        "A type that is not a link type fails too",
        "a word that starts with one of the verbs lift, clear, release, waive, grant, approve, remove, drop, set, decide or override (so settle, setup or clearly count too) before the word gate, hold, permission, spend or removal (a short stretch with no full stop or semicolon between them, case ignored, the noun a whole word)",
        "followed, within the same kind of short stretch, by lifted, cleared, released, waived, granted, approved, removed, dropped, overridden or decided (the exact pattern is `GATE_DECIDES` in `lib/links.py`)",
        "`E-ITER-NO-REVIEW-ENGINE` is raised at intake (wave 0) and never in this wave",
        "an adjustment is one line (an indented continuation line after text on the first line makes it fail; text that starts on an indented line after the form's colon passes)",
        "`apply links --dry-run` writes no plan file",
        "A call that is only waiting, or that put a status line back, exits 1 and prints `waiting`, `why` and `file`; a report unchanged since its worker was registered for `worker_deadline_minutes` does not flip either",
        "`pairs` itself marks any wave 4 worker record that is `started` or `filled` abandoned whenever one exists, with or without `--rebuild`",
        "and `E-ITER-GH-READ` (exit 3, from the live reads of `prepare qa`)",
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
        "or its last decision is ESCALATE, `prepare qa` refuses the next one with `E-ITER-REVIEW-CAP` (exit 5); this cap check runs before the plan staleness check",
        "refuses (exit 1) when no round is prepared, when the stub or the candidate of the round is missing, and when the loop hash changed since the round was prepared",
        "a missing `Findings block` heading (at any heading level, in any letter case)",
        "a line of the block that is not valid JSON, or is valid JSON but not a JSON object",
        "a finding with no usable id (letters, digits, dot, underscore or hyphen, starting with a letter or digit, and no longer than the id length `check_finding` of `lib/review.py` allows) or an id used twice",
        "a severity other than CRITICAL, MAJOR or MINOR",
        "a `blocking` that is not true or false",
        "a claim that is empty or longer than the claim length `check_finding` allows",
        "an `anchor`, or an `anchor2` when it is present, that is not one line, within the anchor length range `check_finding` allows, copied from the candidate",
        "or with a status other than `resolved`, `open` or `regressed`, or saying `open` or `regressed` when no finding is anchored in that row's text",
        "a candidate hash recorded in the stub that is missing or differs from the candidate now and, for `plan`, a plan hash that is missing or differs from the plan now",
        "a first line that is not a status line",
        "(its round or reviewer entry is missing, the report file is missing, its hash differs from the one recorded at the merge, or its finding is no longer in the report, or its category is none of the four)",
        "for `links` it also refuses when there are no link reports at all",
        "After the cap check, the plan staleness check and the check that every part of the candidate exists, it runs the guard preflight (a failure is `E-ITER-WORKER-STALLED`, exit 4), then the overwrite check below",
        "Once the approval is recorded, the session runs `superclaude review ledger defer",
        "`ruling approve` also the approver, relayed-name, `--at` time, approval-line format, run, plan code and `accept-findings` token checks",
        "when the plan review is in state `escalate`, `ruling approve` also refuses with `E-ITER-REVIEW-STALE` unless every open Decision row of the plan review is named, and a plan review already in state `pass` or `accepted-at-cap` needs no token",
        "refuse with `E-ITER-REVIEW-STALE` (exit 4) when the plan review has not run, has not passed, ended without a Decision row to accept, or went stale (the plan or the candidate changed after the last round",
        "a plan review that is blocked, with a strict row unresolved, never gets there: it gives the `E-ITER-REVIEW-CAP` above first",
        "this test is made only for a review whose last verdict is PASS, so at the cap, in state `escalate`, a later change is caught only by the plan code and `plan-writes` staleness checks",
        "Wave 4: the links ledger passes (state `pass` or `accepted-at-cap`, and the other conditions in `refs/links.md`)",
        "the plan ledger's state is `pass` (the last verdict is PASS",
        "or `accepted-at-cap` (every open Decision row was deferred after the approver named it); an answered wait alone does not end the wave",
        "(`links:<id>` for a row of the links review)",
        "a token is refused unless its row is open or regressed, blocking and counted as `other`, and the review of its target is at its cap, state `escalate`",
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
        "the printed line carries the number of differences and the first one (`drift`, `first`); the full list is in the receipt and in `live/<stamp>.json`",
        "An unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row, of the plan review or of the links review, gives `E-ITER-REVIEW-CAP`",
        "a row counts as unresolved in any status but `resolved`",
        "It refuses a stale live read or a stale write plan first (`E-ITER-LIVE-STALE`, exit 4: no successful `plan-writes` receipt, an input changed since it, a newer live read than the one it used, or an `apply-plan.tsv` edited by hand)",
        "After those checks it refuses an `apply-plan.tsv` that differs from what a fresh plan gives (`E-ITER-LIVE-STALE`, exit 4)",
        "(a changed map also changes the plan code, so a line written for the old code gets `E-ITER-APPROVAL-STALE` first)",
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
        'Apart from the Status `Backlog` above, two rulings are the only exceptions to "not set"',
        "A row an earlier run settled is never written again",
        "at the planned value it is `already-correct` (no call); at any other value, the plan-time one included, it is `drift` and is not written",
        "`already-correct` while the Approved field still holds the configured option, `drift` when it does not",
        "A `trigger-label`, `pipeline` or `status` row of a story whose own `approved` row is `verified` is read again and never written",
        "(the time of the label's event and GitHub's own clock, read from an events call, must both be known; before the guard runs, `apply` waits a few short tries for the next whole second, and the guard refuses if less than a second has passed)",
        "stops it, unless an earlier run journaled that row settled)",
        "A refusal journals the `approved` row as `failed` with the first refusal named",
        "or because GitHub's refusal to a write names 403 or 404",
        "A write that times out (exit 124 or 125, or an error that names a timeout, a deadline, a connection reset, refused or closed, an unexpected end of file, an unknown host, an unreachable network or an i/o timeout) is read again and judged by the value, never repeated (for `assignee-add` the read-back alone then counts)",
        "Besides a required row that did not end well, a guard refusal and a failed read, four cases end `failed` before any call: the trigger label does not exist in the repository, the issue is not on the board, the target iteration is not on the board, and a Pipeline or Status value is not an option of the Project",
        "its message also counts the drifted rows and it wins when both hold) or `E-ITER-WRITE-DRIFT` (only drift, nothing failed)",
        "a story's target is the run's iteration, or the title of its `move` ruling",
        "A story is judged only when its `approved` row last ended `verified`; one whose row ended `already-correct` (a repeat run) goes to the left-to-a-person list",
        "so a clean `ready-check` after a repeat run judges nothing for that story",
        'with the reason "its approved row is already-correct, so this run did not approve it" and is not checked',
        "The one row that can still be written again is the `approved` row whose earlier state was `already-correct`: it has no read-only branch, so when the Approved field has been cleared since, the guarded write runs and can approve the issue again",
        "keep their text with each run of whitespace folded to one space, so they hold no tab or line break",
        "(an issue already approved, or whose approval cannot be read, is journaled `drift` before the guard runs)",
        "This holds for the first repeat only: an earlier run's `approved` row that was itself settled as `already-correct` is not `verified`, so on a third and later `apply --approved` the story's `trigger-label`, `pipeline` and `status` rows and its `approved` row read as `drift` (the issue is already approved), the call exits 1 with `E-ITER-WRITE-DRIFT` and wave 11 does not end",
    ],
    "return-contract.md": [
        "Another session's run lock refuses it (`E-ITER-RUN-LOCKED`, exit 4, and nothing is written) unless the run is stopped",
        "When no stop is recorded, the first wave that is stale or has not ended by its end check",
        "`--final` checks no wave and closes the run in whatever state it is",
        "so a run closed with `--final` cannot be resumed or taken over",
        "or null until `plan/map.json` exists",
        "`stop` holds the code and `escalations` is empty",
        "A stop that is a wait (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) prints one `DECISION NEEDED:` line and no block (exit 5; every code with exit 5 in the error table is such a wait)",
        "and a usage stop (`E-ITER-USAGE`) and `E-ITER-NOT-A-PERSON-SESSION` print no block (`status --stop` then exits 2)",
        "`status --stop <E-ITER code>` prints the block for a stop and exits 0",
        "the block then has `run`, `wave` and `plan` null, board counts of zero, no escalation and the `next` text `fix the cause the message names, then run the command again`",
        "the `next` text of a stop is `fix the cause the message names, then resume`, except for `E-ITER-OVERWRITE-REFUSED`, where it is `reinstall the skill if a file changed, then start a new run with intake`",
        "The result line of `status` with a run carries `run`, `dir`, `outcome`, `wave`, `plan`, `report`, `final` and `next` (`status --stop` with no run carries only `outcome` and `stop`)",
        "only when the run lock exists (a run with none was already closed: no flip and no ClickUp line)",
        "a stale or unended wave 10 is listed as the approval wait",
        "(a first stale or unended wave 8 or 12 is not listed;",
        "(leave `--run` out for a stop before any run, with `--stop` and without `--final`:",
        "Between them, in this order, come: one sentence naming every unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row of the plan or links review; one entry for each failed, interrupted (`intent`), drifted or restricted write of the apply journal, with its one next step; each story the watcher would skip, from `ready-check.md`; and the board counts, when any of `closed`, `restricted` or `mismatches` is not zero",
        "`verified` counts as written, `already-correct` as unchanged, `skipped-closed` as closed, `restricted` as restricted, and `drift` and `failed` both as mismatches; `left-alone` and `intent` count nowhere",
        "(once, whatever `clickup_skill` holds and whether or not that skill is installed, and only when the run lock exists)",
    ],
    "refresh.md": [
        "`pull --refresh` and `pairs --new` need `--run`",
        "A run closed with `status --final` has no run lock, and the verbs that work on the plan need it (`status` does not, except that `status --final` is refused with `E-ITER-RUN-LOCKED` while another session holds the lock, unless the run is stopped)",
        "a run that an installed-file change stopped is not resumed (every verb that holds the lock gives `E-ITER-OVERWRITE-REFUSED`, exit 4), start a new run, and a run another session holds needs `worker --take-over` first, else the first verb that works on the plan gives `E-ITER-RUN-LOCKED`; the take-over also abandons every worker job still started and puts its stub back to the version the driver wrote when the wave backup holds it, and a run with no lock cannot be taken over",
        "every later wave that has a receipt is stale with the first one; the run resumes at the first stale or unfinished wave, whichever comes first",
        "`live` compares GitHub now with its baseline `live/plan-facts.tsv` (the wave 1 snapshot when that file does not exist yet) and exits 1 on a difference",
        '(without it: `E-ITER-SNAPSHOT-COUNT`, exit 1, "run pull first")',
        "(`manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv`, `plan/themes.tsv`; not the work map of wave 7); without one of those it exits 1 with a message and no error code",
        "The baseline holds the newest values after every call that reads GitHub, also after one that exits 1 on a difference (a call that stops before the read leaves it as it was), so a second `live` does not report the same difference again",
        "Wave R has no end check of its own and no wave line in `record.md` (the ordinary line a call adds is not one)",
        "An open issue of an in-scope repository that was opened since the snapshot is compared with the wave 1 `keys.tsv` every time, so it is reported on every `live` until `pull` is run again",
        "but only with a `--run` this session holds that is not stopped (without `--run` or without `--target` they give `E-ITER-USAGE`, exit 2; a `--run` that is not a run gives `E-ITER-RUN-NOT-FOUND`, exit 2; a run another session holds, or a run with no lock, gives `E-ITER-RUN-LOCKED`, exit 4; a stopped run gives the code of its stop, exit 4, with no not-built line, no record line and no receipt); they add a line to `record.md` and a receipt",
    ],
    "handoffs.md": [
        "`prepare qa --target handoffs` and `check qa --target handoffs` also print the not-built line and exit 2",
        "its files are covered the same way, so the plan code then changes",
        "The hash already covers the fenced body of every file under `handoff/` in this version (the lines after a line holding `BUILT-START` up to the next line holding `BUILT-END`, or to the end of the file when none follows; a file whose name starts with `.tmp-` is left out, and a file with no such lines still counts through its path), so a file put there by hand changes the plan code, and no verb of this version makes one",
        "but only with a `--run` this session holds that is not stopped (without `--run` or without `--target` they give `E-ITER-USAGE`, exit 2; a `--run` that is not a run gives `E-ITER-RUN-NOT-FOUND`, exit 2; a run another session holds, or a run with no lock, gives `E-ITER-RUN-LOCKED`, exit 4; a stopped run gives the code of its stop, exit 4, with no not-built line, no record line and no receipt); they add a line to `record.md` and a receipt, and never the wave 8 line",
        "(a run that is missing, held by another session, without a lock or stopped is skipped with no error and no line)",
        "while the run is not stopped (a stopped run reports `stopped` and lists no escalation)",
    ],
    "publish.md": [
        "(0 to 3, default 3)",
        "`published` in the result block is null while the run has no `publish/` sub-folder",
        "`intake` writes that line into a new run's `record.md`, and `intake --run` adds it to an older run's, so the wave ends and wave 13 reports it without any call of `publish-prep`",
        "while the run is not stopped (a stopped run reports `stopped` and lists no escalation)",
        "that is, no folder inside `publish/`",
        "the verb appends it (a stopped run gets no line)",
        "Once `record.md` holds the wave 12 line, wave 13 reports `outcome: partial`",
        "What gates that call is not stated in this version: the approval line may carry `no-publish` (after any `without` part and before any `accept-findings` part), which the approval row records as `no_publish` (`yes`, else `no`), and nothing reads that value yet",
    ],
    "dependencies.md": [
        "a `partial` line needs its scope and a `conditional` line needs its condition",
        "after any `card` ruling for that field has replaced it",
        "a value that is not a single key is read as nothing and gives no error",
        "Edges from cards, link rows, blocked-by links and rulings are not in that check",
        "is a row of the selection that is out and is not closed",
        "the message `<person>: a cycle among <keys>`, with no `E-ITER-CYCLE` code",
        "the `merge-scope` pairs of `plan/overlaps.tsv`",
        "only when that closes no cycle, otherwise the pair is skipped without a message",
        "state, assignees, board value, milestone, open blockers, whether the blockers could be read, pull requests, carry-over and picked-up",
        "only the evidence column is not compared",
        "when a story is not in the earlier read (unless a `move` ruling added it), or when an issue of a repository in scope has opened since the snapshot",
        "So does a line whose story waits for itself (`A -> A`): the problem is `a story cannot wait for itself`, and for a kind of the cycle check it also gives `E-ITER-CYCLE`",
        "The map keeps one edge for each story, prerequisite and kind: when two sources give the same edge, the first read wins",
        "so a story with two `after-state` lines keeps only the first",
        "A `merge-scope` pair between two owners adds that start check for the later story of the pair only",
        "every open issue assigned to a login whose person has left, and every key an effective `move` ruling sends to another iteration",
        "an issue opened since the snapshot is reported on every `live` until a new snapshot is pulled, because a live read does not update `keys.tsv`",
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
        "Any MAP check can also fail with the problem `the check could not read the map`",
        "An error of any other kind is not caught",
        "`build map` first rewrites a bare `#123` to `number 123`",
        "reads the state of a story from the snapshot's `keys.tsv`",
        "takes the board iteration from the live read when one exists",
        "the largest task itself never gets a proposal, even when it is below the minimum",
        "a card with no kind counts as `chore` and a kind outside the list sorts last",
        "with no Priority proposal, or one outside the four, sorts after Low",
        "a story with no Complexity on the board sorts after Complex",
        "a size outside the list sorts last",
        "a story `keys.tsv` does not hold counts as open",
        "a live read does not change it, as it does for `select`",
        "refuses (exit 1, nothing written) when a bare number is still left in the text",
        "MAP-19 repeats the bare-number test over the written texts (MAP-18 tests the dashes)",
        "otherwise it names that prerequisite",
        "from another run file, or a value of the wrong type",
        "a `KeyError`, `IndexError`, `TypeError`, `ValueError` or `StopIteration` inside the check",
        "so a dependent with two edges to it counts twice",
        "the start line names it only when the story has no `hard` or `planned-order` prerequisite of the same owner",
        "a `partial` edge adds a note and, when the other story has another owner, a start check",
        "also makes `build map` fail with exit 1 and no error code (the problem names both pairs)",
    ],
    "select.md": [
        "It refuses (exit 1, nothing written) unless wave 4 ended, and when an issue has no card",
        "When a live read exists, its state and board iteration of an issue replace the snapshot's",
        "every issue of `manifest.tsv` that `keys.tsv` knows has exactly one row",
        "(active, with write access to its repository and the capabilities its card needs)",
        "all problems are in the `errors` list of the receipt for that call",
        "and also `keys.tsv`, `manifest.tsv`, `board.tsv`, `issues.tsv`, `parents.tsv` and `live/plan-facts.tsv`",
        "appears only when the run already holds a stop, because `select` checks no file it writes",
        "is raised by `ruling add`, not by `select`",
        "are each `E-ITER-RUN-NOT-FOUND` (exit 2); a missing `--run` is `E-ITER-USAGE`",
        "a card's `hard-depends-on` token or a `dependency` ruling value counts only when it has the form of a story key",
        "`plan/buckets.md` (the themes and their dependencies), `plan/link-dependencies.tsv`, `blocked-by.tsv`",
        "and only when the Iteration write is switched on in the config and the issue is open in the live read",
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
    "ruling names; a Status of `Backlog` counts as not set), never approves",
    "an `assignee-remove` ruling names (a Status of `Backlog` counts as not set), and `Approved`",
    "ruling names; a Status of `Backlog` counts as not set), or write to ClickUp",
    "its result line carries `wave=` and `next=`, and the status report `status/<stamp>.md` it writes says where the run resumes",
    "(`refs/cards.md` lists every cause of that stop)",
    "it refuses a person who is not the approver (`E-ITER-NOT-APPROVER`), a relay without a coordinator's name, `--relayed-by` on the chat channel, an `--at` that is not an ISO 8601 time",
    "(the config loader gives each field a default when it is absent)",
    "`brief`, `ruling approve` and `apply --approved` raise it while",
    "for `status --final`, for `status --stop <code>` and for a plain `status --run`",
    "`gh auth status` fails: gh is not signed in, is missing or timed out (no token scope is checked)",
    "a repository's live full name differs from the configured one (compared without regard to letter case), or its node id differs from the one the run recorded",
    "a repository is not owned by the configured organization (compared without regard to letter case)",
    "(`status` does not raise it for those two: it writes its report without them)",
    "(both only for a repository that is in scope)",
    "(the reads of people access, approver list files, the blocked-by list and the trigger label time are recorded as `unknown` instead and do not stop the run)",
    "a read answer has no Date header (only inside an `apply` row at wave 11, where it is journaled `failed` and the verb exits 1 with `E-ITER-WRITE-FAILED`)",
    "but `apply --approved` then compares it with a time that has one and ends with an uncaught error and no `ITERPLAN` line, so give the offset",
    "(and the run root folder when it is missing, and, during a worker wave, pointer files under `~/.local/state/superclaude/iteration-plan/pointers`)",
    "the gh login is the configured writer, repositories read (owner, name and fork parent checked), the Project and its Iteration field resolved, an Iteration picked",
    "and the board items read equal to the Project's own total",
    "every theme in one feature and within `link_slice_size` of `data/thresholds.json`, every dependency edge with its evidence (a `partial` edge with its scope, a `conditional` edge with its condition), no cycle, and the buckets file quiet and flipped to `Status: complete`",
    "with none, the approval or the config must have taken every row out of the run",
    "the configured Project does not resolve, or its Iteration field is missing or is not an iteration field",
    "the gh wrapper refuses a call (a repository the config does not name, a command or a write this skill does not use; inside an `apply` row it is journaled `failed` and the verb exits 1 with `E-ITER-WRITE-FAILED`)",
    "or a worker or `quiet` call is refused for its arguments (not a worker wave, a bad or reused id, no `--stub`, a missing stub or one written after the wave started or whose first line is not exactly `Status: incomplete`, a reused prompt file name, a path outside the run folder, or a `quiet` path that is not an existing file)",
    "the team file breaks a rule (the message states the rule broken), the team file changed since the run was made and `intake --run` is called without `--amend`",
    "or the run's saved copy of the team file (`config.lock.json`) no longer passes the rules when any verb after intake reads it",
    "| `E-ITER-CONFIG-INVALID` | any |",
    "a usage error: no verb or a first word that starts with a dash, an unknown verb",
    "or, at the `Approved` write, the writer's person is not the approver (inside an `apply` row either is journaled `failed`",
    "or the field values of a board item spill onto a second page (`pull` and `live` then print this code with exit 1)",
    "unless the caller changes it: a wave 0 read of a repository itself is `E-ITER-REPO-UNREADABLE`, `status` writes any read failure into its report and exits 0, and inside an `apply` row it is journaled `failed`",
    "or the board items read differ from the Project's own total (both after one re-pull; `status` writes this into its report and exits 0)",
    "| `E-ITER-SNAPSHOT-COUNT` | 1, 2, 10 (`status`, any wave) |",
    "a run file was changed, or a new file appeared, outside its one writer during a worker wave",
    "(this last stop marks the run stopped, and a later verb that holds the lock of a stopped run gets this code too; `status` does not)",
    "a stub was already replaced once, an end check finds no start record for its wave, the guard preflight refused, or no `HOME` is set when a worker is started, end-checked or taken over, or when `brief` reads the model list",
    "| `E-ITER-WORKER-STALLED` | 2-4, 9, 10 (`brief`), and any wave for `worker --take-over` |",
    "usage stop; a `status --stop` call that leaves out `--run`, or names an existing run, still prints the result block for it",
    "a planned key that is not in the earlier read (unless a `move` ruling just added it)",
    "a read failed inside a row, the trigger label, board item, target iteration or Project option a row needs does not exist, a row it requires failed, ended in drift or never ran",
    "the issue is already approved or its approval cannot be read, or the read-back shows",
    "(inside an `apply` row the guard can also give it, journaled `failed`; the verb then exits 1 with `E-ITER-WRITE-FAILED`)",
    "(inside an `apply` row the guard can also give it when the approval line drops `approved`, journaled `failed`; the verb then exits 1 with `E-ITER-WRITE-FAILED`)",
    "(a `without` or `accept-findings` part with a bad list, or extra words after the allowed parts)",
    "wait for the approver (an unresolved strict row is fixed by a new round, or by a new loop once the ledger is at its cap, never accepted)",
    "`check buckets` finds a cycle among the Dependencies edges of kind hard, partial, completion or planned-order (conditional and after-state edges are not followed)",
    "| `E-ITER-REVIEW-CAP` | 4, 9, 10, 11 |",
    "| `E-ITER-LIVE-DRIFT` | 10 |",
    "`live` finds a value that differs from the previous live read (the snapshot on the first read)",
    "or an in-scope issue opened since the snapshot",
    "`apply-plan.tsv` is missing, was edited by hand or no longer matches what the last ok `plan-writes` read (a rebuild that leaves the same bytes is not stale; with no ok `plan-writes` receipt it is stale), a newer live read is not among the files `plan-writes` read",
    "`brief` builds plan rows that differ from the file",
    "`ruling approve` is given a line with an old plan code",
    "an action is left unsettled (its last state is `intent`), or the guard refused `approved`; it wins over `E-ITER-WRITE-DRIFT` when both hold",
    "or the read-back shows a value that is neither the planned one nor the old one, and nothing failed or is unsettled",
    "or that has an open blocker or a blocker list that could not be read",
    "has no handler (`prepare place`, `build handoffs`, `check handoffs`, `publish-prep`, `prs`)",
    "the not-built forms of built verbs (`pull --refresh`, `pairs --new`, and `--target handoffs` or `--target refresh` of `prepare qa` and `check qa`) print `run=` and `dir=` after it",
    "that Python's `datetime.fromisoformat` reads (a trailing `Z` counts as UTC; a time with no UTC offset passes this check",
    "so a change to any of them hides an earlier PASS and the last verdict reads as none",
    "the newest `apply --approved` that recorded an approval (a later refused attempt does not count)",
    "(that test applies only when a journal exists;",
    "(the branch role wait first prints one explanation line for each unresolved role)",
    "or set `Approved` other than through `apply --approved` after the approver's recorded line (its guard checks the account and the writer's role, then the approval)",
    "except a usage stop, a start as a worker and a wait",
    "so two sessions that give no id share one lock",
    "though a failed listing of the approver folder does stop it, unless the caller changes it:",
    "(with no `HOME` set the call stops with `E-ITER-WORKER-STALLED` after moving the lock)",
    "and `ready-check`, which reads GitHub only |",
    "| `E-ITER-RUN-NOT-FOUND` | any |",
    "| `E-ITER-REPO-REFUSED` | any |",
    "| `E-ITER-REPO-RENAMED` | 0 |",
    "| `E-ITER-PROJECT-FIELD` | 0, 11 |",
    "| `E-ITER-OVERWRITE-REFUSED` | any |",
    "| `E-ITER-LIVE-STALE` | 9-11 |",
    "| `E-ITER-APPROVAL-STALE` | 10, 11 |",
    "| `E-ITER-WRITER` | 0, 11 |",
    "| `E-ITER-GH-READ` | any |",
    "| `E-ITER-RUN-LOCKED` | any |",
    "the map or the rulings changed after the newest live read",
    "(`status` takes no lock; `status --final` is refused only while another session holds it and the run is not stopped)",
    "a branch role the plan needs (`daily` for each in-scope repository, and the handoff roles for the handoff-home repository)",
    "the approver case is only ever journaled that way, never a verb stop",
    "a `partial` edge with its scope, a `conditional` edge with its condition",
    "`ruling list` prints one row per ruling before it",
    "whose first line is not exactly `Status: incomplete`",
    "ended in drift or never ran",
    "a rebuild that leaves the same bytes is not stale; with no ok `plan-writes` receipt it is stale",
    "(it also refuses an approval id with no row in `approvals.tsv`, a plan that holds a blocked-by write kind, a plan that changed since the approval, an unresolved Missing, Safety, Data-loss or unreadable review row as a wait, an account that is not the configured writer and a Project other than the one intake recorded)",
    "holds more issues than `link_slice_size` of `data/thresholds.json`",
    "and a `live` read later than the approval (which `apply --approved` requires, with a current write plan)",
    "no team file `branches` entry (counted only when the repository has no identity file) and no ruling",
    "`carryover` finds the board read incomplete, or `ongoing` writes a row count that differs from the open in-scope issues",
    "the configured Project does not resolve, or its Iteration field is missing or is not an iteration field (a missing Status, Pipeline or Approved name only makes a repository not watcher-ready) | stop | 2 |",
    "or ended at its cap with no open Decision row to accept; `ruling approve` also refuses when the approval line does not name every open Decision row of a plan review at its cap",
    "a handoff needs a route and has none (no code raises it in this version)",
    "a hand edit inside a fenced body (no code raises it in this version)",
    "a published copy could not be read to verify hand edits (no code raises it in this version)",
    "The files the driver builds whole (the plan record, overviews, `approval-brief.md`, `result.md`, the status reports, the apply files) carry no such line",
    "the `gh` wrapper (reads, and the closed list of writes that `apply` and the `Approved` guard make)",
    "a key or table refusal prints this code too, with exit 1",
    "a verb that needs the snapshot (`carryover`, `ongoing`, `prepare`, `live`) finds none",
    "a stub a worker started would be overwritten without `--rebuild`",
    "(also in `prepare qa --target plan`, wave 9)",
    "the plan review has not run, has not passed, or went stale after a PASS",
    "names an `accept-findings` token that is not an open Decision row at its cap",
    "or `approval-brief.md` is missing or was built for another plan code",
    "`superclaude --version` does not run",
    "the run has no lock, or a new run folder name already exists",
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
