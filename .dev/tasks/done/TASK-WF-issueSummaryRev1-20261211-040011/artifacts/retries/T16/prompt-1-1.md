c7a2df7d63a845c2309980725d44eeb396ec0aed
Review one task for spec compliance.

Task brief: ## Task 16: Update the protocol tests: hand runs, secret and write tests, and the clean-run test

Depends on: Task 15

Covers: REQ-1088001, REQ-1088004, REQ-1088005

Continue in `tests/skills/test_closeout_protocol.py`. `test_hand_run_with_no_orchestrator_and_no_orca` (near line 3490): drop the `entry` run and its assertion, and run `_run_check` on the `ISSUE` and `TASK` lines. `test_hand_run_without_a_verdict_leaves_the_issue_alone` (near line 3516): remove the `entry` lines. `test_match_differs_stops_every_step_and_writes_nothing`: remove the `entry` result and its tuple name, keep the empty-log assertions. In the `test_bad_arguments_print_settle_fail` list replace the two `entry` argv entries with `["entry", "--key", "k", "--pr", "34"]`. `test_scripts_never_print_or_write_a_secret` and `test_a_full_run_writes_and_prints_no_secret`: remove the `entry` runs. `test_the_only_writes_of_a_full_run_are_one_note_one_close_and_one_task_update` (near line 4179): remove the `entry` run and assert `scratch.sc_log` is empty, so no `superclaude` call ever happens. Add `test_a_clean_run_on_a_merged_pull_request_ends_complete_without_an_entry_line`: with `make_world`, an Orca task and a done verdict, run `issue` (expect `ISSUE settled ... how=closed_now`) and `task --issue-done` (expect `TASK settled ... how=completed`), assert that no stdout line of either starts with `ENTRY`, and that `_run_check` on the two lines prints `CHECK ok`. Add `test_skill_and_design_say_two_items`: `SKILL.md` has "two items" and names "(`ISSUE`, `TASK`)" for `settle.sh check`, and `docs/designs/sc-closeout.md` contains "Settling the two items" and does not contain "three items".

Acceptance criteria:
- `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py` passes.
- A search of both test files for `ENTRY`, `FAKE_ENTRY`, `report-entry`, `--issue-open` and the argv item `"entry"` finds only the tests that assert the step is gone. Other uses of the word entry stay and are allowed: the permission fake (lines near 293 to 308), the scanner docstring (line near 2223), `test_root_notice_has_entry_2` (lines near 4096 to 4102); the test `test_issue_open_with_a_done_verdict_comments_then_closes` uses `issue_open` with an underscore, is not a hit and stays.
- `uv run ruff check tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py` prints no error.

