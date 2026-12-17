7a48e9acbacc63d1c5eb0c6085a30ef2831a78ce
Review one task for spec compliance.

Task brief: Task T5. Its text and acceptance criteria (AC ids in source order):

## Task 5: Retarget the protocol test from size to structure

Depends on: Task 1, Task 2, Task 3

Edit `tests/skills/test_iteration_clickup_protocol.py` (1079 lines). Follow revised-design.md sections 3.10, 3.11 and 4.5 and merged-requirements.md section 4.4. Keep the pattern of the file: a `check_*` function, a positive test on `SKILL_DIR`, and a paired failing test on the `copy` fixture (line 557) with `_edit` and `_append`.

- Delete: `MAX_SKILL_LINES`, `MAX_REF_LINES`, `MAX_SCAFFOLD_REF_LINES`, `SCAFFOLD_REFS` (lines 44 to 47); `check_sizes` (line 158) and its four tests (`test_router_at_most_127_lines_and_each_ref_within_its_cap` line 474, `test_a_ref_over_60_lines_fails` line 582, `test_a_scaffold_ref_over_25_lines_fails_and_a_built_ref_of_that_size_does_not` line 588, `test_a_router_over_127_lines_fails` line 598); the helper `_lines` (line 575) once nothing uses it.
- Add `check_headings`: `SKILL.md` has the eight headings of Task 1 exactly once and in order. Failing cases: delete one heading, add a second `## Error handling`, swap two headings.
- Retarget `check_file_table` (line 179) and `check_template_rows` (line 192) to the `## Files of this skill` table of `SKILL.md`, reading the first (path) cell of each row only; keep the existing failing cases (unlisted file, listed file gone, a template row dropped, a fifteenth template, a template gone) repointed at `SKILL.md`, and add one that empties a Loaded or used cell. The run and state table of `refs/files.md` is no longer part of the folder check; keep a test that a file named only there is not a skill file.
- Add `check_steps_refs`: every ref the Steps table names exists and is a row of the Files table with the same step names; for a ref with no step row (`refs/errors.md`, `refs/files.md`) the Files cell holds its load rule; when a ref's first line names steps they equal the Steps table (a range such as `# S6 to S8:` counts as every step in it). Failing cases: point a step at `refs/missing.md`; change the step in one Files row; change the step in one ref's first line; empty the load rule of `refs/errors.md`.
- Extend `check_error_codes` (line 211): read the Codes column of the `## Error handling` rows only (so the lead sentence's mention of `E-CLK-NOT-A-PERSON-SESSION` does not count), each code exactly once, a Codes cell may say none, that set equals the codes of `refs/errors.md` and `data/error-codes.json` as sets, each `refs/errors.md` row has five cells equal to the data (Told included), and the check that no code appears elsewhere in the skill stays. Failing cases that delete a section expect `ValueError`. Add failing cases: drop a code from the matrix, list one code in two rows, change one told sentence in the ref, add a code to the data only.
- Add `check_lead_sentence`: `## Error handling` holds the rule for a stop (found by its opening words, which the test pins), the rule in `## Rules` that begins "Read a ref only when its step starts" also names `refs/errors.md` at any stop (found by that text, not by a line number), and the `refs/errors.md` row of the Files table says "any stop". Failing cases: delete the lead sentence; delete "any stop" from the rule or from the row.
- Add `check_not_built`: `refs/approve.md` and `refs/apply.md` keep their "not built in this version" wording and do not tell the session to run a write. Failing case: remove that wording from one of them.
- Turn count asserts into set checks against the named lists: `CODE_COUNT = 32` (lines 50, 214 to 216, 691, 700), `assert len(TEMPLATES) == 14` (line 72), the class A "exactly two" (lines 268 to 271 and 771 to 774), the class P "exactly one" (line 293), and the "not the fourteen" failing case (lines 641 to 652, which is the same "a fifteenth template" case named above: reword it to "a name not on the list fails"). Keep every protection that exists: stub-first, no literals, no Orca commands, no wide dash or write verb, no source-tree path, owner files never read by the session, standard-library imports, token name only in the client, planning names only where allowed, no ignore rule hiding a file, and the seven imports from `tests/skills/test_iteration_plan_protocol.py`.

Acceptance criteria:
- No constant, function, test or comment of the file limits or measures the length of a skill text file; `git grep -n -E "MAX_SKILL_LINES|MAX_REF_LINES|MAX_SCAFFOLD_REF_LINES|check_sizes|_lines\(" tests/skills/test_iteration_clickup_protocol.py` prints nothing.
- Each new or retargeted `check_*` has a positive test on `SKILL_DIR` and at least one failing test that breaks one thing in a temporary copy and expects the check to fail; `uv run pytest tests/skills/test_iteration_clickup_protocol.py -q` passes under the env guard.
- `tests/skills/test_iteration_plan_protocol.py` is not modified (`git diff --stat` shows no change to it) and `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` still passes.

AC ids:
T5.AC1: No constant, function, test or comment of the file limits or measures the length of a skill text file; `git grep -n -E "MAX_SKILL_LINES|MAX_REF_LINES|MAX_SCAFFOLD_REF_LINES|check_sizes|_lines\(" tests/skills/test_iteration_clickup_protocol.py` prints nothing.
T5.AC2: Each new or retargeted `check_*` has a positive test on `SKILL_DIR` and at least one failing test that breaks one thing in a temporary copy and expects the check to fail; `uv run pytest tests/skills/test_iteration_clickup_protocol.py -q` passes under the env guard.
T5.AC3: `tests/skills/test_iteration_plan_protocol.py` is not modified (`git diff --stat` shows no change to it) and `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` still passes.
Global constraints: 
## Constraints

- Inputs are snapshots in this package: ./artifacts/inputs/audit-result.md (section 4 is the change list), ./artifacts/inputs/revised-design.md (the governing wording; sections 3, 4 and 5), ./artifacts/inputs/merged-requirements.md (sections 4.2 to 4.4 hold the eleven matrix rows and the check list) and ./artifacts/inputs/evidence.md. Where revised-design.md and merged-requirements.md differ, revised-design.md wins (its section 2 lists the differences). Verify each line number against the live files before acting; line numbers were read on 15 December 2026 at the head of this branch.
- No replacement number: a count may appear only as a measured fact, never as a limit or a rule. Closed lists (the 32 codes, the 14 templates) are compared by name. The runtime guards of the scripts (the team file 64 KB bound, the page limit `max_pages` with `E-CLK-PAGE-CAP`) stay.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Do not edit the finished C-1 package under `.dev/tasks/done/`, `tests/skills/test_iteration_plan_protocol.py`, any script under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`, any template, or the four data files other than the five `told` sentences of `data/error-codes.json`. The ClickUp tests import nine names from the planning test module (`DENY_BRANCHES`, `DENY_NAMES`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows` in the protocol test; `DENY_BRANCHES`, `DENY_NAMES` in the command test); `_section(text, start, end)` raises `ValueError` when a heading is missing because it uses `text.index`.
- The skill text may not hold the words `gh api` or `gh pr` (the write-verb scan of `tests/skills/test_worker_contract.py`), nor a turn-end marker phrase such as "approve the plan" (`tests/skills/test_turn_end_marker.py` lines 30 to 41, which scans `.md` files only) without a `DECISION NEEDED:` line near it. No em dash or en dash anywhere; plain English.
- Never make a live ClickUp call or a GitHub write. Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the ruff version pinned by the project. Never print the token.
- Review cap: three review attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into the result file `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1b.md`; the executor's later attempts (A4 and A5 of its retry ladder) are not used.
- The per-kind and per-count asserts of `tests/skills/iteration_clickup/test_data_files.py` (`KIND_COUNTS` and the `len(codes)` check) are not edited: the request names only the two static tests. The result file records this as a known gap.
- The skill text and the command are also scanned for git and GitHub write verbs by `tests/skills/test_worker_contract.py` (`git add`, `commit`, `push`, `merge`, `stash`, `update-ref`, `worktree add` and `remove`, as well as `gh api` and `gh pr`); the new text avoids all of them.
- The second copy of the design in the planning-skill worktree is another worktree's file and is not touched.
- C-1's plan criterion that a ref may not be over-long is superseded by this increment: no test limits the length of a skill text file.
Start sha: 7a48e9acbacc63d1c5eb0c6085a30ef2831a78ce
Diff against the start snapshot: 
diff --git a/tests/skills/test_iteration_clickup_protocol.py b/tests/skills/test_iteration_clickup_protocol.py
index 1e12c945c..86d7c8e39 100644
--- a/tests/skills/test_iteration_clickup_protocol.py
+++ b/tests/skills/test_iteration_clickup_protocol.py
@@ -41,15 +41,26 @@ SKILL_DIR = (
 )
 TD = REPO_ROOT / "tests" / "skills" / "iteration_clickup"
 
