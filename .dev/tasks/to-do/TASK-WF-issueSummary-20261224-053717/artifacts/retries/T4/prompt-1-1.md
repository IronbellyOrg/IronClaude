0a4bd384e6eba7b59d4681c380f4a35a6d4d13e4
Review one task for spec compliance.

Task brief: ## Task 4: Print one warning line in `engine status` after an hour degraded (F3)

Covers: REQ-1735005

In `src/superclaude/cli/engine/state.py` give `ModuleState` an optional `degraded_since: str | None = None` (no schema version change, so older records still read). `finish_attempt` sets it only when an attempt ends `degraded` and none is set, and clears it on `success`; a `failed` attempt, `start_attempt` and `interrupt_leftover` keep an existing value and never start one (F3). A failed attempt continues the stretch because the module still has not worked, and clearing on failure would hide a long degraded stretch (R1:N1). `_problem` refuses a value that is neither null nor a time. In `src/superclaude/cli/engine/cli.py`, `_status` adds `warning` to a tick module's row when `degraded_since` is 3600 seconds old or more, and `_echo_rows` prints it as one line of its own that starts `WARNING:` and names the module, the time it started, `no successful run since` that time (R1:N1), the whole minutes and the reason code (`reason_code=none recorded` when the record holds none, R2:F6). The threshold is a constant. No new job, model, setting or message is added.

Dependents that must keep working: `engine/worker.py` (calls `start_attempt`, `finish_attempt`, `interrupt_leftover`) and `_workspace_status` in `engine/cli.py`, which prints through `_echo_rows`.

Acceptance criteria:
- A module degraded for 3600 seconds or more gets exactly one `WARNING:` line per `engine status` run, in the text output and as `warning` in `--json`; at 3599 seconds there is none; after one success there is none and a later degraded stretch counts from its own start (`tests/engine/test_cli.py`, `tests/engine/test_state_record.py`).
- A change of reason code between two degraded attempts keeps the start time; a record without `degraded_since` reads as before; failed, interrupted and running attempts keep an existing value and start none (F3).
- `uv run pytest tests/engine tests/asks tests/coord_watch` passes.
- Start state: none, launch path unchanged: src/superclaude/cli/engine/cli.py:257

AC ids:
T4.AC1 = A module degraded for 3600 seconds or more gets exactly one `WARNING:` line per `engine status` run, in the text output and as `warning` in `--json`; at 3599 seconds there is none; after one success there is none and a later degraded stretch counts from its own start (`tests/engine/test_cli.py`, `tests/engine/test_state_record.py`).
T4.AC2 = A change of reason code between two degraded attempts keeps the start time; a record without `degraded_since` reads as before; failed, interrupted and running attempts keep an existing value and start none (F3).
T4.AC3 = `uv run pytest tests/engine tests/asks tests/coord_watch` passes.
T4.AC4 = Start state: none, launch path unchanged: src/superclaude/cli/engine/cli.py:257
Explicit task instruction from the coordinator: tests cover the warning texts 'no successful run since' and 'reason_code=none recorded'.
Global constraints: - Coordinator direction of 2026-12-24, given with the request, word for word: "Keep the change small: one shared read of all pages of run-list (limit 100 plus nextCursor, with a bound on the pages), used by coord_watch/target.py (both engine modules look the Run up there), asks/relay.py, sweep/module.py and sweep/ledger.py; the policies allow exactly that argv."
- Coordinator direction, word for word: "Tests: the coordinator Run on the second page; a page that cannot be read is unreadable, never missing; two matching Runs on different pages are ambiguous."
- Coordinator direction, word for word: "One visible line when a module has been degraded for an hour or more. No new job, no model, no new setting."
- Coordinator direction, word for word: "Do not turn the old Orca automation ironclaude-ask-net back on."
- The pull request description (written at submit time) says how to see that the check works again after the checkout that cron runs is updated: `superclaude engine status --root <that checkout>` shows `asks` and `coord_watch` without `run_mismatch`.
- No Orca command is run against the real host by the tests; every Orca reply is faked.
- The test runs include `tests/coord_watch`, `tests/engine`, `tests/asks`, `tests/sweep`, `tests/run_ledger`, `tests/lifecycle` and `tests/cli`.
Start sha: 0a4bd384e6eba7b59d4681c380f4a35a6d4d13e4
Diff against the start snapshot: read the whole file /tmp/ic-1735-T4.diff (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1735)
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