AC ids (source order):
T16.AC1: `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py` passes.
T16.AC2: A search of both test files for `ENTRY`, `FAKE_ENTRY`, `report-entry`, `--issue-open` and the argv item `"entry"` finds only the tests that assert the step is gone. Other uses of the word entry stay and are allowed: the permission fake (lines near 293 to 308), the scanner docstring (line near 2223), `test_root_notice_has_entry_2` (lines near 4096 to 4102); the test `test_issue_open_with_a_done_verdict_comments_then_closes` uses `issue_open` with an underscore, is not a hit and stays.
T16.AC3: `uv run ruff check tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py` prints no error.
Global constraints: 
- Scope is the removal of the entry step that the owner dropped on 2026-12-02. Do not add a replacement report surface, a new flag or a new item.
- Edit only `src/superclaude/`, `plugins/superclaude/`, `docs/`, `CHANGELOG.md` and `tests/`. The dev mirror folder that `make sync-dev` produces is never edited by hand and never staged.
- Every file under `src/superclaude/skills/sc-closeout-protocol/`, `src/superclaude/commands/closeout.md` and `src/superclaude/core/HOW-WE-WORK.md` has a byte copy under `plugins/superclaude/`. After each edit, copy the file to its twin with `cp -p` (this keeps the executable bit of the scripts) and confirm with `cmp`. The twin paths are `plugins/superclaude/skills/sc-closeout-protocol/<same relative path>`, `plugins/superclaude/commands/closeout.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.
- Line numbers in this plan were read at HEAD 8ba750f63 of the planning checkout, which is behind `origin/integration` (where the accuracy check was made). Search for the quoted text before each edit; the numbers are only a guide.
- Open issue 1053 edits the same design document (section 5.4, the `--match` paragraph) and the sentence "before any other read or write of the step" in `refs/settle.md`, `SKILL.md`, the `settle.sh` header and the design document. Leave that sentence and section 5.4 as they are. Change only entry-related text, so the two changes merge without a conflict.
- Keep numbered section ids of `docs/designs/sc-closeout.md` stable (leave section 5.3 as a short removal note rather than renumbering), because other documents cite sections 5.4 and 5.6.
- The coordinator's own `superclaude coordinator report-entry` text (in `src/superclaude/skills/sc-coordinator-protocol/`) is a different verb and stays untouched. A `report-entry` hit under a coordinator protocol copy is not a leftover of this change.
- Plain English, no em dashes or en dashes in any text the closeout scripts or tests scan (`tests/skills/test_closeout_protocol.py` checks the skill files for them).
- The word `entry` also has unrelated uses that stay: "escalations entry" in `refs/result.md` (lines near 27 and 29), "the never-as-worker entry" on the scope line of `PROVENANCE.md` (line near 84, both copies), and, in `tests/skills/test_closeout_protocol.py`, the permission fake (lines near 293 to 308), a scanner docstring (line near 2223) and `test_root_notice_has_entry_2` (lines near 4096 to 4102). Acceptance checks below name these as allowed.
- An acceptance check that runs tests names test files or exact test names. It never uses a bare `entry` selector, because `-k` also matches parametrize ids.
Start sha: c7a2df7d63a845c2309980725d44eeb396ec0aed
Diff against the start snapshot: diff --git a/tests/skills/test_closeout_protocol.py b/tests/skills/test_closeout_protocol.py
index 8acfb8d34..1f8b7c2cd 100644
--- a/tests/skills/test_closeout_protocol.py
+++ b/tests/skills/test_closeout_protocol.py
@@ -3282,6 +3282,17 @@ def test_no_entry_step_text_remains() -> None:
             assert phrase not in text, f"{phrase!r} in {path.relative_to(REPO_ROOT)}"
 
 
+def test_skill_and_design_say_two_items() -> None:
+    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
+    assert "two items" in skill
+    assert "the two item lines (`ISSUE`, `TASK`)" in skill
+    design = (REPO_ROOT / "docs" / "designs" / "sc-closeout.md").read_text(
+        encoding="utf-8"
+    )
+    assert "Settling the two items" in design
+    assert "three items" not in design
+
+
 TASK_ROW = {"id": "task_1", "title": f"{REPO_SLUG}#12", "status": "dispatched"}
 WORKER_ROW = {"dispatchId": "ctx_1", "taskId": "task_1", "dispatchStatus": "dispatched"}
 
@@ -3480,12 +3491,10 @@ def test_hand_run_with_no_orchestrator_and_no_orca(scratch: Scratch) -> None:
     assert scratch.status() == ""
     path = write_verdict(directory, verdict_text())
     issue = run_issue(scratch, verdict=path, directory=directory)
-    entry = scratch.run(SETTLE, "entry", "--key", "acme__widgets__12", "--pr", "34")
     task = scratch.run(SETTLE, "task", "34", "--issue", "12", "--issue-done")
     assert issue.line.startswith("ISSUE settled ")
-    assert entry.line == "ENTRY escalated key=acme__widgets__12 why=surface_absent"
     assert task.line == "TASK escalated why=no_orca"
-    check = _run_check("\n".join([issue.line, entry.line, task.line]) + "\n")
+    check = _run_check("\n".join([issue.line, task.line]) + "\n")
     assert check.lines == ["CHECK ok"]
     assert scratch.status() == ""
     # Nothing is created in the checkout.
@@ -3499,12 +3508,27 @@ def test_hand_run_without_a_verdict_leaves_the_issue_alone(scratch: Scratch) ->
     scratch.ensure_repos()
     issue = run_issue(scratch)
     _expect_line(issue, "ISSUE", 1, why="no_verdict", n="12")
-    entry = scratch.run(SETTLE, "entry", "--key", "k", "--issue-open", "--pr", "34")
-    assert entry.line == "ENTRY already_final key=k how=issue_open"
     assert writes(scratch) == []
     assert scratch.status() == ""
 
 
+def test_a_clean_run_on_a_merged_pull_request_ends_complete_without_an_entry_line(
+    scratch: Scratch,
+) -> None:
+    make_world(scratch)
+    scratch.install_orca(tasks=[dict(TASK_ROW)])
+    scratch.install_superclaude()
+    issue = issue_with_verdict(scratch, verdict_text())
+    _expect_line(issue, "ISSUE", 0, how="closed_now")
+    task = scratch.run(SETTLE, "task", "34", "--issue", "12", "--issue-done")
+    _expect_line(task, "TASK", 0, how="completed")
+    for res in (issue, task):
+        assert not any(line.startswith("ENTRY") for line in res.lines)
+    check = _run_check(f"{issue.line}\n{task.line}\n")
+    assert check.code == 0 and check.lines == ["CHECK ok"]
+    assert scratch.sc_log.read_text(encoding="utf-8") == ""
+
+
 def test_match_differs_stops_every_step_and_writes_nothing(scratch: Scratch) -> None:
     make_world(scratch)
     scratch.install_orca(tasks=[dict(TASK_ROW)])
@@ -3515,10 +3539,9 @@ def test_match_differs_stops_every_step_and_writes_nothing(scratch: Scratch) ->
     results = [
         run_issue(scratch, "--match", "differs", verdict=path, directory=directory),
         scratch.run(SETTLE, "evidence", "34", "--issue", "12", "--match", "differs"),
-        scratch.run(SETTLE, "entry", "--key", "k", "--match", "differs"),
         scratch.run(SETTLE, "task", "34", "--issue", "12", "--match", "differs"),
     ]
-    for res, item in zip(results, ("ISSUE", "EVIDENCE", "ENTRY", "TASK"), strict=True):
+    for res, item in zip(results, ("ISSUE", "EVIDENCE", "TASK"), strict=True):
         assert res.code == 1 and res.line.startswith(f"{item} escalated")
         assert fields(res.line)["why"] == "merge_differs"
     assert scratch.gh_calls() == [] and scratch.orca_calls_list() == []
@@ -3537,8 +3560,7 @@ def test_match_differs_stops_every_step_and_writes_nothing(scratch: Scratch) ->
         ["issue", "34", "--issue", "1", "--issue", "2"],
         ["issue", "34", "--bogus", "1"],
         ["evidence", "34"],
-        ["entry"],
-        ["entry", "--key", "bad key"],
+        ["entry", "--key", "k", "--pr", "34"],
         ["task", "34"],
         ["check", "extra"],
     ],
@@ -3554,7 +3576,6 @@ def test_scripts_never_print_or_write_a_secret(scratch: Scratch) -> None:
     path = write_verdict(directory, verdict_text())
     results = [
         run_issue(scratch, verdict=path, directory=directory),
-        scratch.run(SETTLE, "entry", "--key", "k", "--pr", "34"),
         scratch.run(SETTLE, "task", "34", "--issue", "12", "--issue-done"),
     ]
     for res in results:
@@ -4006,7 +4027,6 @@ def test_a_full_run_writes_and_prints_no_secret(scratch: Scratch) -> None:
     path = write_verdict(directory, verdict_text())
     results = [
         run_issue(scratch, verdict=path, directory=directory),
-        scratch.run(SETTLE, "entry", "--key", "k", "--issue-open", "--pr", "34"),
         scratch.run(SETTLE, "task", "34", "--issue", "12", "--issue-done"),
     ]
     for res in results:
@@ -4162,8 +4182,8 @@ def test_the_only_writes_of_a_full_run_are_one_note_one_close_and_one_task_updat
     scratch.install_superclaude()
     scratch.clear_calls()
     issue_with_verdict(scratch, verdict_text())
-    scratch.run(SETTLE, "entry", "--key", "acme__widgets__12", "--pr", "34")
     scratch.run(SETTLE, "task", "34", "--issue", "12", "--issue-done")
+    assert scratch.sc_log.read_text(encoding="utf-8") == "", "no superclaude call"
     issue_writes = writes(scratch)
     assert [tuple(c[:2]) for c in issue_writes] == [
         ("issue", "comment"),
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
