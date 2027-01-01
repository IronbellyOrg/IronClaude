"""Static tests for the sc-coordinator-protocol skill layout (issue 782, item C1).

Every check is a function of a skill directory that raises AssertionError, so each
negative test copies the skill to a temporary directory, breaks one thing and asserts
that the same checker raises. Nothing here runs a script or touches the network.
"""

from __future__ import annotations

import re
import shutil
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-coordinator-protocol"

# Waves that write an output file, and the template each one names; every other wave says `none`.
WRITING_WAVES = {
    5: "templates/escalation.md",
    8: "templates/handoff.md",
}
WAVE_COUNT = 10
MAX_REF_LINES = 25
# Waves whose body is built (issue 785 built wave 0, issue 784 built the wave 9 result block, issue 1623 built the wave 5 Decide step); every other ref is a short scaffold.
BUILT_WAVES = {0, 5, 9}
MAX_BUILT_REF_LINES = 60
MAX_SKILL_LINES = 200

# Same shape as the audit in tests/skills/test_worker_contract.py (WRITE_VERB_RE).
WRITE_VERB_RE = re.compile(
    r"\b(?:git(?:\s+-C\s+\S+)?\s+(?:add|commit|push|merge|stash|update-ref|worktree\s+(?:add|remove))"
    r"|gh\s+(?:pr|api))(?![\w-])"
)
REF_FORBIDDEN = (
    re.compile(r"gh\s+pr\s+merge"),
    re.compile(r"approve a permission", re.I),
    re.compile(r"always allow", re.I),
    re.compile(r"\bgit\s+tag\b"),
    re.compile(r"\bpublish\b", re.I),
)
E_TOKEN_RE = re.compile(r"\bE-[A-Z]+(?:-[A-Z]+)*\b")
# A lowercase orca (or orca-ide) that starts a command: not inside a longer word or a
# path (refs/orca-guide.md) and followed by whitespace, so prose "Orca's" never matches.
ORCA_START_RE = re.compile(r"(?<![\w/.\-])orca(?:-ide)?[ \t]+")
ALLOWED_HEADING = "## Allowed Orca commands"
MAX_ALLOWED_ROWS = 12
# A worker-run command is recognised only by this wording before it on its line and by
# the table's Run by cell, not by runtime identity (that stays with the worker contract).
WORKER_ACTOR_RE = re.compile(
    r"\bworker(?:'s)?\s+(?:session\b|(?:runs?|calls?|starts?|creates?|launch(?:es)?|issues?)\b)",
    re.I,
)
OWNER_LINE = "owner's line"


def _skill_md(skill_dir: Path) -> str:
    return (skill_dir / "SKILL.md").read_text(encoding="utf-8")


def _section(text: str, start: str, end: str | None) -> str:
    head = text.index(start)
    tail = text.index(end, head + len(start)) if end else len(text)
    return text[head:tail]


def _files(skill_dir: Path) -> list[Path]:
    return sorted(
        p
        for p in skill_dir.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts and p.name != "SKILL.md"
    )


def _on_disk(skill_dir: Path) -> set[str]:
    return {p.relative_to(skill_dir).as_posix() for p in _files(skill_dir)}


def _table_paths(skill_dir: Path) -> set[str]:
    table = _section(_skill_md(skill_dir), "## Files of this skill", "\n## ")
    return set(re.findall(r"^\| `([^`]+)` \|", table, re.M))


def _waves(skill_dir: Path) -> list[dict[str, str]]:
    table = _section(_skill_md(skill_dir), "## Waves", "\n## ")
    rows = []
    for line in table.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("|") and cells and cells[0].isdigit():
            assert len(cells) == 6, f"wave row without six cells: {line!r}"
            rows.append(
                dict(
                    zip(("wave", "name", "ref", "commands", "template", "ends"), cells)
                )
            )
    return rows


def _unquote(cell: str) -> str:
    return cell.strip("`")


# -- the checkers -----------------------------------------------------------------


def check_file_table(skill_dir: Path) -> None:
    text = _skill_md(skill_dir)
    named = _table_paths(skill_dir)
    on_disk = _on_disk(skill_dir)
    assert sorted(n for n in named if not (skill_dir / n).is_file()) == [], (
        "a file of the table is missing on disk"
    )
    assert sorted(on_disk - named) == [], "a file on disk is not in the table"
    running = set(re.findall(r"(?:refs|templates)/[A-Za-z0-9_.-]+\.md", text))
    assert sorted(running - named) == [], "a path in the text is not in the table"


