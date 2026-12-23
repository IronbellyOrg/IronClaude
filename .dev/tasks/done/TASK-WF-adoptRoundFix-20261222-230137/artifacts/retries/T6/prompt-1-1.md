c22f0c42005766a151d1da1718f172e1d641a8b6
Review one task for spec compliance.

Task brief: ## Task 6: Add `settled` to the stage-status vocabulary test in `test_stage_status.py`

Depends on: Task 5

Edit `tests/issue_pipeline/test_stage_status.py`. Add `"settled"` to `VOCAB` (lines 70 to 98, asserted near line 371) and add a test that a `settled` latest adoption row prints through `stage-status` as `adoption_state: settled` (the verb reads through `adopt_show` in `_row_facts`, `src/superclaude/cli/issue_pipeline/cli.py` line 714, which needs no source change). This task is green-only (see the constraints): the product code already exists when it runs.

Acceptance criteria:
- `tests/issue_pipeline/test_stage_status.py` holds the `settled` entry in `VOCAB` and a test that creates a round, starts it, settles it, runs `stage-status` through the CLI runner and sees `settled`.
- `test_label_and_comment_make_one_key_and_one_row` in the same file stays green.
- Green log `./artifacts/t6-green.log` exists (green-only, no red run).

Acceptance criterion ids (in source order):
T6.AC1: `tests/issue_pipeline/test_stage_status.py` holds the `settled` entry in `VOCAB` and a test that creates a round, starts it, settles it, runs `stage-status` through the CLI runner and sees `settled`.
T6.AC2: `test_label_and_comment_make_one_key_and_one_row` in the same file stays green.
T6.AC3: Green log `./artifacts/t6-green.log` exists (green-only, no red run).
Global constraints: ## Constraints

- Edit only the files named in the tasks. Do not edit `src/superclaude/cli/issue_pipeline/handoff.py`, `release.py`, `claim_status.py`, `approval_line.py`, the watcher's `src/superclaude/cli/issue_watch/record.py`, or the body of `record_create`. No revoke-on-settle, no `round` field on the `adopted` row of `discover`, no round cap, no use of `claimed_at`, and no check that every earlier round is settled (that state is unreachable without a hand edit).
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and `make verify-sync`; stage no file from the dot-claude mirror folder. No new text inside an installed primitive may tell an agent to read a path that starts with `src/superclaude/`.
- Never run `issue-pipeline adopt-*`, `record-*`, `release-worker` or `handoff-create`/`handoff-mark` against the live records under `~/.local/state/superclaude/issue-pipeline`; every test uses a temporary folder (`tmp_path`).
- A launch guard refuses any command line that names the approval-record module file. Run pytest on whole folders only, with `-k` filters, for example `uv run pytest tests/issue_pipeline -q -k "round or settled"` and `uv run pytest tests/skills -q -k "worker_contract or issue_protocol or handoff_agreement"`.
- Red and green logs: tasks that add behaviour write their new tests first, run them before the code change and save that failing output as `./artifacts/t<N>-red.log`; after the change they save the passing output as `./artifacts/t<N>-green.log`. The tasks that only add guard tests for behaviour that already exists when they run (the concurrency task, the crash task, the stage-status vocabulary task, the second-round task and the pending-list task) are green-only: they save only `./artifacts/t<N>-green.log`, because their setup needs the settle transition and the round helpers, so a run on the base tree fails at setup (the move guard `approval_record.py:279-280`, the validity check `approval_record.py:192`), not at the behaviour. The red and green logs of the CLI task are the runtime-entrypoint witness for the closure row: before that task `--state settled` is not a legal choice (`cli.py:130`) and `adopt-create` takes no `--round` (`cli.py:117-123`).
- The troubleshoot status was partial and the hardening closure verdict is blocked (no fix had been run). The independent review of the built change (closure row HC5) is run by the executor's final review and recorded afterwards; it is not a task here.
- The pull request for this work names issue 1626 with `Refs` only.
Start sha: c22f0c42005766a151d1da1718f172e1d641a8b6
Diff against the start snapshot: diff --git a/tests/issue_pipeline/test_stage_status.py b/tests/issue_pipeline/test_stage_status.py
index 9fb97922a..1cb628a21 100644
--- a/tests/issue_pipeline/test_stage_status.py
+++ b/tests/issue_pipeline/test_stage_status.py
@@ -91,6 +91,7 @@ VOCAB = {
     "reserved",
     "started",
     "uncertain",
+    "settled",
     "recorded",
     "instructed",
     "acked",
@@ -533,6 +534,25 @@ def test_label_and_comment_make_one_key_and_one_row(
     assert len(list(adir.glob("approval-*.json"))) == 1
 
 
+def test_a_settled_latest_adoption_row_prints_as_settled(
+    monkeypatch, plan_dir: Path, tmp_path: Path
+) -> None:
+    world = World()
+    world.plan_reply(plan_sha(plan_dir))
+    world.comment("approved", T1)
+    adir = tmp_path / "approvals"
+    approval_record.init_dir(adir)
+    approval_record.adopt_create(adir, ISSUE, "plan", T0)
+    approval_record.adopt_mark(adir, ISSUE, "plan", "started", "ctx_1", T0)
+    approval_record.adopt_mark(adir, ISSUE, "plan", "settled", "ctx_1", T1)
+    out = status(world, monkeypatch, plan_dir, "--approvals-dir", str(adir))
+    assert out["adoption_state"] == "settled"
+    # a second round makes the latest adoption row the new reserved one
+    approval_record.adopt_create(adir, ISSUE, "plan", T2)
+    out = status(world, monkeypatch, plan_dir, "--approvals-dir", str(adir))
+    assert out["adoption_state"] == "reserved"
+
+
 def test_plan_changed_after_approval(monkeypatch, plan_dir: Path) -> None:
     world = World()
     world.plan_reply(plan_sha(plan_dir))

Codegraph context
index_state: fresh
checked_at: 2026-12-22T23:08:41Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1626
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1626
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols that are not in the diff (Q2b): this task edits only tests/issue_pipeline/test_stage_status.py; the stage-status verb reads the adoption row through adopt_show in _row_facts (src/superclaude/cli/issue_pipeline/cli.py:714), which needs no source change; VOCAB is asserted by assert_closed (test_stage_status.py:355-377). The green-only exemption of the plan's Constraints applies (the product code exists when this task runs). All of tests/issue_pipeline passes (t6-green.log).
Evidence logs of this task (read-only context for the evidence ACs): /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-230137/artifacts/t6-red.log and t6-green.log (a green-only task has only the green log) in the same folder.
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
