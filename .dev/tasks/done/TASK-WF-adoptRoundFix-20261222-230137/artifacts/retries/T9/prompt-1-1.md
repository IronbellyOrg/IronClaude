c0cb5076eca12518ce03671e070ac92709789ed3
Review one task for spec compliance.

Task brief: ## Task 9: Add the second-round and criterion-3 tests in `test_start_fault.py`

Depends on: Task 5

Edit `tests/issue_pipeline/test_start_fault.py`. Add a test that walks the first handoff record the whole chain to `settled` (`start-reserved`, `coordinator-agent-started`, `cleaned-up`, `settled`, `src/superclaude/cli/issue_pipeline/handoff.py` lines 449 to 454 and 487 to 488; the fixture outcome `ready` cannot settle directly, `handoff.py:483-484`, and the existing helper `_reach_lost_reply` stops at `start-reserved`, `tests/issue_pipeline/test_start_fault.py:66-90`), settles the adoption row, creates a second handoff record with `handoff.create` using a different `claim.started_at` (the handoff id hashes it, `handoff.py:113-118` and `:208`, and a second `create` with the same fields returns `already`, `:432-433`; it is refused `handoff-open` while an older record is open, `:434-435`), and shows `adopt_create` returns `created` for round 2 and the folder lists the round-1 file, the `.r2` file and `lock`. Add a CLI-runner test of the same path through the real `adopt-create` verb. This task is green-only (the CLI task is the runtime-entrypoint witness). All tests use temporary folders.

Acceptance criteria:
- Both new tests pass; `test_a_lost_worker_start_reply_blocks_a_second_start` and `test_recovery_after_a_lost_reply_finds_the_dispatch_and_starts_nothing` stay green.
- The CLI-runner test starts from a settled round 1 and ends with a `created` round 2; an immediate second `adopt-create` of round 2 is refused `uncertain-launch`; after `adopt-mark --state started` with a Dispatch id, a further `adopt-create` is refused `already-started`.
- The first handoff walks the whole chain to `settled` and the second record has a different `claim.started_at`.
- Green log `./artifacts/t9-green.log` exists (green-only, no red run).

Acceptance criterion ids (in source order):
T9.AC1: Both new tests pass; `test_a_lost_worker_start_reply_blocks_a_second_start` and `test_recovery_after_a_lost_reply_finds_the_dispatch_and_starts_nothing` stay green.
T9.AC2: The CLI-runner test starts from a settled round 1 and ends with a `created` round 2; an immediate second `adopt-create` of round 2 is refused `uncertain-launch`; after `adopt-mark --state started` with a Dispatch id, a further `adopt-create` is refused `already-started`.
T9.AC3: The first handoff walks the whole chain to `settled` and the second record has a different `claim.started_at`.
T9.AC4: Green log `./artifacts/t9-green.log` exists (green-only, no red run).
Global constraints: ## Constraints

- Edit only the files named in the tasks. Do not edit `src/superclaude/cli/issue_pipeline/handoff.py`, `release.py`, `claim_status.py`, `approval_line.py`, the watcher's `src/superclaude/cli/issue_watch/record.py`, or the body of `record_create`. No revoke-on-settle, no `round` field on the `adopted` row of `discover`, no round cap, no use of `claimed_at`, and no check that every earlier round is settled (that state is unreachable without a hand edit).
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and `make verify-sync`; stage no file from the dot-claude mirror folder. No new text inside an installed primitive may tell an agent to read a path that starts with `src/superclaude/`.
- Never run `issue-pipeline adopt-*`, `record-*`, `release-worker` or `handoff-create`/`handoff-mark` against the live records under `~/.local/state/superclaude/issue-pipeline`; every test uses a temporary folder (`tmp_path`).
- A launch guard refuses any command line that names the approval-record module file. Run pytest on whole folders only, with `-k` filters, for example `uv run pytest tests/issue_pipeline -q -k "round or settled"` and `uv run pytest tests/skills -q -k "worker_contract or issue_protocol or handoff_agreement"`.
- Red and green logs: tasks that add behaviour write their new tests first, run them before the code change and save that failing output as `./artifacts/t<N>-red.log`; after the change they save the passing output as `./artifacts/t<N>-green.log`. The tasks that only add guard tests for behaviour that already exists when they run (the concurrency task, the crash task, the stage-status vocabulary task, the second-round task and the pending-list task) are green-only: they save only `./artifacts/t<N>-green.log`, because their setup needs the settle transition and the round helpers, so a run on the base tree fails at setup (the move guard `approval_record.py:279-280`, the validity check `approval_record.py:192`), not at the behaviour. The red and green logs of the CLI task are the runtime-entrypoint witness for the closure row: before that task `--state settled` is not a legal choice (`cli.py:130`) and `adopt-create` takes no `--round` (`cli.py:117-123`).
- The troubleshoot status was partial and the hardening closure verdict is blocked (no fix had been run). The independent review of the built change (closure row HC5) is run by the executor's final review and recorded afterwards; it is not a task here.
- The pull request for this work names issue 1626 with `Refs` only.
Start sha: c0cb5076eca12518ce03671e070ac92709789ed3
Diff against the start snapshot: diff --git a/tests/issue_pipeline/test_start_fault.py b/tests/issue_pipeline/test_start_fault.py
index fdbbbe012..1063efc64 100644
--- a/tests/issue_pipeline/test_start_fault.py
+++ b/tests/issue_pipeline/test_start_fault.py
@@ -14,13 +14,16 @@ test-side code: no shipped routine reads that folder.
 
 from __future__ import annotations
 
+import json
 from pathlib import Path
 from typing import Any
 
 import pytest