def check_wave_table(skill_dir: Path) -> None:
    rows = _waves(skill_dir)
    assert [int(r["wave"]) for r in rows] == list(range(WAVE_COUNT)), (
        "waves 0 to 9 in order"
    )
    for row in rows:
        ref = _unquote(row["ref"])
        assert re.fullmatch(r"refs/[a-z-]+\.md", ref), (
            f"wave {row['wave']}: bad ref cell"
        )
        assert (skill_dir / ref).is_file(), f"wave {row['wave']}: ref {ref} is missing"
        template = _unquote(row["template"])
        assert template == "none" or (skill_dir / template).is_file(), (
            f"wave {row['wave']}: template {template} is neither none nor a file"
        )
        assert len(row["ends"]) >= 10, f"wave {row['wave']}: no ending check"
        assert len(row["commands"]) >= 4, f"wave {row['wave']}: no commands cell"


def check_templates_named(skill_dir: Path) -> None:
    rows = _waves(skill_dir)
    used = {_unquote(r["template"]) for r in rows if _unquote(r["template"]) != "none"}
    templates = {
        p.relative_to(skill_dir).as_posix()
        for p in _files(skill_dir)
        if p.parent.name == "templates"
    }
    assert templates == used, "every template is named by a wave and the reverse"
    for row in rows:
        want = WRITING_WAVES.get(int(row["wave"]), "none")
        assert _unquote(row["template"]) == want, (
            f"wave {row['wave']} must name {want}: a writing step names its template"
        )
    text = _skill_md(skill_dir)
    for path in templates:
        assert f"`{path}`" in text, f"{path} is not named in SKILL.md"


def check_refs(skill_dir: Path) -> None:
    for row in _waves(skill_dir):
        ref = skill_dir / _unquote(row["ref"])
        lines = ref.read_text(encoding="utf-8").splitlines()
        built = int(row["wave"]) in BUILT_WAVES
        cap = MAX_BUILT_REF_LINES if built else MAX_REF_LINES
        assert len(lines) <= cap, f"{ref.name}: more than {cap} lines"
        assert lines[0].startswith(f"# Wave {row['wave']}"), f"{ref.name}: heading"
        body = "\n".join(lines)
        if not built:
            assert "Scaffolding" in body, f"{ref.name}: not declared as scaffolding"
        assert re.search(r"\bissue\s+\d{3}\b", body), f"{ref.name}: no owning issue"
        assert f"Template: {_unquote(row['template'])}" in body.replace("`", ""), (
            f"{ref.name}: its template line disagrees with the wave table"
        )
        for pattern in REF_FORBIDDEN:
            assert not pattern.search(body), (
                f"{ref.name}: forbidden text {pattern.pattern}"
            )
        assert not WRITE_VERB_RE.search(body), f"{ref.name}: a write verb"
    wave0 = (skill_dir / "refs" / "orca-guide.md").read_text(encoding="utf-8")
    assert "Scaffolding" not in wave0, "wave 0 is built, not scaffolding"
    assert "scripts/load-guide.sh" in wave0 and "E-COORD-NO-GUIDE" in wave0


def check_templates_stub_first(skill_dir: Path) -> None:
    for path in sorted((skill_dir / "templates").glob("*.md")):
        lines = path.read_text(encoding="utf-8").splitlines()
        assert lines[0] == "Status: incomplete", f"{path.name}: first line"
        headers = [i for i, ln in enumerate(lines) if ln.startswith("## ")]
        assert len(headers) >= 3, f"{path.name}: fewer than three section headers"
        for i in headers:
            assert "<!-- fill -->" in lines[i + 2], (
                f"{path.name}: header without placeholder"
            )
        last = [ln for ln in lines if ln.strip()][-1]
        assert last.startswith("<!--") and 'Status: complete"' in last, (
            f"{path.name}: no completion instruction on the last line"
        )
        body = "\n".join(lines)
        assert "deployed" not in body.lower()
        assert not re.search("[" + chr(0x2013) + chr(0x2014) + "]", body), (
            f"{path.name}: a dash"
        )
        assert not re.search(r"(?:^|\s)/(?:home|Users|tmp)/", body), (
            f"{path.name}: abs path"
        )


def check_codes(skill_dir: Path) -> None:
    text = _skill_md(skill_dir)
    table = _section(text, "## Error handling", "\n## ")
    in_table = set(re.findall(r"^\| `(E-[A-Z-]+)` \|", table, re.M))
    assert in_table and all(c.startswith("E-COORD-") for c in in_table)
    seen: set[str] = set()
    for path in [skill_dir / "SKILL.md", *_files(skill_dir)]:
        seen |= set(E_TOKEN_RE.findall(path.read_text(encoding="utf-8")))
    assert seen == in_table, (
        f"E- tokens and the error table differ: {sorted(seen ^ in_table)}"
    )


