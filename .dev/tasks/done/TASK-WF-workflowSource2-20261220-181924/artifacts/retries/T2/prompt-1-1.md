64f0e59300ba8422aeeb8a5b9fce185a6bf0a38a
Review one task for spec compliance.

Task brief: ## Task 2: Move the record tests off the deleted `G01C` row

Depends on: Task 1

In `tests/skills/test_release_testing_record.py`, the fixture catalogue `BUILD_CATALOGUE` (line 1012) and `ROW_NUMS` (line 1038) expand to a `G01C` row (issue 102) that `expand_rows` no longer files. Replace it with a cross-cutting fixture row `B1` (issue 102, safety `no`, paths `src/a/**`, with its `#### row: B1` entry in the fixture `XC-cross-cutting.md` of `BUILD_STEPS`), placed so the row order the tests read stays the same, and rename `G01C` to `B1` in `test_a_row_with_no_result_is_missing_and_fails_the_verdict`, `test_a_row_that_was_never_filed_is_missing`, `test_a_waiver_covers_a_missing_row_and_names_many_rows`, `test_older_evidence_holds_only_when_no_changed_file_matches_the_paths`, `test_never_run_rows_do_not_escalate_a_third_pass`, `many_waivers`, `test_build_accepts_waivers_larger_than_one_argument_can_carry`; in `test_the_coverage_has_one_line_per_group_with_x_for_the_cross_cutting_rows` the `G01` group now has one row and `X` one more. `test_the_row_issue_is_found_by_its_marker` (a `G03C` marker must not match `G03`) stays as it is.

Acceptance criteria:
- T2.AC1: `uv run pytest tests/skills/test_release_testing_record.py -q` passes with no test deleted, the evidence in `./artifacts/t2-tests.log`.
- T2.AC2: `grep -c 'G01C' tests/skills/test_release_testing_record.py` prints `0`.


Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/TASK-WF-workflowSource2-20261220-181924.md; `./artifacts/` means /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/ (reading its logs is allowed; its retries/ folder is not).
Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1479 (you may Read any file there and run read-only commands).
Earlier task: Task 1 changed expand_rows to file one row per group (no GnnC rows).
Global constraints: ## Constraints

- Build small (issue 1479, "Build small" section): reuse the release stages and their scripts, delete first, the smallest script, one small test per behaviour of a script, no test that pins the wording of skill, command or step-file prose, no new rules file, nothing beyond the issue and the design. A prose-pinning test of changed or removed text, or its asserts that pin that text, is deleted, never rewritten to pin the new text; a test of script behaviour is updated.
- The design `.dev/issues/1479/design.md` is the source of every interface (section 4.1 for the script), and the issue's correction comments win over its body: `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` in A5 Parts 2 and 3; the session moves the test workspace itself and the template's active version is never changed.
- Sessions: every session is opened with `orca agent launch --agent claude --surface terminal`; never `claude -p`, never `--surface chat`. The two shell exceptions are G01 Step 8 and G17 Step 14 (`orca terminal create`), each because the step sets the environment Claude starts with, which `orca agent launch` cannot (`.dev/issues/1479/proof/home-env.txt`); both were decided by the coordinator on 20 Dec under Clay's standing direction, and Clay did not answer either himself. A second or later line of an entry is typed with `orca terminal send --enter` only into a session release testing opened for that entry, never into a worker, coordinator or person's terminal. G09 Step 13 opens no session: it runs through `check` under `script`.
- Safety: every session whose step puts a `gh` or `git` stand-in first (G01 Step 13, G06 Step 5, A5 Part 2, A5 Part 3) is set up with `--path-first ../bin`, so no session reaches the real, logged-in `gh` (sessions run with permission prompts off, `proof/typing-2.txt:46`).
- The test workspace is `clay/rt-staging-1478`, Orca environment `rt-staging-1478`. Moving it to a template version restarts it (empties `/tmp`, breaks the port forward, ends open sessions): only while no live session is open. No task before Task 12 runs a live entry.
- Plain English, no em or en dashes in every changed text; the new script and new skill text hold none of the words `integration`, `master` or `main`. Never stage `.claude/` copies (`make sync-dev` output); edit `src/superclaude/` and run `make sync-dev` before running tests that read `.claude/`. `.dev/tasks/` is staged. Never merge, never push to `integration`, `staging` or `master`.
- Not edited: `scripts/record.sh` (its group capture `C?` keeps working with one row per group), `human_rows` and the `human` Runner (design section 6), `docs/designs/sc-release-testing.md`.