-MAX_SKILL_LINES = 127
-MAX_REF_LINES = 60
-MAX_SCAFFOLD_REF_LINES = 25
-SCAFFOLD_REFS = {"apply", "approve"}
 SKILL_NAME = "sc:iteration-clickup-protocol"
 ALLOWED_TOOLS = "Read, Bash(uv run --no-project python *), Task, Agent"
-CODE_COUNT = 32
+# The headings of SKILL.md, once each and in this order. No test limits the length of a skill text file.
+HEADINGS = [
+    "Files of this skill",
+    "Rules",
+    "Steps",
+    "The three waits",
+    "Result block",
+    "Error handling",
+    "Will Do",
+    "Will Not Do",
+]
+# The two refs whose steps are not built in this version; each keeps saying so and tells the session to run nothing.
+NOT_BUILT_REFS = ["approve", "apply"]
+NOT_BUILT_WORDS = "not built in this version"
+# The opening words of the rule for a stop, the first paragraph of `## Error handling`.
+LEAD_OPENING = "When a block's `stop` is a code of kind `stop`"
 
-# The fourteen templates of design section 4: two class A, one class P, eleven class B.
+# The named templates of design section 4: class A, class P and class B.
 TEMPLATES_A = ["templates/record.md", "templates/texts.md"]
 TEMPLATES_P = ["templates/prompts/prompt-clickup-text.md"]
 TEMPLATES_B = [
@@ -69,7 +80,6 @@ TEMPLATES_B = [
     )
 ]
 TEMPLATES = sorted(TEMPLATES_A + TEMPLATES_P + TEMPLATES_B)