# shortcut: text lint; an invoked binary held in a variable is not seen, revisit if a
# script ever builds the command name at run time
def _command_words(rest: str) -> tuple[str, ...]:
    """The words of one command: up to the first flag, redirect, quote or closing mark."""
    words: list[str] = []
    for token in rest.split():
        if token[0] in "-<$\"'`(|&;>)" or re.match(r"\d*[<>]", token):
            break
        word = token.rstrip("`,.;:)|")
        if word:
            words.append(word)
        if word != token:  # a closing backtick or punctuation ends the command
            break
    return tuple(words)


def _orca_commands(skill_dir: Path) -> list[tuple[str, tuple[str, ...], str]]:
    """Every orca command in SKILL.md and the folder's files: (relative path, words, line)."""
    found = []
    for path in [skill_dir / "SKILL.md", *_files(skill_dir)]:
        rel = path.relative_to(skill_dir).as_posix()
        for line in path.read_text(encoding="utf-8").splitlines():
            starts = list(ORCA_START_RE.finditer(line))
            for i, start in enumerate(starts):
                end = starts[i + 1].start() if i + 1 < len(starts) else len(line)
                found.append((rel, _command_words(line[start.end() : end]), line))
    return found


def _allowed_commands(skill_dir: Path) -> dict[tuple[str, ...], dict[str, str]]:
    """Rows of the allowed-commands table, keyed by their words (binary dropped)."""
    text = _skill_md(skill_dir)
    assert ALLOWED_HEADING in text, f"SKILL.md has no '{ALLOWED_HEADING}' section"
    rows: dict[tuple[str, ...], dict[str, str]] = {}
    count = 0
    for line in _section(text, ALLOWED_HEADING, "\n## ").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|") or not cells[0].startswith("`"):
            continue  # the header, the separator or prose
        assert len(cells) == 4, f"allowed-table row without four cells: {line!r}"
        count += 1
        binary, *words = _unquote(cells[0]).split()
        assert binary in ("orca", "orca-ide") and words, f"bad command: {cells[0]}"
        assert tuple(words) not in rows, f"duplicate allowed-table row: {cells[0]}"
        rows[tuple(words)] = {
            "run_by": cells[1],
            "where": cells[2],
            "condition": cells[3],
        }
    assert 1 <= count <= MAX_ALLOWED_ROWS, f"the allowed table has {count} rows"
    return rows


def check_orca_commands(skill_dir: Path) -> None:
    allowed = _allowed_commands(skill_dir)
    for rel, words, _line in _orca_commands(skill_dir):
        assert any(words[: len(key)] == key for key in allowed), (
            f"{rel}: orca command not in the allowed table: "
            f"{' '.join(words) or '(no words)'}"
        )
    check_orca_deny(skill_dir)


def _allowed_row_for(
    words: tuple[str, ...], allowed: dict[tuple[str, ...], dict[str, str]]
) -> dict[str, str] | None:
    return next((row for key, row in allowed.items() if words[: len(key)] == key), None)


def _deny_reason(
    words: tuple[str, ...], row: dict[str, str] | None, before: str
) -> str | None:
    """Why a command with these words is denied, or None. `row` is its table row."""
    if "worker-stop" in words:
        return "stops a worker"
    if words[:2] == ("terminal", "send"):
        return "types into a terminal"
    if "run-create" in words and not (
        row is not None
        and row["run_by"] == "coordinator"
        and OWNER_LINE in row["condition"]
    ):
        return "creates a Run without the owner's line"
    if {"task-create", "worker-start"} & set(words):
        if WORKER_ACTOR_RE.search(before):
            return "is run by a worker"
        if row is not None and row["run_by"] != "coordinator":
            return "has a table row that is not run by the coordinator"
    return None


# shortcut: a line with several commands is judged by the text before its first command,
# revisit if a skill file ever puts a coordinator and a worker command on one line
def check_orca_deny(skill_dir: Path) -> None:
    allowed = _allowed_commands(skill_dir)
    for key, row in allowed.items():
        reason = _deny_reason(key, row, "")
        assert reason is None, f"SKILL.md: allowed-table row '{' '.join(key)}' {reason}"
    for rel, words, line in _orca_commands(skill_dir):
        first = ORCA_START_RE.search(line)
        before = line[: first.start()] if first else ""
        reason = _deny_reason(words, _allowed_row_for(words, allowed), before)
        assert reason is None, f"{rel}: orca command '{' '.join(words)}' {reason}"


def check_skill_md(skill_dir: Path) -> None:
    text = _skill_md(skill_dir)
    assert text.startswith("---\n")
    head = text[4:].split("\n---\n", 1)[0]
    front = dict(
        (k.strip(), v.strip())
        for k, _, v in (ln.partition(":") for ln in head.splitlines())
    )
    assert front["name"] == "sc:coordinator-protocol"
    assert front["allowed-tools"] == "Read, Write, Edit, Bash"
    assert front["description"]
    for heading in ("## Will Do", "## Will Not Do", "## Error handling", "## Waves"):
        assert re.search(rf"^{re.escape(heading)}$", text, re.M), heading
    assert not re.search(r"^#+\s*Activation", text, re.M | re.I), (
        "Activation is in the command"
    )
    assert len(text.splitlines()) < MAX_SKILL_LINES
    assert "~/.claude/commands/sc/coordinator.md" in text
    assert "Each ref is read only when the session reaches that wave" in text


def check_text_rules(skill_dir: Path) -> None:
    for path in [skill_dir / "SKILL.md", *_files(skill_dir)]:
        body = path.read_text(encoding="utf-8")
        assert "src/superclaude/" not in body, f"{path.name}: a source-tree path"
        assert not WRITE_VERB_RE.search(body), f"{path.name}: a git or gh write verb"
    will_not = _section(_skill_md(skill_dir), "## Will Not Do", None)
    for needle in (
        "standing permission to merge",
        "Interrupt a worker",
        "Tag or publish",
    ):
        assert needle in will_not, f"Will Not Do lacks: {needle}"
    outside = _skill_md(skill_dir).replace(will_not, "")
    assert not re.search(r"interrupt", outside, re.I), (
        "an interrupt outside Will Not Do"
    )


# -- positive tests ---------------------------------------------------------------


def test_every_listed_file_exists_and_every_file_is_listed() -> None:
    check_file_table(SKILL_DIR)
    assert len(_table_paths(SKILL_DIR)) == 14


def test_wave_table_has_ten_waves_each_with_ref_template_and_ending_check() -> None:
    check_wave_table(SKILL_DIR)
    assert len(_waves(SKILL_DIR)) == WAVE_COUNT


def test_every_template_is_named_and_every_writing_wave_names_its_template() -> None:
    check_templates_named(SKILL_DIR)


def test_refs_are_short_scaffolding_with_an_owner_and_no_forbidden_text() -> None:
    check_refs(SKILL_DIR)


def test_templates_are_stub_first() -> None:
    check_templates_stub_first(SKILL_DIR)


def test_every_error_code_is_in_the_table_and_the_reverse() -> None:
    check_codes(SKILL_DIR)


def test_skill_md_frontmatter_headings_and_size() -> None:
    check_skill_md(SKILL_DIR)


def test_every_orca_command_of_the_skill_is_in_the_allowed_table() -> None:
    check_orca_commands(SKILL_DIR)
    found = {(rel, words) for rel, words, _line in _orca_commands(SKILL_DIR)}
    # The loader is a script and its command sits inside a timeout wrapper: a scan of
    # the Markdown files only, or of one command family only, would miss it.
    assert ("scripts/load-guide.sh", ("skills", "get", "orchestration")) in found
    assert ("refs/start-worker.md", ("orchestration", "worker-start")) in found


def test_no_source_tree_path_no_write_verb_no_standing_instruction() -> None:
    check_text_rules(SKILL_DIR)


# -- negative tests: break one thing in a copy and the checker raises ---------------


@pytest.fixture
def copy(tmp_path: Path) -> Path:
    dest = tmp_path / "sc-coordinator-protocol"
    shutil.copytree(SKILL_DIR, dest, ignore=shutil.ignore_patterns("__pycache__"))
    return dest


def _edit_skill(skill: Path, old: str, new: str) -> None:
    text = _skill_md(skill)
    assert old in text, old
    (skill / "SKILL.md").write_text(text.replace(old, new, 1), encoding="utf-8")


def test_a_deleted_ref_fails_the_file_table_and_the_wave_table(copy: Path) -> None:
    (copy / "refs" / "watch.md").unlink()
    with pytest.raises(AssertionError):
        check_file_table(copy)
    with pytest.raises(AssertionError):
        check_wave_table(copy)


def test_an_unlisted_file_fails_the_file_table(copy: Path) -> None:
    (copy / "refs" / "extra.md").write_text("# Wave 10\n", encoding="utf-8")
    with pytest.raises(AssertionError):
        check_file_table(copy)


def test_a_blank_ending_check_fails_the_wave_table(copy: Path) -> None:
    row = next(ln for ln in _skill_md(copy).splitlines() if ln.startswith("| 3 |"))
    cells = row.strip().strip("|").split("|")
    cells[-1] = " "
    _edit_skill(copy, row, "|" + "|".join(cells) + "|")
    with pytest.raises(AssertionError):
        check_wave_table(copy)


def test_a_writing_wave_that_says_none_fails_the_template_check(copy: Path) -> None:
    row = next(ln for ln in _skill_md(copy).splitlines() if ln.startswith("| 8 |"))
    _edit_skill(copy, row, row.replace("`templates/handoff.md`", "none"))
    with pytest.raises(AssertionError):
        check_templates_named(copy)


def test_a_template_no_wave_names_fails_the_template_check(copy: Path) -> None:
    (copy / "templates" / "spare.md").write_text(
        "Status: incomplete\n", encoding="utf-8"
    )
    with pytest.raises(AssertionError):
        check_templates_named(copy)


def test_a_template_that_is_not_stub_first_fails(copy: Path) -> None:
    path = copy / "templates" / "escalation.md"
    path.write_text(
        path.read_text(encoding="utf-8").replace(
            "Status: incomplete", "Status: complete", 1
        ),
        encoding="utf-8",
    )
    with pytest.raises(AssertionError):
        check_templates_stub_first(copy)


def test_a_ref_longer_than_the_cap_fails(copy: Path) -> None:
    path = copy / "refs" / "chain.md"
    path.write_text(path.read_text(encoding="utf-8") + "line\n" * 30, encoding="utf-8")
    with pytest.raises(AssertionError):
        check_refs(copy)


def test_an_unlisted_stop_code_fails_the_code_check(copy: Path) -> None:
    path = copy / "refs" / "wake.md"
    path.write_text(
        path.read_text(encoding="utf-8") + "E-COORD-OTHER\n", encoding="utf-8"
    )
    with pytest.raises(AssertionError):
        check_codes(copy)


def test_dropping_the_no_guide_row_fails_the_code_check(copy: Path) -> None:
    row = next(
        ln
        for ln in _skill_md(copy).splitlines()
        if ln.startswith("| `E-COORD-NO-GUIDE`")
    )
    _edit_skill(copy, row + "\n", "")
    with pytest.raises(AssertionError):
        check_codes(copy)


def test_a_write_verb_in_a_ref_fails_the_text_rules(copy: Path) -> None:
    path = copy / "refs" / "merge-gate.md"
    path.write_text(
        path.read_text(encoding="utf-8") + "gh pr merge 1\n", encoding="utf-8"
    )
    with pytest.raises(AssertionError):
        check_text_rules(copy)
    with pytest.raises(AssertionError):
        check_refs(copy)


def test_an_activation_heading_in_skill_md_fails(copy: Path) -> None:
    _edit_skill(
        copy,
        "## Stub-first output files",
        "## Activation\n\n## Stub-first output files",
    )
    with pytest.raises(AssertionError):
        check_skill_md(copy)


# -- agreement with the owner standing orders (issue 1154) ---------------------------


def check_refs_agree_with_orders(skill_dir: Path) -> None:
    refs = skill_dir / "refs"
    approval = (refs / "plan-approval.md").read_text(encoding="utf-8")
    assert "without asking" in approval, "plan-approval: order O1 missing"
    assert (
        "the plan text as it now stands passed a review the coordinator ran itself"
        in approval
    ), "plan-approval: order O1 limit (the coordinator reads the review itself) missing"
    assert (
        "a plan that passed a review the coordinator ran itself needs no ask"
        in approval
    ), "plan-approval: order O1 limit on the no-ask rule missing"
    assert "from the person's own answer, and only then" not in approval, (
        "plan-approval: the old ending is back"
    )
    # issue 1350: a failed review runs the fix cycle; it is not put to the person
    assert "fix cycle" in approval, "plan-approval: the O1 fix cycle is missing"
    assert "its review failed or is missing" not in approval, (
        "plan-approval: the old failed-review purpose is back"
    )
    pull = (refs / "pull-request.md").read_text(encoding="utf-8")
    assert "never asks a worker" not in pull, "pull-request: the old purpose is back"
    assert "scope check" in pull, "pull-request: order O2 missing"
    chain = (refs / "chain.md").read_text(encoding="utf-8")
    assert "standing order" in chain, "chain: orders O5 and O6 missing"
    gate = (refs / "merge-gate.md").read_text(encoding="utf-8")
    assert "standing order O5" in gate and "typed go" in gate, (
        "merge-gate: order O5 and the typed go for other pull requests missing"
    )
    closeout = (refs / "closeout.md").read_text(encoding="utf-8")
    assert "standing order O5" in closeout, "closeout: order O5 missing"
    skill = _skill_md(skill_dir)
    for old in ("the person's own approval is recorded", "in a person-opened session"):
        assert old not in skill, f"SKILL.md wave table: old wording {old!r}"
    row3 = next((ln for ln in skill.splitlines() if ln.startswith("| 3 |")), "")
    assert "(O1)" in row3 and "passed a review the coordinator ran itself" in row3, (
        "SKILL.md wave 3: order O1 missing"
    )
    # issue 1170: the worker is sent on only when plan-check passed
    assert "`superclaude coordinator plan-check` printed `pass`" in row3, (
        "SKILL.md wave 3: plan-check pass missing"
    )
    ends = next(ln for ln in approval.splitlines() if ln.startswith("Ends when:"))
    assert ends.count("plan-check` printed `pass`") == 2, (
        "plan-approval: plan-check pass missing on a route"
    )
    assert "`review-needs-person`, `review-missing`" in ends, (
        "plan-approval: the words that go to the person are missing"
    )
    for name, text in (("plan-approval", approval), ("chain", chain)):
        commands = next(ln for ln in text.splitlines() if ln.startswith("Commands:"))
        assert "`superclaude coordinator plan-check` (built" in commands, (
            f"{name}: plan-check is not marked built"
        )
    assert "the worker never runs it" in chain, (
        "chain: plan-check reads as a command of the worker's chain"
    )
    row6 = next((ln for ln in skill.splitlines() if ln.startswith("| 6 |")), "")
    assert "(O2, O3)" in row6 and "launch guard blocks it" in row6, (
        "SKILL.md wave 6: orders O2 and O3 missing"
    )
    for wave in ("| 7 |", "| 8 |"):
        row = next((ln for ln in skill.splitlines() if ln.startswith(wave)), "")
        assert "standing order O5" in row, f"SKILL.md wave {wave[2]}: order O5 missing"


