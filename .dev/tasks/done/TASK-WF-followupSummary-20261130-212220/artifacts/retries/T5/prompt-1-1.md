03db7f3aaa52db2155284c453369f8dee3d29ef0
Review one task for spec compliance.

Task brief: ## Task 5: Add the recoverable-error run test

Depends on: Task 3, Task 4

Create `tests/skills/test_api_error_recovery_run.py`. Stand-in worker tests (always run): start the stand-in worker in a pty with the halt scenario, run `Coordinator` sweeps on the simulated clock against the worker's live transcript file and screen buffer (read from the pty master), assert detection, assert the run-notes line precedes the one typed send through the pty, assert the message equals the contract's fenced text with `<incident>` replaced by the incident id (the error record's uuid) and no `<incident>` remains (F3), then assert progress is observed at a later sweep from a new assistant transcript entry after the message (acceptance of input alone is not progress) and that `l5_reports` stays empty. Further stand-in tests: after the one message the worker fails again, so the coordinator sends nothing more and `l5_reports` has one entry naming repeated error; the busy scenario sends nothing for 30 simulated minutes; a worker whose screen shows a permission prompt gets no input; a second incident without substantive resumed work in between cannot reset the allowance. Real CLI test: when `shutil.which("claude")` finds the binary, start `claude` with `--bare`, dummy credentials, `ANTHROPIC_BASE_URL` set to the fake gateway, `CLAUDE_CODE_MAX_RETRIES=0`, `CLAUDE_CODE_FORCE_SESSION_PERSISTENCE=1`, a temporary `CLAUDE_CONFIG_DIR` and working folder, passing the first request as a launch argument and answering the first-run prompts as `.dev/issues/901/evidence/screen_probe.py` does (test-setup input, allowed) (F2); wait for the real `API Error` screen and the transcript error record (`isApiErrorMessage: true`), let `Coordinator` classify the live screen and transcript with the simulated clock advanced past W, send the retry message once, and assert the gateway saw a second request and the transcript shows a new assistant `end_turn` entry. Skip with the reason `claude CLI not installed` when the binary is absent. Mark the test module docstring: simulated coordinator, scripted gateway, not a live production recovery.

Acceptance criteria:
- T5.AC1: `uv run pytest tests/skills/test_api_error_recovery_run.py -v -s` passes; the stand-in tests run with no `claude` binary, and the real CLI test either passes or is reported skipped with the stated reason.
- T5.AC2: The test output prints the sequence detect, record, send, observe-progress with simulated minutes and the gateway request count, taken from the run.
- T5.AC3: Each of these tests fails when its protection is removed: a mutation that skips the run-notes write, one that allows a second send, and one that treats input acceptance as progress each make a named test fail (one negative-control test per veto, using a monkeypatched `Coordinator` method).
- T5.AC4: The real CLI case receives no coordinator input (the retry message or anything `Coordinator` sends) before `classify` returns `S12`; the first-run answers are allowed setup input (F2); the pty process is the only receiver of input.
Global constraints: - Tests and fixtures only. No runtime detector in `src/`, no change to `src/superclaude/cli/observe/`, the ccsession proxy (`src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`) or `tests/unit/test_ccsession_tiers.py`.
- `src/superclaude/core/WORKER-CONTRACT.md` is read by the new tests and is not expected to change. If a run exposes a real gap in row S12 or the `**API-error continuation.**` subsection, fix the contract once there, add the matching pin in `tests/skills/test_worker_contract.py` and keep the unrelated WC-9 text from PR 912 intact.
- The simulated coordinator never types into a real worker session: the only process that receives input is a throwaway local process started by the test.
- Names, docstrings and test output say plainly that this is a simulated coordinator on a simulated clock with a scripted gateway. A scripted OK shows request resumption, not model reasoning.
- Run Python through `uv run` only.
Start sha: 03db7f3aaa52db2155284c453369f8dee3d29ef0
Diff against the start snapshot: The task edited two untracked files under `tests/skills/` (a plain `git diff` shows nothing because they are untracked): it extended `test_api_error_recovery_run.py` (Task 4 had created it with 6 tests; it now has 15) and changed `api_error_fake_worker.py` (an optional gateway URL so the stand-in worker makes its start-up request and its post-message request to the scripted gateway, and the gateway's status decides whether it resumes). The delta against the start snapshot is the file `/tmp/wf901/T5-delta.diff` (read it); read the files themselves from the repository.
Orchestrator measurements (parent-run, you may re-run them): `uv run pytest tests/skills/test_api_error_recovery_run.py tests/skills/test_api_error_detection_run.py -q` printed `43 passed in 15.3s` on three repeated runs (the installed `claude` is 2.1.332, so the real-CLI test ran and passed); `uv run pytest tests/skills/test_api_error_recovery_run.py -v -s -k detect_record_send` printed the sweep log plus `detect +10 min -> record intent in run notes -> send once (+10 min) -> observe progress +15 min | gateway message requests: 2 | simulated coordinator, scripted gateway`; the real-CLI test printed `REAL CLI (simulated coordinator, scripted gateway): detect +10 min -> send once -> observe progress +15 min | gateway message requests: 2`; `uv run ruff check tests/skills/` printed `All checks passed!`.
Codegraph context: index_state=fresh checked_at=2026-11-30T21:29:46Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-901 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-901. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the worker file's `_worker_main` and `PtyWorker.__init__` gained an optional argument; their only callers are in `tests/skills/test_api_error_recovery_run.py`.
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
