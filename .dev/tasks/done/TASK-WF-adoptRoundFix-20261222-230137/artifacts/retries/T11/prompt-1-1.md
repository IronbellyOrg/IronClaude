017271004b9382d99806d284ee9b274bdd1cfc33
Review one task for spec compliance.

Task brief: ## Task 11: Pin the `pending-list` output with a settled pair in `test_pending_list_cli.py`

Depends on: Task 10

Edit `tests/issue_pipeline/test_pending_list_cli.py`. Add a test that a level-none claim with a `settled` row and both claim files newer is listed `unadopted` with `ready` true through the real `pending-list` verb, that the `adopted` row key set pinned near lines 47 to 55 is unchanged, and that the verb stays read-only (extend the check of `test_the_verb_is_read_only_through_the_real_cli`). The test of the older-files case passes the verb's `--all` flag, because adopted rows are only listed with it (`src/superclaude/cli/issue_pipeline/discover.py:419-421`, `cli.py:1053-1054`). Uses temporary folders and `os.utime`. This task is green-only.

Acceptance criteria:
- The new test passes and all existing tests of `tests/issue_pipeline/test_pending_list_cli.py` stay green.
- The output of a settled pair with older claim files, read with `--all`, still lists the claim under `adopted` with `state` `settled`.
- Green log `./artifacts/t11-green.log` exists (green-only, no red run).

Acceptance criterion ids (in source order):
T11.AC1: The new test passes and all existing tests of `tests/issue_pipeline/test_pending_list_cli.py` stay green.
T11.AC2: The output of a settled pair with older claim files, read with `--all`, still lists the claim under `adopted` with `state` `settled`.
T11.AC3: Green log `./artifacts/t11-green.log` exists (green-only, no red run).
Global constraints: ## Constraints