def test_the_refs_and_the_wave_table_agree_with_the_standing_orders() -> None:
    check_refs_agree_with_orders(SKILL_DIR)


def test_the_old_plan_approval_ending_fails_the_agreement_check(copy: Path) -> None:
    path = copy / "refs" / "plan-approval.md"
    path.write_text(
        path.read_text(encoding="utf-8")
        + "Ends when: the person's approval is recorded from the person's own "
        "answer, and only then is the worker told to go on.\n",
        encoding="utf-8",
    )
    with pytest.raises(AssertionError, match="the old ending is back"):
        check_refs_agree_with_orders(copy)


def test_the_old_failed_review_purpose_fails_the_agreement_check(copy: Path) -> None:
    path = copy / "refs" / "plan-approval.md"
    path.write_text(
        path.read_text(encoding="utf-8")
        + "Purpose: let the person approve the plan when its review failed or is missing.\n",
        encoding="utf-8",
    )
    with pytest.raises(AssertionError, match="the old failed-review purpose is back"):
        check_refs_agree_with_orders(copy)


def test_a_pull_request_ref_without_the_scope_check_fails_the_agreement_check(
    copy: Path,
) -> None:
    path = copy / "refs" / "pull-request.md"
    path.write_text(
        path.read_text(encoding="utf-8").replace("scope check", ""), encoding="utf-8"
    )
    with pytest.raises(AssertionError, match="order O2 missing"):
        check_refs_agree_with_orders(copy)


