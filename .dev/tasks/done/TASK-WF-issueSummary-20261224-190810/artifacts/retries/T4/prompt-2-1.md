112ce2d99f3b76829b7f80cb3fd5f859981b350a
Review one task for spec compliance.

Task brief: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1734)
## Task 4: Give each first-run step its own comment number

In `first_run` of `src/superclaude/cli/issue_watch/first_run.py`, two step comments are numbered 4. Renumber the dry-run, lock and restart comments to 5, 6 and 7, which matches the numbered list in the module docstring. Change no code.

Covers: REQ-1734001, REQ-1734002

Acceptance criteria:
- The step comments in `first_run` read 1 to 7 once each, in order.
- The diff of `first_run.py` touches comment lines only, and `uv run pytest tests/issue_watch/test_first_run.py -q` passes.

AC ids:
T4.AC1: The step comments in `first_run` read 1 to 7 once each, in order.
T4.AC2: The diff of `first_run.py` touches comment lines only, and `uv run pytest tests/issue_watch/test_first_run.py -q` passes.
Global constraints: ## Constraints

- Change only `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/first_run.py`, `src/superclaude/cli/issue_watch/dispatch.py`, files under `tests/issue_watch/` and `docs/designs/issue-watcher-setup.md`.
- Change no approval rule and do not edit `src/superclaude/cli/issue_watch/predicates.py`. Add no per-project entry anywhere.
- Keep the report's line names, order and format, and keep every reason code.
- Change no wording that an existing test pins.
- Meaning of the loss report, as sent by the coordinator on 2026-12-24 (it reports Decide's recommendation with high confidence; it is not an owner decision): "a real before-and-after. Change only _roster_read_lines in cycle.py, not predicates.py, and keep the output lines and their format. Before = roles off with the list as it is read today. After = for a config on the old shared list, roles on and no list; for a local file, roles on and the list kept; build it with the existing approver_policy function. Keep this separate from the no_approver_evidence check, which is about the config as it is now."
Start sha: 112ce2d99f3b76829b7f80cb3fd5f859981b350a
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/issue_watch/first_run.py b/src/superclaude/cli/issue_watch/first_run.py
index 122a6e708..56b27aa32 100644
--- a/src/superclaude/cli/issue_watch/first_run.py
+++ b/src/superclaude/cli/issue_watch/first_run.py
@@ -302,7 +302,7 @@ def first_run(
         return done(step)
     baseline = _store_bytes(config.state_dir)
 
-    # 4. one dry-run cycle
+    # 5. one dry-run cycle
     first = cycle.run_cycle(deps_factory(config), True)
     if first.exit_code != 0:
         step = Step("dry_run", False, str(first.reason))
@@ -310,7 +310,7 @@ def first_run(
         return done(step)
     steps.append(Step("dry_run", True))
 
-    # 5. the lock test: while the store lock is held, a second cycle ends with exit 75
+    # 6. the lock test: while the store lock is held, a second cycle ends with exit 75
     second_deps = deps_factory(config)
     with second_deps.store.lock():
         held = cycle.run_cycle(deps_factory(config), True)
@@ -320,7 +320,7 @@ def first_run(
         return done(step)
     steps.append(Step("lock", True))
 
-    # 6. the restart test: the state reloads and a second dry-run changes nothing
+    # 7. the restart test: the state reloads and a second dry-run changes nothing
     try:
         record.FileStore(config.state_dir).load()
     except record.StoreError:

New file .dev/tasks/to-do/TASK-WF-issueSummary-20261224-190810/artifacts/t4-test.log (full contents):
Command: uv run pytest tests/issue_watch/test_first_run.py -q -p no:cacheprovider
..............................................                           [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1734/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1734/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1734
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
46 passed, 1 warning in 0.38s

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T4.AC2 at=/tmp/implement-1734/review-T4.md:17 anchor="`uv run pytest tests/issue_watch/test_first_run.py -q` passes" chk=y,n,n,n family=missing-test-evidence fix=Provide the recorded execution result for the required test command. covers="`uv run pytest tests/issue_watch/test_first_run.py -q` passes" first=start origin=new: No execution evidence was supplied, so the passing-test requirement cannot be verified.
Saved-probe re-check hit locations (may be empty): .dev/tasks/to-do/TASK-WF-issueSummary-20261224-190810/artifacts/t4-test.log:9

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
