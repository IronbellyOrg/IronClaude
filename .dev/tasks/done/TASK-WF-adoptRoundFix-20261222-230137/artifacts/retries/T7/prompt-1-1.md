df8a69de1562a6118fb3e27331b792ad7b6f917d
Review one task for spec compliance.

Task brief: ## Task 7: Add concurrency tests for round 2 in `test_approval_concurrency.py`

Depends on: Task 4

Edit `tests/issue_pipeline/test_approval_concurrency.py`. Add tests: six forked default `adopt_create` calls after round 1 is `settled` give exactly one `created` and five closed refusals of any word (the loser can get `uncertain-launch` or `lock-held`, so the assertion does not name one word; reuse the `_adopt_worker` pattern at line 38). For the two-creator case, hold the `FileStore` lock in the test process while one creator runs so that `lock-held` is certain, or accept `lock-held` or `uncertain-launch` for the loser; `_run` always forks 6 processes (`:49`), so this case does not reuse it as written. Keep the existing exact-count assertion near line 77 (`len(list(d.glob("adoption-*.json"))) == 1`) valid for round-1 cases; the glob also matches `.r2.json`, so the round-2 cases assert a count of 2. This task is green-only.

Acceptance criteria:
- The new tests pass and the existing `test_concurrent_adopt_create_has_one_reserved_winner` and `test_concurrent_record_create_makes_one_row_and_one_winner` stay green.
- The round-2 cases assert exactly two adoption files after one winner.
- Green log `./artifacts/t7-green.log` exists (green-only, no red run).

Acceptance criterion ids (in source order):
T7.AC1: The new tests pass and the existing `test_concurrent_adopt_create_has_one_reserved_winner` and `test_concurrent_record_create_makes_one_row_and_one_winner` stay green.
T7.AC2: The round-2 cases assert exactly two adoption files after one winner.
T7.AC3: Green log `./artifacts/t7-green.log` exists (green-only, no red run).
Global constraints: ## Constraints

- Edit only the files named in the tasks. Do not edit `src/superclaude/cli/issue_pipeline/handoff.py`, `release.py`, `claim_status.py`, `approval_line.py`, the watcher's `src/superclaude/cli/issue_watch/record.py`, or the body of `record_create`. No revoke-on-settle, no `round` field on the `adopted` row of `discover`, no round cap, no use of `claimed_at`, and no check that every earlier round is settled (that state is unreachable without a hand edit).
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and `make verify-sync`; stage no file from the dot-claude mirror folder. No new text inside an installed primitive may tell an agent to read a path that starts with `src/superclaude/`.
- Never run `issue-pipeline adopt-*`, `record-*`, `release-worker` or `handoff-create`/`handoff-mark` against the live records under `~/.local/state/superclaude/issue-pipeline`; every test uses a temporary folder (`tmp_path`).
- A launch guard refuses any command line that names the approval-record module file. Run pytest on whole folders only, with `-k` filters, for example `uv run pytest tests/issue_pipeline -q -k "round or settled"` and `uv run pytest tests/skills -q -k "worker_contract or issue_protocol or handoff_agreement"`.
- Red and green logs: tasks that add behaviour write their new tests first, run them before the code change and save that failing output as `./artifacts/t<N>-red.log`; after the change they save the passing output as `./artifacts/t<N>-green.log`. The tasks that only add guard tests for behaviour that already exists when they run (the concurrency task, the crash task, the stage-status vocabulary task, the second-round task and the pending-list task) are green-only: they save only `./artifacts/t<N>-green.log`, because their setup needs the settle transition and the round helpers, so a run on the base tree fails at setup (the move guard `approval_record.py:279-280`, the validity check `approval_record.py:192`), not at the behaviour. The red and green logs of the CLI task are the runtime-entrypoint witness for the closure row: before that task `--state settled` is not a legal choice (`cli.py:130`) and `adopt-create` takes no `--round` (`cli.py:117-123`).
- The troubleshoot status was partial and the hardening closure verdict is blocked (no fix had been run). The independent review of the built change (closure row HC5) is run by the executor's final review and recorded afterwards; it is not a task here.
- The pull request for this work names issue 1626 with `Refs` only.
Start sha: df8a69de1562a6118fb3e27331b792ad7b6f917d
Diff against the start snapshot: diff --git a/tests/issue_pipeline/test_approval_concurrency.py b/tests/issue_pipeline/test_approval_concurrency.py
index 6fc87033c..30cf138a3 100644
--- a/tests/issue_pipeline/test_approval_concurrency.py
+++ b/tests/issue_pipeline/test_approval_concurrency.py
@@ -7,6 +7,7 @@ import time
 from pathlib import Path
 
 from superclaude.cli.issue_pipeline import approval_record as ar