def test_a_merge_gate_ref_without_order_o5_fails_the_agreement_check(
    copy: Path,
) -> None:
    path = copy / "refs" / "merge-gate.md"
    path.write_text(
        path.read_text(encoding="utf-8").replace("standing order O5", "an order"),
        encoding="utf-8",
    )
    with pytest.raises(AssertionError, match="merge-gate: order O5"):
        check_refs_agree_with_orders(copy)


def test_a_wave_table_without_order_o1_fails_the_agreement_check(copy: Path) -> None:
    _edit_skill(copy, "(O1)", "")
    with pytest.raises(AssertionError, match="order O1 missing"):
        check_refs_agree_with_orders(copy)


def test_a_wave_table_without_orders_o2_and_o3_fails_the_agreement_check(
    copy: Path,
) -> None:
    _edit_skill(copy, "(O2, O3)", "")
    with pytest.raises(AssertionError, match="orders O2 and O3 missing"):
        check_refs_agree_with_orders(copy)


# -- the allowed Orca command table and the scan of the skill folder (issue 787, C6) ----

WORKER_START_ROW = (
    "| `orca orchestration worker-start` | coordinator | Wave 2 and "
    "`refs/start-worker.md` | only after Wave 0 succeeded |"
)


def _edit_file(skill: Path, rel: str, old: str, new: str) -> None:
    path = skill / rel
    text = path.read_text(encoding="utf-8")
    assert old in text, old
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def _append_to(skill: Path, rel: str, text: str) -> None:
    path = skill / rel
    path.write_text(path.read_text(encoding="utf-8") + text, encoding="utf-8")