-assert len(TEMPLATES) == 14
 
 # The marker sets of the two item templates, from design section 15 (the table of markers).
 ITEM_MARKERS = {
@@ -152,17 +162,12 @@ def _script_text(skill: Path) -> str:
     return "\n".join(_text(p) for p in _scripts(skill))
 
 
-# -- the checkers: size, name and tools --------------------------------------------
+# -- the checkers: headings, name and tools -----------------------------------------
 
 
-def check_sizes(skill: Path) -> None:
-    lines = len(_skill_md(skill).splitlines())
-    assert lines <= MAX_SKILL_LINES, f"SKILL.md has {lines} lines"
-    for path in sorted((skill / "refs").glob("*.md")):
-        cap = MAX_SCAFFOLD_REF_LINES if path.stem in SCAFFOLD_REFS else MAX_REF_LINES
-        assert len(_text(path).splitlines()) <= cap, (
-            f"{path.name}: more than {cap} lines"
-        )
+def check_headings(skill: Path) -> None:
+    found = re.findall(r"^## (.+)$", _skill_md(skill), re.M)
+    assert found == HEADINGS, f"the headings of SKILL.md are {found}, not {HEADINGS}"
 
 
 def check_name_and_tools(skill: Path) -> None:
@@ -173,16 +178,36 @@ def check_name_and_tools(skill: Path) -> None:
     )
 
 
-# -- the checkers: the file table equals the folder --------------------------------
+# -- the checkers: the Files table equals the folder, and the Steps table equals the Files table ---
+
+
+def _files_table(skill: Path) -> list[list[str]]:
+    """The rows of the `## Files of this skill` table of SKILL.md: [paths cell, Loaded or used cell]."""
+    section = _section(_skill_md(skill), "## Files of this skill")
+    rows = [cells for cells in _table_rows(section) if cells[0] != "Path"]
+    for cells in rows:
+        assert len(cells) == 2, f"a Files row without two cells: {cells}"
+    return rows
+
+
+def _files_load_rules(skill: Path) -> dict[str, str]:
+    """Each path of the Files table with the Loaded or used cell of its row."""
+    return {
+        path: cells[1]
+        for cells in _files_table(skill)
+        for path in re.findall(r"`([^`]+)`", cells[0])
+    }
 
 
 def check_file_table(skill: Path) -> None:
-    table = _text(skill / "refs" / "files.md")
-    marker = "## Run and state files"
-    assert marker in table, "no run and state table heading"
-    # Rows hold several backticked paths, and the second table holds run files that are not in the folder.
-    named = set(re.findall(r"`([^`]+)`", table.split(marker, 1)[0]))
-    on_disk = {_rel(skill, p) for p in _files(skill)}
+    named: set[str] = set()
+    for cells in _files_table(skill):
+        paths = re.findall(r"`([^`]+)`", cells[0])
+        assert paths, f"a Files row names no path: {cells}"
+        assert cells[1], f"{paths[0]}: no Loaded or used cell"
+        named |= set(paths)
+    # Rows hold several backticked paths. The run and state files are in refs/files.md and are not part of this check.
+    on_disk = {_rel(skill, p) for p in _files(skill)} - {"SKILL.md"}
     assert sorted(n for n in named if n not in on_disk) == [], (
         "a file of the table is missing on disk"
     )
@@ -190,33 +215,113 @@ def check_file_table(skill: Path) -> None:
 
 
 def check_template_rows(skill: Path) -> None:
