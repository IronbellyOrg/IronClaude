07e357213af68f4f5a53a68ce5bfead76a316a15
Review one task for spec compliance.

Task brief: ## Task 1: Date the Runs for which Orca sends no time

The 7-day cutoff (`entry_recent`, `src/superclaude/cli/sweep/ledger.py`) never fires today: Orca's Run and Task rows carry no time, so the ledger writes no `last_active_at` and old Runs stay forever. Fix it where the ledger is built (`build_ledger`, same file). The cutoff itself does not change.

For a Run that `decide` keeps and that got no `last_active_at` from Orca's times:

- Fetch its worker rows (`_fetch_workers`) if the build has not fetched them already. `decide` still receives only the rows it receives today, so no Run gains or loses a reason.
- Store `state`, a fingerprint of its Task ids and statuses and its Dispatch ids, states and outcomes (liveness is left out, it flips on its own).
- Liveness and outcome are top-level `liveness` and `outcome` on a concise worker row, `projection.liveness.verdict` and `projection.outcome` on a full row; a row without an outcome is not running (R2:R2).
- A worker that is live (liveness `live` and outcome `in_progress`): `last_active_at` is the build time. The entry records `live_workers: true` when a worker is running: outcome `in_progress` and liveness not `exited` (R2:B4).
- The next two rules use a previous entry only when it has a `state` and a readable `last_active_at`; without them it is first sight (R2:B3).
- Else the previous ledger entry has the same `state`: keep its `last_active_at`.
- Else the previous entry has a different `state`: the build time, because something changed.
- Else the previous ledger was built with this rule and has no entry for the Run: the build time. Every build writes a top-level `dating: 1` to mark this (R2:B2).
- Else (first sight): one `worker-show --json --full` of the newest Dispatch (the first row) and the later of `dispatchedAt` and `completedAt`, whichever exists. With no Dispatch, a failed call or no readable time, use the build time.

A failed `worker-list` among those this task adds does not abort the build: the Run keeps Orca's date, else the previous entry's `last_active_at` and `state`, else gets the build time (R2:R3).

Also check a Run that `decide` keeps whose Orca time is older than the cutoff: fetch its worker rows too, without passing them to `decide`, and apply only the rule above for live and running workers (R2:Q1).

Add that `worker-show` form to `RUN_LEDGER_ORCA` (`src/superclaude/cli/sweep/module.py`), with a `<dispatch>` placeholder that matches `DISPATCH_ID_RE`; keep the two-name import limit of `ledger.py` on `probes`. Only the two times of that reply are kept.

T1.AC1: Tests in `tests/run_ledger/` with a fake Orca that sends no times cover: first sight of a Run whose newest Dispatch is 10 days old (dated 10 days back, left out by `entry_recent`); a second build with no change (same date, no `worker-show`); a changed Task or worker (dated now); a live worker in an old Run (dated now, R2:B4); a failed `worker-show` (kept); a newest Dispatch with `dispatchedAt` only; a Run missing from a marked previous ledger, dated now (R2:B2); a previous ledger without `state`, dated as first sight (R2:B3); a live worker read from `tests/sweep/fixtures/live-worker-list-concise.json` (R2:R2); a failed added `worker-list`, build succeeds (R2:R3); an old Orca time with a live worker, dated now (R2:Q1). The first case fails before the change.
T1.AC2: `test_workers_not_fetched_for_runs_already_in` is updated to the Runs now fetched (R2:Q1); it and the other tests of `tests/run_ledger/` and `tests/engine/test_allowlist_sweep.py`, `tests/engine/test_callsite_static.py`, `tests/engine/test_callsite_inventory.py` pass.
T1.AC3: `docs/user-guide/run-ledger.md` says how a Run without Orca times is dated, and that a Run left out this way drops its open blocked questions and frozen-plan marks from the report and that sessions in still existing worktrees can return as rows built from their logs. `docs/developer-guide/sweep-engine.md` names the dating rule where it describes the cutoff.
T1.AC4: Start state: none, launch path unchanged: src/superclaude/cli/sweep/ledger.py:660
Global constraints: ## Constraints

- Do item 7 (Tasks 1 and 2) first. It must be merged before the next release.
- Add no new sweep class.
- A worker that waits for its own background jobs or helpers is never shown as waiting because its turn ended. When the log cannot show that nothing is pending, today's 45 minute rule applies.
- Run only the affected test files while building; run the full suite once, right before the commit.
- No paid or live model tests. Do not run `superclaude install` and copy nothing into `~/.claude`.
- Edit under `src/` only, never `.claude/`.
Start sha: 07e357213af68f4f5a53a68ce5bfead76a316a15
Diff against the start snapshot: the full diff is in the file /tmp/impl-1699/T1.diff (470 lines); read all of it. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1699.
Codegraph context
index_state: fresh; checked_at: 2026-12-24T20:30:16Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1699; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1699
call codegraph only when index_state: fresh, never to widen scope
Q2b found no dependent outside the diff that the change breaks.
Delta diff from the previous reviewed tree (empty on the first review): the delta diff is in the file /tmp/impl-1699/T1.delta2.diff; read all of it.
Earlier blocking findings of this start (empty on the first review): F1.2 sev=blocking trigger=B2 ac=T1.AC3 at=docs/user-guide/run-ledger.md:19 anchor=src/superclaude/cli/sweep/ledger.py:440 chk=n,y,n,n family=doc-first-sight fix=Say that the newest-Dispatch time is used only when there is no usable earlier record and the Run is not simply missing from a ledger already built this way; narrow the same phrase at ledger.py:489 and module.py:399. first=A1 origin=new: The guide says a Run "seen for the first time" takes its newest Dispatch's time. A new Run that is missing from a previous ledger built this way is dated with the build time instead, and `worker-show` is not called.
Saved-probe re-check hit locations (may be empty): docs/user-guide/run-ledger.md:11, docs/user-guide/run-ledger.md:19, docs/developer-guide/sweep-engine.md:107, src/superclaude/cli/sweep/ledger.py:373, src/superclaude/cli/sweep/ledger.py:442, src/superclaude/cli/sweep/ledger.py:516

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
