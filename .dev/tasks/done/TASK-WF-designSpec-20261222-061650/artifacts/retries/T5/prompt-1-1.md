3118aaa26d4c0301aed6032478fe3d842737b927
Review one task for spec compliance.

Task brief: ## Task 5: Keep a number-holding result file at a stage start

Depends on: Task 4

In `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` change the stage-start step at about line 32 ("first delete `.dev/issues/<N>/result.md` if it exists") and the same step in block `planfull` at about line 68 to: at a stage start, if `.dev/issues/<N>/result.md` exists, rename it to `result.done` when its `pull_request:` line holds a number, and delete it otherwise. Move the two pins that read the old phrase in the same step: `tests/skills/test_worker_contract.py` (about line 6150, a `_LAUNCH_PROMPT.read_text()` assertion) and `tests/skills/test_issue_orca_worktree.py` (about line 1399, the assertion on "delete `.dev/issues/302/result.md` if it exists"): both now assert the rename wording, red on the old template. (F3) The third pin moved is the whole-file sha256 of `templates/launch-prompt.md` in `tests/skills/test_issue_protocol.py` (about lines 2609-2623, `test_stage_text_is_unchanged` about lines 2669-2676): move the digest Task 4 recorded to the sha256 of the edited file, with a comment that names that previous digest and says the card-moving text (the `stage.md` clause at about lines 32 and 68) is unchanged.

Covers: REQ-1593005

