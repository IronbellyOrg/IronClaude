e559f8fe4ef0b9a7a6ac8cdd7df65d0442d3dbba
Review one task for spec compliance.

Task brief: Task 1: File one row per group in `expand_rows` (plan .dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/TASK-WF-workflowSource2-20261220-181924.md lines 29-37)

In `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`, function `expand_rows` (line 407): a group row `Gnn` takes the entries of its Tier A and B (`step_entries ab`) followed by its Tier C (`step_entries c`); its `R_RUNNER` is `live` when the Tier C list is not empty and `agent` otherwise (`human` as today when `R_HUMAN` is 1); `R_TIERS` and `R_TESTS` name Tier C as run in live sessions on the Coder test workspace when the group has Tier C entries. Delete the `GnnC` branch (lines 435-442) and update the comment above the function (lines 405-406). Update the header comments of `scripts/file-tests.sh` (lines 63-67: the expansion; line 87: "Gnn before GnnC") and of `scripts/run-test.sh` (line 9), and delete `G[0-9][0-9]C` from the refusal case at `run-test.sh:101`. In `templates/catalogue.md` delete the clause "a Tier C row (Gnn followed by C) is always Complex" from the comment on line 1. In `tests/skills/test_release_testing_file_tests.py` update every fixture and test that expects a `G01C` row, five rows or issue numbers 101-105 for the default fixture, so they expect one row per group: `DEFAULT_IDS` (line 887); `test_rows_files_every_row_and_prints_the_summary`, `test_rows_create_argument_vector_is_exact`, `test_rows_body_is_the_template_filled`, `test_rows_runs_the_helper_after_all_rows_are_created`, `test_rows_expansion_group_with_and_without_tier_c`, `test_rows_a_heading_inside_a_fenced_block_is_not_a_step`, `test_rows_a_partial_rerun_files_only_the_missing_rows`, `test_rows_a_failed_set_on_one_row_never_stops_the_pass`, `test_rows_read_back_failures_are_unset_lines_of_the_row`, `test_rows_a_group_with_one_agent_step_is_not_human`, `test_rows_a_safety_row_gets_urgent_and_the_others_high`, `test_rows_a_failed_create_stops_the_run_and_names_the_row`, `test_rows_catalogue_text_cannot_forge_a_slot_or_a_marker`, and the six that hard-code the count or the numbers: `test_rows_rerun_finds_every_row_by_its_marker_and_creates_nothing` (line 1278), `test_rows_ignores_a_lookalike_of_another_author_or_another_parent` (line 1312), `test_rows_reads_a_paginated_sub_issue_list` (line 1338), `test_rows_a_created_row_that_is_not_listed_is_an_orphan` (line 1356), `test_rows_unset_counts_every_unset_line_and_exit_code_follows` (line 1468), `test_rows_a_failed_view_is_an_unset_for_type_label_and_body` (line 1521).