Start sha: 64f0e59300ba8422aeeb8a5b9fce185a6bf0a38a
Diff against the start snapshot: diff --git a/tests/skills/test_release_testing_record.py b/tests/skills/test_release_testing_record.py
index 44ff57eb6..ce32eb808 100644
--- a/tests/skills/test_release_testing_record.py
+++ b/tests/skills/test_release_testing_record.py
@@ -1012,6 +1012,7 @@ STEP_DIR = "docs/testing/release"
 # (id, name, covers, steps file, paths, safety, complexity): a fixture catalogue.
 BUILD_CATALOGUE = [
     ("G01", "Routing", "cmd:help", "G01-a.md", "src/a/**", "no", "Medium"),
+    ("B1", "Build check", "", "XC-cross-cutting.md", "src/a/**", "no", "Medium"),
     ("G02", "Review", "cmd:review", "G02-b.md", "src/b/**", "no", "Simple"),
     ("C1", "CI green", "", "XC-cross-cutting.md", "**", "yes", "Simple"),
     ("U1", "Fresh install", "", "XC-cross-cutting.md", "**", "no", "Medium"),
@@ -1029,13 +1030,14 @@ BUILD_STEPS = {
     ),
     "XC-cross-cutting.md": (
         "# Cross-cutting rows\n\n"
+        "#### row: B1\n**Expected result:** builds\n\n"
         "#### row: C1\n**Expected result:** green\n\n"
         "#### row: U1\n**Expected result:** counts equal\n\n"
         "#### row: R1\n**Expected result:** clean\n"
     ),
 }
 # The rows `file-tests.sh rows` files for that catalogue, and their issue numbers.
