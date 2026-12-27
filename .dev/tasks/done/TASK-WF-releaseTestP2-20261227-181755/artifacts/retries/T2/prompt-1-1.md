cbe36f694c77291b37f76d3925fe0487c2bd5764
Review one task for spec compliance.

Task brief: ## Task 2: Read the dispatch list fresh before starting a template build

C-0837: in `cmd_run` of `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh`, keep the first read of the dispatch list and `check_in_flight` on it, and after `scan_runs` read the list a second time and run `check_in_flight` on that read too, so that an unfinished run in either read refuses with no dispatch. Take the baseline ids from the second read. A failed read refuses as the first read does. In `tests/skills/test_release_testing_build_template.py`, every scripted sequence of dispatch list answers and every assertion on call order that reaches the new read gains that one read, and each test keeps what it proves.

Acceptance criteria:
- T2.AC1: A new test in `tests/skills/test_release_testing_build_template.py` fails on the old code: a run that appears during the scan is seen as in flight and no build is dispatched.
- T2.AC2: A second test keeps today's protection: a run unfinished at the first read and finished at the second still dispatches nothing.
- T2.AC3: The existing tests of that file pass.
- T2.AC4: Start state: none, launch path unchanged: src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh:336
- T2.AC5: `./artifacts/outcomes-part2.md` has a line for C-0837.
Global constraints: - One pull request against `integration` on `IronbellyOrg/IronClaude`; its body says `Refs IronbellyOrg/IronClaude#1782`.
- Each task records one line per statement it handles in `./artifacts/outcomes-part2.md`: the C-number, then `fixed` (naming the changed file and test), `not a defect` (naming the line that shows it) or `known note` (what is left and why). No follow-up issues are filed. These lines go into the pull request body, where each `fixed` line also names its commit id. A security statement left open is marked `SECURITY OPEN`.
- Read the real code first. Find lines by their text, not their number.
- Do not change the release procedure (the order and gates of release steps). Do not fix findings of other work areas.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Do not run `make test`; run the named test files, `make lint`, `uv run ruff format --check src/ tests/` and `make sync-dev && make verify-sync`.
- When a change moves a line listed in `docs/testing/release/a6-baseline.md`, update that row from the failure of `tests/skills/test_release_testing_baselines.py`.
Start sha: cbe36f694c77291b37f76d3925fe0487c2bd5764
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-releaseTestP2-20261227-181755/artifacts/outcomes-part2.md b/.dev/tasks/to-do/TASK-WF-releaseTestP2-20261227-181755/artifacts/outcomes-part2.md
index 2d0b265461..799d2b4104 100644
--- a/.dev/tasks/to-do/TASK-WF-releaseTestP2-20261227-181755/artifacts/outcomes-part2.md
+++ b/.dev/tasks/to-do/TASK-WF-releaseTestP2-20261227-181755/artifacts/outcomes-part2.md
@@ -2,3 +2,4 @@
 
 - C-0957: fixed. The role-flag exceptions are stated alike in `sc-release-testing-protocol/SKILL.md` (two places) and `src/superclaude/commands/release-testing.md`; test `tests/commands/test_release_testing_command.py` quotes the new sentence.
 - C-0838: fixed. `scripts/file-tests.sh` keeps one `Expansion` paragraph, with the sentence on when a row is for a human moved into it; the `select_rows` comment in `scripts/common.sh` no longer names a `GnnC` row. `docs/testing/release/a6-baseline.md` rows moved with the removed lines; `tests/skills/test_release_testing_baselines.py` passes.