Acceptance criteria:
- T1.AC1: For a fixture group whose step file has Tier A and Tier C entries, `file-tests.sh rows` files exactly one issue for that group: its body's Acceptance Criteria hold the Tier C steps after the Tier A and B steps, and its first line is `Runner: live`; a group with no Tier C entry is `Runner: agent`; no `G..C` row and no `(Tier C, live session)` title is filed (shown by `test_rows_expansion_group_with_and_without_tier_c` and `test_rows_body_is_the_template_filled`).
- T1.AC2: `file-tests.sh cmd_rows` (line 500) and `record.sh build_rows` (line 657), the two callers of `expand_rows`, keep working: `uv run pytest tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_run_test.py -q` passes with every test of the file still present, the evidence in `./artifacts/t1-tests.log` (that is /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/t1-tests.log).
- T1.AC3: `grep -n 'GnnC\|}C"' src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh` prints nothing.
- T1.AC4: Start state: none, launch path unchanged: src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:471

Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1479 (you may Read any file there and run read-only commands; the record.sh tests are the next task's, Task 2, and are expected to fail until then).
Global constraints: ## Constraints

- Build small (issue 1479, "Build small" section): reuse the release stages and their scripts, delete first, the smallest script, one small test per behaviour of a script, no test that pins the wording of skill, command or step-file prose, no new rules file, nothing beyond the issue and the design. A prose-pinning test of changed or removed text, or its asserts that pin that text, is deleted, never rewritten to pin the new text; a test of script behaviour is updated.
- The design `.dev/issues/1479/design.md` is the source of every interface (section 4.1 for the script), and the issue's correction comments win over its body: `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` in A5 Parts 2 and 3; the session moves the test workspace itself and the template's active version is never changed.
- Sessions: every session is opened with `orca agent launch --agent claude --surface terminal`; never `claude -p`, never `--surface chat`. The two shell exceptions are G01 Step 8 and G17 Step 14 (`orca terminal create`), each because the step sets the environment Claude starts with, which `orca agent launch` cannot (`.dev/issues/1479/proof/home-env.txt`); both were decided by the coordinator on 20 Dec under Clay's standing direction, and Clay did not answer either himself. A second or later line of an entry is typed with `orca terminal send --enter` only into a session release testing opened for that entry, never into a worker, coordinator or person's terminal. G09 Step 13 opens no session: it runs through `check` under `script`.
- Safety: every session whose step puts a `gh` or `git` stand-in first (G01 Step 13, G06 Step 5, A5 Part 2, A5 Part 3) is set up with `--path-first ../bin`, so no session reaches the real, logged-in `gh` (sessions run with permission prompts off, `proof/typing-2.txt:46`).
- The test workspace is `clay/rt-staging-1478`, Orca environment `rt-staging-1478`. Moving it to a template version restarts it (empties `/tmp`, breaks the port forward, ends open sessions): only while no live session is open. No task before Task 12 runs a live entry.
- Plain English, no em or en dashes in every changed text; the new script and new skill text hold none of the words `integration`, `master` or `main`. Never stage `.claude/` copies (`make sync-dev` output); edit `src/superclaude/` and run `make sync-dev` before running tests that read `.claude/`. `.dev/tasks/` is staged. Never merge, never push to `integration`, `staging` or `master`.
- Not edited: `scripts/record.sh` (its group capture `C?` keeps working with one row per group), `human_rows` and the `human` Runner (design section 6), `docs/designs/sc-release-testing.md`.

Start sha: e559f8fe4ef0b9a7a6ac8cdd7df65d0442d3dbba
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
index 8f65e811c..2b3e20a48 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
@@ -402,8 +402,8 @@ append_row() {
         <<<"$ROWS_JSON") || refuse gh_failed "jq failed while expanding the catalogue"
 }
 