-    table = _text(skill / "refs" / "files.md").split("## Run and state files", 1)[0]
-    rows = sorted(
-        n for n in re.findall(r"`([^`]+)`", table) if n.startswith("templates/")
-    )
-    assert rows == TEMPLATES, f"the table rows are not the fourteen: {rows}"
+    rows = sorted(n for n in _files_load_rules(skill) if n.startswith("templates/"))
+    assert rows == TEMPLATES, f"the table rows are not the named templates: {rows}"
     on_disk = sorted(
         _rel(skill, p)
         for p in _files(skill)
         if p.parts[len(skill.parts)] == "templates"
     )
     assert on_disk == TEMPLATES, (
-        f"the templates on disk are not the fourteen: {on_disk}"
+        f"the templates on disk are not the named templates: {on_disk}"
+    )
+
+
+def _steps_of(text: str) -> set[int]:
+    """The step numbers a text names: S4 is {4}, `S6 to S8` is {6, 7, 8}."""
+    steps: set[int] = set()
+    for found in re.finditer(r"\bS(\d)(?: to S(\d))?", text):
+        low = int(found.group(1))
+        steps |= set(range(low, int(found.group(2) or low) + 1))
+    return steps
+
+
+def check_steps_refs(skill: Path) -> None:
+    """Every ref the Steps table names is a Files row with the same steps; every other ref has its load rule."""
+    loads = _files_load_rules(skill)
+    by_ref: dict[str, set[int]] = {}
+    for cells in _table_rows(_section(_skill_md(skill), "## Steps")):
+        if re.fullmatch(r"S\d", cells[0]):
+            for ref in re.findall(r"`(refs/[^`]+)`", cells[2]):
+                by_ref.setdefault(ref, set()).add(int(cells[0][1:]))
+    for ref, steps in sorted(by_ref.items()):
+        assert (skill / ref).is_file(), f"{ref}: named in the Steps table, not on disk"
+        assert ref in loads, f"{ref}: in the Steps table, not in the Files table"
+        assert _steps_of(loads[ref]) == steps, (
+            f"{ref}: the steps of the Steps table {sorted(steps)} differ from its Files row {loads[ref]!r}"
+        )
+    for path in sorted((skill / "refs").glob("*.md")):
+        ref = f"refs/{path.name}"
+        assert ref in loads, f"{ref}: not in the Files table"
+        named = _steps_of(_text(path).splitlines()[0])
+        if ref in by_ref:
+            assert not named or named == by_ref[ref], (
+                f"{ref}: its first line names steps {sorted(named)}, not {sorted(by_ref[ref])}"
+            )
+        else:
+            assert loads[ref].strip(), f"{ref}: no load rule in the Files table"
+
+
+def check_lead_sentence(skill: Path) -> None:
+    """The rule for a stop opens `## Error handling`; the Rules and the Files table name refs/errors.md at any stop."""
+    text = _skill_md(skill)
+    assert LEAD_OPENING in _section(text, "## Error handling"), "no rule for a stop"
+    bullet = next(
+        (
+            line
+            for line in _section(text, "## Rules").splitlines()
+            if line.startswith("- Read a ref only when its step starts")
+        ),
+        "",
     )
+    assert "`refs/errors.md` at any stop" in bullet, (
+        "the Rules do not name refs/errors.md at any stop"
+    )
+    assert "any stop" in _files_load_rules(skill).get("refs/errors.md", ""), (
+        "the Files row of refs/errors.md does not say any stop"
+    )
+
+
+def check_not_built(skill: Path) -> None:
+    """The two scaffold refs keep saying their steps are not built, and tell the session to run no verb."""
+    for name in NOT_BUILT_REFS:
+        body = _text(skill / "refs" / f"{name}.md")
+        assert NOT_BUILT_WORDS in body.splitlines()[0], (
+            f"{name}.md: the first line lost the wording {NOT_BUILT_WORDS!r}"
+        )
+        assert "uv run" not in body and "iterclick.py" not in body, (
+            f"{name}.md: tells the session to run a verb"
+        )
+
+
+# -- the checkers: the codes ----------------------------------------------------
 
 
-# -- the checkers: the 32 codes ----------------------------------------------------
+def _matrix_rows(skill: Path) -> list[list[str]]:
+    """The rows of the table of `## Error handling` in SKILL.md: [scenario, codes, what the session does].
+
+    A missing section raises ValueError (the shared _section uses text.index), not AssertionError."""
+    section = _section(_skill_md(skill), "## Error handling")
+    rows = [cells for cells in _table_rows(section) if cells[0] != "Scenario"]
+    assert rows, "the Error handling section has no table"
+    for cells in rows:
+        assert len(cells) == 3, f"an Error handling row without three cells: {cells}"
+    return rows
 
 
 def check_error_codes(skill: Path) -> None:
     data = json.loads(_text(skill / "data" / "error-codes.json"))["codes"]
     codes = [c["code"] for c in data]