+from click.testing import CliRunner
 
 from superclaude.cli.issue_pipeline import approval_record as ar
 from superclaude.cli.issue_pipeline import handoff as ho
+from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
 
 ISSUE = 788
 STAGE = "implement"
@@ -177,3 +180,107 @@ def test_recovery_after_a_lost_reply_finds_the_dispatch_and_starts_nothing(
         f"adoption-{ISSUE}-{STAGE}.json",
         "lock",
     ]
+
+
+# --- issue 1626 Task 9: a second round after the first is settled (green-only) ------------------
+
+
+def _settle_first_round(issue_dir: Path, approvals: Path, hid: str) -> None:
+    """Walk the first record H7 to H10: start-reserved, started, cleaned-up, settled."""
+    dispatch = "ctx_788"
+    ho.mark(issue_dir, hid, 1, "start-reserved", RESERVE)
+    ar.adopt_mark(approvals, ISSUE, STAGE, "started", dispatch, T)
+    ho.mark(
+        issue_dir,
+        hid,
+        2,
+        "coordinator-agent-started",
+        {"execution.dispatch_id": dispatch, "execution.run_id": "run_788"},
+    )
+    ho.mark(issue_dir, hid, 3, "cleaned-up")
+    # H10: the adoption row first, then the handoff
+    done = ar.adopt_mark(approvals, ISSUE, STAGE, "settled", dispatch, T)
+    assert (done["result"], done["round"]) == ("marked", 1)
+    final = ho.mark(issue_dir, hid, 4, "settled")
+    assert (final["status"], final["state"]) == ("written", "settled")
+
+
+def test_a_second_handoff_after_a_settled_first_one_reserves_round_2(
+    tmp_path: Path,
+) -> None:
+    issue_dir = tmp_path / "788"
+    approvals = tmp_path / "approvals"
+    ar.init_dir(approvals)
+    first = ho.create(issue_dir, _fields())
+    assert first["status"] == "written"
+    hid = first["handoff_id"]
+    assert ar.adopt_create(approvals, ISSUE, STAGE, T)["round"] == 1
+    _settle_first_round(issue_dir, approvals, hid)
+
+    # a later claim of the same issue and stage: a different claim.started_at gives a
+    # different handoff id (the id hashes it), and a record is only created once the
+    # earlier one is settled
+    later = _fields()
+    later["claim"]["started_at"] = "2026-12-02T10:00:00Z"
+    second = ho.create(issue_dir, later)
+    assert second["status"] == "written" and second["handoff_id"] != hid
+
+    made = ar.adopt_create(approvals, ISSUE, STAGE, T)
+    assert (made["result"], made["round"], made["row"]["round"]) == ("created", 2, 2)
+    assert sorted(p.name for p in approvals.iterdir()) == [
+        f"adoption-{ISSUE}-{STAGE}.json",
+        f"adoption-{ISSUE}-{STAGE}.r2.json",
+        "lock",
+    ]
+    assert ar.adopt_show(approvals, ISSUE, STAGE)["state"] == "reserved"
+
+
+def test_the_adopt_create_verb_opens_round_2_and_still_refuses_the_same_round(
+    tmp_path: Path,
+) -> None:
+    approvals = tmp_path / "approvals"
+    ar.init_dir(approvals)
+    runner = CliRunner()
+    base = [str(approvals), "--issue", str(ISSUE), "--stage", STAGE]
+
+    def run(*args: str):
+        return runner.invoke(issue_pipeline_group, list(args))
+
+    assert json.loads(run("adopt-create", *base).output)["round"] == 1
+    assert (
+        run(
+            "adopt-mark", *base, "--state", "started", "--dispatch-id", "ctx_1"
+        ).exit_code
+        == 0
+    )
+    assert (
+        run(
+            "adopt-mark", *base, "--state", "settled", "--dispatch-id", "ctx_1"
+        ).exit_code
+        == 0
+    )
+
+    second = run("adopt-create", *base)
+    assert second.exit_code == 0
+    assert (
+        json.loads(second.output)["result"],
+        json.loads(second.output)["round"],
+    ) == (
+        "created",
+        2,
+    )
+    again = run("adopt-create", *base)  # round 2 is only reserved
+    assert (again.exit_code, again.output.strip()) == (1, "refused:uncertain-launch")
+    assert (
+        run(
+            "adopt-mark", *base, "--state", "started", "--dispatch-id", "ctx_2"
+        ).exit_code
+        == 0
+    )
+    later = run("adopt-create", *base)  # round 2 is now started
+    assert (later.exit_code, later.output.strip()) == (1, "refused:already-started")
+    assert sorted(p.name for p in approvals.iterdir()) == [
+        f"adoption-{ISSUE}-{STAGE}.json",
+        f"adoption-{ISSUE}-{STAGE}.r2.json",
+        "lock",
+    ]

Codegraph context
index_state: fresh
checked_at: 2026-12-22T23:08:41Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1626
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1626
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols that are not in the diff (Q2b): this task edits only tests/issue_pipeline/test_start_fault.py (imports json, CliRunner and issue_pipeline_group; no source file changes). The green-only exemption of the plan's Constraints applies (the CLI task is the runtime-entrypoint witness). The two existing tests of the file (test_a_lost_worker_start_reply_blocks_a_second_start and test_recovery_after_a_lost_reply_finds_the_dispatch_and_starts_nothing) are unchanged; handoff state moves used by the new test are the real ones (src/superclaude/cli/issue_pipeline/handoff.py:449-454 forward chain, create blocks while a record is not settled at :434-435). All of tests/issue_pipeline passes (t9-green.log).
Evidence logs of this task (read-only context for the evidence ACs): /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-230137/artifacts/t9-red.log and t9-green.log (a green-only task has only the green log) in the same folder.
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