def _extra_row(i: int) -> str:
    return f"| `orca orchestration verb-{i}` | coordinator | Wave 5 | none |"


def _add_rows(skill: Path, anchor_row: str, indexes: range) -> None:
    rows = "".join(f"\n{_extra_row(i)}" for i in indexes)
    _edit_skill(skill, anchor_row, anchor_row + rows)


def test_an_unlisted_command_in_a_ref_fails_the_command_check(copy: Path) -> None:
    _append_to(copy, "refs/chain.md", "Commands: `orca orchestration task-update`\n")
    with pytest.raises(AssertionError, match="refs/chain.md"):
        check_orca_commands(copy)


@pytest.mark.parametrize("changed", ["skills list", "skills get other-skill"])
def test_a_changed_loader_command_fails_the_command_check(
    copy: Path, changed: str
) -> None:
    _edit_file(
        copy,
        "scripts/load-guide.sh",
        'timeout -s KILL "$limit" orca skills get orchestration',
        f'timeout -s KILL "$limit" orca {changed}',
    )
    with pytest.raises(AssertionError, match="load-guide.sh"):
        check_orca_commands(copy)


def test_a_missing_allowed_table_fails_the_command_check(copy: Path) -> None:
    text = _skill_md(copy)
    head = text.index(ALLOWED_HEADING)
    tail = text.index("## Stub-first output files")
    (copy / "SKILL.md").write_text(text[:head] + text[tail:], encoding="utf-8")
    with pytest.raises(AssertionError, match="Allowed Orca commands"):
        check_orca_commands(copy)