+from superclaude.cli.issue_watch.record import FileStore
 
 H = "0123456789abcdef" * 4
 T = "2026-11-16T10:00:00Z"
@@ -76,3 +77,61 @@ def test_concurrent_adopt_create_has_one_reserved_winner(tmp_path: Path) -> None
     assert all(r in ("created", "uncertain-launch", "lock-held") for r in results)
     assert len(list(d.glob("adoption-*.json"))) == 1
     assert ar.adopt_show(d, 9, "plan")["state"] == "reserved"
+
+
+# --- issue 1626 Task 7: round 2 (green-only: the settle step and the round helpers exist) ----
+
+
+def _settled_round_1(d: Path) -> None:
+    ar.init_dir(d)
+    ar.adopt_create(d, 9, "plan", T)
+    ar.adopt_mark(d, 9, "plan", "started", "ctx_1", T)
+    ar.adopt_mark(d, 9, "plan", "settled", "ctx_1", T)
+
+
+def _one_creator(directory: str, out) -> None:
+    try:
+        out.put(ar.adopt_create(directory, 9, "plan", T)["result"])
+    except ar.ApprovalError as exc:
+        out.put(exc.reason)
+
+
+def test_six_concurrent_default_creators_after_round_1_is_settled_make_one_round_2(
+    tmp_path: Path,
+) -> None:
+    d = tmp_path / "c"
+    _settled_round_1(d)
+    results = _run(_adopt_worker, lambda n, s, o: (str(d), s, o))
+    assert results.count("created") == 1
+    # the five losers get a closed refusal; which word depends on who holds the lock
+    # when they arrive (uncertain-launch or lock-held), so no one word is asserted
+    refusals = [r for r in results if r != "created"]
+    assert len(refusals) == 5
+    assert all(isinstance(r, str) and r for r in refusals)
+    # round 1 and round 2 only: exactly two adoption files after one winner
+    assert len(list(d.glob("adoption-*.json"))) == 2
+    row = ar.adopt_show(d, 9, "plan")
+    assert (row["round"], row["state"]) == (2, "reserved")
+
+
+def test_a_creator_that_meets_a_held_lock_is_lock_held_and_the_next_one_wins(
+    tmp_path: Path,
+) -> None:
+    d = tmp_path / "d"
+    _settled_round_1(d)
+    ctx = mp.get_context("fork")
+    with FileStore(d).lock():  # held here, so the creator below can only get lock-held
+        out = ctx.Queue()
+        p = ctx.Process(target=_one_creator, args=(str(d), out))
+        p.start()
+        assert out.get(timeout=30) == "lock-held"
+        p.join(timeout=30)
+        assert p.exitcode == 0
+    assert len(list(d.glob("adoption-*.json"))) == 1  # no round 2 yet
+    out = ctx.Queue()
+    p = ctx.Process(target=_one_creator, args=(str(d), out))
+    p.start()
+    assert out.get(timeout=30) == "created"
+    p.join(timeout=30)
+    assert p.exitcode == 0
+    assert len(list(d.glob("adoption-*.json"))) == 2

Codegraph context
index_state: fresh
checked_at: 2026-12-22T23:08:41Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1626
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1626
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols that are not in the diff (Q2b): this task edits only tests/issue_pipeline/test_approval_concurrency.py (and imports FileStore from src/superclaude/cli/issue_watch/record.py, the same lock the helper uses); no source file changes. The green-only exemption of the plan's Constraints applies (the settle step and the round helpers exist when the task runs). The new tests ran five times in a row without a failure and all of tests/issue_pipeline passes (t7-green.log).
Evidence logs of this task (read-only context for the evidence ACs): /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-230137/artifacts/t7-red.log and t7-green.log (a green-only task has only the green log) in the same folder.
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