- Edit only the files named in the tasks. Do not edit `src/superclaude/cli/issue_pipeline/handoff.py`, `release.py`, `claim_status.py`, `approval_line.py`, the watcher's `src/superclaude/cli/issue_watch/record.py`, or the body of `record_create`. No revoke-on-settle, no `round` field on the `adopted` row of `discover`, no round cap, no use of `claimed_at`, and no check that every earlier round is settled (that state is unreachable without a hand edit).
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and `make verify-sync`; stage no file from the dot-claude mirror folder. No new text inside an installed primitive may tell an agent to read a path that starts with `src/superclaude/`.
- Never run `issue-pipeline adopt-*`, `record-*`, `release-worker` or `handoff-create`/`handoff-mark` against the live records under `~/.local/state/superclaude/issue-pipeline`; every test uses a temporary folder (`tmp_path`).
- A launch guard refuses any command line that names the approval-record module file. Run pytest on whole folders only, with `-k` filters, for example `uv run pytest tests/issue_pipeline -q -k "round or settled"` and `uv run pytest tests/skills -q -k "worker_contract or issue_protocol or handoff_agreement"`.
- Red and green logs: tasks that add behaviour write their new tests first, run them before the code change and save that failing output as `./artifacts/t<N>-red.log`; after the change they save the passing output as `./artifacts/t<N>-green.log`. The tasks that only add guard tests for behaviour that already exists when they run (the concurrency task, the crash task, the stage-status vocabulary task, the second-round task and the pending-list task) are green-only: they save only `./artifacts/t<N>-green.log`, because their setup needs the settle transition and the round helpers, so a run on the base tree fails at setup (the move guard `approval_record.py:279-280`, the validity check `approval_record.py:192`), not at the behaviour. The red and green logs of the CLI task are the runtime-entrypoint witness for the closure row: before that task `--state settled` is not a legal choice (`cli.py:130`) and `adopt-create` takes no `--round` (`cli.py:117-123`).
- The troubleshoot status was partial and the hardening closure verdict is blocked (no fix had been run). The independent review of the built change (closure row HC5) is run by the executor's final review and recorded afterwards; it is not a task here.
- The pull request for this work names issue 1626 with `Refs` only.
Start sha: 017271004b9382d99806d284ee9b274bdd1cfc33
Diff against the start snapshot: diff --git a/tests/issue_pipeline/test_pending_list_cli.py b/tests/issue_pipeline/test_pending_list_cli.py
index 0d750d2c6..13f95b4e8 100644
--- a/tests/issue_pipeline/test_pending_list_cli.py
+++ b/tests/issue_pipeline/test_pending_list_cli.py
@@ -20,6 +20,9 @@ from superclaude.cli.issue_watch import record
 from tests.issue_pipeline.test_discover import (
     ROW_TIME,
     World,
+    _epoch,
+    _settle,
+    _stamp_claim_files,
     entry,
     prompt,
     put,
@@ -307,6 +310,11 @@ def test_the_verb_is_read_only_through_the_real_cli(world, tmp_path, monkeypatch
     approval_record.adopt_create(world.approvals, 11, "plan", ROW_TIME)
     (world.approvals / "adoption-12-plan.json").write_text("junk")
     cwd9 = world.cwd(9, steps="Stage: plan\nLevel: none\n")
+    # issue 1626: a settled round whose claim files are newer is listed unadopted, read-only
+    cwd14 = world.cwd(14, steps="Stage: plan\nLevel: none\n")
+    _settle(world, 14, "plan", ROW_TIME)
+    newer = (_epoch(ROW_TIME) + 2) * 10**9
+    _stamp_claim_files(world, 14, newer, newer)
     store(
         world,
         entry(9, launch_cwd=cwd9),
@@ -314,6 +322,7 @@ def test_the_verb_is_read_only_through_the_real_cli(world, tmp_path, monkeypatch
         entry(11, launch_prompt=prompt(11, "none", "plan")),
         entry(12, launch_prompt=prompt(12, "none", "plan")),
         entry(13, launch_prompt=prompt(13, "worktree", "plan")),
+        entry(14, launch_prompt=prompt(14, "none", "plan"), launch_cwd=cwd14),
     )
     put(world, "issue-9", 9, "result.md")
     put(world, "issue-10", 10, "stage.md")
@@ -338,4 +347,36 @@ def test_the_verb_is_read_only_through_the_real_cli(world, tmp_path, monkeypatch
     assert result.exit_code == 0, result.output
     assert tree_snapshot(*roots) == before
     out = json.loads(result.output)
-    assert out["counts"]["claimed"] == 5 and out["counts"]["files"] == 2
+    assert out["counts"]["claimed"] == 6 and out["counts"]["files"] == 2
+    assert 14 in [
+        r["issue"] for r in out["unadopted"]
+    ]  # the settled pair, read as a re-claim
+
+
+def test_a_settled_pair_is_listed_unadopted_with_newer_claim_files_and_adopted_with_older(
+    world,
+):
+    cwd1 = world.cwd(1, steps="Stage: plan\nLevel: none\n")
+    cwd2 = world.cwd(2, steps="Stage: plan\nLevel: none\n")
+    _settle(world, 1, "plan", ROW_TIME)
+    _settle(world, 2, "plan", ROW_TIME)
+    newer = (_epoch(ROW_TIME) + 2) * 10**9
+    older = (_epoch(ROW_TIME) - 60) * 10**9
+    _stamp_claim_files(world, 1, newer, newer)
+    _stamp_claim_files(world, 2, older, older)
+    store(
+        world,
+        entry(1, launch_prompt=prompt(1, "none", "plan"), launch_cwd=cwd1),
+        entry(2, launch_prompt=prompt(2, "none", "plan"), launch_cwd=cwd2),
+    )
+    out = json.loads(run(world).output)
+    assert [(r["issue"], r["stage"], r["ready"]) for r in out["unadopted"]] == [
+        (1, "plan", True)
+    ]
+    assert set(out["unadopted"][0]) == ROW_KEYS["unadopted"]
+    assert out["counts"]["unadopted"] == 1 and out["counts"]["adopted"] == 1
+    # with --all the older pair is still listed under adopted, with state settled
+    full = json.loads(run(world, "--all").output)
+    assert [(r["issue"], r["state"]) for r in full["adopted"]] == [(2, "settled")]
+    assert set(full["adopted"][0]) == ROW_KEYS["adopted"]
+    assert full["counts"] == out["counts"]

Codegraph context
index_state: fresh
checked_at: 2026-12-22T23:08:41Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1626
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1626
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols that are not in the diff (Q2b): this task edits only tests/issue_pipeline/test_pending_list_cli.py (it imports the helpers _epoch, _settle and _stamp_claim_files that Task 10 added to test_discover.py); no source file changes. The pending-list verb (pending_list_command in src/superclaude/cli/issue_pipeline/cli.py) reaches rule D1 through discover.build and discover.claims. The green-only exemption of the plan's Constraints applies (the rule exists when this task runs). All of tests/issue_pipeline passes (t11-green.log).
Evidence logs of this task (read-only context for the evidence ACs): /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-230137/artifacts/t11-red.log and t11-green.log (a green-only task has only the green log) in the same folder.
Delta diff from the previous reviewed tree (empty on the first review): (empty: first review)
Earlier blocking findings of this start (empty on the first review): (empty: first review)
Saved-probe re-check hit locations (may be empty): (none)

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