def test_twelve_allowed_rows_pass_and_a_thirteenth_fails(copy: Path) -> None:
    # Count the rows of the real table: as many more distinct rows as it takes reach the cap of 12.
    need = MAX_ALLOWED_ROWS - len(_allowed_commands(copy))
    assert need >= 1
    _add_rows(copy, WORKER_START_ROW, range(need))
    check_orca_commands(copy)
    _add_rows(copy, _extra_row(need - 1), range(need, need + 1))
    with pytest.raises(AssertionError, match="13 rows"):
        check_orca_commands(copy)


def test_prose_and_the_guide_path_are_not_commands(copy: Path) -> None:
    before = _orca_commands(copy)
    _append_to(copy, "refs/chain.md", "See refs/orca-guide.md and Orca's own guide.\n")
    assert _orca_commands(copy) == before
    check_orca_commands(copy)


def test_the_ide_binary_is_read_as_the_same_command(copy: Path) -> None:
    _append_to(
        copy, "refs/chain.md", "Commands: `orca-ide orchestration worker-start`\n"
    )
    check_orca_commands(copy)


def test_an_unlisted_command_of_the_ide_binary_fails(copy: Path) -> None:
    _append_to(copy, "refs/chain.md", "Commands: `orca-ide skills list`\n")
    with pytest.raises(AssertionError, match="skills list"):
        check_orca_commands(copy)


# -- the deny list: every entry fails, the coordinator's own worker-start passes ------


def _add_row(skill: Path, row: str) -> None:
    _edit_skill(skill, WORKER_START_ROW, WORKER_START_ROW + "\n" + row)


@pytest.mark.parametrize("binary", ["orca", "orca-ide"])
def test_a_worker_stop_command_fails_the_deny_list(copy: Path, binary: str) -> None:
    _append_to(
        copy, "refs/chain.md", f"Commands: `{binary} orchestration worker-stop`\n"
    )
    with pytest.raises(AssertionError, match="worker-stop"):
        check_orca_commands(copy)
    # Called alone, the deny list must still refuse it: the table check would reject
    # this copy anyway, so the line above cannot show the deny branch exists.
    with pytest.raises(AssertionError, match="stops a worker"):
        check_orca_deny(copy)


def test_a_terminal_send_command_fails_the_deny_list(copy: Path) -> None:
    _append_to(copy, "refs/chain.md", "Commands: `orca terminal send --text x`\n")
    with pytest.raises(AssertionError, match="terminal send"):
        check_orca_commands(copy)
    with pytest.raises(AssertionError, match="types into a terminal"):
        check_orca_deny(copy)


def test_a_run_create_command_without_a_row_fails_the_deny_list(copy: Path) -> None:
    _append_to(copy, "refs/chain.md", "Commands: `orca orchestration run-create`\n")
    with pytest.raises(AssertionError, match="run-create"):
        check_orca_commands(copy)
    with pytest.raises(AssertionError, match="without the owner's line"):
        check_orca_deny(copy)


def test_a_run_create_row_without_the_owners_line_fails(copy: Path) -> None:
    _add_row(copy, "| `orca orchestration run-create` | coordinator | Wave 2 |  |")
    with pytest.raises(AssertionError, match="without the owner's line"):
        check_orca_commands(copy)


