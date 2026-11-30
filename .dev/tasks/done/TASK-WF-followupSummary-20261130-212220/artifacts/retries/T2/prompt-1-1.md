221680f5d5cf70f7c018bca9724da2fd81f1b3e9
Review one task for spec compliance.

Task brief: ## Task 2: Write the simulated coordinator helper

Depends on: Task 1

Create `tests/skills/api_error_coordinator_sim.py`, a test-side helper (not under `src/`). It holds: a `Constants` loader that reads the numbers and the retry message from `src/superclaude/core/WORKER-CONTRACT.md` through a module-level path that defaults to `src/superclaude/core/WORKER-CONTRACT.md` and can be pointed at a tmp copy, the same convention as `CONTRACT_PATH` in `tests/skills/test_worker_contract.py`: deadline W floor of 10 minutes, the sweep spacing of at most 5 minutes, the transcript age of 5 minutes, the 15-minute no-progress report deadline, the L2 allowance (1 per incident, 2 per lineage) and the fenced retry message under `**API-error continuation.**`. It also holds `classify(screen_text, transcript_lines, now, last_semantic_progress, ask_pending, worker_done_in_final_turn)`, returning a state (`S12`, `S3-no-api-error`, `S11-unknown`, `busy`, `person-prompt`) plus `send_allowed` and the list of reasons. `classify` first reduces `screen_text` (a raw capture or the live pty buffer) to the current screen with `current_screen(raw)` (F1): a small standard-library handler replays the byte stream, applies clear-screen, erase-line and cursor-movement sequences and returns the final frame, so frames the CLI later erased are never searched. `S12` needs all of: the latest completed transcript turn is a synthetic assistant record with `isApiErrorMessage: true`; the last transcript entry is at least 5 minutes old; at least W has passed since the last semantic progress; the screen shows an empty prompt with no interrupt indicator (`esc to interrupt`), no thinking/streaming line and no permission or person prompt; no `system/api_retry` record after the error; no pending ask and no `worker_done` in the final turn. Anything stale or unknown returns `S11-unknown` with `send_allowed` false. It also holds a `Coordinator` class with a simulated clock that runs a sweep at most every 5 minutes, writes a run-notes line (incident id from the error record's uuid, Task ID, Dispatch ID, lineage, evidence times, send intent, spent allowance) to a file BEFORE sending and refuses to send if that write fails, rechecks `classify` immediately before the send, sends the retry message once through a caller-supplied `send(text)` callable, appends the receipt or `unknown` afterwards, never refunds the allowance, and reports through an `l5_reports` list on repeated error, no progress by 15 minutes after the last semantic progress, or an exhausted allowance. It never sends a second message for the same incident.

Acceptance criteria:
- T2.AC1: The module imports under pytest from `tests/skills/` using only the standard library and `pytest`.
- T2.AC2: `Constants` values equal the contract text: W floor 10, sweep 5, transcript age 5, report deadline 15, and the message template equals the fenced block (the `Coordinator` replaces `<incident>` with the error record's uuid before sending, F3) under `**API-error continuation.**` in `src/superclaude/core/WORKER-CONTRACT.md`.
- T2.AC3: `Coordinator` writes the run-notes line before `send` is called (the unit test of Task 3 checks the order) and does not call `send` when the notes write raises.
- T2.AC4: `current_screen` on `halt-before.pty` yields a screen with the `API Error` block, an empty prompt and no `esc to interrupt`, and on `failover-inflight.pty` yields a screen that still shows `esc to interrupt` (F1).
Global constraints: - Tests and fixtures only. No runtime detector in `src/`, no change to `src/superclaude/cli/observe/`, the ccsession proxy (`src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`) or `tests/unit/test_ccsession_tiers.py`.
- `src/superclaude/core/WORKER-CONTRACT.md` is read by the new tests and is not expected to change. If a run exposes a real gap in row S12 or the `**API-error continuation.**` subsection, fix the contract once there, add the matching pin in `tests/skills/test_worker_contract.py` and keep the unrelated WC-9 text from PR 912 intact.
- The simulated coordinator never types into a real worker session: the only process that receives input is a throwaway local process started by the test.
- Names, docstrings and test output say plainly that this is a simulated coordinator on a simulated clock with a scripted gateway. A scripted OK shows request resumption, not model reasoning.
- Run Python through `uv run` only.
Start sha: 221680f5d5cf70f7c018bca9724da2fd81f1b3e9
Diff against the start snapshot: The task wrote one new untracked file, `tests/skills/api_error_coordinator_sim.py` (about 430 lines; it is a real file on disk, read it from the repository; a `git diff` against the start snapshot is empty because the file is untracked and new). Task 1's fixtures at `tests/skills/fixtures/api_error_halt/` are an input, not part of this review.
Orchestrator measurements from a scratch run (parent-run, not saved in the repo; you may re-run equivalents with `uv run --no-project python` after `sys.path.insert(0, "tests/skills")`):
- `load_constants()` returned w_floor_min=10, sweep_min=5, transcript_age_min=5, report_deadline_min=15, l2_per_incident=1, l2_per_lineage=2 and a message_template equal to the fenced block under `**API-error continuation.**` (it still contains `<incident>`).
- `current_screen(halt-before.pty)` printed a final frame ending `error: API Error: 500 Scripted recoverable API halt. ...`, `Resend your message to try again`, `$` and contained no `esc to interrupt`; `current_screen(failover-inflight.pty)` printed a final frame containing `Perambulating…` and `auto mode on (shift+tab to cycle)  ·  esc to interrupt`.
- `classify(halt-before.pty, halt transcript truncated at line 11, now = error time + m minutes)` returned `not-due` for m = 0, 5, 9 and `S12` (send_allowed true) for m = 10 and 15. `classify(failover-inflight.pty, failover transcript, +30 min)` returned `busy`.
The task does not itself add tests; the Task 3 and Task 5 tests exercise the helper later. Extras (lint) have not run yet.
Codegraph context: index_state=fresh checked_at=2026-11-30T21:29:46Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-901 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-901. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the file defines new symbols only and no existing symbol changed.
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