Acceptance criteria:
- (T5.AC1) A `result.md` holding `pull_request: 812` at a stage start becomes `result.done` so the number can still be saved by the coordinator when no coordinator ran in between (the repository and pull request identity are kept), and one holding `none` is deleted.
- (T5.AC2) Both pins fail on the old template text and pass on the new; `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_worker_contract.py tests/skills/test_issue_protocol.py -q` shows no new failure from these pins.
- (T5.AC3) Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:32
Global constraints: - Limited form decided by the owner on 2026-12-22: no longer wait, no new watcher, cron job, sweep step or message type, `pr_gone` stays dropped, `result.md` keeps exactly its three lines, and the coordinator still asks the owner before closeout.
- The wording of every changed rule is the "text of record" in `.dev/brainstorms/20261222-040335-pr-submit-merge-alert/merged-requirements.md` (requirements MON-1 to MON-7 and RCV-1 to RCV-9) as corrected by `./source.md` (the design spec, sections 3 and 5). Where the two differ, `./source.md` wins.
- Defaults taken by the design so the plan builds without the owner's answers: the branch read (RCV-8) is not built and its fall-back limit sentence goes into the coverage sentence; reopened pull requests stay a named limit; the run note has no code reader, so the restart limit is named.
- Edit only `src/superclaude/` sources and `tests/`; the copies that `make sync-dev` makes under `.claude/` are not part of the change. Edit the three test pins named in each task in the same step as their text, red first, then green.
- Every `branch-landed.sh` call in a test is a stub of the whole script, including its `git fetch`; no test merges, closes, releases or removes anything.
- Size: about 35 product lines and about 400 test lines, inside the 500-line plan budget.
Start sha: 3118aaa26d4c0301aed6032478fe3d842737b927
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md b/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
index 87bc78e11..81ca01f59 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
@@ -29,7 +29,7 @@ Ruling halt: when `/sc:implement` stops for a Ruling (`E-HALT-QA` or `E-NO-RULIN
 
 Secrets: never print, log, commit, or write into a file, pull request or comment a token, password, API key, private key or credential; name the file that holds one, never its value. If a command prints one, copy it nowhere.
 
-At the start of every stage, including a stage a person tells you in this session to begin, first delete `.dev/issues/<N>/result.md` if it exists, then write `.dev/issues/<N>/stage.md` with exactly one line `stage: <research|spec|plan|implement|debug>` (the word of the stage you are starting). The coordinator reads `stage.md` to move the Project Status; you never move it yourself.
+At the start of every stage, including a stage a person tells you in this session to begin, first, if `.dev/issues/<N>/result.md` exists, rename it to `result.done` when its `pull_request:` line holds a number, and delete it otherwise; then write `.dev/issues/<N>/stage.md` with exactly one line `stage: <research|spec|plan|implement|debug>` (the word of the stage you are starting). The coordinator reads `stage.md` to move the Project Status; you never move it yourself.
 
 <!-- block:worktree -->
 Level: worktree. Follow the steps of `next-steps.md` up to the line `Plan boundary: after step <K>` (the number after `after step` is the last step you may run before a human approves). If the line reads `Plan boundary: before step 1`, there is nothing to run yet. Do not run `/sc:implement`, `/task`, `git commit`, `git push` or `/sc:pr-submit`.
@@ -67,7 +67,7 @@ Stage: spec. Step 1 of `next-steps.md` is `/sc:design` when `issue-summary.md` h
 Stage: plan. Step 1 of `next-steps.md` is `/sc:workflow` on `.dev/issues/<N>/issue-summary.md`. Stop at the tasklist package it writes; never run `/sc:implement` or `/task` for this stage.
 
 <!-- block:planfull -->
-Stage: plan. Step 1 of `next-steps.md` is `/sc:workflow` on `.dev/issues/<N>/issue-summary.md`. When the tasklist package exists, do not stop: continue with the implement step of the chain in `next-steps.md`, which runs the tasklist locator it describes and then `/sc:implement`. At the start of that step, delete `.dev/issues/<N>/result.md` if it exists and write `.dev/issues/<N>/stage.md` with the one line `stage: implement`.
+Stage: plan. Step 1 of `next-steps.md` is `/sc:workflow` on `.dev/issues/<N>/issue-summary.md`. When the tasklist package exists, do not stop: continue with the implement step of the chain in `next-steps.md`, which runs the tasklist locator it describes and then `/sc:implement`. At the start of that step, if `.dev/issues/<N>/result.md` exists, rename it to `result.done` when its `pull_request:` line holds a number, and delete it otherwise, and write `.dev/issues/<N>/stage.md` with the one line `stage: implement`.
 
 <!-- block:implementworktree -->
 Stage: implement. You run no implement step yourself at this level. Run the tasklist locator of `next-steps.md`. When it finds none or several tasklists, write `.dev/issues/<N>/result.md` with outcome `blocked` and stop. When it finds exactly one, write `.dev/issues/<N>/continue.md` with exactly one line `continue: implement`, print the tasklist path and the words `Waiting for the coordinator`, then wait. The coordinator sends the `/sc:implement` instruction in this session.
diff --git a/tests/skills/test_issue_orca_worktree.py b/tests/skills/test_issue_orca_worktree.py
index c9fe7723d..d09fa252c 100644
--- a/tests/skills/test_issue_orca_worktree.py
+++ b/tests/skills/test_issue_orca_worktree.py
@@ -1396,7 +1396,10 @@ def test_every_stage_prompt_has_the_stage_start_rules(tmp_path: Path) -> None:
     for level in ("worktree", "full"):
         for stage in ("research", "spec", "plan", "implement", "debug"):
             text = stage_text(tmp_path, level, stage)
-            assert "delete `.dev/issues/302/result.md` if it exists" in text
+            assert (
+                "if `.dev/issues/302/result.md` exists, rename it to `result.done` "
+                "when its `pull_request:` line holds a number, and delete it otherwise"
+            ) in text
             assert "`stage: <research|spec|plan|implement|debug>`" in text
             assert "never post an issue comment" in text
             assert "a Project field" in text
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index e5d22b629..954ec2eb9 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -2623,7 +2623,10 @@ STAGE_TEXT_PINS = {
             # Issue 1593 added the merge sentence to the --submit block and the outcome and send-once
             # sentences to the result block; the card-moving text (the stage.md clause at lines 32 and
             # 68) is unchanged. The previous digest was 05140e0297f7d9c1703d0061990be697a33e70cbce44604c65fe952de13bf4b6.
-            "fd8407a51af4ad4d7f5760df724c3ea97258234abd7231b9009b115a1bb6c71f",
+            # Issue 1593, task 5, changed the stage-start step of the common and planfull blocks: it
+            # renames a result.md that holds a pull request number to result.done instead of deleting
+            # it; the stage.md clause is unchanged. The previous digest was fd8407a51af4ad4d7f5760df724c3ea97258234abd7231b9009b115a1bb6c71f.
+            "56f49b1f1b009d751b291a936a79f93f26b5de717c0d0efd477ead315bf8262b",
         ),
     ],
 }
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index f54dbf233..b640c71fd 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -6147,8 +6147,9 @@ def test_a_wake_after_a_person_move_to_implement_finds_no_result_file_m02():
     ) in b
     assert "acts only on `result.md` and `stage.md` files that exist" in b
     assert (
-        "delete `.dev/issues/<N>/result.md` if it exists" in _LAUNCH_PROMPT.read_text()
-    )
+        "if `.dev/issues/<N>/result.md` exists, rename it to `result.done` when its "
+        "`pull_request:` line holds a number, and delete it otherwise"
+    ) in _LAUNCH_PROMPT.read_text()
 
 
 def test_after_a_successful_send_the_second_wake_sends_nothing_m04():


Codegraph context
index_state: fresh
checked_at: 2026-12-22T06:23:09Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1593
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1593
call codegraph only when index_state: fresh, never to widen scope
Q2b: the old phrase delete .dev/issues/<N>/result.md if it exists is pinned by tests/skills/test_worker_contract.py (about line 6150) and tests/skills/test_issue_orca_worktree.py (about line 1399), both moved in this diff; docs/designs/issue-watcher-status-pipelines.md:195 holds a prose copy of the old rule outside the plan's edit scope (src/ and tests/ only).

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