def test_a_run_create_row_with_the_owners_line_passes(copy: Path) -> None:
    _add_row(
        copy,
        "| `orca orchestration run-create` | coordinator | Wave 2 | "
        "only when the owner's line names it |",
    )
    _append_to(copy, "refs/chain.md", "Commands: `orca orchestration run-create`\n")
    check_orca_commands(copy)


def test_a_task_create_run_by_a_worker_fails_the_deny_list(copy: Path) -> None:
    # A row for it, so the table check passes and only the worker wording can fail.
    _add_row(copy, "| `orca orchestration task-create` | coordinator | Wave 2 | none |")
    _append_to(
        copy, "refs/chain.md", "A worker runs `orca orchestration task-create`\n"
    )
    with pytest.raises(AssertionError, match="is run by a worker"):
        check_orca_commands(copy)


def test_a_worker_start_called_by_a_worker_fails_the_deny_list(copy: Path) -> None:
    _append_to(
        copy, "refs/chain.md", "The worker calls `orca orchestration worker-start`\n"
    )
    with pytest.raises(AssertionError, match="is run by a worker"):
        check_orca_commands(copy)


def test_a_worker_start_row_run_by_a_worker_fails_the_deny_list(copy: Path) -> None:
    _edit_skill(
        copy,
        WORKER_START_ROW,
        WORKER_START_ROW.replace("| coordinator |", "| worker |"),
    )
    with pytest.raises(AssertionError, match="not run by the coordinator"):
        check_orca_commands(copy)


def test_start_worker_ref_points_to_the_naming_rule_and_stays_scaffolding() -> None:
    # Issue 1418: the ref names the rule and repeats none of it.
    lines = (SKILL_DIR / "refs" / "start-worker.md").read_text("utf-8").splitlines()
    body = [line for line in lines[1:] if line.strip()]
    assert body[0].startswith("Scaffolding: this file is a placeholder.")
    text = "\n".join(lines)
    for needle in (
        "~/.claude/HOW-WE-WORK.md",
        "Worktrees and branches",
        "Also allowed as named",
    ):
        assert needle in text, needle


def test_the_coordinators_own_worker_start_passes_the_deny_list() -> None:
    check_orca_deny(SKILL_DIR)
    found = {(rel, words) for rel, words, _line in _orca_commands(SKILL_DIR)}
    assert ("SKILL.md", ("orchestration", "worker-start")) in found
    assert ("refs/start-worker.md", ("orchestration", "worker-start")) in found


# Issues 795 and 797 dropped these; the skill and the command must not tell a session to use them.
DROPPED_PHRASES = ("report-entry", "report entry", "superclaude coordinator merge-gate")
COMMAND_FILE = REPO_ROOT / "src" / "superclaude" / "commands" / "coordinator.md"


def check_no_dropped_commands(skill_dir: Path) -> None:
    for path in [skill_dir / "SKILL.md", *_files(skill_dir), COMMAND_FILE]:
        body = path.read_text(encoding="utf-8")
        for phrase in DROPPED_PHRASES:
            assert phrase not in body, f"{path.name}: names a dropped command: {phrase}"


def test_no_dropped_command_is_named() -> None:
    check_no_dropped_commands(SKILL_DIR)


@pytest.mark.parametrize("phrase", DROPPED_PHRASES)
def test_a_dropped_command_fails(copy: Path, phrase: str) -> None:
    with (copy / "refs" / "merge-gate.md").open("a", encoding="utf-8") as handle:
        handle.write(f"\nRun {phrase} first.\n")
    with pytest.raises(AssertionError):
        check_no_dropped_commands(copy)


# The placeholder step bodies moved out of issue 716 to issues 1158 and 1159.
def check_placeholder_owners(skill_dir: Path) -> None:
    for row in _waves(skill_dir):
        if int(row["wave"]) in BUILT_WAVES:
            continue
        ref = skill_dir / _unquote(row["ref"])
        body = ref.read_text(encoding="utf-8")
        for owner in ("issue 1158", "issue 1159"):
            assert owner in body, f"{ref.name}: does not name {owner}"
    for path in [skill_dir / "SKILL.md", *_files(skill_dir)]:
        assert "later child of issue 716" not in path.read_text(encoding="utf-8"), (
            f"{path.name}: still names a later child of issue 716"
        )


def test_every_placeholder_names_its_new_owners() -> None:
    check_placeholder_owners(SKILL_DIR)


def test_the_old_ownership_sentence_fails(copy: Path) -> None:
    ref = copy / "refs" / "wake.md"
    lines = ref.read_text(encoding="utf-8").split("\n")
    lines[2] = (
        "Scaffolding: this file is a placeholder. "
        "The wave body is owned by a later child of issue 716."
    )
    ref.write_text("\n".join(lines), encoding="utf-8")
    with pytest.raises(AssertionError):
        check_placeholder_owners(copy)
