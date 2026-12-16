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
    "8": [
        "whose child has the state `open` exactly",
        "a child that neither file holds is not counted as open",
        "the two are not the same test and the text does not make them agree",
    ],
    "12": [
        "a line of `open-questions` with exactly three parts separated by a vertical bar"
    ],
    "7": [
        "the pull requests that `ongoing.tsv` lists as closing or naming it",
        "so with no current snapshot there are none",
        "a branch with no slash adds no login",
        "logins are compared without regard to letter case",
        "The evidence is the assignees column of that `ongoing.tsv` row",
    ],
    "15": [
        "A person ruling leaves only the person it names",
        "a value there that is unknown or missing leaves the config value",
        "a repository that is not in the person's access map counts as none",
        "the stricter of the config and the access that intake read from GitHub and kept in `facts.json` as `people_access`, which the `live` verb does not change",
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
        "and only for an earlier owner who is still in the config",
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
        "the stricter of the config and the access that intake read from GitHub and kept in `facts.json` as `people_access`, which the `live` verb does not change",
        "a value there that is unknown or missing leaves the config value",
    ],
    "MAP-16": [
        "the number of table rows equals the owner's story count",
        "so extra text after the expected counts passes",
        "(the rows are counted, not compared)",
        "and every owner of a story has an overview",
        "a line whose first cell starts with `Feature` is taken for the header and is not counted (so a row whose feature name starts with `Feature` is missed)",
    ],
    "MAP-17": [
        "a repository the config names",
        "a fenced worker text that ends in `...` before its closing sign",
        "The exemption is a fixed set of exact texts, each only in the shortened form the build wrote",
        "Any other text the build shortens is not exempt",
        "so any other ellipsis fails, one in a title or a note that nobody cut off too",
    ],
    "MAP-20": [
        "or `2026-12-12T05:56`",
        "is followed at once by its zone label, a short name and the zone in brackets",
    ],
    "MAP-21": [
        "minute, hour, day, week or month, singular or plural",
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
    "MAP-19": [
        "A problem whose message holds the word `dash` is left out, because MAP-18 owns the dashes",
    ],
    "MAP-18": [
        "(the em dash or the en dash, no other character)",
    ],
    "MAP-4": [
        "An edge of a story to itself is left out of the lanes and fails this check",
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
    "a `person` ruling names (recorded by the approver, by the session or by another person of the config, each with a source)",
    "(by rules 1 to 4, or by this rule for another partner)",
    "`person` (one story, one owner) is recorded with `ruling add` by the approver, by the session or by another person of the config (`--by`), each with a source",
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
    "which the `live` verb does not change (`assign` reads nothing from GitHub). A value there that is unknown or missing leaves the config value. A read that failed is stored as `unknown`, and only that case is reported",
    "write access as defined under Candidate owners (an access value that is unknown or missing leaves the config to decide)",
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
        "a `writer` that is not a person id, a capability tag that no active person holds, an area owner who is not active, the reserved feature id `other`, a theme listed in two features, two task ids that collide, a handoff role that is not `daily`, `staging` or `release`, and a number outside its allowed range.",
        "(a list that cannot be read is skipped, not a stop).",
        "the approver rule is `yes`, `no` or `unknown`, decided in this order:",
        "otherwise the list files on the daily branch are read (the files with the list suffix in the approvers folder, both named in `data/release-pieces.json`):",
        "(`--amend` without `--run`, or any other argument the parser refuses; also, with exit 1 because the table error carries no code, an `intake --run` on a run whose `rulings.tsv` is not a table the table reader accepts)",
        "The owner must be the configured organization",
        "(a repository with an identity file and a non-empty `branches` map is `E-ITER-CONFIG-INVALID`)",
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
        "`no` when the writer's account is not a user, before the daily branch is looked at (so a writer who is not a user with no daily branch is `no`, not `unknown`); `unknown` when there is no daily branch",
        "any other failure of it, a failed listing of the approvers folder included, stops intake with `E-ITER-GH-READ` (exit 3), so for the approvers folder the rule is not `unknown` and the run stops",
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
        "`yes` when the writer's account id is on a list that was read, `no` when every list was read and the id is on none, and `unknown` when no list file exists there or a list could not be read and the id is on none of the others",
        "a verb that opens a run takes the group and other permission bits off an older, wider folder",
        "(adding, removing or reordering a repository entry is refused too)",
        "This list is not complete: `_read_json`, `load` and `validate` in `lib/config.py`, with the small checks they call (`_obj`, `_str`, `_int`, `_bool`, `_list`, `_pat`), hold every refusal, among them a team file that is not a regular file or not valid JSON",
        "(leave `--run` out when the stop came before any run)",
        "a name that does not resolve only makes a watched repository not watcher-ready",
        "so the folder is closed to other local users and every file in it is private to the owner",
        "`intake --run <run dir>` (after a branch-role ruling, or with `--amend`) reads every live fact again and rewrites `facts.json`; the repository node ids must still equal the ones the run recorded",
        "A list holds one account id per line; empty lines and lines that begin with `#` are skipped.",
        "A read that accepts a 404 as an answer (the organization's issue fields, the identity file and the branch it is read from, the approvers folder and the trigger label) is not wrapped",
        "(the writer's own comes from the repository read, and a person whose access cannot be read is recorded as `unknown`, not as a difference) and the open milestones of each in-scope repository",
        "`E-ITER-RUN-LOCKED` (a run folder name that already exists, or, for `intake --run`, a run whose lock is missing or held by another session)",
        "It records one `config-change` ruling per changed top-level key, backs up the old `config.lock.json`, and marks stale the first wave that reads each changed key and every later wave.",
        "When no top-level key has a different value (an edit of whitespace or key order only), it records nothing, backs up nothing and leaves `config.lock.json` as it was; the result line shows `config_changes=none`, and a plain `intake --run` on that file still stops.",
        "(a flag of the command; the driver script takes the folder it finds as `--run <run dir>`)",
        "it is written into the `record.md` of a new run and ignored by `intake --run`",
        "The file is recorded in `facts.json`, so a run folder that has no `facts.json` records none and the install default is used.",
        "except an `intake` call that stops before it has taken in the run (every stop of the team file, the lock and the live reads), which prints no `run=` or `dir=` even for an existing run",
        "Sessions are told apart by `--session`, else `ITERPLAN_SESSION`, else the word `session`, so two sessions that give no id share one lock.",
        "The organization's issue fields are read in every run, whether or not a repository is watched, and a failure of that read other than a 404 stops intake with `E-ITER-GH-READ` too.",
        "The quoted words must hold, between straight or curly double quotes, a span as long as `RE_QUOTE` of `lib/rulings.py` requires; a source without such a span is refused with `E-ITER-RULING-INVALID` (exit 4).",
        "and inside it the empty folders `receipts`, `tmp`, `backup` and `guard`.",
        "It also replaces `config.lock.json` with the bytes of the edited file, and, when a worker wave has already recorded the install hashes, moves the config hash in `state.json` to the new file",
        "`E-ITER-REPO-REFUSED` (exit 4) also comes from the check that `lib/gh.py` makes on every `gh` call: a call whose text holds `://`, `--hostname`, `GH_HOST`, a placeholder form such as `{owner}`, or the letters `orca` in any case is refused.",
        "Each of these is percent-encoded before the check, so only `orca` in any case, `--hostname` and `GH_HOST` in it stop the run under this code.",
        "A person's login and the path of an approvers list file reach the check without encoding, but a refusal there is caught: the person's access is recorded as `unknown` and that list counts as unread.",
        "A repository or organization name that holds any of them is not this code: the repository read turns every refusal into `E-ITER-REPO-UNREADABLE` (exit 3).",
        "In intake the values that reach this check include the default branch of an in-scope repository and, for a watched repository, its daily branch and its trigger label.",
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
        "`inputs/<key>.md` (each as that issue's comments are read),",
        "writes the inputs, stubs and prompts batch by batch, then `manifest.tsv`,",
        "and only then registers one worker per batch.",
        "Each card is read as `parse_cards` of `lib/cards.py` returns it: every field line, and every continuation line of a field (a line that starts with two spaces or with `- `),",
        "`Status: complete` that is not byte for byte what the checker flipped",
        "(`record.md`, `state.json`, `run.lock`, `workers.tsv`, every file under the folders `receipts`, `guard`, `backup` and `tmp`, and a file whose name starts with `.tmp-` are not compared);",
        "`worker --end-check` ends the call with `E-ITER-WORKER-STALLED` (exit 4) for a failed stub only when such a row already exists (otherwise it exits 1 and a replacement may be started), and a registration for a stub that has such a row stops the same way",
        "`check cards` does not look at the worker rows for this.",
        "so there the first failed `check qa` after a restart already stalls with no replacement.",
        "Failed calls that are not stops (exit 1): `prepare` without a snapshot (`E-ITER-SNAPSHOT-COUNT`),",
        "so a restarted job that then fails its end check still gets its replacement",
        "A second failure of the same stub, after its replacement, ends the `worker --end-check` call with `E-ITER-WORKER-STALLED`.",
        "The newest `check cards` call that carried wave 2",
        "`check cards` and the worker loop make no GitHub call)",
        "Left out of the list above, because they come from the opening that every verb shares and from reading the run's own files:",
        "This is the cards path; on the review path of `refs/review.md` `check qa` adds a third test that counts worker ids",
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
        'With no open in-scope issue it writes nothing and ends there, before the preflight (it writes no `manifest.tsv` then, so unless an earlier call left one, `check cards` fails with "run prepare first" and wave 2 never ends)',
        "a stub file that exists and whose worker row is `started` or `filled` refuses with `E-ITER-OVERWRITE-REFUSED`, exit 4, unless `--rebuild` is given; `prepare` itself registers every worker as `started` before any is launched, so a second plain `prepare` is refused at once, while a stub whose workers are all `abandoned` or `replaced` is overwritten without `--rebuild`",
        "The body is cut at the fixed length `BODY_CHARS` of `lib/cards.py` with no note; all the comments of one issue together, in the order GitHub returns them (the code does not sort them), are cut at `COMMENT_CHARS` with a note where they are cut; so a worker never sees the rest, and `check cards` does not check that a linked comment exists",
        "the part of `gate` before the colon must be a word of `card_gate_kinds` in the vocabulary",
        "`open-questions` is `none` or each open question must read `- question | kind | answer` (the leading dash is optional)",
        "the four machine lines (`Title`, `Repository`, `Input`, `Input hash`) must be present and every card field must be present and not empty",
        "has not changed since its current worker was registered (by `prepare`, or by `worker` for a replacement) and `worker_deadline_minutes` have passed since then (a stub with no `started` or `filled` worker row has no deadline), exits 1",
        "(only the stop for an installed file marks the run stopped)",
        "a replacement refused for its arguments (exit 2) changes nothing, and a stub that was already replaced once is refused with `E-ITER-WORKER-STALLED` (exit 4)",
        "A restart after `--take-over` therefore does not use up the one replacement a stub is allowed: `--take-over` marks the job `abandoned`, only a `started` or `filled` job becomes `replaced`",
        "once it has reset the wave 2 worker records when any exist, in any state",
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
        "exits 1 and prints `waiting` (how many files wait), and `why` and `file` of the first",
        "(a line a worker set itself, or a flipped file a worker edited) is put back to `Status: incomplete` (`why` then says a worker flipped the status itself when the first file that waits is that one; every file that waits is in `errors`), but only on a call where every file already passed these checks",
        "A failed check prints the number of problems and the first one (`problems`, `first`); every problem is in the `errors` list of that call's receipt",
        "puts the stub of each job still `started` (of any wave) back to what the driver wrote and marks that job abandoned",
        "It first checks the installed files against what the run recorded, then the run folder",
        "either stops the wave with `E-ITER-OVERWRITE-REFUSED` (exit 4) before any job is judged",
        "(`wave`, `filled`, `failed`, `worker`, `why`)",
        "start with a letter or a digit",
        "that no earlier worker of that stub used",
        "(it must also be one the wave started with)",
        "The replacement puts the stub back to what the driver wrote and marks the earlier job `replaced`",
        "(only a call that exits 0 or 1 does; a call that stops with exit 2 or higher carries no wave and is not counted) exited 0 and every `cards/batch-*.md` reads `Status: complete`",
        "On the cards path (wave 2) the one replacement is counted by a `replaced` row of that stub in `workers.tsv`, and by nothing else",
        "a project copy of the worker agent (under `--root`) that is not byte for byte the user-level copy or the shipped copy, whichever of the two exists (so also when neither exists; the shipped copy exists only in a checkout of this project)",
        "(a read that still fails after `TRIES` of `lib/gh.py` tries ends the call with `E-ITER-GH-READ`, exit 3; see Stops)",
        "`E-ITER-GH-READ` (exit 3, from `prepare` only: the comments of an issue could not be read from GitHub after `TRIES` of `lib/gh.py` tries",
        "(so the restart of a job whose stub was already replaced once is refused, and a `prepare --rebuild` stops at the registration of that batch's worker, after it rewrote the files and after the workers of the earlier batches were registered)",
        "The two `replaced` row tests of `worker --end-check` and of the registration are the same on every worker wave (3, 4 and 9 too).",
        "on the review path of `refs/review.md` `check qa` adds a third test that counts worker ids (two ids that ever held the stub stall it, whatever their states)",
        "since the wave's start record was made (`prepare` makes a new record, so after a rebuild the list of used names starts again)",
        "The replacement command runs the preflight of step 1 first (after it has checked that the wave is a worker wave and that `--id` and `--prompt` are given, and before it checks the stub, prompt and id), so a failed preflight stops it with `E-ITER-WORKER-STALLED` (exit 4) and changes nothing.",
        "its file must exist, at least one `--stub` is needed, and every `--stub` and `--input` path must lie inside the run folder, as the prompt must",
        "A comment read that fails after its tries therefore stops the call after the reset (when rows existed) and after the inputs, stubs and prompts written so far (this call has not written its `manifest.tsv`; one left by an earlier call stays), with no worker registered; run `prepare` again.",
        "(the worker id is `card-NN`, or `card-NN-r<k>` when `workers.tsv` already holds a row for that stub, whatever its state and whether or not `--rebuild` was given, with `<k>` the number of worker ids that ever held the stub)",
        "(the groups sorted by repository key, which fixes the `batch-NN` numbers)",
        "(every `started` or `filled` row becomes `abandoned`, the wave's pointer files and start record are dropped, no row is deleted)",
        "then starts the wave (the preflight runs again; the installed scripts, data, templates, agent copy, guard and team file are compared with the hashes the run recorded earlier, if it recorded any, and a difference stops with `E-ITER-OVERWRITE-REFUSED` and marks the run stopped, see Stops; the current hashes are recorded; a snapshot of the run files with backup copies is made)",
        "A failed preflight starts no worker and stops with `E-ITER-WORKER-STALLED` (exit 4), naming its cause: `HOME` unset or empty; the guard script absent or not an executable file",
        "a `realpath` that does not accept `-m` (or cannot be run, or does not answer in time)",
        "is made one neutral line (whitespace collapsed, backticks and angle brackets turned to spaces, square brackets to round ones, control characters dropped) and cut at `WORKER_TEXT_CAP`, so a line longer than that is judged on its cut text and can fail the checks below",
        "a driver file that changed outside the stubs of the wave's `started` or `filled` workers is restored from the backup",
        "This list is the stops that belong to this wave's own work, with their causes; it is not every code the verbs of this wave can end with (the kinds left out follow it).",
        "`E-ITER-WORKER-STALLED` (exit 4: a failed preflight, including `HOME` unset; a stub already replaced once at a registration; a failed stub whose replacement also failed at `worker --end-check`; a wave with no start record)",
        "`E-ITER-OVERWRITE-REFUSED` (a run file other than a worker's own stub changed or appeared during a wave (the files that step 2 of the worker loop says are not compared do not count), `prepare` would overwrite a stub a worker started and `--rebuild` was not given, or the installed scripts, data, templates, agent copy, guard or team file differ from what the run recorded;",
        "after a stop for an installed file the run is marked stopped and every later verb of the run that this version has built, except `status`, refuses with exit 4 under this same code (a verb that needs the lock checks the lock first, so a session that does not hold it gets `E-ITER-RUN-LOCKED`), `worker --take-over` too, so reinstall the skill and start a new run",
        "`E-ITER-RUN-LOCKED` (exit 4: another session holds the run lock, which `worker --take-over` moves to this session; or the run has no lock, which `worker --take-over` refuses with the same code)",
        "`E-ITER-USAGE` (exit 2, every verb: a missing or unknown option, no `--run`, or for `worker` no `--wave` (`--take-over` needs none), or no `--id` or `--prompt` when starting a worker)",
        "`E-ITER-RUN-NOT-FOUND` (exit 2: for every verb no run folder (or one without `state.json`); for `prepare` and `check cards` no `config.lock.json`, or one that is not readable JSON; no `facts.json`, at the start of the call for `check cards` and `worker` (except `--take-over`), and for `prepare` only at the wave start, after the files and `manifest.tsv` are written; and for `worker` an argument that is refused, which changes nothing)",
        "`E-ITER-CONFIG-INVALID` (exit 2: the run's `config.lock.json` does not validate; of this wave's verbs only `prepare` and `check cards` read it, a verb of another wave that reads the config gives it too)",
        "`prepare` with a prompt that still holds an `@@` marker after its values are filled (from the template, or from a filled value such as a meaning in the team file; no code; it fails at the first batch whose prompt holds one, after the inputs and stubs written so far and before any worker is registered), `check cards` problems and waits, `worker --end-check` with failed jobs, and a run table or key rule that does not hold (its line shows `E-ITER-USAGE` with exit 1)",
        "It takes every open in-scope issue from the wave 1 snapshot and reads that issue's comments from GitHub, every page",
        "The characters dropped are not only control characters: format characters (zero width and bidirectional marks), surrogate and private-use characters and line and paragraph separators go too.",
        "One more stop is possible from the comment reads of `prepare`: `E-ITER-REPO-REFUSED` (exit 4), which `lib/gh.py` raises for a `gh` call whose text holds the letters `orca` in any case, `--hostname` or `GH_HOST`, and a repository name in the team file may hold any of them.",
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
        "(`link_slice_size` in `data/thresholds.json`).",
        "(an issue whose key has the same prefix as the issue whose text is read);",
        "so `ABC-1` is not found in `ABC-12`, and a key must match exactly, capitals counted;",
        "the title is compared in lower case, only the letters a to z and the digits count so that any other character ends a word, and the stop words are `title_stopwords` of `data/vocabulary.json`)",
        "the extension is letters or digits of the length range the `PATH` pattern of `lib/links.py` sets, and no word character may follow it);",
        "the whole quoted text is the identifier and the two spellings must be the same, capitals counted).",
        "(this holds only while the report's worker row is `started` or `filled`).",
        "This list is the stops that belong to this wave's own work; it is not every code its verbs can end with. Left out, because `pairs`, `check links` and `apply links` share them with every verb (their causes are in the Stops section of `refs/cards.md`):",
        "Failed calls that are not stops (exit 1):",
        "needs wave 3 ended (exit 1 otherwise)",
        "A stub whose worker row is `started` or `filled` is refused (`E-ITER-OVERWRITE-REFUSED`) unless `--rebuild` is given",
        "a links review round (`prepare qa --target links`) that gets past its own checks (the round cap, complete link reports and `plan/link-dependencies.tsv`, the preflight, the review stub overwrite check, the live reads and the prompt fill) marks the `started` or `filled` wave 4 worker rows abandoned, so after such a round `pairs` no longer refuses and overwrites the filled reports",
        "a pair of type `none` carries only the adjustment `none` or `confirmed`",
        "the adjustment forms are fixed in `lib/links.py`",
        "`plan/link-dependencies.tsv`, `plan/overlaps.tsv`, `plan/same-owner.tsv`, `plan/connected.tsv` and `plan/questions.tsv`",
        "once the real apply has run, the dry run must report no changed file",
        "and there is no `plan/links/slices.tsv`",
        "a card names the other issue in `hard-depends-on`, `blocks`, `soft-related` or `overlap-candidates`",
        "the text of one issue (its body and its comments, not its title; the body is cut at `BODY_CHARS` and all the comments together at `COMMENT_CHARS` of `lib/cards.py`, so a key, path or identifier past the cut is not seen) holds the other's key, or `#<number>` for an issue of the same repository",
        "a key is not seen directly after a word character or a hyphen, and `#<number>` is not seen directly after a word character, a slash or `#`; neither is seen directly before a digit",
        "writes an empty `plan/pairs.tsv`, skips the guard preflight",
        "when a pair exists the guard preflight runs first (a failure is `E-ITER-WORKER-STALLED`, exit 4, and no plan file is written)",
        "With no pair, `check links` and `apply links` return ok and write none of the five files, `plan/questions.tsv` included",
        "(letters or digits, at least the minimum length `title_words` of `lib/links.py` sets, not all digits, not stop words;",
        "they name the same path text (one with a directory part and an extension, written the same way: `./src/a.py` is not `src/a.py`, and a path that follows a slash, dot, hyphen or word character, such as an absolute path or the path inside a URL, is not seen;",
        "the same backtick-quoted identifier (letters, digits and underscore, starting with a letter or underscore, at least the minimum length `IDENT` of `lib/links.py` sets;",
        "a pair belongs to the slice that holds its first key (the smaller one, by key prefix in plain character order and then by number)",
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
        "(the field is split at commas and any white space, each piece is cut at its first colon and counts when what is left is a key, so a key written after a space, even inside a note, is an entry too; each line of the field, the first and every continuation line, is made one neutral line and cut at `WORKER_TEXT_CAP` of `lib/cards.py` before this, so a key past the cut is not seen; the card of either issue can name the other)",
        "(both issues must be issues of this run, that is keys of `manifest.tsv`; an issue never pairs with itself, and a key outside the run makes no pair)",
        "`pairs --new` belongs to wave R and is not built in this version (exit 2, status `not-built`)",
        "(a stub whose file does not exist is not refused)",
        "(this runs only after the guard preflight and the refusal above have passed, and when a wave 4 worker record of any state exists; it then also drops the wave 4 start record and the worker pointers, so the next start records the rewritten stubs; a call with no pair, or one that stops at the preflight or the refusal, changes no worker record)",
        "With no `plan/links/slices.tsv` and no `no-pairs` recorded, `check links` and `apply links` both fail with exit 1 and the message to run `pairs` first.",
        "`apply links` judges the reports exactly as `check links` does (any problem is exit 1 and nothing is written) and needs every report to read `Status: complete`.",
        "The pattern reads each line of the field after it was made one neutral line and cut at `WORKER_TEXT_CAP` of `lib/cards.py`, so a phrase past the cut is not seen.",
        "otherwise when the newest `check links` call and the newest `apply links` call that carried wave 4 (a call that exits 0 or 1 does; a call that stops with exit 2 or higher does not, and a dry run is an `apply links` call) both exited 0, the reports still pass the judging of `check links` and `apply links --dry-run` changes nothing, and the links review ledger passes",
        "The ledger is the one of the current loop, named by a hash of the wave 4 slice of the config and of those of `keys.tsv`, `issues.tsv`, `parents.tsv` and `blocked-by.tsv` that exist, so a change to any of them hides an earlier PASS.",
        "The ledger test is `ledger_gate` of `lib/review.py` (gate G5, the link synthesis review), and a ledger that passes with deferred Decision rows counts as accepted at the cap.",
        "`E-ITER-USAGE`, `E-ITER-RUN-NOT-FOUND` and `E-ITER-CONFIG-INVALID` (exit 2; `pairs` reads the config at its start, `check links` and `apply links` only once link slices exist)",
        "`pairs` when wave 3 has not ended, or when a worker prompt still holds an `@@` marker after its values are filled (no code; it fails at the first slice whose prompt holds one, after the plan files and stubs written so far and before any worker is registered); `check links` and `apply links` when there are no link slices and `no-pairs` is not recorded, when a report fails its checks, and, for `apply links`, when a report is not complete; `check links` while it waits; and a run table or key rule that does not hold (its line shows `E-ITER-USAGE` with exit 1)",
        "The no-pair case holds only while there is no `plan/links/slices.tsv`.",
        "A `pairs` call with no pair writes an empty `plan/pairs.tsv` but does not remove a `slices.tsv`, the report stubs or the wave 4 worker rows that an earlier call wrote.",
        "`check links` and `apply links` then judge those old slices against the empty `pairs.tsv` and fail with exit 1 (a stub fails as a stub, a filled report because its PAIR blocks are no longer the slice's pairs), so the wave does not end.",
        "this is the no-pair case of step 1, which needs no `plan/links/slices.tsv`.",
        "Only one indented line can follow the colon: with two, the adjustment fails.",
    ],
    "review.md": [
        "replacement reviewer is a second worker id on the same round stub: it is made by the replacement start of the worker loop (`refs/cards.md`) or by `prepare qa` run again for the same round (`--rebuild` is needed when a worker started the stub),",
        "On this review path the two stops do not use the same test.",
        "and with one worker id on the stub a failed report exits 1 and a replacement may be started. So after `prepare qa` is run again for the same round (with `--rebuild` once a worker had started the stub), or after `worker --take-over` and a restart of that reviewer (a restart is a new worker id),",
        "the status `ledger revise` gives a row after a fix, until a later round confirms it),",
        "(for `brief` the check that a map exists, for both the",
        "in the approval line (`brief` lists only the open Decision rows of the plan review,",
        "(it computes the plan code from the plan as it is now); other changes are not named here);",
        "Rows of the other three categories are never deferred by the session",
        "for `plan` it needs `PLAN.md` and `apply-plan.tsv` (a missing `apply-plan.tsv` is already the `E-ITER-LIVE-STALE` stop above;",
        "nothing strict is unresolved and the candidate is unchanged (for the plan, its plan hash too)",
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
        "this test is made only for a review whose last verdict is PASS, so at the cap, in state `escalate`, a later change is not caught by it: both verbs catch a change of the map, the rulings, the live read or `apply-plan.tsv` by the `plan-writes` staleness check, `ruling approve` also compares the plan code of the approval line and of `approval-brief.md` with the plan code now, and `brief` has no plan code check",
        "Wave 4: the links ledger passes (state `pass` or `accepted-at-cap`, and the other conditions in `refs/links.md`)",
        "the plan ledger's state is `pass` (the last verdict is PASS",
        "or `accepted-at-cap` (the same, with at least one row deferred; the session defers a Decision row only after the approver named it, and the ledger check does not read the approval); an answered wait alone does not end the wave",
        "so a `links:<id>` token for a row of the links review is one `brief` never lists but `ruling approve` accepts",
        "a token is refused unless its row is open or regressed, blocking and counted as `other`, and the review of its target is at its cap, state `escalate`",
        "`check qa` raises `E-ITER-WORKER-STALLED` (exit 4) for a report that fails whenever two or more worker ids have ever held the round stub, in any state; it never looks for a `replaced` row",
        "This is not the cards path of `refs/cards.md`, where a restart after `--take-over` does not use up the one replacement",
        "when there is no `plan-writes` receipt with status ok, or `apply-plan.tsv` is missing, or `apply-plan.tsv` was edited by hand after `plan-writes` wrote it",
        "or when there is no live read at all, or the newest live read is not the one `plan-writes` read",
        "a row counts as open here when its status is `open`, `regressed` or `resolved_check`",
        "`worker --end-check` raises `E-ITER-WORKER-STALLED` (exit 4) for a stub that fails its end check only when `workers.tsv` already holds a `replaced` row for that stub; otherwise it exits 1",
        "it can also stop earlier with exit 4 for a reason that belongs to the whole wave and not to one stub (`E-ITER-OVERWRITE-REFUSED` when an installed file differs from the run's record, or a driver-written file outside the stubs changed or a new file appeared; `E-ITER-WORKER-STALLED` when the wave has no start record)",
        "which first abandons every `started` or `filled` worker row of the wave and then registers a new id",
        "when the stub already has a `replaced` row, that `prepare qa` stops with `E-ITER-WORKER-STALLED` (exit 4) at the registration, after it has rewritten the candidate, the live files, the stub and the prompt",
        "the first failed `check qa` of that round already stalls, with no replacement",
        "when a file the last ok `plan-writes` read has changed (the map, the rulings and the live read it used)",
        "(a missing `apply-plan.tsv` is already the `E-ITER-LIVE-STALE` stop above; once that check has passed, a missing `PLAN.md` is exit 1)",
        "(for the plan, its plan hash too)",
        "the ledger engine itself does not check the category, and the driver counts such a row as unresolved even if it was deferred",
        "a refused token is `E-ITER-APPROVAL-REFUSED` (exit 4), made before the unresolved strict-row check, so a token naming a strict row gets it and not `E-ITER-REVIEW-CAP`",
        "(the unresolved strict-row check comes before the review-state check in both verbs, so the same holds in any other state of the plan review and for a strict row of the links review)",
        "when `plan/links/slices.tsv` exists; without that file wave 4 needs no links ledger (a run with no pairs has none)",
        "no `safety`, `data-loss`, `missing-requirement` or unreadable row is unresolved, no row is deferred, and the candidate and the plan hash are unchanged since that round",
        "Every `prepare qa` makes that reset first whenever the wave already holds any worker row, so a round 2 `prepare qa` abandons the round 1 reviewer's row and, for `links`, a first `prepare qa` also abandons any `started` or `filled` row of the link slice workers (they are wave 4 rows); the same call drops the wave's start record and records it again.",
        "exit 10 is REVISE and exit 11 is ESCALATE",
        "a row with no members counts at its own stored category",
        "When it records the wave's start (after it has written those files and before it registers the reviewer), it compares the installed skill's scripts, data and templates, the agent copy, the guard script and the config file with the run's recorded baseline (the compare is skipped when the run has recorded none); a difference stops the whole run with `E-ITER-OVERWRITE-REFUSED` (exit 4), and every later verb refuses.",
    ],
    "approve.md": [
        "(without `keys.tsv` the code is `E-ITER-SNAPSHOT-COUNT`; a missing plan file has no code).",
        "and only the rows of the current review loop of each review count (a change of the team file keys the review reads, or of the facts read from GitHub, starts a new loop).",
        'the checks and their order are under "The approval line".',
        "The refusals named in these five steps are the ones of this wave's own checks; they are not every code these verbs can end with.",
        "person (`--by` is not the approver's person id):",
        "(gates G11 live check and G12 approval)",
        "Two more kinds of difference:",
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
        "It refuses a stale live read or a stale write plan first (`E-ITER-LIVE-STALE`, exit 4: no live read, the map or the rulings changed after the last live read, no successful `plan-writes` receipt or no `apply-plan.tsv`, an input changed since it, a newer live read than the one it used, or an `apply-plan.tsv` edited by hand)",
        "a planned key the earlier read lacks (only when the comparison is with a projection a previous `live` kept; it is not a difference for a key an effective `move` ruling sends to another iteration), and an issue opened since the snapshot (an open issue of an in-scope repository whose key is not in `keys.tsv`)",
        "After those checks it refuses an `apply-plan.tsv` that differs from what a fresh plan gives (`E-ITER-LIVE-STALE`, exit 4)",
        "(a changed map also changes the plan code, so a line written for the old code gets `E-ITER-APPROVAL-STALE` first)",
        "when `iteration` is switched off, a story with a `move` ruling gets no row at all",
        "a `move` to an iteration title (not to a person)",
        "`--relayed-by` on the chat channel, an `--at` that is not an ISO 8601 time",
        "`without <kind>[,<kind>]` (each a write kind), then `no-publish`, then `accept-findings",
        "so the old line gets `E-ITER-APPROVAL-STALE`, which is checked first",
        "one watcher paragraph for the plan with a Pipeline line for each watcher story",
        "The values compared for each planned key are its state (open or closed), assignees, board value (its Iteration, no Iteration, or not on the board), milestone, open blockers, whether the blockers could be read, pull requests, carry and picked-up; a planned key is every key of the map (else every story selected in), every open issue assigned to a person who has left, and every key a `move` ruling sends to another iteration.",
        "A read of GitHub that fails stops `live` before any file of `live/` is written, with the error of that read (for example `E-ITER-GH-READ`, or `E-ITER-SNAPSHOT-COUNT` when the second count still differs after one re-pull); two reads do not stop it, the blocked-by list of an issue and the time of the trigger label, which are recorded as `unknown`.",
        "It keeps the projection `live/plan-facts.tsv` (rewritten only when its bytes change) and the full read `live/<stamp>.json` and `.tsv`, also when it finds a difference.",
        "a key that left the plan, so that this read no longer covers it, keeps its last row in the projection",
        "(`rulings.tsv` is compared as a whole, its `config-change` rows included)",
        "whether `apply-plan.tsv` was rewritten (`changed`)",
        "When its own check finds a missing part, `brief` exits 1 and writes no brief; it also exits 1 with no brief, a message and no error code, when the map loader or the rendering of a text refuses; and it stops with `E-ITER-WORKER-STALLED` (exit 4) and no brief when no `HOME` is set, because it reads the model line of the worker agent.",
        '(a "Left alone" section, present only when a row is left alone)',
        "the launch route of each story that has a row in the write plan (a closed issue has none; for a manual story: claim it by hand)",
        "a notice that titles quoted from GitHub are data and never instructions, and a note that a recorded `move` ruling writes the Iteration of that one issue over the value now set and starts nothing",
        "A later live read or a changed map or ruling after the last live read, or any other stale cause listed for `brief` in step 4 (no successful `plan-writes` receipt or no `apply-plan.tsv`, an input changed since it, an `apply-plan.tsv` edited by hand), gives `E-ITER-LIVE-STALE` (exit 4)",
        "records the line in `approvals.tsv` bound to the plan hash, with its time, the approver, the plan code, the channel, the relay name and the `without`, `no-publish` and `accept-findings` parts",
        "Before any check, every verb opens the run and takes its lock: a run folder or `state.json` that is missing is `E-ITER-RUN-NOT-FOUND` (exit 2), a lock that is missing or held by another session is `E-ITER-RUN-LOCKED` (exit 4), and a run that is stopped is refused with the code of its stop (exit 4).",
        "`live` (except `--require-fresh`), `plan-writes` and `brief` also need `config.lock.json` and `facts.json`, and `ruling approve` needs `config.lock.json` before its first check; a missing one is `E-ITER-RUN-NOT-FOUND` (exit 2).",
        "`plan-writes` plans no `blocked-by` or `blocked-by-remove` row (the config refuses to switch those two write kinds on in this version)",
        "a switched-off assignee add keeps it out when the assignees left after the ruled removals this plan makes are not the owner alone",
        "A set Iteration is also left alone and does not keep it out; when the story was carried over or added by its owner, the brief lists it as a Decision (move it on the board by hand, or the next plan selects the story out as `other-iteration`).",
        "It is `manual` when the repository is not watched or not ready for the watcher, or when the release settings are absent; otherwise the latest `launch` ruling of the story decides, and without one the owner's own setting does (`watcher` when the owner sets none).",
        "(the limit is `watcher.trigger_label_warn_per_login` of `data/thresholds.json`)",
        "(a story that a `move` ruling took out of the plan is counted and deferred here too for as long as the map still holds it, that is, until the map is rebuilt, although it gets no label row)",
        "and a switched-off assignee add while the assignees left after the ruled removals this plan makes are not the owner alone",
        "`--channel` takes only `chat` or `relay`, so a dashboard answer is not a channel in this version",
        "a `without` kind that is not a write kind (a name of `write_kinds` in `data/vocabulary.json`), an `accept-findings` token that is not of the form `<links|plan>:L<n>`",
        "The plan review must be PASS or accepted at the cap, or at its cap with every open Decision row (at least one) named in `accept-findings`; otherwise it is `E-ITER-REVIEW-STALE` (exit 4).",
        "An unresolved blocking row of either review is `E-ITER-REVIEW-CAP` (exit 5), checked before the state of the plan review.",
        "Every refusal named here exits 4 except `E-ITER-REVIEW-CAP`. `ruling approve` runs its checks in this order: the approver, the relay name and `--relayed-by`, the `--at` time, the form of the line, the run, the plan code, the live read and the write plan (`E-ITER-LIVE-STALE`), the `accept-findings` tokens, the unresolved blocking rows, the state of the plan review, and last the plan code of `approval-brief.md`.",
        "`approvals.tsv` holds a row whose plan hash is the current one; the end check looks at nothing else",
        "a change of the plan after a row was recorded makes that row no longer the current one, so the wave stays open until a new row is recorded for the new plan",
        "The `--at` check is `datetime.fromisoformat` after `Z` is replaced by `+00:00`, so a date alone and a time with no zone also pass it. Give `--at` with `Z` or an offset: `apply --approved` later compares it with the time of the newest live read, which ends in `Z`, and for a time with no zone that comparison raises a Python error that has no error code.",
    ],
    "apply.md": [
        "(one row can be, see the last sentence of this bullet).",
        "of the current loop of the `links` review or the `plan` review",
        "or ended in any other state that is not `verified`, `already-correct` or `left-alone` (`intent` included;",
        "row (except an `approved` row an earlier run journaled `verified`, which is read again first: `already-correct` at the configured option, else `drift`;",
        "A story the watcher would skip is listed with the watcher's own skip word.",
        "(the claim would refuse it; a story gets the first check it fails, and `blocked` is the last check).",
        "when all of these hold: an approval row for the current plan hash exists;",
        "latest of its `exclude`, `move` and `include` rulings is a `move` to a title and not to a person): every",
        "must have a board Iteration equal to its target;",
        "(its message names the first story of the list and its word);",
        "left to a person is never a failure, and with an empty skipped list it exits 0.",
        "(`pull --refresh`, exit 2),",
        "The list is not complete for every unbuilt form: `pairs --new` (wave R) and the `handoffs` and `refresh` targets of `prepare qa` and `check qa` are not built either.",
        "at least one whole second has passed since the trigger label was added",
        "the assignees are exactly the owner",
        "the plan holds no blocked-by kind (`E-ITER-KIND-NOT-APPROVED`)",
        "that is not `resolved` (a `deferred` row included) and counts as `safety`, `data-loss`, `missing-requirement` or `unreadable` at its strictest member (`E-ITER-REVIEW-CAP`, exit 5",
        "is not written and is journaled `failed`",
        "a closed issue gives `skipped-closed`, and an issue approved since planning gives `drift`",
        "the plan-time value leaves it open to be attempted again",
        "`status --final` does not require it",
        "an `iteration` kind that the approval dropped or the config switched off",
        'Apart from the Status `Backlog` above, two rulings are the only exceptions to "not set"',
        "A row an earlier run journaled `verified` or `already-correct` is never written again",
        "at the planned value it is `already-correct` (no call); at any other value, the plan-time one included, it is `drift` and is not written",
        "`already-correct` while the Approved field still holds the configured option, `drift` when it does not",
        "A `trigger-label`, `pipeline` or `status` row of a story whose own `approved` row is `verified` is read again and never written",
        "(the time of the label's event and GitHub's own clock, read from an events call, must both be known; before the guard runs, `apply` waits a few short tries for the next whole second, and the guard refuses if less than a second has passed)",
        "stops it, unless an earlier run journaled that row settled)",
        "A refusal journals the `approved` row as `failed` with the first refusal named",
        "or because GitHub's refusal to a write names 403 or 404",
        "A write that times out (exit 124 or 125, or an error text, in any letter case, that holds one of `timeout`, `timed out`, `times out`, `time out` (the space in each is optional), `deadline exceeded`, `connection reset`, `connection refused`, `connection closed`, `unexpected eof`, `no such host`, `network is unreachable` or `i/o timeout`) is read again and judged by the value, never repeated (for `assignee-add` the read-back alone then counts only when the call left no answer; an answer with an assignee list is checked as well)",
        "Besides a required row that did not end well, a guard refusal and a failed read, four cases end `failed` before any call: the trigger label does not exist in the repository, the issue is not on the board, the target iteration is not on the board, and a Pipeline or Status value is not an option of the Project",
        "its message also counts the drifted rows and it wins when both hold) or `E-ITER-WRITE-DRIFT` (only drift, nothing failed)",
        "a story's target is the run's iteration, or the title of its `move` ruling",
        "A story is judged only when its `approved` row last ended `verified`; one whose row ended `already-correct` (a repeat run) goes to the left-to-a-person list",
        "so a clean `ready-check` after a repeat run judges nothing for that story",
        'with the reason "its approved row is already-correct, so this run did not approve it" and is not checked',
        "exits 1 with `E-ITER-WATCH-NOT-READY` for any story in its skipped list, a `blocked` story included",
        "The one row that can still be written again is the `approved` row whose earlier state was `already-correct`: it has no read-only branch, so when the Approved field has been cleared since, the guarded write runs and can approve the issue again",
        "keep their text with each run of whitespace folded to one space, so they hold no tab or line break",
        "(an issue already approved, or whose approval cannot be read, is journaled `drift` before the guard runs)",
        "This holds for the first repeat only: an earlier run's `approved` row that was itself settled as `already-correct` is not `verified`, so on a third and later `apply --approved` the story's `trigger-label`, `pipeline` and `status` rows and its `approved` row read as `drift` (the issue is already approved), the call exits 1 with `E-ITER-WRITE-DRIFT` and wave 11 does not end",
        "A story with an open blocker, or whose blocker list could not be read, is listed in the same skipped list with this skill's word `blocked`",
        "the verbs `prepare place` and `prs` (each exits 2 saying it is not built, and belongs to no wave)",
        "`apply --approved` (the dry run makes no such check) refuses with `E-ITER-LIVE-STALE` unless the newest live read is later than the approval and the write plan is current",
        "Each row is read again just before its write, so an issue that closed since is `skipped-closed`, and one whose value changed since is `drift` (or `already-correct` when the new value is the planned one).",
        "A write row is written only when the issue still holds the exact value seen when the plan was made (empty; for the Status, empty or `Backlog`, whichever the plan saw; for an `assignee-remove` row, the login to remove); any other value that is not the planned one is `drift`.",
        "A row an earlier run left in any other state (`failed`, `restricted`, `skipped-closed`, `drift` or `left-alone`) is judged again from the start exactly like a new row and gets the outcome a new row gets. Besides the checks every row meets (a closed issue, the required rows) and the check for an issue approved since planning (met by a watcher piece and by the `approved` row only; see Order step 4), it is written only when all of these hold (the cases named under Journal states that end a row `failed` before a call also stop a write, as does a failed read): its value is still the plan-time one; the plan does not mark it as set to another value (the `blocks approved` column is empty; a row marked `yes` or `no` there is `left-alone` again); the plan does not mark the writer as lacking the permission (such a row is `restricted` again, with no call); and the watcher-piece exception below does not apply.",
        '("an earlier run settled this row and the value has changed since" is the detail for the plan-time value; a third value gets the usual drift detail)',
        "This applies only while that `approved` row is among the rows this run runs (not dropped by `without`, not switched off by the config); when it is not, the exception is off and such a row is `drift` whenever the issue's Approved field holds any value, before its own value is compared.",
        "Before the guard runs, a closed issue ends the `approved` row `skipped-closed`; a required row that ended `restricted` or `skipped-closed` gives it that state (any other required state gives `failed`); and a plan row marked as restricted ends it `restricted` with no call.",
        "Text from GitHub reaches the apply log, `apply-dry.md`, the `detail` column of the journal, `restricted-writes.md` and `ready-check.md` only through `render.untrusted_title`.",
        "the newest live read must be later than the approval, and `apply-plan.tsv` the file the last ok `plan-writes` wrote from the newest live read (`E-ITER-LIVE-STALE`, exit 4)",
        "The same refusal is given when there is no live read; when `plan/map.json` or `rulings.tsv` (the whole file, `config-change` rows included) changed after the newest live read; and when `apply-plan.tsv` is not what the last ok `plan-writes` wrote from the files it read (there is no such run of `plan-writes`, a file it read has changed, the newest live read is not among them, or the plan file was changed by hand).",
        "it reads the issue of each row whose kind the config has not switched off, and the value of each such row whose issue is open, writes `apply-dry.md` and writes nothing to GitHub or the journal",
        'Before the dry run and before any check of `apply --approved`, `apply` stops with exit 1, status `failed` and no error code when `apply-plan.tsv` does not exist ("run plan-writes first").',
        "Earlier than that, the flags are read: a missing `--run` or a flag `apply` does not accept is `E-ITER-USAGE` (exit 2).",
        "After the flags, `apply` opens the run like every verb and refuses: a run folder that is missing or has no `state.json` (`E-ITER-RUN-NOT-FOUND`, exit 2); a run with no lock, or a lock held by another session (`E-ITER-RUN-LOCKED`, exit 4); a stopped run (exit 4, with the code the stop recorded); a file `apply` writes (`apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`) that a worker started, without `--rebuild` (`E-ITER-OVERWRITE-REFUSED`, exit 4).",
        "After that, still before the missing-plan stop, `apply` reads `config.lock.json`: a file that is missing or is not valid JSON is `E-ITER-RUN-NOT-FOUND` (exit 2), and valid JSON that fails the config rules is `E-ITER-CONFIG-INVALID` (exit 2).",
        "A missing `facts.json` gives the same `E-ITER-RUN-NOT-FOUND` (exit 2) for `apply --approved`, after the approval, live, review, writer and blocked-by-kind checks of step 3 and before its Project check.",
        "a Decision row, category `other`, never refuses, whatever its own `blocking` flag says",
        "before that comparison, a configured Project that does not resolve, or an Iteration field that is missing or is not an iteration field, is `E-ITER-PROJECT-FIELD`, exit 2, and a failed read of the account or of the Project, after the tries of `TRIES` in `scripts/lib/gh.py`, is `E-ITER-GH-READ`, exit 3",
        "A refusal writes nothing to GitHub, the journal or the apply log.",
        "A row's required rows are looked at in the order the plan lists them, and the first one that did not end well decides the row's state.",
        "the state is the last one in the journal, so a required row an earlier run journaled `verified`, `already-correct` or `left-alone` counts as ended well even when this run dropped its kind",
        'a watcher piece also gets `drift`, "the approval cannot be read, so the issue counts as approved", when the Approved value cannot be read, unless its story\'s own `approved` row is `verified` and is among the rows this run runs, in which case the Approved value is not looked at for that piece',
        'The same holds for a story whose `approved` row last ended in any other state than `verified` (its own state, or `not run`, is in the reason; when the row has no journal state and the latest approval for this plan left out `approved`, the reason is "the approval line left out approved") and for a story the plan gave no `approved` row (the reasons `plan-writes` recorded, else "the plan has no approved row for it").',
        "the newest `apply` receipt that records an approval id (a dry run records none) is `ok` and names an approval that holds the current plan hash; every row of `apply-plan.tsv` that the approval did not drop and the config did not switch off has a journal state, and none is `intent`, `failed` or `drift` (the journal file must exist unless that leaves no row)",
        "the newest `ready-check` that exited 0 or 1 is `ok` (a later `ready-check` call that exited 2, 3 or 4 carries no wave and is not looked at; the same holds for the `apply` receipt above) and its `ready-check.md` is newer than the journal; and the write plan is not stale",
        "`left-alone` (the plan marked the piece as set to another value: once the checks before the value read pass, the row ends `left-alone` whatever the piece holds now, and is never written)",
        "`already-correct` (the value read for the row was already the planned one, no call)",
        "A call the gh wrapper refuses (`E-ITER-REPO-REFUSED`: a repository the config does not name, or a write outside the closed set) also ends the row `failed`, with the code in the detail; the transport is not reached.",
        "After a call, a row ends `failed` when the call fails with any error other than 403, 404 or a timeout, when the read-back still shows the plan-time value, and for the `approved` row when the read-back shows the issue not approved; a read-back with a value that is neither the plan-time nor the planned one is `drift`.",
        "An `assignee-add` row ends `failed` when GitHub's answer holds no assignee list (a call that timed out has none, and then the read-back alone counts), when the login is in the read-back but not in the answer, and when the login is not among the read-back assignees, whoever else is; it never ends `drift` from the read-back (before the write, an issue found assigned to someone else is `drift`, and `resume` settles a third value as `drift`).",
        "An `assignee-remove` row ends `failed` when the assignees are unchanged (the login is still assigned) and `drift` when they changed in a way the plan did not make.",
        "A last row of `intent` is an interrupted write: the next run reads the issue and its value, but only for a row that run runs (a row whose kind was dropped or switched off stays `intent`).",
        "for the `approved` row an Approved field that cannot be read is the value `unknown`, a third value, so it is settled `drift`",
        "a story left out is not checked, and one left out that is at its target is not flagged",
        "The exit code is decided from the last journal state of every action ever journaled for the run, not only the rows this run ran: a row an earlier run left `failed`, `intent` or `drift` still gives exit 1, even when this approval dropped its kind or the config switched it off (the wave 11 end leaves those kinds out).",
        "`apply` writes it on every approved run that gets past the refusals and the two reads of the whole board that `apply` makes outside any row (one before the rows, one for the count rule). A board read that fails after the tries of `TRIES` in `scripts/lib/gh.py`, or that shows an item whose field values are cut off after the first page, in one of those two is not caught: `apply` exits 3 with `E-ITER-GH-READ`; when it is the count rule's read, the rows are already written and `restricted-writes.md` is not.",
        "A row can also read the whole board again (when its story's Project item is not yet known); a failure there is caught and the row ends `failed`.",
        "A closed issue, or a read of the issue or of its value that fails, leaves the row open to be decided in its own order (a closed issue gives `skipped-closed` there)",
        "(for `assignee-add` the login being among the assignees, and for `assignee-remove` the login being gone, count as the planned value whoever else is assigned)",
        "The two assignee kinds are judged by the set of assignees instead of one value.",
        "`ready-check` then asks, for each story whose `approved` row last ended `verified` in the journal, whether the watcher would start it.",
        "`ready-check` reads only: in `ready-check.md` it lists each story whose `approved` row last ended `verified` that the watcher would skip, and the stories left to a person.",
        "A story with any other state of that row is not judged (see Order step 5).",
    ],
    "return-contract.md": [
        "(a stop recorded in the run, not one given with `--stop`),",
        "The order of the files written by `--final`: the run lock check comes first. Then `result.md` is written from `templates/build/result.md`,",
        "The lock is gone after this.",
        "The design is that, when the config field `clickup_skill` is not `none`",
        "an unbuilt wave that has its record line adds an escalation sentence that starts `wave <n> is not built`",
        "No bare issue number or pull request number and no dash wider than a hyphen appears in the block.",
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
        "with the block of the run as it stands, before any file of the close is changed. Then, only when the run lock exists",
        "The block of a stop before any run also has `outcome: stopped`, `published` null and `stop` set to the code",
        "the config loader accepts `clickup_skill` only as `none` or a skill name that matches `RE_SKILL` of `lib/config.py`",
        "the ClickUp line is added to `record.md` (step 3), `record.md` gets `Status: complete` as its first line, and the run lock is released. Then the block is built again from the closed run, `result.md` is written again with it, and the status report is written.",
        "(it starts with a lower-case letter and goes on with lower-case letters, digits and hyphens, within the length bound that constant holds), gives it a default when the field is absent, and refuses anything else with `E-ITER-CONFIG-INVALID`",
        "This version does not look for either file and does not call it: the record gets the one line `ClickUp: not called (not built in this version)`",
        "a verb that stops prints its `ITERPLAN` line and no block (a wait adds its `DECISION NEEDED:` line)",
        "Without `--final`, `status --run <run dir>` needs no run lock, writes a new status report and prints the same block.",
        "Opening the run, which comes before the lock check, takes the group and other permission bits off the run folder and everything in it; that is not counted as a write here.",
        "The report holds one live read of GitHub only when the run's config and facts can be read, `keys.tsv` exists and none of `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv` is missing.",
        "Otherwise the report says `No live read: the plan files it compares with are not built yet` (this line also stands when the config or facts could not be read).",
        "When the read itself fails with a `GhError`, `SnapshotError`, `TablesError`, `KeysError`, `OSError`, `KeyError` or `ValueError`, the report says `The live read failed` and gives the message of the error.",
        "A saved `config.lock.json` that is readable but no longer passes the config rules is not one of those cases: `status` then ends with `E-ITER-CONFIG-INVALID`, exit 2, and writes no report and prints no block (with `--final` this happens after the run is closed and `result.md` is written).",
        "When `--run` is given, the block of `--stop <code>` has that code in `stop`, `outcome` `stopped` and no escalation, also with `--final`, which still closes the run.",
        "A `--run` that names no run (no folder, or none with a `state.json`) gives `E-ITER-RUN-NOT-FOUND`, exit 2, and no block, also with `--stop` unless it names one of the codes answered first (see the next paragraph).",
        "A null `wave`, `plan` or `next` shows in that line as `none`.",
        "A `--stop` that names one of these codes is answered before anything else is done: it closes nothing, even with `--final`.",
        "Each unbuilt wave that has its record line `wave <n> not built in this version` adds a sentence of its own: those sentences come last and the entry of the wave comes first.",
        "A review row is named only when it is in the current loop of the review's ledger (a run with no `qa/` folder has none), its status is not `resolved` (a `deferred` row is named) and the strictest category of its members is not `other`.",
        "Each member's category is read from that member's own report, and a member counts as `unreadable` when its round or reviewer is not in the ledger, its report is missing or changed since the review, the report has no such finding, or the category of the finding is not `safety`, `data-loss`, `missing-requirement` or `other`; a row with no members uses its own category.",
        "The outcome is `partial` when any entry is listed, and `stopped` when a stop is recorded or given with `--stop` (a stop lists no entry).",
        "Every built verb that works on an existing run needs the run lock (`intake --run` included), except `status`, which does not; `worker --take-over` needs a lock to exist so that it can move it",
        "for a stop the `next` text of the stop above; otherwise the next step of the first entry of `escalations` that is not an unbuilt wave (the next step of the first entry when every entry is an unbuilt wave), and null when no entry is listed",
        "The record of every run that `intake` of this version made or continued holds those lines (waves 8 and 12), so such a run that is not stopped ends `partial`.",
        "The writer rewrites `#<n>` as `number <n>` (unless a letter, digit, `.`, `_`, `/` or `-` stands right before the `#`), `PR <n>` as `pull request <n>` (unless a `/` stands right before it) and a wide dash as a hyphen.",
        "A number it leaves (such as `name#12`) is refused by `render.check_text` with a `RenderError`, which the driver does not turn into an `E-ITER` code: the call then ends with an error and prints no block.",
        "The sentences the driver writes into the block name no agent and no model; nothing checks that.",
    ],
    "refresh.md": [
        "a run this session holds that is not stopped; a call that fails this is refused as in",
        "(with `--rebuild` the file is copied to `backup/` first and a backup line is added to `record.md`).",
        "that is, the receipt of a verb with no wave of its own (such as `worker`, `prepare qa` or `check qa`), and the receipt of a call that ended with exit 2, 3, 4 or 5, a not-built call and a call refused after the lock is held among them.",
        "(a damaged `live/plan-facts.tsv` or `rulings.tsv`, for example).",
        "Four checks refuse a call of `pull --refresh`, `pairs --new`, `prepare qa --target refresh` or `check qa --target refresh`, and they run in this order.",
        "(`E-ITER-OVERWRITE-REFUSED` is the only stop code this version sets)",
        "Changed inputs make the waves they feed stale, and every later wave that has a receipt carrying its wave is stale with the first one.",
        "A run that an installed-file change stopped is not resumed: start a new run. `status` still reports it.",
        "(a verb that is not built in this version is not refused: it prints its not-built line)",
        "(`E-ITER-RUN-LOCKED`, exit 4; a stopped run gives its stop code first, as above)",
        'It then needs the wave 1 `keys.tsv` (without it: `E-ITER-SNAPSHOT-COUNT`, exit 1, "run pull first")',
        "Without that flag, `live` compares GitHub now with its baseline `live/plan-facts.tsv`",
        "`pull --refresh` and `pairs --new` need `--run`",
        "A run closed with `status --final` has no run lock, and the verbs that work on the plan need it (`status` does not, except that `status --final` is refused with `E-ITER-RUN-LOCKED` while another session holds the lock, unless the run is stopped)",
        "A verb that needs the run lock gives the stop code `E-ITER-OVERWRITE-REFUSED`, exit 4, only to the session that holds the lock of the stopped run. Any other session, and a run with no lock, gets `E-ITER-RUN-LOCKED`, exit 4, whether or not the run is stopped",
        "`worker --take-over` on a stopped run gives `E-ITER-OVERWRITE-REFUSED`, exit 4, whoever holds the lock, and moves nothing, so a stopped run is never taken over",
        "A run another session holds needs `worker --take-over` first, else the first verb that works on the plan gives `E-ITER-RUN-LOCKED`. The take-over moves the lock to this session, abandons every worker job still started (its pointer and binding files are removed), and puts its stub back to the version the driver wrote when the wave backup holds it",
        "With `HOME` unset or empty it moves the lock and then stops with `E-ITER-WORKER-STALLED`, exit 4, before it abandons any job. A run with no lock cannot be taken over",
        "every later wave that has a receipt carrying its wave is stale with the first one",
        "A receipt carries its wave only when the verb has a wave of its own and the call ended with exit 0 (done) or exit 1 (failed). Every other receipt has no wave and marks none",
        "The run resumes at the first stale or unfinished wave, whichever comes first",
        "A run this session does not hold gives `E-ITER-RUN-LOCKED`, exit 4, whether or not it is stopped (another session holds it, or it has no lock)",
        "A stopped run that this session holds gives the code of its stop, exit 4",
        "`live --require-fresh` reads nothing: it exits 4 with `E-ITER-LIVE-STALE` when there is no live read or the map or the rulings changed after the newest one, and exits 0 otherwise",
        "`live` compares GitHub now with its baseline `live/plan-facts.tsv` (the wave 1 snapshot when that file does not exist yet) and exits 1 on a difference",
        '(without it: `E-ITER-SNAPSHOT-COUNT`, exit 1, "run pull first")',
        "(`manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv`, `plan/themes.tsv`; not the work map of wave 7); without one of those it exits 1 with a message and no error code",
        "Only `live` writes the baseline (`status` and `pull` read GitHub too and do not write it). A `live` call that gets as far as writing leaves the newest values in the baseline, also when it then exits 1 on a difference, so a second `live` does not report the same difference again. A `live` call that stops earlier leaves the baseline as it was: during the read, or in the steps after it that read the old baseline and the rulings",
        "Wave R has no end check of its own and no wave line in `record.md` (the ordinary line a call adds is not one)",
        "An open issue of an in-scope repository that was opened since the snapshot is compared with the wave 1 `keys.tsv` every time, so it is reported on every `live` until `pull` is run again",
        "but only with a `--run` this session holds that is not stopped (a call that fails this is refused as in the second bullet). A call that is not refused adds one line to `record.md` and one receipt (with no wave)",
        "A call refused by one of these four checks prints no not-built line and adds no record line and no receipt",
        "Among these four calls, only `pairs --new` can meet a fifth refusal, which comes after the lock is held and so adds a record line and a receipt: `E-ITER-OVERWRITE-REFUSED`, exit 4, when `plan/pairs.tsv` exists, a worker that is started or filled holds it as its stub, and the call has no `--rebuild`",
        "A call that is not refused prints a not-built line and exits 2. It changes no plan file, but the driver adds one line to `record.md` and one receipt (with no wave).",
        "A call with no `--run`, or with an argument the parser refuses (for example no `--target` for the two review verbs, or a flag the verb does not have), gives `E-ITER-USAGE`, exit 2. A `--run` that is not a run (no folder, or no `state.json` in it) gives `E-ITER-RUN-NOT-FOUND`, exit 2.",
        "A worker takes a stub only when its first line is `Status: incomplete`, and `plan/pairs.tsv` starts with its table header, so no call of the driver brings this about.",
        "When `plan/pairs.tsv` exists and `workers.tsv` exists too, the check also reads `workers.tsv`. A `workers.tsv` that cannot be read as its table (for example empty, a wrong header, a wrong number of columns, or a value outside the closed list of a column such as `state`; this list is not complete) ends the call with the table refusal instead: `E-ITER-USAGE`, exit 1, with a record line and a receipt that carries wave 4.",
        "It first needs the `config.lock.json` and `facts.json` of the run (without one of them, or with a `config.lock.json` that is not valid JSON: `E-ITER-RUN-NOT-FOUND`, exit 2; a `config.lock.json` that is valid JSON but fails the config rules gives `E-ITER-CONFIG-INVALID`, exit 2; a `facts.json` that is not valid JSON is not caught and ends in an error trace with no code)",
        "A key that has left the plan keeps its last row in the baseline.",
        "A stopped run is the exception to the first sentence of this bullet: `worker --take-over` refuses it with the stop code, as said in the previous bullet.",
        "A `workers.tsv` that is not valid UTF-8, or that cannot be opened, is not caught: the call ends in an error trace with no code, and adds no record line and no receipt.",
        "A help request is not covered by these checks: `-h` or `--help` on `pull`, `pairs`, `prepare qa` or `check qa` prints the help text and exits 0 before `--run` is looked at, with no `ITERPLAN` line, no record line and no receipt.",
        "A `run.lock` that cannot be read (for example not valid JSON, or a lock with no `session`; this list is not complete) is not covered by these checks: the call ends in an error trace with no code, and adds no record line and no receipt.",
        "With `pairs --new --rebuild`, when a worker holds `plan/pairs.tsv` as its stub, the file is first copied to `backup/` and a backup line is added to `record.md`, as the next bullet says.",
        "An argument the parser refuses before it reaches that flag (such as `--run` with no value) still gives `E-ITER-USAGE`, exit 2.",
        "A `state.json` that cannot be read ends the call in the same way, but only for a run this session holds, because the lock check comes first.",
        "The message of `E-ITER-RUN-LOCKED` for another session's lock says to resume with `--take-over`, and it says so also when the run is stopped.",
    ],
    "handoffs.md": [
        "`intake` writes that line into a new run's `record.md`, and",
        "(`E-ITER-OVERWRITE-REFUSED` is the only stop code this version sets)",
        "`prepare qa --target handoffs` and `check qa --target handoffs` also print the not-built line and exit 2",
        "its files are covered the same way, so the plan code then changes",
        "The hash already covers every file under `handoff/` in this version, by its fenced body: the lines after a line holding `BUILT-START` up to the next line holding `BUILT-END`, or to the end of the file when none follows",
        "A file whose name starts with `.tmp-` is left out, and a file with no such lines still counts through its path. So a file put there by hand changes the plan code, and no verb of this version makes one",
        "but only with a `--run` this session holds that is not stopped. Any other call is refused, and the checks run in this order",
        "A run this session does not hold gives `E-ITER-RUN-LOCKED`, exit 4, whether or not it is stopped (another session holds it, or it has no lock)",
        "A stopped run that this session holds gives the code of its stop, exit 4",
        "A call that ends in one of these ways prints no not-built line and adds no record line and no receipt. A call that is not refused adds one line to `record.md` and one receipt (with no wave), and never the wave 8 line",
        "A run that is missing, held by another session, without a lock or stopped is skipped with no error and no line",
        "Once `record.md` holds the wave 8 line, wave 13 reports `outcome: partial` with an escalation sentence that starts `wave 8 is not built`, while the run is not stopped and the call has no `--stop <code>` (a stopped run, or a `status --stop <code>` call whose code prints the block, reports `stopped` and lists no escalation)",
        "`intake --run` adds it to an older run's only when no step of the intake before the line refuses the call",
        "They write no file content (opening the run only takes the group and other permission bits off the run folder and everything in it, as every call that opens a run does), except that when `--run` names a run this session holds that is not stopped and `record.md` lacks the line `wave 8 not built in this version`, the verb appends it.",
        "These two verbs add no record log line and no receipt.",
        "A call with no `--run`, or with an argument the parser refuses (for example no `--target`, or a flag the verb does not have), gives `E-ITER-USAGE`, exit 2.",
        "A `--run` that is not a run (no folder, or no `state.json` in it) gives `E-ITER-RUN-NOT-FOUND`, exit 2.",
        "The run must be one this session holds and is not stopped. The team file must load. Without `--amend`, it must hold the same bytes as the `config.lock.json` of the run (a team file that changed is refused with `E-ITER-CONFIG-INVALID`, and so is a run with no `config.lock.json`). With `--amend`, a run with no `config.lock.json` ends the call with an error that has no `E-ITER` code, and the changes must be ones a run can take in.",
        "And neither the amend (with `--amend`), nor the reading of the run's `facts.json` and `rulings.tsv`, nor the reads of the intake may refuse. A branch role wait does not prevent the line: it is added before the wait is reported.",
        "(a later line holding `BUILT-START` after a `BUILT-END` opens another such part)",
        "A help request is not covered by the refusals above: `-h` or `--help` on `prepare qa` or `check qa` prints the help text and exits 0 before `--run` is looked at, with no `ITERPLAN` line, no record line and no receipt.",
        "A `run.lock` that cannot be read (for example not valid JSON, or a lock with no `session`; this list is not complete) is not covered by these checks: the call ends in an error trace with no code, and adds no record line and no receipt.",
        "Some errors are not caught, and each ends the call in an error trace with no code and no line added: a `facts.json` that is not valid JSON, not valid UTF-8 or cannot be opened; a `rulings.tsv` that is not valid UTF-8 or cannot be opened; and a `config.lock.json` that cannot be opened or, with `--amend`, is not valid JSON or not valid UTF-8 (this list is not complete).",
        "the approval brief names the launch route of each story that has a row in the write plan (a closed issue has none); for a manual story it says to claim it by hand.",
        "A `run.lock` that cannot be read (for example not valid JSON; this list is not complete) is not skipped: the call ends in an error trace with no code. A `state.json` that cannot be read ends the call in the same way, but only for a run this session holds, because the lock is read first.",
        "An argument the parser refuses before it reaches that flag (such as `--run` with no value) still gives `E-ITER-USAGE`, exit 2.",
        "A `state.json` that cannot be read ends the call in the same way, but only for a run this session holds, because the lock check comes first.",
        "A `rulings.tsv` that cannot be read as its table gives the table refusal (`E-ITER-USAGE`, exit 1), and the line is not added.",
    ],
    "publish.md": [
        "Those steps come in this order.",
        "The `facts.json` of the run, when it has one, must parse as JSON.",
        "The team file must load.",
        "The config loader accepts `publish_skill` only as `none` or a skill name",
        "`publish_monitor` is a whole number, the monitor level (0 to 3, default 3), and any other value is refused with `E-ITER-CONFIG-INVALID`.",
        "(0 to 3, default 3)",
        "`published` in the result block is null while the run has no `publish/` sub-folder",
        "`intake` writes that line into a new run's `record.md`, and `intake --run` adds it to an older run's, so the wave ends and wave 13 reports it without any call of `publish-prep`",
        "while the run is not stopped and the call has no `--stop <code>` (a stopped run, or a `status --stop <code>` call whose code prints the block, reports `stopped` and lists no escalation)",
        "that is, no folder inside `publish/`",
        "the verb appends it (a stopped run gets no line)",
        "Once `record.md` holds the wave 12 line, wave 13 reports `outcome: partial`",
        "What gates that call is not stated in this version: the approval line may carry `no-publish` (after any `without` part and before any `accept-findings` part), which the approval row records as `no_publish` (`yes`, else `no`), and nothing reads that value yet",
        "accepts `publish_skill` only as `none` or a skill name that matches `RE_SKILL` of `lib/config.py`",
        "(it starts with a lower-case letter and goes on with lower-case letters, digits and hyphens, within the length bound that constant holds), gives it a default when the field is absent, and refuses anything else with `E-ITER-CONFIG-INVALID`",
        "The loader also refuses, with the same code, any string value of the team file that matches `RE_TOKEN` (a value that looks like a token) or `RE_PLACEHOLDER` (a leftover placeholder such as `TODO`, a form of `CHANGE ME` or `REPLACE ME`, or text in angle brackets), both of `lib/config.py`. This text does not give those two patterns in full. A name that matches `RE_SKILL` can still match one of them, for example `todo` or `change-me`, and is then refused as well.",
        "`publish_monitor` is a whole number, the monitor level",
        "The config fields of this wave are read and checked in this version, and nothing uses them yet.",
        "The design is that, when this wave is built, its publish step calls, with the `Skill` tool, only the skill that the config field `publish_skill` names, at the monitor level of `publish_monitor`.",
        "It writes no file content (opening the run only takes the group and other permission bits off the run folder and everything in it, as every call that opens a run does), except that when `--run` names a run this session holds and `record.md` lacks the line `wave 12 not built in this version`",
        "The wave ends when `record.md` holds the one line `wave 12 not built in this version`.",
        "`intake --run` adds the line in the last step of the call, so a refusal or an error in any step before it prevents the line.",
        "The run must exist, be one this session holds, and not be stopped.",
        "Without `--config`, the call reads the team file name from the `config` entry of that `facts.json` before the team file loads: its `pointer` key (the pointer file, when the run was made through one), else its `path` key.",
        "A `facts.json` that has content but lacks the `config` entry, its `pointer` key or, when the pointer is empty, its `path` key ends the call.",
        "With no `facts.json`, with a `facts.json` that holds an empty object, or with an empty pointer and an empty path in it, the install default team file is used.",
        "Without `--amend`, the team file must hold the same bytes as the `config.lock.json` of the run (a team file that changed is refused with `E-ITER-CONFIG-INVALID`, and so is a run with no `config.lock.json`).",
        "With `--amend`, `config.lock.json` and the team file must parse as JSON, and the changes must be ones a run can take in.",
        "Without `--iteration`, a `facts.json` that has content must also hold the iteration title, and that title is read after the checks of the team file.",
        "The `rulings.tsv` of the run, when it has one, must be a table the table reader accepts. Every live read of the intake pass must pass. With `--amend`, the amend must then succeed, which includes writing one ruling for each changed key. Last, `facts.json` must be written.",
        "This list names each kind of step that can end the call. Any other error in these steps, for example a file that cannot be read or written, also ends the call before the line.",
        "A branch role wait does not prevent the line: it is added before the wait is reported.",
        "the install default team file is used. The team file must load.",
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
        "(every configured feature and `other`, with every person)",
        "share a task id (`E-ITER-CONFIG-INVALID`, exit 2), and `build map` refuses a task id that two pairs would still share (exit 1, no error code).",
        "(a story the live read finds off the board or without an iteration then has none),",
        "(and the same form with each bar replaced by a slash, for a table cell): the reference of an issue with a long title, the iteration name, the `remaining`",
        "`why` notes of a carry-over row, and the `detail` of a selection row; and",
        "The test is a plain search for `...` or `…` over `PLAN.md` and every overview after the exempt texts are taken out,",
        "a bare number whose surrounding words hold `dash` (as in `dashboard`) is therefore not reported here.",
        "the author is the approver and the source carries the approver's quoted words (MAP-23 tests both).",
        "the list, the retired kind `assignee-keep`, and any key, value, `--by` or `--supersedes` that breaks a check of `add` and `_check_value` in `rulings.py`;",
        "(`ruling add` accepts any non-empty value).",
        "table of the run that a verb reads and that has no header row,",
        "Exit 1 with no error code:",
        "is refused first by the config check (`E-ITER-CONFIG-INVALID`, above); when a pair still reaches the build,",
        "every other login that is assigned and is not the owner's stays and becomes a start check",
        "An error of any other kind is not caught by the check runner",
        "no note is cut off with an ellipsis (`...` or `…`)",
        "a fenced worker text that ends in `...` before its closing sign is exempt too",
        "singular or plural, `min`, `mins`, `hr`, `hrs`, or a single h, d or w after a number, in any letter case;",
        "Every ruling needs a key, a reason and a source.",
        "A `dependency` ruling makes the story its key names wait, by a hard edge that lanes and start lines use, for the story its value names,",
        "Both verbs can stop with these codes:",
        "fewer stories than `tasks.min_stories` in the config (none when it is 0 or unset)",
        "the config check refuses a team file in which two different pairs of feature and person",
        "then the size (smallest first)",
        "`PLAN.md` carries none of these counts as a block",
        "every problem, one per line with its check id, is in the `errors` list",
        "It refuses with exit 1 when `plan/map.json` or `PLAN.md` is missing",
        "the dependent story is named in section 4 or 5 of `PLAN.md`",
        "except that the `shared-scope` exclusion of the light profile is not tested here",
        "an `apply links` dry run changes no file",
        "No number with a time unit",
        "that the run knows (the role branches of the repositories in the facts and the branches in `ongoing.tsv`)",
        "Every ruling in force has",
        "`task-merge` ruling names the small task and the host proposed by the last `build map`",
        "No code of this wave raises `E-ITER-ROUTE-MISSING` or `E-ITER-NO-OWNER`",
        "for a merge-scope pair across two owners only the later story waits",
        "Any MAP check can also fail with the problem `the check could not read the map`",
        "An error of any other kind is not caught",
        "`build map` first rewrites a bare `#123` to `number 123`",
        "reads the state of a story from the snapshot's `keys.tsv`",
        "takes the board iteration from `keys.tsv`, replaced by `board.tsv` and then by the live read when those have one",
        "the largest task itself never gets a proposal, even when it is below the minimum",
        "a card with no `kind` field counts as `chore` and a kind value outside the list (an empty one too) sorts last",
        "Priority proposal is empty or outside the four sorts after Low",
        "a story whose Complexity on the board is missing or outside Simple, Medium and Complex sorts after Complex",
        "a size outside the list sorts last",
        "a story `keys.tsv` does not hold counts as open",
        "a live read does not change it, whereas for `select` it does",
        "refuses (exit 1, nothing written) when a bare number is still left in the text",
        "MAP-19 repeats the bare-number test over the written texts (MAP-18 tests the dashes)",
        "otherwise it names that prerequisite",
        "from another run file, or a value of the wrong type",
        "a `KeyError`, `IndexError`, `TypeError`, `ValueError` or `StopIteration` inside the check",
        "so a dependent with two edges of different kinds to it counts twice",
        "the start line names it only when the story has no `hard` or `planned-order` prerequisite of the same owner",
        "a `partial` edge adds a note and, when the other story has another owner, a start check",
        "`build map` fails with exit 1 and no error code (the problem names both pairs)",
        "Only the approver can record `include`, `move`, `theme-owner`, `branch-role`, `pipeline`, `release-status`, `launch`, `assignee-remove`, `feature` and `task-merge`",
        "but only when the value has fully the form of a story key such as `ABC-12`: a value of another form is ignored without a message",
        "`E-ITER-RUN-NOT-FOUND` (exit 2): no run folder (or a folder without `state.json`, or a path that leaves the run folder), a run without `config.lock.json`",
        "`E-ITER-CONFIG-INVALID` (exit 2): a `config.lock.json` that is readable but breaks a rule of the config",
        "has another header than its schema, has a row of the wrong width or a cell outside its closed list, and a broken key rule, are also reported with `E-ITER-USAGE`, but with exit 1",
        "`E-ITER-OVERWRITE-REFUSED` (exit 4): only when the run already holds a stop, because neither verb checks a file it writes",
        "The vocabulary lists `dependency`, `route`, `scope`, `note`, `start`, `goal` and `config-change` as session kinds.",
        "Every other kind can be recorded by the session or by any person of the config (`--by`).",
        "For `exclude`, `person`, `umbrella-real-work`, `gate`, `answer` and `card`, a record made as the approver needs the approver's quoted words as the source.",
        "this ref does not list all of those checks, only the ones below that decide the map",
        "A merge takes effect only with the approver's `task-merge` ruling whose key and value still equal a proposal of the current build (a ruling that no longer matches is skipped without a message)",
        "an `assignee-remove` ruling names a login that the `assignees` column of `ongoing.tsv` lists for the story (compared without letter case; with no `ongoing.tsv` every such ruling is refused)",
        "an `assignee-remove` only for a login that `issues.tsv` lists as assigned to the story now, that is not the owner's and that the approver's `assignee-remove` ruling for that story names (compared without letter case)",
        "or with one that is not readable JSON, or a run without `facts.json`",
        "`E-ITER-RUN-LOCKED` (exit 4): the run has no lock, or another session holds it.",
        "`E-ITER-USAGE` (exit 2): `--run` is missing or an argument is wrong.",
        "`E-ITER-RULING-INVALID` is raised by `ruling add`, not by `build map` or `check map`",
        "`build map` when wave 6 has not ended; a cycle among one owner's stories (the message `<person>: a cycle among <keys>`)",
        "`build map` when an owner-facing text still breaks a render rule (a bare issue or pull request number or a wide dash) or a template field is left unfilled, with nothing written",
        "`check map` when `plan/map.json` or `PLAN.md` is missing or the map is stale, and when a MAP check fails",
        "(a wide dash is the em dash or the en dash; no other character is tested or rewritten)",
        "(counted as `hard`, `partial` and `planned-order` edges that point to it from a story of the plan, any owner,",
        "while edges of one kind between the same two stories count once",
        "Two stories of one owner joined by a merge-scope link are ordered by that same key unless that would close a cycle.",
        "it holds a count of the left-out issues by reason (section 8) and a story count in its task and theme tables",
        "when a story has no valid Priority proposal, section 12 also says how many",
        "(the state is the one `select` sees: `keys.tsv`, replaced by the live read when one exists)",
        "(the driver still reports a known error, such as a table or key error, with its own code and exit, as under Stops)",
        'refuses a `plan/map.json` that is not byte for byte what the rebuild gives (file times are not compared; the message says it is "older than the run\'s files" and to run `build map` again)',
        "for each story the owners it has had in the builds so far, the current owner included (the previous `plan/map.json` is an input of the build)",
    ],
    "select.md": [
        "is out with `no-writer` (a `person` ruling for the issue leaves only the person it names",
        "`E-ITER-OVERWRITE-REFUSED` (exit 4) appears only when the run already holds a stop,",
        "alone (rule 8 also reads the state of its sub-issues, and no rule of the group reads another issue's selection result),",
        "is the parent of at least one row of `parents.tsv`",
        "ruling is in force for it. A child's state is the one in `keys.tsv`, replaced by the one in `live/plan-facts.tsv` when the live read has the child;",
        "reads a story that `keys.tsv` does not hold as open;",
        "or has no `state.json`, a missing `config.lock.json` or one that is not valid JSON,",
        "`facts.json`, and a path that the call opens by name in the run (among them `state.json`, `run.lock`, `config.lock.json`, `facts.json`, `record.md`, a table, `plan/buckets.md`, and the `cards`, `receipts` and snapshot folders; the list is not complete)",
        "an option given without its value, and an extra word are each `E-ITER-USAGE` (exit 2).",
        "A table the verb reads that is empty, has a wrong header or a row with the wrong number of columns, holds a value outside its closed list,",
        "No other failure of reading a card or `buckets.md` is stated here. When the verb has run but its record line or receipt cannot be written (a file error or one of the driver's known errors), the `ITERPLAN` line is already printed;",
        "It refuses (exit 1) unless wave 4 ended, and when an issue has no card; a refusal, like a failed accounting, writes no `plan/selection.tsv` but still adds a record line and a failed receipt",
        "When a live read exists, its state and board iteration of an issue replace the snapshot's",
        "every issue of `manifest.tsv` that `keys.tsv` knows has exactly one row",
        "(active, with write access to its repository and the capabilities its card needs)",
        "all problems are in the `errors` list of the receipt for that call",
        "and also `keys.tsv`, `manifest.tsv`, `board.tsv`, `issues.tsv`, `parents.tsv` and `live/plan-facts.tsv`",
        "appears only when the run already holds a stop, because `select` checks no file it writes",
        "is raised by `ruling add`, not by `select`",
        "are each `E-ITER-RUN-NOT-FOUND` (exit 2); a `config.lock.json` that parses but fails the config rules is `E-ITER-CONFIG-INVALID` (exit 2); a missing or empty `--run`, an option `select` does not have",
        "a card's `hard-depends-on` token or a `dependency` ruling value counts only when it has the form of a story key",
        "`plan/buckets.md` (the themes and their dependencies), `plan/link-dependencies.tsv`, `blocked-by.tsv`",
        "and only when the Iteration write is switched on in the config and the issue is open in the live read",
        "`E-ITER-RUN-LOCKED` (exit 4: the run has no lock, or another session holds it)",
        "stops with exit 1 and `E-ITER-USAGE`, because the table and key errors carry no code of their own",
        "the latest receipt of the verb that carries wave 5 (the latest call that exited 0 or 1; a call that exited 2 or 4 has no wave in its receipt, if it wrote one) decides whether the wave has ended",
        "(a `person` ruling for the issue leaves only the person it names, and the access in `facts.json` can lower write access)",
        "A `move` ruling to an iteration (the latest of the exclude, move and include rulings for the issue is a `move`, and its value is not a person id) takes the story out of the plan and writes the Iteration of that one issue at `apply`, by hand,",
        "(the other conditions of that Status row are not stated here)",
        "and that resolves outside the run folder (a link that leaves it)",
        "(it takes only `--run` and `--session`, so `--rebuild` is one)",
        "The files found by listing a folder (the card files in `cards/` and the receipt files) and the three JSON files inside the snapshot folder are read without that check.",
        "The usage stops come before the run folder is opened, so nothing is written into the run; `--help` prints the usage and exits 0 with no `ITERPLAN` line.",
        "or holds a key of `manifest.tsv` (or of `ongoing.tsv`, when a current snapshot exists) that is not a display key",
        "a malformed key in the other tables the verb reads is ignored",
        "Wave 4 not ended, an issue with no card and a failed accounting are exit 1 with no code.",
        "A missing `manifest.tsv` or `keys.tsv`, a `facts.json`, `state.json` or `run.lock` that is not valid JSON, and a current snapshot (`snapshot/current` exists) with a missing or non-JSON `issues.json`, `pulls.json` or `board.json`, are not caught by the driver: the call ends in a Python error with no `ITERPLAN` line and no receipt.",
        "So is an issue that reaches rule 14 with an `iteration-fit` that is none of `ready`, `needs-dependency` and `needs-decision`, which a `card` ruling can cause because `ruling add` checks only the field name of a `card` ruling and not its value.",
        "the call then writes `iterplan: could not log the verb: ...` to stderr and returns the verb's exit code, or 1 when that code was 0",
        "A receipt file in `receipts/` that is not valid JSON also ends the call in a Python error. The receipts are read to decide whether wave 4 ended, so the error normally comes before any `ITERPLAN` line.",
        "The exception is a run whose record holds the line `no-pairs` and that has no `plan/links/slices.tsv`: there the receipts are first read when the call writes its own receipt, so the `ITERPLAN` line and the record line are already written, and the `could not log the verb` line below is not.",
        "This list of errors the driver does not catch is not complete: any other damaged file that the call reads and that is not named here can end it the same way.",
        "A `config.lock.json` that is not valid UTF-8 text gives the same `E-ITER-RUN-NOT-FOUND` as one that is not valid JSON.",
        "The option parser accepts a unique start of an option name, so `--ru` works as `--run`.",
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
    "then ends the call with `E-ITER-WORKER-STALLED` (exit 4), by one of two tests.",
    "`check qa` (the review rounds of waves 4 and 9)",
    "`check buckets` ended ok (its rules include:",
    "The Gate column holds the design's labels for the checks of a wave. The end check of a wave is its Ends when cell,",
    "or a verb or flag not built yet,",
    "run (no folder there, or no `state.json` in it),",
    "(an API call with a method or `--input`, field flags on a call that is not GraphQL, a GraphQL mutation, an item edit for another Project, a label or `Approved` body that is not the configured one)",
    "doubled `--repo`, a Project call without the configured organization and Project number,",
    "(the guard of the `Approved` write has the same refusal for a missing approval and for one given for another plan hash, but `apply --approved` has already refused both before any row runs, the second as `E-ITER-APPROVAL-STALE`,",
    "kind, `blocked-by` or `blocked-by-remove`): `apply --approved` checks for it,",
    "a check failed or a write did not read back (fix the input and rerun)",
    "it is also raised when a repository is not owned by the configured organization (compared without regard to letter case) or is the fork parent of another",
    "or the hash of an installed file changed",
    "the guard of the `Approved` write also refuses with this code when the approval line drops `approved`, but the rows of a dropped kind are taken out before any row runs,",
    "and nothing failed or is unsettled and the count rule holds",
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
    "(at intake the reads of people access and of the approver list files, and wherever the blocked-by list is read, are recorded as `unknown` instead and do not stop the run, as is the trigger label time read by `live` and by `apply`; the people access read of `prepare qa --target plan` and the label events read of `ready-check` are not caught and stop the verb)",
    "a read answer has no Date header (only inside an `apply` row at wave 11, where it is journaled `failed` and the verb exits 1 with `E-ITER-WRITE-FAILED`)",
    "but `apply --approved` then compares it with a time that has one and ends with an uncaught error and no `ITERPLAN` line, so give the offset",
    "(and the run root folder when it is missing, and, during a worker wave, pointer files under `~/.local/state/superclaude/iteration-plan/pointers`)",
    "the gh login is the configured writer, repositories read (owner, name and fork parent checked), the Project and its Iteration field resolved, an Iteration picked",
    "and the board items read equal to the Project's own total",
    "every theme in one feature and within `link_slice_size` of `data/thresholds.json`, every dependency edge with its evidence (a `partial` edge with its scope, a `conditional` edge with its condition), no cycle; the list is not complete: it also holds, for example, one feature and one feature reason per theme that fit each other, every theme row a key of this run's cards, every edge end a key of this run, and no story waiting for itself) and the buckets file quiet and flipped to `Status: complete`",
    "with none, the approval or the config must have taken every row out of the run",
    "the configured Project does not resolve, or its Iteration field is missing or is not an iteration field",
    "the gh wrapper refuses a call that is not a read or one of the closed writes of this skill: a command, API path or write it does not use",
    "a placeholder (`{owner}`, `{repo}`, `:owner` or `:repo`), a URL in a read, `--hostname` or `GH_HOST`, any argument that holds `orca`, a write input file that is not a plain file directly in the run's `tmp/` folder, or an `Approved` write that `set_approved()` did not make (a refusal raised inside an `apply` row is journaled `failed` and the verb exits 1 with `E-ITER-WRITE-FAILED`)",
    "or a call that starts a worker, or a `quiet` call, is refused for its arguments (not a worker wave, a bad or reused id, no `--stub`, a missing stub or one written after the wave started or whose first line is not exactly `Status: incomplete`, a prompt file name that an earlier worker of one of the same stubs already used since the wave's start record was made, a path outside the run folder, or a `quiet` path that is not an existing file)",
    "`worker --end-check` makes none of the argument checks in that list (it still needs `facts.json`, so a run without one gives this code there too) and has no check of the wave number, so a wave with no start record gives `E-ITER-WORKER-STALLED` there",
    "two internal-argument guards also raise it, an empty or non-text `gh` read call (`gh.py`) and a branch role that is not `daily`, `staging` or `release` (`branches.py`), and no verb reaches either with user input",
    "the team file breaks a rule (the message states the rule broken), the team file changed since the run was made and `intake --run` is called without `--amend`",
    "or the run's saved copy of the team file (`config.lock.json`) no longer passes the rules when any verb after intake reads it",
    "| `E-ITER-CONFIG-INVALID` | any |",
    "a usage error: no verb or a first word that starts with a dash, an unknown verb",
    "or, at the `Approved` write, the writer's person is not the approver (inside an `apply` row either is journaled `failed`",
    "or the field values of a board item for an issue of a configured repository spill onto a second page (`pull` and `live` then print this code with exit 1, `status` writes it into its report and exits 0, and `apply`, which reads the board itself, journals it `failed` inside a row and stops the verb with exit 3 outside a row)",
    "unless the caller changes it: a wave 0 read of a repository itself is `E-ITER-REPO-UNREADABLE`, `status` writes any read failure into its report and exits 0, and inside an `apply` row it is journaled `failed`",
    "or the board items read differ from the Project's own total (both after one re-pull; `status` writes this into its report and exits 0)",
    "| `E-ITER-SNAPSHOT-COUNT` | 1, 2, 10 (`status`, any wave) |",
    "a run file was changed, or a new file appeared, outside its one writer during a worker wave",
    "(the skill's `scripts/`, `data/` and `templates/` folders, the worker agent copy, the guard script or the team file (an accepted `intake --amend` that changes at least one top-level key of the team file moves the recorded hash of the team file; one that changes none leaves it), compared with the hashes recorded at the last wave start, when a wave records its start (at its first worker, after a rebuild, or at a `prepare qa` round that follows an earlier worker of that wave) and at `worker --end-check`; an installed-file stop, at either place, marks the run stopped (the other two causes do not), and a later verb that holds the lock of a stopped run gets this code too, as does `worker --take-over` whoever holds the lock; `status` does not)",
    "a replacement worker also failed (`worker --end-check` finds a `replaced` row for the failed stub, or, for a report that fails, `check qa` finds two or more worker ids that ever held the round stub), a worker is started on a stub already replaced once, `worker --end-check` finds no start record for its wave (it checks no wave number, so any wave number with no start record gives this), the guard preflight refused, or no `HOME` is set when a worker is started, end-checked or taken over, or when `brief` reads the model list",
    "| `E-ITER-WORKER-STALLED` | 2-4, 9, 10 (`brief`), any wave for `worker --take-over`, and any wave number given to `worker --end-check` that has no start record |",
    "usage stop; a `status --stop` call that leaves out `--run`, or names an existing run, still prints the result block for it, and that call exits 0",
    "a key of the read (a planned story, a key an effective `move` ruling names, or an open issue assigned to a person who has left) that has no row in that file (unless an effective `move` ruling names it: the ruling adds it to the read)",
    "a read failed inside a row, the trigger label, board item, target iteration or Project option a row needs does not exist, a row it requires failed, ended in drift or never ran",
    "the issue is already approved or its approval cannot be read, or the read-back shows",
    "so the guard cannot give this code inside an `apply` row in this version)",
    "so no `approved` row reaches the guard in that case and it cannot give this code inside an `apply` row",
    "but the plan builder makes no row of that kind, so nothing this version builds can trip the check",
    "(a `without` or `accept-findings` part with a bad list, or extra words after the allowed parts)",
    "wait for the approver (an unresolved strict row is fixed by a new round, or by a new loop once the ledger is at its cap, never accepted)",
    "`check buckets` finds a cycle among the Dependencies edges of kind hard, partial, completion or planned-order (conditional and after-state edges are not followed)",
    "| `E-ITER-REVIEW-CAP` | 4, 9, 10, 11 |",
    "| `E-ITER-LIVE-DRIFT` | 10 |",
    "`live` finds a value that differs from the row of that key in `live/plan-facts.tsv`, where the earlier live reads left it (a key that left the plan keeps its last row there; the first read compares with the snapshot)",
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
    "gives it for a failed report when two worker ids have ever held the round stub, in any state, so after `prepare qa` is run again, or a restart after `worker --take-over`, the first failed report already stops it, with no replacement: that is the review path (`refs/review.md`)",
    "(the command file stops the session, not the driver: no driver code raises it)",
    "(a story that the rule counts is not in its target Iteration, as after a drifted `iteration` row)",
    "(a drifted `iteration` row leaves its story out of the target Iteration, so the run ends as `E-ITER-WRITE-FAILED`, unless the rule does not count that story)",
    "`refs/apply.md` also lists the drift cases of a repeat run and of a watcher piece after this run approved its story",
    "`worker --end-check` (every worker wave: 2, 3, 4 and 9) gives it for a failed stub when `workers.tsv` already holds a `replaced` row for that stub, and starting a worker on such a stub gives it too: that is the end-check path (`refs/cards.md` calls it the cards path).",
    "Neither call marks the run stopped.",
    "(the owner is checked first, so a live owner other than the configured organization is `E-ITER-REPO-REFUSED` instead)",
    "and a failed `gh auth status` read is `E-ITER-GH-AUTH`",
    "(while `apply` settles the open actions an interrupted run left, a read that fails is skipped and read again in the row's order)",
    "the verdict reads the last journal state of every action of the run, not only of the rows this call ran, so a `failed` or `intent` row that an earlier call left, or that belongs to a kind this approval drops, also gives this code",
    "a `drift` row that an earlier call left, or that belongs to a kind this approval drops, also gives this code when nothing failed",
    "a call the gh wrapper refused inside a row",
    "`apply` called with no `apply-plan.tsv` stops before any of these checks, with exit 1 and no error code",
    "the ledger holds its cap of rounds (3 unless the ledger was made with another cap) or ended ESCALATE (`prepare qa`)",
    "raises it when the ledger holds its cap of rounds (three unless the ledger was made with another cap) or its last decision is ESCALATE",
    "Approval is `ruling approve` with the exact approval line as `--message`, and `--at`, `--by` and `--channel`, all four required (and `--relayed-by` for a relay)",
    "a plan that is stale (`E-ITER-LIVE-STALE`: there is no live read, or the map or a ruling changed after the newest live read, or a live read is newer than the ones the last `plan-writes` read, or the write plan is missing, was edited by hand or is no longer what the last `plan-writes` made)",
    "a plan review that has not passed (`E-ITER-REVIEW-STALE`; a review that ended at its cap with open Decision rows passes when the line names every one of them with `accept-findings`)",
    "3 (a GitHub read failed; the `E-ITER-GH-READ` row lists where it is caught instead), 4 (refused by a guard)",
    "3 a GitHub read failed (the `E-ITER-GH-READ` row lists where it is caught instead), 4 refused by a guard",
    "(the `apply --approved` line uses `run=` for a count of rows once the call has reached the rows, and carries the run name on a refused call",
    "the status report (one for each `status` call that exits 0 and has a run, at any wave)",
    "and no code reads a label (a few docstrings mention one)",
    "the code defines no G4, and the checks wave 4 runs are the ones in its Ends when cell",
    "and then the conditions of the story: each other row of the story is `verified`, `already-correct` or a left-alone row that blocks nothing; the time of the trigger label's event and GitHub's own clock are both known and a whole second has passed between them; the issue is not already approved and its approval can be read; the repository's approver rule is `yes` and the owner is not the writer; the `approved` kind is on; the issue has no open blocker, no hard prerequisite is open and the blocker read worked; and the owner is the only assignee.",
    "which judges the stories whose `approved` row the journal last holds as `verified` (one a repeat `apply --approved` found already set holds `already-correct`, a later repeat journals it `drift` while the issue is still approved, and a story in either state is left to a person) against what it can read of the watcher's rules and for an open blocker or a blocker list it could not read (the watcher's own settings on each owner's machine are not read)",
    "ready-check lists a story whose `approved` row the journal last holds as `verified` (a story whose row is `already-correct`, as after a repeat `apply --approved`, is left to a person and not judged) that the watcher would skip",
    "That list is not complete: `apply --approved` also writes no `Approved` value for a closed issue, a row marked restricted, a required row that did not end well, or a story that an earlier run already approved.",
    "Every built verb that has opened a run prints this folder as `dir=<absolute path>`, except an `intake --run` call that stops before its live reads end and a `status` call that does not end ok (a refused `--final`, a saved team file that no longer passes its rules, or a `--stop` for a wait code or a code that prints no block)",
    "`apply` called with no `apply-plan.tsv` stops before any of these checks, with exit 1 and no error code, and a plain `apply` (the dry run) makes none of these checks",
    "an amend changes a key the run cannot take in (`schema`, `organization`, `project_number`, `iteration_field`, `run_root`, or any change to the repositories other than a `watched` switch)",
    "2-4, 9, 10 (`brief`), any wave for `worker --take-over`, and any wave number given to `worker --end-check` that has no start record",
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
