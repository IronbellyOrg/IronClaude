a7edbe612d593c965621106edc44e4dc723de597
Review one task for spec compliance.

Task brief: 
T5 (source plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-084418/TASK-WF-issueSummary-20261203-084418.md)
Task 5: Add the skill tests for the file table, the wave table and the templates

Depends on: Task 3

Create `tests/skills/test_coordinator_protocol.py`, modelled on `test_every_named_path_exists_and_every_file_is_named` in `tests/skills/test_closeout_protocol.py` and its `_table_paths` and `_section` helpers (copy the few lines needed; do not import closeout fixtures). Tests: the file table and the folder match in both directions (a listed file missing fails, an unlisted file fails, a path named in running text but not in the table fails); the wave table has rows 0 to 9 in order and for each row the ref exists, the template is `none` or an existing file, and the ending check is not empty; every file under `templates/` is named by a wave row or step, and every wave row that names a template names an existing one; frontmatter name and `allowed-tools`; `## Will Do`, `## Will Not Do` and `## Error handling` headings exist; `SKILL.md` has no Activation heading and under 200 lines; each ref is at most 25 lines and starts with a `# Wave <n>` heading matching its row; each template starts with `Status: incomplete` and ends with the completion instruction; every `E-` token in the skill folder is in the error table and the reverse; no `src/superclaude/` path in any skill file. Each test is written to fail when the thing it guards is removed (add one negative case that copies the skill to `tmp_path`, deletes a ref, and asserts the checker raises). Also (M3): waves 5, 8 and 9 each name `templates/escalation.md`, `templates/handoff.md` and `templates/entry.md` respectively, every other wave names `none`, and a negative case replaces one required template with `none` in the copied wave table and asserts the checker raises.