-# expand_rows: ROWS_JSON = the rows to file (D5.3): Gnn, GnnC when the step file at X holds a
-# Tier C entry, and the cross-cutting rows as they are. Reads only git and the catalogue.
+# expand_rows: ROWS_JSON = the rows to file (D5.3): one row per group, all its tiers, and the
+# cross-cutting rows as they are. Reads only git and the catalogue.
 expand_rows() {
     local cat humans id name covers steps paths safety cx ab c e us=$'\037'
     cat=$(catalogue_rows) || {
@@ -430,16 +430,13 @@ expand_rows() {
             R_ID=$id R_CHECK=$(neutral "$name") R_RUNNER=agent R_ENTRIES=$ab
             R_TIERS="Tier A and Tier B steps, run by an agent"
             R_TESTS="the Tier A and Tier B steps of \`$steps\`, in order, one shell per tier; a pytest folder a step names as covered by C1 is not rerun"
-            [ "$R_HUMAN" = 0 ] || R_RUNNER=human
-            append_row
             if [ -n "$c" ]; then
-                R_ID="${id}C" R_CHECK=$(neutral "$name (Tier C, live session)") R_RUNNER=live R_ENTRIES=$c
-                R_TIERS="Tier C steps, run in a live Claude Code session"
-                R_TESTS="the Tier C steps of \`$steps\`, typed into a live session of the installed candidate"
-                R_CX=complex
-                [ "$R_HUMAN" = 0 ] || R_RUNNER=human
-                append_row
+                R_RUNNER=live R_ENTRIES=${ab:+$ab$'\n'}$c
+                R_TIERS="Tier A and Tier B steps by the runner, Tier C steps in live sessions on the Coder test workspace"
+                R_TESTS+="; then the Tier C steps, typed into live sessions on the Coder test workspace"
             fi
+            [ "$R_HUMAN" = 0 ] || R_RUNNER=human
+            append_row
         else
             e=$(step_entries row "$id" <<<"$STEP_TEXT")
             [ -n "$e" ] || refuse no_steps "$steps has no entry '#### row: $id' at $X; nothing was created"
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
index 3a001c69e..e25001384 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
@@ -60,9 +60,9 @@
 #   catalogue is malformed (bad_catalogue) or expands to more than 100 rows (too_many_rows),
 #   when the parent is not an open candidate parent of the login (no_parent), and when the
 #   issue type Test, the label enhancement or the helper is missing.
-#   Expansion: a group row Gnn becomes Gnn (the Tier A and B entries of its step file, run by an
-#   agent) and, when the step file at X has a '#### ' entry under '### Tier C', GnnC (the Tier C
-#   entries, run in a live session, Complexity Complex). Every other row is taken as it is, with
+#   Expansion: a group row Gnn becomes one row with the Tier A and B entries of its step file,
+#   then its Tier C entries; its Runner is live when the step file at X has a '#### ' entry under
+#   '### Tier C', else agent. Every other row is taken as it is, with
 #   the entry '#### row: <id>' of its step file. A row is human by the rule of human_rows in
 #   common.sh: its Runner line is human, its title carries '(human)' and its Complexity is Complex.
 #   Per row: the sub-issues of the parent (gh api repos/<R>/issues/<P>/sub_issues --paginate),
@@ -84,7 +84,7 @@
 #   number,author'); none: the words 'none found' and one WARN line.
 # Output  : rows prints, one stdout line each, in this order:
 #   WARN promotion_pr: ...                    only when no promotion pull request was found
-#   EXISTS <id> #<n> | FILED <id> #<n>        one per row, in catalogue order (Gnn before GnnC)
+#   EXISTS <id> #<n> | FILED <id> #<n>        one per row, in catalogue order
 #   orphan <id> #<n>: ...                     zero or more
 #   SET <id> #<n> ok | UNSET <id> #<n> <item>: <reason>   one SET or one or more UNSET per row
 #   ROWS filed=<a> exists=<b> orphan=<c> unset=<d>        always the last line (unset counts
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh
index c63db6635..28602af45 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh
@@ -6,7 +6,7 @@
 # Run it from the repo root of the session's folder. <id> is a group row (Gnn: its Tier A and B
 # steps) or a cross-cutting row (not R1: the session reads that one from the pr-submit result block;
 # not A5: its blocks are split by interactive sessions and by a Part 3 after its first expected result).
-# GnnC rows (Tier C, a live session) and [PERSON] steps are not run by this script.
+# Tier C entries (live sessions) and [PERSON] steps are not run by this script.
 #
 # What it reads: step_entries (common.sh) says which entries of the step file at <sha> are in scope;
 #   the awk below adds the fenced blocks between each **Do:** label and its **Expected result:** label.
@@ -98,7 +98,7 @@ prepare() {
     need_set commit staging
     [ -n "$ROW_ARG" ] || usage_error "missing --row"
     case "$ROW_ARG" in
-        R1 | A5 | G[0-9][0-9]C) refuse not_a_runner_row "$ROW_ARG is not run by this script: the session runs it as refs/run.md says" ;;
+        R1 | A5) refuse not_a_runner_row "$ROW_ARG is not run by this script: the session runs it as refs/run.md says" ;;
     esac
     origin_repo
     X=$(git rev-parse --verify --quiet "$COMMIT^{commit}" </dev/null) ||
diff --git a/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md b/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
index 250b23f9e..3889ca277 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
@@ -1,4 +1,4 @@
-<!-- Release-testing catalogue: one row per surface group (G01 to G18) and per cross-cutting check. Cells that hold lists are separated by a comma and a space. id: row id. name: what the row checks. covers: shipped names as cmd:, skill:, agent:, hook:, cli: entries, each name in exactly one row. steps: the step file the row runs. paths: git pathspecs from the repo root; after a fix the row reruns only when a changed file matches; empty means never. safety: yes means the row can never be waived. complexity: Simple, Medium or Complex, the Complexity field of the row issue; a Tier C row (Gnn followed by C) is always Complex. -->
+<!-- Release-testing catalogue: one row per surface group (G01 to G18) and per cross-cutting check. Cells that hold lists are separated by a comma and a space. id: row id. name: what the row checks. covers: shipped names as cmd:, skill:, agent:, hook:, cli: entries, each name in exactly one row. steps: the step file the row runs. paths: git pathspecs from the repo root; after a fix the row reruns only when a changed file matches; empty means never. safety: yes means the row can never be waived. complexity: Simple, Medium or Complex, the Complexity field of the row issue. -->
 
 | id | name | covers | steps | paths | safety | complexity |
 |---|---|---|---|---|---|---|
diff --git a/tests/skills/test_release_testing_file_tests.py b/tests/skills/test_release_testing_file_tests.py
index 9ee7628f2..4ff9d8610 100644
--- a/tests/skills/test_release_testing_file_tests.py
+++ b/tests/skills/test_release_testing_file_tests.py
@@ -884,7 +884,7 @@ DEFAULT_STEPS = {
     "G02-b.md": G02_STEPS,
     "XC-cross-cutting.md": XC_STEPS,
 }
-DEFAULT_IDS = ["G01", "G01C", "G02", "C1", "U1"]
+DEFAULT_IDS = ["G01", "G02", "C1", "U1"]
 STEP_DIR = "docs/testing/release"
 
 
@@ -1101,14 +1101,13 @@ def test_rows_files_every_row_and_prints_the_summary(
     assert res.stderr == ""
     assert res.lines == [
         "FILED G01 #101",
-        "FILED G01C #102",
-        "FILED G02 #103",
-        "FILED C1 #104",
-        "FILED U1 #105",
+        "FILED G02 #102",
+        "FILED C1 #103",
+        "FILED U1 #104",
         *[f"SET {rid} #{nums[rid]} ok" for rid in DEFAULT_IDS],
-        "ROWS filed=5 exists=0 orphan=0 unset=0",
+        "ROWS filed=4 exists=0 orphan=0 unset=0",
     ]
-    assert_rows_writes_only_the_creates(repo, 5)
+    assert_rows_writes_only_the_creates(repo, 4)
 
 
 def test_rows_create_argument_vector_is_exact(
@@ -1119,12 +1118,11 @@ def test_rows_create_argument_vector_is_exact(
     made = creates(repo)
     titles = [
         "[TEST G01] Routing and help (candidate #41)",
-        "[TEST G01C] Routing and help (Tier C, live session) (candidate #41)",
         "[TEST G02] Review (candidate #41)",
         "[TEST C1] CI green (candidate #41)",
         "[TEST U1] Fresh install (candidate #41)",
     ]
-    assert len(made) == 5
+    assert len(made) == 4
     for call, title, rid in zip(made, titles, DEFAULT_IDS, strict=True):
         assert call[:-1] == [
             "issue",
@@ -1151,21 +1149,22 @@ def test_rows_body_is_the_template_filled(
     assert run_rows(repo, skill, x).code == 0
     bodies = create_bodies(repo)
     g01 = bodies["G01"]
-    assert g01.startswith("Runner: agent\nSafety: no\n## Feature Summary\n")
+    assert g01.startswith("Runner: live\nSafety: no\n## Feature Summary\n")
     assert "{{" not in g01
-    assert "- [ ] cmd: help. Expected result: prints the usage block" in g01
-    assert "- [ ] Step 2. Expected result: exit=0" in g01
-    assert "cmd: recommend" not in g01  # a Tier C step is not a criterion of G01
+    ac = g01.split("## Acceptance Criteria")[1].split("\n## ")[0]
+    assert ac.index("- [ ] cmd: help. Expected result: prints the usage block") < ac.index(
+        "- [ ] Step 2. Expected result: exit=0"
+    )
+    # the Tier C step follows the Tier A and B steps in the one row of the group
+    assert ac.index("- [ ] Step 2.") < ac.index(
+        "- [ ] cmd: recommend. Expected result: loads its skill"
+    )
     assert "Parent: #41. Promotion pull request: #33; no search is run." in g01
     assert f"Repo: {REPO_SLUG}. Base branch: {repo.roles.staging}." in g01
     assert "Covers: cmd:help. Paths: src/a/**." in g01
     assert "## Priority\nHigh: " in g01
     assert g01.endswith(f"<!-- sc:release-testing row=G01 parent=41 -->\n{CLOSING}\n")
-    g01c = bodies["G01C"]
-    assert g01c.startswith("Runner: live\nSafety: no\n")
-    assert "- [ ] cmd: recommend. Expected result: loads its skill" in g01c
-    assert "cmd: help" not in g01c.split("## Acceptance Criteria")[1].split("##")[0]
-    assert g01c.endswith(f"<!-- sc:release-testing row=G01C parent=41 -->\n{CLOSING}\n")
+    assert bodies["G02"].startswith("Runner: agent\n")  # an empty Tier C heading
     c1 = bodies["C1"]
     assert c1.startswith("Runner: agent\nSafety: yes\n")
     assert "## Priority\nUrgent: " in c1
@@ -1185,7 +1184,7 @@ def test_rows_runs_the_helper_after_all_rows_are_created(
     assert names.index(["issue", "view"]) > last_create
     calls = helper_args(prep)
     assert list(calls) == [str(nums[r]) for r in DEFAULT_IDS]  # catalogue order
-    assert len(prep.uv_calls()) == 5
+    assert len(prep.uv_calls()) == 4
 
     def vec(n: int, who: list[str], prio: str, cx: str) -> list[str]:
         return [
@@ -1209,10 +1208,9 @@ def test_rows_runs_the_helper_after_all_rows_are_created(
 
     want = {
         "G01": vec(101, ["--no-assign"], "high", "medium"),
-        "G01C": vec(102, ["--no-assign"], "high", "complex"),
-        "G02": vec(103, ["--no-assign"], "high", "simple"),
-        "C1": vec(104, ["--no-assign"], "urgent", "simple"),
-        "U1": vec(105, ["--no-assign"], "high", "medium"),
+        "G02": vec(102, ["--no-assign"], "high", "simple"),
+        "C1": vec(103, ["--no-assign"], "urgent", "simple"),
+        "U1": vec(104, ["--no-assign"], "high", "medium"),
     }
     for rid, args in want.items():
         got = calls[str(nums[rid])]
@@ -1226,26 +1224,23 @@ def test_rows_runs_the_helper_after_all_rows_are_created(
 def test_rows_expansion_group_with_and_without_tier_c(
     repo: ScratchRepo, prep: FakePrepare, skill: Path
 ) -> None:
-    # G01 has a Tier C entry (two rows); G02 has an empty Tier C heading (one row)
+    # G01 has a Tier C entry (live); G02 has an empty Tier C heading (agent): one row each
     x, _ = setup_rows(repo, skill)
     res = run_rows(repo, skill, x)
     assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
-    # a group with entries in Tier C only: its Gnn row still exists, with the fixed note
+    bodies = create_bodies(repo)
+    assert bodies["G01"].startswith("Runner: live\n")
+    assert bodies["G02"].startswith("Runner: agent\n")
+    assert not any("(Tier C, live session)" in c[c.index("--title") + 1] for c in creates(repo))
+    # a group with entries in Tier C only: one live row holding its Tier C step
     steps = {**DEFAULT_STEPS, "G02-b.md": "### Tier C\n#### cmd: review\n"}
     repo2 = repo
-    x2, _ = setup_rows(
-        repo2, skill, steps=steps, ids=["G01", "G01C", "G02", "G02C", "C1", "U1"]
-    )
+    x2, _ = setup_rows(repo2, skill, steps=steps)
     res2 = run_rows(repo2, skill, x2)
-    assert [line.split()[1] for line in row_lines(res2, "FILED")] == [
-        "G01",
-        "G01C",
-        "G02",
-        "G02C",
-        "C1",
-        "U1",
-    ]
-    assert "The step file has no step of this tier" in create_bodies(repo2)["G02"]
+    assert [line.split()[1] for line in row_lines(res2, "FILED")] == DEFAULT_IDS
+    g02 = create_bodies(repo2)["G02"]
+    assert g02.startswith("Runner: live\n")
+    assert "- [ ] cmd: review" in g02
 
 
 def test_rows_a_heading_inside_a_fenced_block_is_not_a_step(
@@ -1260,6 +1255,8 @@ def test_rows_a_heading_inside_a_fenced_block_is_not_a_step(
     res = run_rows(repo, skill, x)
     assert res.code == 0, res.stdout
     assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
+    g02 = create_bodies(repo)["G02"]
+    assert g02.startswith("Runner: agent\n") and "cmd: fake" not in g02
 
 
 def test_rows_cross_cutting_rows_are_taken_as_they_are(
@@ -1285,7 +1282,7 @@ def test_rows_rerun_finds_every_row_by_its_marker_and_creates_nothing(
     assert res.lines == [
         *[f"EXISTS {rid} #{n}" for rid, n in existing.items()],
         *[f"SET {rid} #{n} ok" for rid, n in existing.items()],
-        "ROWS filed=0 exists=5 orphan=0 unset=0",
+        "ROWS filed=0 exists=4 orphan=0 unset=0",
     ]
     assert creates(repo) == []
     assert_rows_writes_only_the_creates(repo, 0)
@@ -1300,13 +1297,9 @@ def test_rows_a_partial_rerun_files_only_the_missing_rows(
     res = run_rows(repo, skill, x)
     assert res.code == 0, res.stdout
     assert row_lines(res, "EXISTS") == ["EXISTS G01 #201", "EXISTS C1 #202"]
-    assert [line.split()[1] for line in row_lines(res, "FILED")] == [
-        "G01C",
-        "G02",
-        "U1",
-    ]
-    assert res.lines[-1] == "ROWS filed=3 exists=2 orphan=0 unset=0"
-    assert len(creates(repo)) == 3
+    assert [line.split()[1] for line in row_lines(res, "FILED")] == ["G02", "U1"]
+    assert res.lines[-1] == "ROWS filed=2 exists=2 orphan=0 unset=0"
+    assert len(creates(repo)) == 2
 
 
 def test_rows_ignores_a_lookalike_of_another_author_or_another_parent(
@@ -1332,7 +1325,7 @@ def test_rows_ignores_a_lookalike_of_another_author_or_another_parent(
     res = run_rows(repo, skill, x)
     assert res.code == 0, res.stdout
     assert row_lines(res, "EXISTS") == []
-    assert len(row_lines(res, "FILED")) == 5
+    assert len(row_lines(res, "FILED")) == 4
 
 
 def test_rows_reads_a_paginated_sub_issue_list(
@@ -1345,7 +1338,7 @@ def test_rows_reads_a_paginated_sub_issue_list(
     repo.gh.on(SUBS_PATH, stdout=json.dumps(items[:2]) + json.dumps(items[2:]))
     res = run_rows(repo, skill, x)
     assert res.code == 0, res.stdout
-    assert res.lines[-1] == "ROWS filed=0 exists=5 orphan=0 unset=0"
+    assert res.lines[-1] == "ROWS filed=0 exists=4 orphan=0 unset=0"
     call = next(c for c in repo.gh.calls() if c[0] == "api" and "sub_issues" in c[1])
     assert call == ["api", f"repos/{REPO_SLUG}/issues/41/sub_issues", "--paginate"]
 
@@ -1360,11 +1353,11 @@ def test_rows_a_created_row_that_is_not_listed_is_an_orphan(
     res = run_rows(repo, skill, x)
     assert res.code == 1, (res.stdout, res.stderr)
     (orphan,) = row_lines(res, "orphan")
-    assert orphan.startswith("orphan C1 #104: ")
+    assert orphan.startswith("orphan C1 #103: ")
     assert "BEFORE any rerun" in orphan and "duplicate" in orphan
-    assert res.lines[-1] == "ROWS filed=5 exists=0 orphan=1 unset=0"
+    assert res.lines[-1] == "ROWS filed=4 exists=0 orphan=1 unset=0"
     # the orphan is still given its settings
-    assert "SET C1 #104 ok" in res.lines
+    assert "SET C1 #103 ok" in res.lines
     assert res.lines.index(orphan) < res.lines.index("SET G01 #101 ok")
     # the list is read twice and no more
     reads = [c for c in repo.gh.calls() if c[0] == "api" and "sub_issues" in c[1]]
@@ -1428,12 +1421,12 @@ def selective_prepare(repo: ScratchRepo, bad: dict[int, tuple[str, int, str]]) -
                 0,
                 "",
             ),
-            "UNSET G02 #103 Iteration current: no iteration covers today",
+            "UNSET G02 #102 Iteration current: no iteration covers today",
         ),
-        (("prepare: partial\n", 0, ""), "UNSET G02 #103 settings: "),
+        (("prepare: partial\n", 0, ""), "UNSET G02 #102 settings: "),
         (
             ("", 2, "unrecognized arguments: --iteration x\n"),
-            "UNSET G02 #103 settings: ",
+            "UNSET G02 #102 settings: ",
         ),
     ],
 )
@@ -1451,18 +1444,13 @@ def test_rows_a_failed_set_on_one_row_never_stops_the_pass(
     (got,) = row_lines(res, "UNSET")
     assert got.startswith(line)
     # every other row was visited and is SET; the failed row has no SET line
-    assert [x.split()[1] for x in row_lines(res, "SET")] == [
-        "G01",
-        "G01C",
-        "C1",
-        "U1",
-    ]
+    assert [x.split()[1] for x in row_lines(res, "SET")] == ["G01", "C1", "U1"]
     assert calls.read_text(encoding="utf-8").split() == [
         str(nums[r]) for r in DEFAULT_IDS
     ]
-    assert res.lines[-1] == "ROWS filed=5 exists=0 orphan=0 unset=1"
+    assert res.lines[-1] == "ROWS filed=4 exists=0 orphan=0 unset=1"
     # the failed row stays filed: a rerun repeats the call
-    assert len(creates(repo)) == 5
+    assert len(creates(repo)) == 4
 
 
 def test_rows_unset_counts_every_unset_line_and_exit_code_follows(
@@ -1481,9 +1469,9 @@ def test_rows_unset_counts_every_unset_line_and_exit_code_follows(
     assert row_lines(res, "UNSET") == [
         "UNSET G01 #101 a: x",
         "UNSET G01 #101 b: y",
-        "UNSET U1 #105 c: z",
+        "UNSET U1 #104 c: z",
     ]
-    assert res.lines[-1] == "ROWS filed=5 exists=0 orphan=0 unset=3"
+    assert res.lines[-1] == "ROWS filed=4 exists=0 orphan=0 unset=3"
 
 
 def test_rows_read_back_failures_are_unset_lines_of_the_row(
@@ -1491,10 +1479,11 @@ def test_rows_read_back_failures_are_unset_lines_of_the_row(
 ) -> None:
     views = {
         "G01": view_json(row_body("G01"), type_name=None),
-        "G01C": view_json(
-            row_body("G01C"), type_name="Test", labels=("enhancement", TRIGGER)
+        "G02": view_json(
+            "## Feature Summary\nplain text\n",
+            type_name="Test",
+            labels=("enhancement", TRIGGER),
         ),
-        "G02": view_json("## Feature Summary\nplain text\n", type_name="Test"),
         "C1": view_json(
             row_body("C1").replace("<!-- sc:release-testing row=C1", "<!-- x"),
             type_name="Test",
@@ -1507,15 +1496,15 @@ def test_rows_read_back_failures_are_unset_lines_of_the_row(
     got = row_lines(res, "UNSET")
     assert [line.split(": ")[0] for line in got] == [
         "UNSET G01 #101 type",
-        "UNSET G01C #102 label",
-        "UNSET G02 #103 body",
-        "UNSET C1 #104 body",
-        "UNSET U1 #105 type",
+        "UNSET G02 #102 label",
+        "UNSET G02 #102 body",
+        "UNSET C1 #103 body",
+        "UNSET U1 #104 type",
     ]
     assert "the row marker for C1 is missing" in got[3]
     assert TRIGGER in got[1]
     assert row_lines(res, "SET") == []
-    assert res.lines[-1] == "ROWS filed=5 exists=0 orphan=0 unset=5"
+    assert res.lines[-1] == "ROWS filed=4 exists=0 orphan=0 unset=5"
 
 
 def test_rows_a_failed_view_is_an_unset_for_type_label_and_body(
@@ -1526,11 +1515,11 @@ def test_rows_a_failed_view_is_an_unset_for_type_label_and_body(
     res = run_rows(repo, skill, x)
     assert res.code == 1
     assert [line.split(":")[0] for line in row_lines(res, "UNSET")] == [
-        "UNSET U1 #105 type",
-        "UNSET U1 #105 label",
-        "UNSET U1 #105 body",
+        "UNSET U1 #104 type",
+        "UNSET U1 #104 label",
+        "UNSET U1 #104 body",
     ]
-    assert len(row_lines(res, "SET")) == 4
+    assert len(row_lines(res, "SET")) == 3
 
 
 # -- human rows, safety ---------------------------------------------------------
@@ -1560,11 +1549,10 @@ def test_rows_a_group_with_one_agent_step_is_not_human(
         skill,
         rows=HUMAN_ROWS,
         steps=steps,
-        ids=["G03", "G03C"],
+        ids=["G03"],
     )
     assert run_rows(repo, skill, x).code == 0
-    assert create_bodies(repo)["G03"].startswith("Runner: agent\n")
-    assert create_bodies(repo)["G03C"].startswith("Runner: live\n")
+    assert create_bodies(repo)["G03"].startswith("Runner: live\n")
 
 
 def test_rows_a_safety_row_gets_urgent_and_the_others_high(
@@ -1579,14 +1567,13 @@ def test_rows_a_safety_row_gets_urgent_and_the_others_high(
     }
     assert prios == {
         "G01": "high",
-        "G01C": "high",
         "G02": "high",
         "C1": "urgent",
         "U1": "high",
     }
     bodies = create_bodies(repo)
     assert "## Priority\nUrgent: " in bodies["C1"]
-    assert all("## Priority\nHigh: " in bodies[r] for r in ("G01", "G01C", "G02", "U1"))
+    assert all("## Priority\nHigh: " in bodies[r] for r in ("G01", "G02", "U1"))
     assert "Safety: yes\n" in bodies["C1"] and "Safety: no\n" in bodies["U1"]
 
 
@@ -1757,7 +1744,7 @@ def test_rows_a_failed_create_stops_the_run_and_names_the_row(
     assert res.code == 1
     assert res.lines[0] == "FILED G01 #101"
     assert res.lines[1].startswith(
-        "REFUSE gh_failed: gh issue create failed for row G01C"
+        "REFUSE gh_failed: gh issue create failed for row G02"
     )
     assert len(res.lines) == 2
     assert "\x1b" not in res.stdout and "G09" not in res.stdout
@@ -1914,7 +1901,7 @@ def test_rows_catalogue_text_cannot_forge_a_slot_or_a_marker(
             "Medium",
         )
     ]
-    x, _ = setup_rows(repo, skill, rows=rows, ids=["G01", "G01C"])
+    x, _ = setup_rows(repo, skill, rows=rows, ids=["G01"])
     res = run_rows(repo, skill, x)
     assert res.code == 0, (res.stdout, res.stderr)
     for text in create_bodies(repo).values():
@@ -1941,7 +1928,7 @@ def test_rows_helper_and_gh_text_never_forge_a_line(
     assert res.code == 1
     assert not re.search(r"[\x00-\x09\x0b-\x1f\x7f]", res.stdout)
     assert len(row_lines(res, "ROWS")) == 1 and res.lines[-1].startswith(
-        "ROWS filed=5 "
+        "ROWS filed=4 "
     )
     assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
     assert all(len(line) < 300 for line in res.lines)

Codegraph context
index_state: fresh
checked_at: 2026-12-20T18:25:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1479
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1479
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep/Read floor; shell scripts are not indexed): src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:657 (build_rows calls expand_rows; its tests are Task 2's); tests/skills/test_release_testing_protocol.py:437 (names expand_rows in a list); GnnC wording in refs/run.md, refs/helpers.md, README.md, rehearsal.md and the coverage, step-file, protocol and record tests (later tasks 2, 3, 5, 6, 7).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/test_release_testing_file_tests.py b/tests/skills/test_release_testing_file_tests.py
index ff7646848..4ff9d8610 100644
--- a/tests/skills/test_release_testing_file_tests.py
+++ b/tests/skills/test_release_testing_file_tests.py
@@ -1255,6 +1255,8 @@ def test_rows_a_heading_inside_a_fenced_block_is_not_a_step(
     res = run_rows(repo, skill, x)
     assert res.code == 0, res.stdout
     assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
+    g02 = create_bodies(repo)["G02"]
+    assert g02.startswith("Runner: agent\n") and "cmd: fake" not in g02
 
 
 def test_rows_cross_cutting_rows_are_taken_as_they_are(

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=tests/skills/test_release_testing_file_tests.py:1257 anchor=tests/skills/test_release_testing_file_tests.py:1257 chk=n,y,n,n family=vacuous-behaviour-test fix=in test_rows_a_heading_inside_a_fenced_block_is_not_a_step, also assert that create_bodies(repo)["G02"] starts with "Runner: agent\n" and does not contain "cmd: fake" covers="a test of script behaviour is updated" first=start origin=inherited: This test is named "a heading inside a fenced block is not a step", but it can no longer catch a break in that behaviour. At the start snapshot its only check (FILED ids == DEFAULT_IDS) failed whenever the script read the fenced `### Tier C` / `#### cmd: fake` as a step, because the script then filed an extra G02C row. Now `expand_rows` files exactly one row per group whatever the step file holds, so the FILED ids depend only on the catalogue. If the script stopped skipping fenced blocks, G02 would just become `Runner: live` with a "cmd: fake" criterion and the test would still pass. No other test of `file-tests.sh rows` covers this; the fence handling in test_release_testing_coverage.py is a separate Python parser, not the script.

Saved-probe re-check hit locations (may be empty): tests/skills/test_release_testing_file_tests.py:1230
tests/skills/test_release_testing_file_tests.py:1257
tests/skills/test_release_testing_file_tests.py:1836
tests/skills/test_release_testing_file_tests.py:1933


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
