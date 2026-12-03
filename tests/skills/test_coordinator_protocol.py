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
    9: "templates/entry.md",
}
WAVE_COUNT = 10
MAX_REF_LINES = 25
# Waves whose body is built (issue 785 built wave 0, issue 784 built the wave 9 result block); every other ref is a short scaffold.
BUILT_WAVES = {0, 9}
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
    path = copy / "templates" / "entry.md"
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
    assert "read that passing result itself" in approval, (
        "plan-approval: order O1 limit (the coordinator reads the review itself) missing"
    )
    assert "from the person's own answer, and only then" not in approval, (
        "plan-approval: the old ending is back"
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
    assert "(O1)" in row3 and "passed review on disk" in row3, (
        "SKILL.md wave 3: order O1 missing"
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