-    assert len(codes) == len(set(codes)) == CODE_COUNT, (
-        f"{len(codes)} codes, not {CODE_COUNT}"
+    assert len(codes) == len(set(codes)), "a code is listed twice in the data"
+    # Only the Codes column of the matrix counts: the rule for a stop above it also names a code.
+    in_matrix = [
+        code for cells in _matrix_rows(skill) for code in CODE_RE.findall(cells[1])
+    ]
+    assert len(in_matrix) == len(set(in_matrix)), (
+        f"a code is in two rows of the matrix: {sorted(c for c in set(in_matrix) if in_matrix.count(c) > 1)}"
     )
-    in_router = set(CODE_RE.findall(_section(_skill_md(skill), "## Error codes")))
-    assert in_router == set(codes), (
-        f"SKILL.md and error-codes.json differ: {sorted(in_router ^ set(codes))}"
+    assert set(in_matrix) == set(codes), (
+        f"SKILL.md and error-codes.json differ: {sorted(set(in_matrix) ^ set(codes))}"
     )
     rows = [
         cells
@@ -234,6 +339,7 @@ def check_error_codes(skill: Path) -> None:
             "none" if item["exit"] is None else str(item["exit"]),
             item["kind"],
             ", ".join(item["steps"]),
+            item["told"],
         ]
         got = [by_code[item["code"]][0].strip("`"), *by_code[item["code"]][1:]]
         assert got == want, f"{item['code']}: a cell differs ({got} against {want})"
@@ -265,10 +371,9 @@ def check_codes_named_in_tests(skill: Path, td: Path = TD) -> None:
 
 def check_class_a(skill: Path) -> None:
     """record.md passes the coordinator's stub-first helper; texts.md is its three-header exception."""
-    assert sorted(p.name for p in (skill / "templates").glob("*.md")) == [
-        "record.md",
-        "texts.md",
-    ], "class A is two files"
+    assert sorted(p.name for p in (skill / "templates").glob("*.md")) == sorted(
+        Path(t).name for t in TEMPLATES_A
+    ), "class A is not the named list"
     with tempfile.TemporaryDirectory() as tmp:
         (Path(tmp) / "templates").mkdir()
         shutil.copy2(
@@ -290,7 +395,9 @@ def check_class_a(skill: Path) -> None:
 def check_class_p(skill: Path) -> None:
     """The class P prompt holds only @@NAME@@ markers, a script fills each, and no @@ is left after filling."""
     folder = skill / "templates" / "prompts"
-    assert [p.name for p in sorted(folder.iterdir())] == ["prompt-clickup-text.md"]
+    assert sorted(p.name for p in folder.iterdir()) == sorted(
+        Path(t).name for t in TEMPLATES_P
+    ), "class P is not the named list"
     body = _text(folder / "prompt-clickup-text.md")
     names = set(AT_RE.findall(body))
     assert names, "the prompt holds no marker"
@@ -471,8 +578,8 @@ def check_not_ignored(root: Path, skill: Path) -> None:
 # -- positive tests ---------------------------------------------------------------
 
 
-def test_router_at_most_127_lines_and_each_ref_within_its_cap() -> None:
-    check_sizes(SKILL_DIR)
+def test_skill_md_has_its_headings_once_each_and_in_order() -> None:
+    check_headings(SKILL_DIR)
 
 
 def test_router_name_and_allowed_tools_are_exact() -> None:
@@ -483,14 +590,26 @@ def test_every_file_is_in_the_table_and_every_listed_file_exists() -> None:
     check_file_table(SKILL_DIR)
 
 
-def test_the_table_rows_and_the_disk_hold_the_fourteen_templates() -> None:
+def test_the_table_rows_and_the_disk_hold_the_named_templates() -> None:
     check_template_rows(SKILL_DIR)
 
 
-def test_the_32_codes_agree_in_router_table_and_data() -> None:
+def test_the_steps_table_and_the_files_table_name_the_same_steps() -> None:
+    check_steps_refs(SKILL_DIR)
+
+
+def test_the_codes_agree_in_the_matrix_the_ref_and_the_data() -> None:
     check_error_codes(SKILL_DIR)
 
 
+def test_the_rule_for_a_stop_and_the_any_stop_load_rule_are_there() -> None:
+    check_lead_sentence(SKILL_DIR)
+
+
+def test_the_two_scaffold_refs_keep_their_not_built_wording() -> None:
+    check_not_built(SKILL_DIR)
+
+
 def test_every_code_is_named_in_a_test_file_of_the_skill_tests() -> None:
     check_codes_named_in_tests(SKILL_DIR)
 
@@ -572,33 +691,40 @@ def _append(path: Path, line: str) -> None:
     path.write_text(_text(path).rstrip("\n") + "\n" + line + "\n", encoding="utf-8")
 
 
-def _lines(count: int) -> str:
-    return "\n".join("x" for _ in range(count))
+# headings, name and tools
 
 
-# size, name and tools
+def test_a_long_skill_md_and_long_refs_are_not_a_failure(copy: Path) -> None:
+    """No check limits the length of a skill text file."""
+    _append(
+        copy / "SKILL.md", "\n".join("A sentence that adds length." for _ in range(400))
+    )
+    _append(copy / "refs" / "read.md", "\n".join("More length." for _ in range(400)))
+    check_headings(copy)
+    check_file_table(copy)
+    check_steps_refs(copy)
+    check_error_codes(copy)
+    check_lead_sentence(copy)
 
 
-def test_a_ref_over_60_lines_fails(copy: Path) -> None:
-    _append(copy / "refs" / "read.md", _lines(MAX_REF_LINES))
-    with pytest.raises(AssertionError, match="more than 60"):
-        check_sizes(copy)
+def test_a_missing_heading_fails(copy: Path) -> None:
+    _edit(copy / "SKILL.md", "## The three waits", "The three waits")
+    with pytest.raises(AssertionError, match="the headings of SKILL.md"):
+        check_headings(copy)
 
 
-def test_a_scaffold_ref_over_25_lines_fails_and_a_built_ref_of_that_size_does_not(
-    copy: Path,
-) -> None:
-    _append(copy / "refs" / "read.md", _lines(10))  # over 25 lines, within 60
-    check_sizes(copy)
-    _append(copy / "refs" / "apply.md", _lines(MAX_SCAFFOLD_REF_LINES))
-    with pytest.raises(AssertionError, match="more than 25"):
-        check_sizes(copy)
+def test_a_second_error_handling_heading_fails(copy: Path) -> None:
+    _append(copy / "SKILL.md", "## Error handling")
+    with pytest.raises(AssertionError, match="the headings of SKILL.md"):
+        check_headings(copy)
 
 
-def test_a_router_over_127_lines_fails(copy: Path) -> None:
-    _append(copy / "SKILL.md", _lines(MAX_SKILL_LINES))
-    with pytest.raises(AssertionError, match="SKILL.md has"):
-        check_sizes(copy)
+def test_two_swapped_headings_fail(copy: Path) -> None:
+    _edit(copy / "SKILL.md", "## Rules", "## Temporary")
+    _edit(copy / "SKILL.md", "## Steps", "## Rules")
+    _edit(copy / "SKILL.md", "## Temporary", "## Steps")
+    with pytest.raises(AssertionError, match="the headings of SKILL.md"):
+        check_headings(copy)
 
 
 def test_another_skill_name_fails(copy: Path) -> None:
@@ -638,22 +764,28 @@ def test_a_file_named_only_in_the_run_file_table_is_not_a_skill_file(
     check_file_table(copy)
 
 
-def test_a_fifteenth_template_listed_and_present_fails_the_template_rows(
+def test_an_empty_loaded_or_used_cell_fails_the_file_table(copy: Path) -> None:
+    _edit(copy / "SKILL.md", "| `refs/intake.md` | S0 |", "| `refs/intake.md` |  |")
+    with pytest.raises(AssertionError, match="no Loaded or used cell"):
+        check_file_table(copy)
+
+
+def test_a_template_not_on_the_named_list_fails_the_template_rows(
     copy: Path,
 ) -> None:
     (copy / "templates" / "build" / "extra.md").write_text("{{X}}\n", encoding="utf-8")
     _edit(
-        copy / "refs" / "files.md",
+        copy / "SKILL.md",
         "| `templates/build/probe-results.md` |",
         "| `templates/build/probe-results.md`, `templates/build/extra.md` |",
     )
     check_file_table(copy)
-    with pytest.raises(AssertionError, match="not the fourteen"):
+    with pytest.raises(AssertionError, match="not the named templates"):
         check_template_rows(copy)
 
 
 def test_a_template_row_dropped_from_the_table_fails(copy: Path) -> None:
-    _edit(copy / "refs" / "files.md", "`templates/build/status.md`", "status")
+    _edit(copy / "SKILL.md", "`templates/build/status.md`", "status")
     with pytest.raises(AssertionError):
         check_template_rows(copy)
     with pytest.raises(AssertionError, match="not in the table"):
@@ -666,15 +798,134 @@ def test_a_template_file_that_is_gone_fails_the_template_rows(copy: Path) -> Non
         check_template_rows(copy)
 
 
-# the 32 codes
+# the Steps table against the Files table
+
+
+def test_a_step_that_names_a_missing_ref_fails(copy: Path) -> None:
+    _edit(
+        copy / "SKILL.md",
+        "| `read` | `refs/read.md` |",
+        "| `read` | `refs/missing.md` |",
+    )
+    with pytest.raises(AssertionError, match="not on disk"):
+        check_steps_refs(copy)
+
+
+def test_a_step_changed_in_one_files_row_fails(copy: Path) -> None:
+    _edit(copy / "SKILL.md", "| `refs/read.md` | S1 |", "| `refs/read.md` | S2 |")
+    with pytest.raises(AssertionError, match="differ from its Files row"):
+        check_steps_refs(copy)
 
 
-def test_a_code_dropped_from_the_router_fails(copy: Path) -> None:
+def test_a_step_changed_in_the_first_line_of_a_ref_fails(copy: Path) -> None:
+    _edit(copy / "refs" / "read.md", "# S1: read", "# S2: read")
+    with pytest.raises(AssertionError, match="its first line names steps"):
+        check_steps_refs(copy)
+
+
+def test_a_ref_without_a_step_row_and_without_a_load_rule_fails(copy: Path) -> None:
+    _edit(
+        copy / "SKILL.md", "| `refs/errors.md` | any stop |", "| `refs/errors.md` |  |"
+    )
+    with pytest.raises(AssertionError, match="no load rule"):
+        check_steps_refs(copy)
+
+
+def test_a_ref_missing_from_the_files_table_fails(copy: Path) -> None:
+    (copy / "refs" / "extra.md").write_text("# Extra\n", encoding="utf-8")
+    with pytest.raises(AssertionError, match="not in the Files table"):
+        check_steps_refs(copy)
+
+
+# the rule for a stop and the scaffold wording
+
+
+def test_a_missing_rule_for_a_stop_fails(copy: Path) -> None:
+    _edit(copy / "SKILL.md", LEAD_OPENING, "When something stops")
+    with pytest.raises(AssertionError, match="no rule for a stop"):
+        check_lead_sentence(copy)
+
+
+def test_the_any_stop_words_dropped_from_the_rules_fail(copy: Path) -> None:
+    _edit(copy / "SKILL.md", ", and `refs/errors.md` at any stop", "")
+    with pytest.raises(AssertionError, match="the Rules do not name"):
+        check_lead_sentence(copy)
+
+
+def test_the_any_stop_words_moved_to_another_rule_fail(copy: Path) -> None:
+    _edit(copy / "SKILL.md", ", and `refs/errors.md` at any stop", "")
+    _edit(
+        copy / "SKILL.md",
+        "- Never print, store or pass",
+        "- Read `refs/errors.md` at any stop. Never print, store or pass",
+    )
+    with pytest.raises(AssertionError, match="the Rules do not name"):
+        check_lead_sentence(copy)
+
+
+def test_the_any_stop_words_dropped_from_the_files_row_fail(copy: Path) -> None:
+    _edit(
+        copy / "SKILL.md",
+        "| `refs/errors.md` | any stop |",
+        "| `refs/errors.md` | when needed |",
+    )
+    with pytest.raises(AssertionError, match="does not say any stop"):
+        check_lead_sentence(copy)
+
+
+@pytest.mark.parametrize("name", NOT_BUILT_REFS)
+def test_a_scaffold_ref_that_loses_its_not_built_wording_fails(
+    copy: Path, name: str
+) -> None:
+    path = copy / "refs" / f"{name}.md"
+    first, _, rest = _text(path).partition("\n")
+    path.write_text(
+        first.replace(f" ({NOT_BUILT_WORDS})", "") + "\n" + rest, encoding="utf-8"
+    )
+    with pytest.raises(AssertionError, match="first line lost the wording"):
+        check_not_built(copy)
+
+
+def test_a_scaffold_ref_that_tells_the_session_to_run_a_verb_fails(copy: Path) -> None:
+    _append(copy / "refs" / "apply.md", "Run `uv run python iterclick.py apply` now.")
+    with pytest.raises(AssertionError, match="tells the session to run a verb"):
+        check_not_built(copy)
+
+
+# the codes
+
+
+def test_a_code_dropped_from_the_matrix_fails(copy: Path) -> None:
     _edit(copy / "SKILL.md", "E-CLK-DRIFT", "")
     with pytest.raises(AssertionError, match="SKILL.md and error-codes.json differ"):
         check_error_codes(copy)
 
 
+def test_a_code_listed_in_two_rows_of_the_matrix_fails(copy: Path) -> None:
+    _edit(
+        copy / "SKILL.md", "`E-CLK-PLAN-SHAPE`,", "`E-CLK-PLAN-SHAPE`, `E-CLK-DRIFT`,"
+    )
+    with pytest.raises(AssertionError, match="in two rows"):
+        check_error_codes(copy)
+
+
+def test_a_code_named_only_in_the_rule_for_a_stop_does_not_count(copy: Path) -> None:
+    # The rule for a stop above the table names E-CLK-NOT-A-PERSON-SESSION; only the Codes column is read.
+    _edit(
+        copy / "SKILL.md",
+        "| The session is a worker run | `E-CLK-NOT-A-PERSON-SESSION` |",
+        "| The session is a worker run | none |",
+    )
+    with pytest.raises(AssertionError, match="SKILL.md and error-codes.json differ"):
+        check_error_codes(copy)
+
+
+def test_a_missing_error_handling_section_raises_value_error(copy: Path) -> None:
+    _edit(copy / "SKILL.md", "## Error handling", "## Error notes")
+    with pytest.raises(ValueError):
+        check_error_codes(copy)
+
+
 def test_a_code_dropped_from_the_error_table_fails(copy: Path) -> None:
     path = copy / "refs" / "errors.md"
     kept = [ln for ln in _text(path).splitlines() if "`E-CLK-DRIFT`" not in ln]
@@ -688,7 +939,7 @@ def test_a_code_dropped_from_the_data_fails(copy: Path) -> None:
     data = json.loads(_text(path))
     data["codes"] = data["codes"][:-1]
     path.write_text(json.dumps(data), encoding="utf-8")
-    with pytest.raises(AssertionError, match="not 32"):
+    with pytest.raises(AssertionError, match="differ"):
         check_error_codes(copy)
 
 
@@ -697,13 +948,14 @@ def test_a_code_added_to_the_data_only_fails(copy: Path) -> None:
     data = json.loads(_text(path))
     data["codes"].append({**data["codes"][-1], "code": "E-CLK-MADE-UP"})
     path.write_text(json.dumps(data), encoding="utf-8")
-    with pytest.raises(AssertionError, match="not 32"):
+    with pytest.raises(AssertionError, match="differ"):
         check_error_codes(copy)
 
 
 @pytest.mark.parametrize(
     ("old", "new"),
     [
+        ("Another run holds the lock;", "Another run holds a lock;"),
         ("`E-CLK-AUTH` | 4 |", "`E-CLK-AUTH` | 3 |"),
         ("`E-CLK-AUTH` | 4 | stop |", "`E-CLK-AUTH` | 4 | wait |"),
         ("| `E-CLK-AMBIGUOUS` | 5 | wait | S2, S6 |", "| `E-CLK-AMBIGUOUS` | 5 | wait | S2 |"),
@@ -770,7 +1022,7 @@ def test_a_dash_in_the_texts_stub_fails(copy: Path) -> None:
 
 def test_a_third_class_a_template_fails(copy: Path) -> None:
     shutil.copy2(copy / "templates" / "record.md", copy / "templates" / "extra.md")
-    with pytest.raises(AssertionError, match="two files"):
+    with pytest.raises(AssertionError, match="not the named list"):
         check_class_a(copy)
 
 

Q2b note: tests only; no dependents.


Codegraph context:
index_state: fresh
checked_at: 2026-12-15T02:59:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): see the note after the diff, if any.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/test_iteration_clickup_protocol.py b/tests/skills/test_iteration_clickup_protocol.py
index 6990ac64d..86d7c8e39 100644
--- a/tests/skills/test_iteration_clickup_protocol.py
+++ b/tests/skills/test_iteration_clickup_protocol.py
@@ -266,7 +266,15 @@ def check_lead_sentence(skill: Path) -> None:
     """The rule for a stop opens `## Error handling`; the Rules and the Files table name refs/errors.md at any stop."""
     text = _skill_md(skill)
     assert LEAD_OPENING in _section(text, "## Error handling"), "no rule for a stop"
-    assert "`refs/errors.md` at any stop" in _section(text, "## Rules"), (
+    bullet = next(
+        (
+            line
+            for line in _section(text, "## Rules").splitlines()
+            if line.startswith("- Read a ref only when its step starts")
+        ),
+        "",
+    )
+    assert "`refs/errors.md` at any stop" in bullet, (
         "the Rules do not name refs/errors.md at any stop"
     )
     assert "any stop" in _files_load_rules(skill).get("refs/errors.md", ""), (
@@ -286,7 +294,7 @@ def check_not_built(skill: Path) -> None:
         )
 
 
-# -- the checkers: the 32 codes ----------------------------------------------------
+# -- the checkers: the codes ----------------------------------------------------
 
 
 def _matrix_rows(skill: Path) -> list[list[str]]:
@@ -844,6 +852,17 @@ def test_the_any_stop_words_dropped_from_the_rules_fail(copy: Path) -> None:
         check_lead_sentence(copy)
 
 
+def test_the_any_stop_words_moved_to_another_rule_fail(copy: Path) -> None:
+    _edit(copy / "SKILL.md", ", and `refs/errors.md` at any stop", "")
+    _edit(
+        copy / "SKILL.md",
+        "- Never print, store or pass",
+        "- Read `refs/errors.md` at any stop. Never print, store or pass",
+    )
+    with pytest.raises(AssertionError, match="the Rules do not name"):
+        check_lead_sentence(copy)
+
+
 def test_the_any_stop_words_dropped_from_the_files_row_fail(copy: Path) -> None:
     _edit(
         copy / "SKILL.md",

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/skills/test_iteration_clickup_protocol.py:269 anchor="the rule in `## Rules` that begins \"Read a ref only when its step starts\" also names `refs/errors.md` at any stop (found by that text, not by a line number)" chk=n,n,n,y family=lead-sentence-locator fix=find the Rules bullet that starts with "Read a ref only when its step starts" and assert the phrase is in that bullet first=start origin=new: The check looks for the phrase anywhere in the Rules section, so it passes if another rule holds the phrase and the "Read a ref only when its step starts" rule loses it. Parent Read-back: the quoted text is byte-present in the task text of Task 5; the check at tests/skills/test_iteration_clickup_protocol.py:269 searches the whole section.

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
