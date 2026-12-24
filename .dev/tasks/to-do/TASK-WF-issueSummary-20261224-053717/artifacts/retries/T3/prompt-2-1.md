c449e0531e0e9b6ddac48bb7a100b90c86dc0470
Review one task for spec compliance.

Task brief: ## Task 3: Use the shared read in the Run ledger

Depends on: Task 2

Covers: REQ-1735002, REQ-1735003

In `src/superclaude/cli/sweep/ledger.py`, `build_ledger` reads Runs with `read_run_list(runner)` and turns `RunListError`, a missing Orca binary and a timeout into `OrcaFailure` with the same `orca-failure:` wording `_call` uses. In `src/superclaude/cli/sweep/module.py`, replace the bare `run-list` template of `RUN_LEDGER_ORCA` with the two templates of `RUN_LIST`. The only other dependent of `build_ledger` is `ledger_command` in the same file.

Acceptance criteria:
- `build_ledger` over a two-page fake lists the Runs of both pages (`orca.runs_listed` counts them), and a second page that cannot be read raises `OrcaFailure` so the old ledger file is kept (`tests/run_ledger/test_build.py`).
- `RUN_LEDGER_ORCA` accepts exactly the two new `run-list` argv and rejects the bare one (`tests/engine/test_allowlist_sweep.py`); `test_callsite_inventory.py` and `test_callsite_static.py` are updated for the call that left `ledger.py`.
- `uv run pytest tests/run_ledger tests/engine tests/sweep` passes.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/ledger.py:642

AC ids:
T3.AC1 = `build_ledger` over a two-page fake lists the Runs of both pages (`orca.runs_listed` counts them), and a second page that cannot be read raises `OrcaFailure` so the old ledger file is kept (`tests/run_ledger/test_build.py`).
T3.AC2 = `RUN_LEDGER_ORCA` accepts exactly the two new `run-list` argv and rejects the bare one (`tests/engine/test_allowlist_sweep.py`); `test_callsite_inventory.py` and `test_callsite_static.py` are updated for the call that left `ledger.py`.
T3.AC3 = `uv run pytest tests/run_ledger tests/engine tests/sweep` passes.
T3.AC4 = Start state: none, launch path unchanged: src/superclaude/cli/sweep/ledger.py:642
Global constraints: - Coordinator direction of 2026-12-24, given with the request, word for word: "Keep the change small: one shared read of all pages of run-list (limit 100 plus nextCursor, with a bound on the pages), used by coord_watch/target.py (both engine modules look the Run up there), asks/relay.py, sweep/module.py and sweep/ledger.py; the policies allow exactly that argv."
- Coordinator direction, word for word: "Tests: the coordinator Run on the second page; a page that cannot be read is unreadable, never missing; two matching Runs on different pages are ambiguous."
- Coordinator direction, word for word: "One visible line when a module has been degraded for an hour or more. No new job, no model, no new setting."
- Coordinator direction, word for word: "Do not turn the old Orca automation ironclaude-ask-net back on."
- The pull request description (written at submit time) says how to see that the check works again after the checkout that cron runs is updated: `superclaude engine status --root <that checkout>` shows `asks` and `coord_watch` without `run_mismatch`.
- No Orca command is run against the real host by the tests; every Orca reply is faked.
- The test runs include `tests/coord_watch`, `tests/engine`, `tests/asks`, `tests/sweep`, `tests/run_ledger`, `tests/lifecycle` and `tests/cli`.
Start sha: c449e0531e0e9b6ddac48bb7a100b90c86dc0470
Diff against the start snapshot: read the whole file /tmp/ic-1735-T3.diff (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1735)
Delta diff from the previous reviewed tree (empty on the first review): read the file /tmp/ic-1735-T3-delta.diff
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/sweep/ledger.py:344 anchor="turns `RunListError`, a missing Orca binary and a timeout into `OrcaFailure` with the same `orca-failure:` wording `_call` uses" chk=n,n,n,y family=run-list-failure-wording fix=In `_fetch_runs` only, give a non-zero exit the `_call` form (`orca ` before the command and `({_ORCA_HINT}?)` after the exit code), put `orca ` before the command in the other reply errors, and assert the hint in the `exit` case of `test_orca_failure_raises`. Leave the shared `RunListError` texts alone, because `tests/lifecycle/test_launch_paths.py:429` pins one. covers="with the same `orca-failure:` wording `_call` uses" first=A1 origin=new: On a non-zero exit the new code drops the "orca not found or Orca app not running?" hint that _call gives, and docs/user-guide/run-ledger.md:67 tells the person to expect it.
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/sweep/ledger.py:333 anchor=src/superclaude/cli/sweep/ledger.py:259 chk=n,y,n,n family=run-list-failure-wording fix=The F1.1 fix makes the sentence true; no separate edit is needed. covers="with the same `orca-failure:` wording `_call` uses" first=A1 origin=new: The docstring says failures are OrcaFailure as _call words them, which is false for a non-zero exit.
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