-ROW_NUMS = {"G01": 101, "G01C": 102, "G02": 103, "C1": 104, "U1": 105, "R1": 106}
+ROW_NUMS = {"G01": 101, "B1": 102, "G02": 103, "C1": 104, "U1": 105, "R1": 106}
 BLOCKING = "FINDING Blocking Decision Step 8: a documented command is broken"
 RECORD_TEMPLATE = SKILL_DIR / "templates" / "record.md"
 CAP_SENTENCE = (
@@ -1288,12 +1290,12 @@ def test_a_row_with_no_result_is_missing_and_fails_the_verdict(
     repo: ScratchRepo, world: World
 ) -> None:
     results = all_pass(repo.base)
-    del results["G01C"]
+    del results["B1"]
     arm_build(repo, world, repo.base, results)
     res = run_build(repo, world)
     assert res.code == 10
-    assert row_lines(res)["G01C"] == ("MISSING", "CURRENT", "-", "#102")
-    assert reasons(res) == ["G01C MISSING"]
+    assert row_lines(res)["B1"] == ("MISSING", "CURRENT", "-", "#102")
+    assert reasons(res) == ["B1 MISSING"]
 
 
 def test_a_row_that_was_never_filed_is_missing(repo: ScratchRepo, world: World) -> None:
@@ -1302,8 +1304,8 @@ def test_a_row_that_was_never_filed_is_missing(repo: ScratchRepo, world: World)
     assert res.code == 10
     got = row_lines(res)
     assert got["U1"] == ("MISSING", "CURRENT", "-", "-")
-    assert got["R1"][0] == "MISSING" and got["G01C"][0] == "MISSING"
-    assert reasons(res) == ["3 rows MISSING: G01C, U1, R1"]
+    assert got["R1"][0] == "MISSING" and got["B1"][0] == "MISSING"
+    assert reasons(res) == ["3 rows MISSING: B1, U1, R1"]
 
 
 def test_with_no_sub_issue_at_all_every_row_is_missing(
@@ -1433,7 +1435,7 @@ def test_a_waiver_of_a_non_safety_row_is_accepted_and_printed(
     assert "VERDICT PASS" in res.lines and reasons(res) == []
     assert "FINDINGS blocking_open=0 medium=1 note=0" in res.lines
     assert [ln for ln in res.lines if ln.startswith("COVERAGE X ")] == [
-        "COVERAGE X selected=3 passed=2 failed=0 waived=1 missing=0"
+        "COVERAGE X selected=4 passed=3 failed=0 waived=1 missing=0"
     ]
     _, rec = record_of(res)
     assert json.loads(rec["waivers"]) == [
@@ -1454,13 +1456,13 @@ def test_a_waiver_covers_a_missing_row_and_names_many_rows(
 ) -> None:
     head = repo.base
     results = all_pass(head)
-    del results["G01C"], results["U1"]
-    arm_build(repo, world, head, results, on_parent=[waive("G01C,U1,Q9", head)])
+    del results["B1"], results["U1"]
+    arm_build(repo, world, head, results, on_parent=[waive("B1,U1,Q9", head)])
     res = run_build(repo, world)
     assert res.code == 0, (res.stdout, res.stderr)
-    assert statuses(res)["G01C"] == statuses(res)["U1"] == "WAIVED"
+    assert statuses(res)["B1"] == statuses(res)["U1"] == "WAIVED"
     _, rec = record_of(res)
-    assert json.loads(rec["waivers"])[0]["rows"] == ["G01C", "U1"]
+    assert json.loads(rec["waivers"])[0]["rows"] == ["B1", "U1"]
 
 
 def test_a_waiver_of_a_safety_row_is_ignored_and_prints_never_waived(
@@ -1607,13 +1609,13 @@ def test_older_evidence_holds_only_when_no_changed_file_matches_the_paths(
     got = row_lines(res)
     short = first[:7]
     assert got["G01"] == ("MISSING", "RERUN", "-", "#101")  # src/a/** matches
-    assert got["G01C"] == ("MISSING", "RERUN", "-", "#102")
+    assert got["B1"] == ("MISSING", "RERUN", "-", "#102")
     assert got["G02"] == ("PASS", "CURRENT", short, "#103")  # src/b/** does not
     assert got["C1"][:2] == ("MISSING", "RERUN")  # ** always runs again
     assert got["U1"][:2] == ("MISSING", "RERUN")
     assert got["R1"] == ("PASS", "CURRENT", short, "#106")  # no paths: for good
     assert res.code == 10
-    assert reasons(res) == ["4 rows MISSING: G01, G01C, C1, U1"]
+    assert reasons(res) == ["4 rows MISSING: G01, B1, C1, U1"]
 
 
 MOVED_TEXT = "".join(f"line {i} of a file that is moved whole\n" for i in range(30))
@@ -1830,10 +1832,10 @@ def test_never_run_rows_do_not_escalate_a_third_pass(
     repo: ScratchRepo, world: World
 ) -> None:
     _, _, third, results = three_passes(repo, g02="PASS")
-    del results["G01C"]  # never run: it can still run on the third head
+    del results["B1"]  # never run: it can still run on the third head
     arm_build(repo, world, third, results)
     res = run_build(repo, world)
-    assert res.code == 10 and reasons(res) == ["G01C MISSING"]
+    assert res.code == 10 and reasons(res) == ["B1 MISSING"]
 
 
 # -- owner extras, fixes, version ------------------------------------------------
@@ -1863,7 +1865,7 @@ def test_an_owner_extra_is_counted_on_top_of_the_catalogue_rows(
     got = row_lines(res)
     assert got["Z1"][0] == "PASS" and got["Z2"] == ("MISSING", "CURRENT", "-", "#108")
     assert [ln for ln in res.lines if ln.startswith("COVERAGE X ")] == [
-        "COVERAGE X selected=5 passed=4 failed=0 waived=0 missing=1"
+        "COVERAGE X selected=6 passed=5 failed=0 waived=0 missing=1"
     ]
     assert res.code == 10 and reasons(res) == ["Z2 MISSING"]
     # an extra with no Safety line is a safety row: it is never waived
@@ -1893,23 +1895,23 @@ def test_the_coverage_has_one_line_per_group_with_x_for_the_cross_cutting_rows(
     head = repo.base
     results = all_pass(head)
     results["G01"] = [rcomment("G01", head, "FAIL", BLOCKING)]
-    del results["G01C"]
+    del results["B1"]
     arm_build(repo, world, head, results)
     res = run_build(repo, world)
     cov = [ln for ln in res.lines if ln.startswith("COVERAGE ")]
     assert cov == [
-        "COVERAGE G01 selected=2 passed=0 failed=1 waived=0 missing=1",
+        "COVERAGE G01 selected=1 passed=0 failed=1 waived=0 missing=0",
         "COVERAGE G02 selected=1 passed=1 failed=0 waived=0 missing=0",
-        "COVERAGE X selected=3 passed=3 failed=0 waived=0 missing=0",
+        "COVERAGE X selected=4 passed=3 failed=0 waived=0 missing=1",
     ]
     _, rec = record_of(res)
     assert json.loads(rec["coverage"])[0] == {
         "group": "G01",
-        "selected": 2,
+        "selected": 1,
         "passed": 0,
         "failed": 1,
         "waived": 0,
-        "missing": 1,
+        "missing": 0,
     }
     rows = json.loads(rec["rows"])
     assert rows[0] == {
@@ -3122,10 +3124,10 @@ def noisy_results(head: str, findings_per_row: int = 80) -> dict[str, list[dict]
 
 def many_waivers(head: str, count: int = 400) -> list[dict]:
     """``count`` waivers of U1 (a row that passes, so they change no status) and, last, the
-    one waiver of G01C that the build has to find among them."""
+    one waiver of B1 that the build has to find among them."""
     words, reason = f'"{"w" * 190}"', "r" * 190
     decoys = [waive("U1", head, words, reason) for _ in range(count - 1)]
-    return decoys + [waive("G01C", head, '"the last of many"', "the host is down")]
+    return decoys + [waive("B1", head, '"the last of many"', "the host is down")]
 
 
 def test_the_noisy_results_and_the_many_waivers_are_each_below_and_together_above_one_argument(
@@ -3160,19 +3162,19 @@ def test_build_accepts_waivers_larger_than_one_argument_can_carry(
 ) -> None:
     head = repo.base
     results = all_pass(head)
-    del results["G01C"]
+    del results["B1"]
     arm_build(repo, world, head, results, on_parent=many_waivers(head))
     res = run_build(repo, world)
     assert res.code == 0, (res.stdout[-600:], res.stderr[-600:])
     assert "jq failed while computing the statuses" not in res.stdout
-    assert statuses(res)["G01C"] == "WAIVED"
+    assert statuses(res)["B1"] == "WAIVED"
     assert any(
-        line.startswith("WAIVER rows=G01C ") and 'words="the last of many"' in line
+        line.startswith("WAIVER rows=B1 ") and 'words="the last of many"' in line
         for line in res.lines
     ), res.lines
     assert "VERDICT PASS" in res.lines
     _, pairs = record_of(res)
-    assert json.loads(pairs["waivers"])[0]["rows"] == ["G01C"]
+    assert json.loads(pairs["waivers"])[0]["rows"] == ["B1"]
 
 
 def test_a_jq_failure_computing_the_statuses_is_still_refused(

Codegraph context
index_state: fresh
checked_at: 2026-12-20T18:25:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1479
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1479
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none (the change is to test fixtures and asserts only; record.sh build_rows is unchanged and is what these tests drive). Two tests not named in the task brief, test_a_waiver_of_a_non_safety_row_is_accepted_and_printed and test_an_owner_extra_is_counted_on_top_of_the_catalogue_rows, hard-code the X coverage count and were updated by one because the fixture gained the cross-cutting row B1.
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
