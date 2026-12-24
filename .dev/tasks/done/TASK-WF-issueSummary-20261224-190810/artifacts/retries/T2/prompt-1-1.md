27210e8d0b0e586b90bb9d753c77350845d3dffc
Review one task for spec compliance.

Task brief: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1734)
## Task 2: Make the roles-only stop tests notice a changed order

In `tests/issue_watch/test_cycle.py`, extend `test_a_roles_only_cycle_stops_when_the_role_list_cannot_be_read`: before the first run, store an old `pending` entry for an issue number other than 9 with the existing `_seed` helper. The code order in `_Cycle._steps` of `src/superclaude/cli/issue_watch/cycle.py` (cleanup, then the stop, then the issue search) is already correct and does not change. Replace the assertion that there are no decision lines with one that the only decision line is the cleanup of the seeded entry, and assert that the issue search command (`_discover_argv(world)`) was not run.

Covers: REQ-1734001, REQ-1734002

Acceptance criteria:
- For every parameter case, the stopped cycle writes exactly one decision line, the `pending_orphan` cleanup of the seeded entry, and `_discover_argv(world)` is not among the commands run.
- On a real run the seeded entry is stored as `abandoned`; on a dry run the stored entry stays `pending`.
- The rest of the test, including the approval after the wait, still passes.
- Temporarily moving the `self._sweep()` call below the pending stop makes the test fail, and so does temporarily running `self._discover()` before that stop. `./artifacts/t2-order-mutations.log` records both failing runs, and `git diff` shows no change to `cycle.py` from these two trials afterwards.
- `uv run pytest tests/issue_watch/test_cycle.py -q` passes.

AC ids:
T2.AC1: For every parameter case, the stopped cycle writes exactly one decision line, the `pending_orphan` cleanup of the seeded entry, and `_discover_argv(world)` is not among the commands run.
T2.AC2: On a real run the seeded entry is stored as `abandoned`; on a dry run the stored entry stays `pending`.
T2.AC3: The rest of the test, including the approval after the wait, still passes.
T2.AC4: Temporarily moving the `self._sweep()` call below the pending stop makes the test fail, and so does temporarily running `self._discover()` before that stop. `./artifacts/t2-order-mutations.log` records both failing runs, and `git diff` shows no change to `cycle.py` from these two trials afterwards.
T2.AC5: `uv run pytest tests/issue_watch/test_cycle.py -q` passes.
Global constraints: ## Constraints

- Change only `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/first_run.py`, `src/superclaude/cli/issue_watch/dispatch.py`, files under `tests/issue_watch/` and `docs/designs/issue-watcher-setup.md`.
- Change no approval rule and do not edit `src/superclaude/cli/issue_watch/predicates.py`. Add no per-project entry anywhere.
- Keep the report's line names, order and format, and keep every reason code.
- Change no wording that an existing test pins.
- Meaning of the loss report, as sent by the coordinator on 2026-12-24 (it reports Decide's recommendation with high confidence; it is not an owner decision): "a real before-and-after. Change only _roster_read_lines in cycle.py, not predicates.py, and keep the output lines and their format. Before = roles off with the list as it is read today. After = for a config on the old shared list, roles on and no list; for a local file, roles on and the list kept; build it with the existing approver_policy function. Keep this separate from the no_approver_evidence check, which is about the config as it is now."
Start sha: 27210e8d0b0e586b90bb9d753c77350845d3dffc
Diff against the start snapshot: 
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 67a3114c3..3b8944ff5 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -11474,11 +11474,14 @@ def test_a_roles_only_cycle_stops_when_the_role_list_cannot_be_read(
 ):
     world, roles = _roles_only_world(gh_world, tmp_path)
     roles.fail = failure()
+    _seed(tmp_state, 8, "pending", world.clock.now())  # an old entry to clean up
     res, deps = _run(tmp_path, tmp_state, world, dry_run=dry_run)
     assert (res.exit_code, res.reason) == (code, reason)
     assert res.launched_issue is None and res.would_launch is None
     assert deps.launcher.calls == []
-    assert _decisions(res.lines) == []  # no issue was looked for
+    assert _decisions(res.lines) == [(8, "pending_orphan")]  # cleanup ran first
+    assert _entry(tmp_state, 8).state == ("pending" if dry_run else "abandoned")
+    assert _discover_argv(world) not in world.gh_argvs  # no issue was looked for
     assert not [a for a in world.gh_argvs if any("/events" in x for x in a)]
     (warning,) = _roles_warnings(res.lines)
     waits = code == 5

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