+- C-0837: fixed. `scripts/build-template.sh` reads the dispatch list again after the run scan; a run unfinished at either read stops the call, and the baseline ids come from the second read. Tests in `tests/skills/test_release_testing_build_template.py`. Known note: a build that both starts and finishes between the two reads can still be duplicated, as before.
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh
index 0d57e94b1f..ed825d4513 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh
@@ -337,6 +337,11 @@ cmd_run() {
     LIST_DISPATCH=$LIST_RESULT
     scan_runs
     check_in_flight
+    # The scan can take minutes: look again. Both checks stay, so a run unfinished at either
+    # look stops the call, and the baseline ids come from the newer list.
+    read_list "databaseId,status,url" --event workflow_dispatch
+    LIST_DISPATCH=$LIST_RESULT
+    check_in_flight
     # Steps 3 to 6: the one write, then the run it made, then the wait and the judgment.
     dispatch_run
     identify_run
diff --git a/tests/skills/test_release_testing_build_template.py b/tests/skills/test_release_testing_build_template.py
index 51819eee66..b15d40f956 100644
--- a/tests/skills/test_release_testing_build_template.py
+++ b/tests/skills/test_release_testing_build_template.py
@@ -641,6 +641,41 @@ def test_a_dispatch_run_that_is_still_running_stops_the_call_with_no_dispatch(
         assert call[call.index("--repo") + 1] == REPO, call
 
 
+def test_a_dispatch_run_that_appears_during_the_scan_stops_the_call(
+    repo: ScratchRepo,
+) -> None:
+    fake_runs(repo, [], dispatch=[])
+    late = [{"databaseId": 9401, "status": "in_progress", "url": f"{URL}/9401"}]
+    repo.gh.on_seq(
+        LIST_DISPATCH,
+        [
+            {"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []}
+            for x in ([], late)
+        ],
+    )
+    res = scan(repo)
+    assert res.code == 1 and "why=dispatch_in_flight run=9401" in res.stdout
+    assert all(c[0] != "workflow" for c in repo.gh.calls())
+
+
+def test_a_run_unfinished_at_the_first_look_stops_the_call_even_if_it_ends_later(
+    repo: ScratchRepo,
+) -> None:
+    fake_runs(repo, [], dispatch=[])
+    busy = [{"databaseId": 9402, "status": "in_progress", "url": f"{URL}/9402"}]
+    done = [{"databaseId": 9402, "status": "completed", "url": f"{URL}/9402"}]
+    repo.gh.on_seq(
+        LIST_DISPATCH,
+        [
+            {"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []}
+            for x in (busy, done)
+        ],
+    )
+    res = scan(repo)
+    assert res.code == 1 and "why=dispatch_in_flight run=9402" in res.stdout
+    assert all(c[0] != "workflow" for c in repo.gh.calls())
+
+
 def test_a_queued_dispatch_run_counts_as_in_flight_too(repo: ScratchRepo) -> None:
     fake_runs(repo, [run_row(9301, status="queued", conclusion=None)])
     res = scan(repo)
@@ -881,6 +916,7 @@ def test_every_call_of_the_scan_carries_the_repo_and_the_workflow_and_the_list_s
         "run list",
         "run view",
         "run view",
+        "run list",
         "workflow run",
     ], calls
     for call in calls:
@@ -1124,7 +1160,7 @@ def test_the_run_is_found_by_the_baseline_difference_when_no_url_is_printed(
         LIST_DISPATCH,
         [
             {"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []}
-            for x in (base, after)
+            for x in (base, base, after)
         ],
     )
     fake_dispatch(repo, None)
@@ -1148,7 +1184,7 @@ def test_two_new_dispatch_runs_are_ambiguous_and_no_new_run_is_not_found(
         LIST_DISPATCH,
         [
             {"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []}
-            for x in ([], two)
+            for x in ([], [], two)
         ],
     )
     fake_dispatch(repo, None)
@@ -1173,6 +1209,7 @@ def test_a_failed_read_while_looking_for_the_new_run_is_run_unreadable(
     repo.gh.on_seq(
         LIST_DISPATCH,
         [
+            {"stdout": "[]", "stderr": "", "code": 0, "run": []},
             {"stdout": "[]", "stderr": "", "code": 0, "run": []},
             {"stdout": "", "stderr": "HTTP 502", "code": 1, "run": []},
         ],
@@ -1198,7 +1235,7 @@ def test_a_printed_url_of_another_repo_is_never_taken_as_the_run(
         LIST_DISPATCH,
         [
             {"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []}
-            for x in ([], after)
+            for x in ([], [], after)
         ],
     )
     fake_view(repo, NEW_RUN, [view(NEW_RUN, "completed", "success")])
@@ -1246,7 +1283,7 @@ def test_the_baseline_is_the_newest_dispatch_runs_not_the_newest_of_all_events(
         LIST_DISPATCH,
         [
             {"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []}
-            for x in (base, after)
+            for x in (base, base, after)
         ],
     )
     fake_dispatch(repo, None)
@@ -1479,7 +1516,7 @@ def test_a_second_call_while_the_first_run_still_runs_is_dispatch_in_flight(
         LIST_DISPATCH,
         [
             {"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []}
-            for x in ([], first_after)
+            for x in ([], [], first_after)
         ],
     )
     fake_dispatch(repo)
@@ -1947,7 +1984,7 @@ def test_a_dispatch_call_that_times_out_is_reconciled_with_the_run_list_and_the_
         LIST_DISPATCH,
         [
             {"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []}
-            for x in ([], after)
+            for x in ([], [], after)
         ],
     )
     repo.gh.on(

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