Acceptance criteria:
T5.AC1: `uv run pytest tests/skills/test_coordinator_protocol.py -v` passes.
T5.AC2: Deleting `refs/watch.md`, adding an unlisted file, or blanking one ending check each makes a named test fail (shown by the negative case in the file).
Global constraints: 
- Edit only under `src/superclaude/` and `tests/`, then run `make sync-dev`; never stage anything under `.claude/` (the project rule in CLAUDE.md). Skill and command text uses installed paths only (`~/.claude/skills/sc-coordinator-protocol/...`, with the project `.claude/skills/...` copy named second); no `src/superclaude/` path appears in them.
- This item is the skeleton. Wave bodies belong to later items: wave 0 (load Orca's orchestration guide) to issue 785, the per-step verb column to issue 787, the blocks inside `SKILL.md` to issues 783 and 784, ref text to issues 786, 788 to 795 and 799 to 801. Each ref therefore holds only its heading, a one-line purpose, its commands, its template, its ending check and a line naming the owning issue, and is declared as scaffolding in its own text. No ref may carry a rule copied from the removed design text.
- Wave rules the skeleton must not contradict (SPEC FR-01, SEC-01, FR-35, OD-7, SEC-11): an assignment is not the trigger, no standing merge or close, a hand-back needs re-approval, no interrupt, no tag or publish. Wave names are labels taken from the plan flow in SPEC lines 140 to 158 and the S04 rows; later items may rename them with the table test still passing.
- Activation lives in the command file, not in `SKILL.md` (the issue's premise was wrong: no `SKILL.md` has an Activation heading, 25 command files do). The "Activation section" requirement is met by `commands/coordinator.md`, and the glossary line of decision D08 stays with that command.
- The command takes no flags in this item. The flags of SPEC FR-24 (`--wake`, `--hourly`, `--resume`, `--take`, `--sub`) arrive with their own items.
- The runtime kill-and-restart test of stub-first files (S04-F10 done-when, SPEC S15a) needs a running coordinator and is out of scope; this item makes the templates stub-first and tests that statically.
Start sha: a7edbe612d593c965621106edc44e4dc723de597
Diff against the start snapshot: 
diff --git a/tests/skills/test_coordinator_protocol.py b/tests/skills/test_coordinator_protocol.py
new file mode 100644
index 000000000..c5a711c37
--- /dev/null
+++ b/tests/skills/test_coordinator_protocol.py
@@ -0,0 +1,380 @@
+"""Static tests for the sc-coordinator-protocol skill layout (issue 782, item C1).
+
+Every check is a function of a skill directory that raises AssertionError, so each
+negative test copies the skill to a temporary directory, breaks one thing and asserts
+that the same checker raises. Nothing here runs a script or touches the network.
+"""
+
+from __future__ import annotations
+
+import re
+import shutil
+from pathlib import Path
+
+import pytest
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-coordinator-protocol"
+
+# Waves that write an output file, and the template each one names; every other wave says `none`.
+WRITING_WAVES = {
+    5: "templates/escalation.md",
+    8: "templates/handoff.md",
+    9: "templates/entry.md",
+}
+WAVE_COUNT = 10
+MAX_REF_LINES = 25
+MAX_SKILL_LINES = 200
+
+# Same shape as the audit in tests/skills/test_worker_contract.py (WRITE_VERB_RE).
+WRITE_VERB_RE = re.compile(
+    r"\b(?:git(?:\s+-C\s+\S+)?\s+(?:add|commit|push|merge|stash|update-ref|worktree\s+(?:add|remove))"
+    r"|gh\s+(?:pr|api))(?![\w-])"
+)
+REF_FORBIDDEN = (
+    re.compile(r"gh\s+pr\s+merge"),
+    re.compile(r"approve a permission", re.I),
+    re.compile(r"always allow", re.I),
+    re.compile(r"\bgit\s+tag\b"),
+    re.compile(r"\bpublish\b", re.I),
+)
+E_TOKEN_RE = re.compile(r"\bE-[A-Z]+(?:-[A-Z]+)*\b")
+
+
+def _skill_md(skill_dir: Path) -> str:
+    return (skill_dir / "SKILL.md").read_text(encoding="utf-8")
+
+
+def _section(text: str, start: str, end: str | None) -> str:
+    head = text.index(start)
+    tail = text.index(end, head + len(start)) if end else len(text)
+    return text[head:tail]
+
+
+def _files(skill_dir: Path) -> list[Path]:
+    return sorted(
+        p
+        for p in skill_dir.rglob("*")
+        if p.is_file() and "__pycache__" not in p.parts and p.name != "SKILL.md"
+    )
+
+
+def _on_disk(skill_dir: Path) -> set[str]:
+    return {p.relative_to(skill_dir).as_posix() for p in _files(skill_dir)}
+
+
+def _table_paths(skill_dir: Path) -> set[str]:
+    table = _section(_skill_md(skill_dir), "## Files of this skill", "\n## ")
+    return set(re.findall(r"^\| `([^`]+)` \|", table, re.M))
+
+
+def _waves(skill_dir: Path) -> list[dict[str, str]]:
+    table = _section(_skill_md(skill_dir), "## Waves", "\n## ")
+    rows = []
+    for line in table.splitlines():
+        cells = [c.strip() for c in line.strip().strip("|").split("|")]
+        if line.startswith("|") and cells and cells[0].isdigit():
+            assert len(cells) == 6, f"wave row without six cells: {line!r}"
+            rows.append(
+                dict(
+                    zip(("wave", "name", "ref", "commands", "template", "ends"), cells)
+                )
+            )
+    return rows
+
+
+def _unquote(cell: str) -> str:
+    return cell.strip("`")
+
+
+# -- the checkers -----------------------------------------------------------------
+
+
+def check_file_table(skill_dir: Path) -> None:
+    text = _skill_md(skill_dir)
+    named = _table_paths(skill_dir)
+    on_disk = _on_disk(skill_dir)
+    assert sorted(n for n in named if not (skill_dir / n).is_file()) == [], (
+        "a file of the table is missing on disk"
+    )
+    assert sorted(on_disk - named) == [], "a file on disk is not in the table"
+    running = set(re.findall(r"(?:refs|templates)/[A-Za-z0-9_.-]+\.md", text))
+    assert sorted(running - named) == [], "a path in the text is not in the table"
+
+
+def check_wave_table(skill_dir: Path) -> None:
+    rows = _waves(skill_dir)
+    assert [int(r["wave"]) for r in rows] == list(range(WAVE_COUNT)), (
+        "waves 0 to 9 in order"
+    )
+    for row in rows:
+        ref = _unquote(row["ref"])
+        assert re.fullmatch(r"refs/[a-z-]+\.md", ref), (
+            f"wave {row['wave']}: bad ref cell"
+        )
+        assert (skill_dir / ref).is_file(), f"wave {row['wave']}: ref {ref} is missing"
+        template = _unquote(row["template"])
+        assert template == "none" or (skill_dir / template).is_file(), (
+            f"wave {row['wave']}: template {template} is neither none nor a file"
+        )
+        assert len(row["ends"]) >= 10, f"wave {row['wave']}: no ending check"
+        assert len(row["commands"]) >= 4, f"wave {row['wave']}: no commands cell"
+
+
+def check_templates_named(skill_dir: Path) -> None:
+    rows = _waves(skill_dir)
+    used = {_unquote(r["template"]) for r in rows if _unquote(r["template"]) != "none"}
+    templates = {
+        p.relative_to(skill_dir).as_posix()
+        for p in _files(skill_dir)
+        if p.parent.name == "templates"
+    }
+    assert templates == used, "every template is named by a wave and the reverse"
+    for row in rows:
+        want = WRITING_WAVES.get(int(row["wave"]), "none")
+        assert _unquote(row["template"]) == want, (
+            f"wave {row['wave']} must name {want}: a writing step names its template"
+        )
+    text = _skill_md(skill_dir)
+    for path in templates:
+        assert f"`{path}`" in text, f"{path} is not named in SKILL.md"
+
+
+def check_refs(skill_dir: Path) -> None:
+    for row in _waves(skill_dir):
+        ref = skill_dir / _unquote(row["ref"])
+        lines = ref.read_text(encoding="utf-8").splitlines()
+        assert len(lines) <= MAX_REF_LINES, (
+            f"{ref.name}: more than {MAX_REF_LINES} lines"
+        )
+        assert lines[0].startswith(f"# Wave {row['wave']}"), f"{ref.name}: heading"
+        body = "\n".join(lines)
+        assert "Scaffolding" in body, f"{ref.name}: not declared as scaffolding"
+        assert re.search(r"\bissue\s+\d{3}\b", body), f"{ref.name}: no owning issue"
+        assert f"Template: {_unquote(row['template'])}" in body.replace("`", ""), (
+            f"{ref.name}: its template line disagrees with the wave table"
+        )
+        for pattern in REF_FORBIDDEN:
+            assert not pattern.search(body), (
+                f"{ref.name}: forbidden text {pattern.pattern}"
+            )
+        assert not WRITE_VERB_RE.search(body), f"{ref.name}: a write verb"
+    wave0 = (skill_dir / "refs" / "orca-guide.md").read_text(encoding="utf-8")
+    assert "only provides the slot for issue 785" in wave0
+    assert "does not itself say to load Orca's skill" in wave0
+
+
+def check_templates_stub_first(skill_dir: Path) -> None:
+    for path in sorted((skill_dir / "templates").glob("*.md")):
+        lines = path.read_text(encoding="utf-8").splitlines()
+        assert lines[0] == "Status: incomplete", f"{path.name}: first line"
+        headers = [i for i, ln in enumerate(lines) if ln.startswith("## ")]
+        assert len(headers) >= 3, f"{path.name}: fewer than three section headers"
+        for i in headers:
+            assert "<!-- fill -->" in lines[i + 2], (
+                f"{path.name}: header without placeholder"
+            )
+        last = [ln for ln in lines if ln.strip()][-1]
+        assert last.startswith("<!--") and 'Status: complete"' in last, (
+            f"{path.name}: no completion instruction on the last line"
+        )
+        body = "\n".join(lines)
+        assert "deployed" not in body.lower()
+        assert not re.search("[" + chr(0x2013) + chr(0x2014) + "]", body), (
+            f"{path.name}: a dash"
+        )
+        assert not re.search(r"(?:^|\s)/(?:home|Users|tmp)/", body), (
+            f"{path.name}: abs path"
+        )
+
+
+def check_codes(skill_dir: Path) -> None:
+    text = _skill_md(skill_dir)
+    table = _section(text, "## Error handling", "\n## ")
+    in_table = set(re.findall(r"^\| `(E-[A-Z-]+)` \|", table, re.M))
+    assert in_table and all(c.startswith("E-COORD-") for c in in_table)
+    seen: set[str] = set()
+    for path in [skill_dir / "SKILL.md", *_files(skill_dir)]:
+        seen |= set(E_TOKEN_RE.findall(path.read_text(encoding="utf-8")))
+    assert seen == in_table, (
+        f"E- tokens and the error table differ: {sorted(seen ^ in_table)}"
+    )
+
+
+def check_skill_md(skill_dir: Path) -> None:
+    text = _skill_md(skill_dir)
+    assert text.startswith("---\n")
+    head = text[4:].split("\n---\n", 1)[0]
+    front = dict(
+        (k.strip(), v.strip())
+        for k, _, v in (ln.partition(":") for ln in head.splitlines())
+    )
+    assert front["name"] == "sc:coordinator-protocol"
+    assert front["allowed-tools"] == "Read, Write, Edit, Bash"
+    assert front["description"]
+    for heading in ("## Will Do", "## Will Not Do", "## Error handling", "## Waves"):
+        assert re.search(rf"^{re.escape(heading)}$", text, re.M), heading
+    assert not re.search(r"^#+\s*Activation", text, re.M | re.I), (
+        "Activation is in the command"
+    )
+    assert len(text.splitlines()) < MAX_SKILL_LINES
+    assert "~/.claude/commands/sc/coordinator.md" in text
+    assert "Each ref is read only when the session reaches that wave" in text
+
+
+def check_text_rules(skill_dir: Path) -> None:
+    for path in [skill_dir / "SKILL.md", *_files(skill_dir)]:
+        body = path.read_text(encoding="utf-8")
+        assert "src/superclaude/" not in body, f"{path.name}: a source-tree path"
+        assert not WRITE_VERB_RE.search(body), f"{path.name}: a git or gh write verb"
+    will_not = _section(_skill_md(skill_dir), "## Will Not Do", None)
+    for needle in (
+        "standing permission to merge",
+        "Interrupt a worker",
+        "Tag or publish",
+    ):
+        assert needle in will_not, f"Will Not Do lacks: {needle}"
+    outside = _skill_md(skill_dir).replace(will_not, "")
+    assert not re.search(r"interrupt", outside, re.I), (
+        "an interrupt outside Will Not Do"
+    )
+
+
+# -- positive tests ---------------------------------------------------------------
+
+
+def test_every_listed_file_exists_and_every_file_is_listed() -> None:
+    check_file_table(SKILL_DIR)
+    assert len(_table_paths(SKILL_DIR)) == 13
+
+
+def test_wave_table_has_ten_waves_each_with_ref_template_and_ending_check() -> None:
+    check_wave_table(SKILL_DIR)
+    assert len(_waves(SKILL_DIR)) == WAVE_COUNT
+
+
+def test_every_template_is_named_and_every_writing_wave_names_its_template() -> None:
+    check_templates_named(SKILL_DIR)
+
+
+def test_refs_are_short_scaffolding_with_an_owner_and_no_forbidden_text() -> None:
+    check_refs(SKILL_DIR)
+
+
+def test_templates_are_stub_first() -> None:
+    check_templates_stub_first(SKILL_DIR)
+
+
+def test_every_error_code_is_in_the_table_and_the_reverse() -> None:
+    check_codes(SKILL_DIR)
+
+
+def test_skill_md_frontmatter_headings_and_size() -> None:
+    check_skill_md(SKILL_DIR)
+
+
+def test_no_source_tree_path_no_write_verb_no_standing_instruction() -> None:
+    check_text_rules(SKILL_DIR)
+
+
+# -- negative tests: break one thing in a copy and the checker raises ---------------
+
+
+@pytest.fixture
+def copy(tmp_path: Path) -> Path:
+    dest = tmp_path / "sc-coordinator-protocol"
+    shutil.copytree(SKILL_DIR, dest, ignore=shutil.ignore_patterns("__pycache__"))
+    return dest
+
+
+def _edit_skill(skill: Path, old: str, new: str) -> None:
+    text = _skill_md(skill)
+    assert old in text, old
+    (skill / "SKILL.md").write_text(text.replace(old, new, 1), encoding="utf-8")
+
+
+def test_a_deleted_ref_fails_the_file_table_and_the_wave_table(copy: Path) -> None:
+    (copy / "refs" / "watch.md").unlink()
+    with pytest.raises(AssertionError):
+        check_file_table(copy)
+    with pytest.raises(AssertionError):
+        check_wave_table(copy)
+
+
+def test_an_unlisted_file_fails_the_file_table(copy: Path) -> None:
+    (copy / "refs" / "extra.md").write_text("# Wave 10\n", encoding="utf-8")
+    with pytest.raises(AssertionError):
+        check_file_table(copy)
+
+
+def test_a_blank_ending_check_fails_the_wave_table(copy: Path) -> None:
+    row = next(ln for ln in _skill_md(copy).splitlines() if ln.startswith("| 3 |"))
+    cells = row.strip().strip("|").split("|")
+    cells[-1] = " "
+    _edit_skill(copy, row, "|" + "|".join(cells) + "|")
+    with pytest.raises(AssertionError):
+        check_wave_table(copy)
+
+
+def test_a_writing_wave_that_says_none_fails_the_template_check(copy: Path) -> None:
+    row = next(ln for ln in _skill_md(copy).splitlines() if ln.startswith("| 8 |"))
+    _edit_skill(copy, row, row.replace("`templates/handoff.md`", "none"))
+    with pytest.raises(AssertionError):
+        check_templates_named(copy)
+
+
+def test_a_template_no_wave_names_fails_the_template_check(copy: Path) -> None:
+    (copy / "templates" / "spare.md").write_text(
+        "Status: incomplete\n", encoding="utf-8"
+    )
+    with pytest.raises(AssertionError):
+        check_templates_named(copy)
+
+
+def test_a_template_that_is_not_stub_first_fails(copy: Path) -> None:
+    path = copy / "templates" / "entry.md"
+    path.write_text(
+        path.read_text(encoding="utf-8").replace(
+            "Status: incomplete", "Status: complete", 1
+        ),
+        encoding="utf-8",
+    )
+    with pytest.raises(AssertionError):
+        check_templates_stub_first(copy)
+
+
+def test_a_ref_longer_than_the_cap_fails(copy: Path) -> None:
+    path = copy / "refs" / "chain.md"
+    path.write_text(path.read_text(encoding="utf-8") + "line\n" * 30, encoding="utf-8")
+    with pytest.raises(AssertionError):
+        check_refs(copy)
+
+
+def test_an_unlisted_stop_code_fails_the_code_check(copy: Path) -> None:
+    path = copy / "refs" / "wake.md"
+    path.write_text(
+        path.read_text(encoding="utf-8") + "E-COORD-OTHER\n", encoding="utf-8"
+    )
+    with pytest.raises(AssertionError):
+        check_codes(copy)
+
+
+def test_a_write_verb_in_a_ref_fails_the_text_rules(copy: Path) -> None:
+    path = copy / "refs" / "merge-gate.md"
+    path.write_text(
+        path.read_text(encoding="utf-8") + "gh pr merge 1\n", encoding="utf-8"
+    )
+    with pytest.raises(AssertionError):
+        check_text_rules(copy)
+    with pytest.raises(AssertionError):
+        check_refs(copy)
+
+
+def test_an_activation_heading_in_skill_md_fails(copy: Path) -> None:
+    _edit_skill(
+        copy,
+        "## Stub-first output files",
+        "## Activation\n\n## Stub-first output files",
+    )
+    with pytest.raises(AssertionError):
+        check_skill_md(copy)
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
