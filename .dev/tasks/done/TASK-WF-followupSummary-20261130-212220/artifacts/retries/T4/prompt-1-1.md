0ffd6a42d4d98d308bc8da510db10a36fb2f0035
Review one task for spec compliance.

Task brief: ## Task 4: Write the stand-in worker and the fake gateway

Depends on: Task 2

Create `tests/skills/api_error_fake_worker.py` containing (a) a deterministic stand-in worker script run as a subprocess in a pseudo-terminal (`pty.openpty`): it prints the screen from `tests/skills/fixtures/api_error_halt/halt-before.pty`, appends the error record to a transcript file it writes in a temp folder, waits for a line on stdin, and when it receives the retry message appends a user entry and then a new assistant `end_turn` entry (a later timestamp than the error) and prints `claude: OK`; it can be told to fail again instead (second API error) or to stay busy (print the failover screen, never read input); and (b) a small local fake gateway (`http.server` on `127.0.0.1`, port 0) answering Anthropic streaming requests, with a scripted first response of status 500 and body `{"type":"error","error":{"type":"api_error","message":"Scripted recoverable API halt"}}` and a second response that streams a short `OK` message (copy the event shape from `success()` in `.dev/issues/392/e2e/run.py`; do not import that file). The helper exposes the request count so a test can assert a second request happened after the retry message.

Acceptance criteria:
- T4.AC1: Running the stand-in worker alone in a pty prints the halt screen, then, after the retry message is written to its pty, prints `claude: OK` and the transcript file has an assistant entry whose timestamp is after the message's user entry.
- T4.AC2: The fake gateway returns 500 once and 200 afterwards; a direct `urllib` request sequence in a test shows `[500, 200]` and a request count of 2.
- T4.AC3: Neither file opens a network connection beyond `127.0.0.1`, and the dummy credential string is the only secret used.
Global constraints: - Tests and fixtures only. No runtime detector in `src/`, no change to `src/superclaude/cli/observe/`, the ccsession proxy (`src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`) or `tests/unit/test_ccsession_tiers.py`.
- `src/superclaude/core/WORKER-CONTRACT.md` is read by the new tests and is not expected to change. If a run exposes a real gap in row S12 or the `**API-error continuation.**` subsection, fix the contract once there, add the matching pin in `tests/skills/test_worker_contract.py` and keep the unrelated WC-9 text from PR 912 intact.
- The simulated coordinator never types into a real worker session: the only process that receives input is a throwaway local process started by the test.
- Names, docstrings and test output say plainly that this is a simulated coordinator on a simulated clock with a scripted gateway. A scripted OK shows request resumption, not model reasoning.
- Run Python through `uv run` only.
Start sha: 0ffd6a42d4d98d308bc8da510db10a36fb2f0035
Diff against the start snapshot: The task wrote one new untracked file, `tests/skills/api_error_fake_worker.py` (the stand-in worker script, the `PtyWorker` harness class and the `FakeGateway` class; read it from the repository), and, so that its acceptance criteria can be checked by a test, the first six tests of `tests/skills/test_api_error_recovery_run.py` (a new untracked file that Task 5 extends later; only the Task 4 tests are present now). A plain `git diff` against the start snapshot is empty because both files are new and untracked. Tasks 1 to 3 files are inputs.
Orchestrator measurements (parent-run, you may re-run them): `uv run pytest tests/skills/test_api_error_recovery_run.py -v` printed `6 passed in 1.90s` (stand-in worker prints the halt screen then `claude: OK` after the retry message with an assistant transcript entry later than the user entry; fail-again; busy never reads input; fake gateway statuses `[500, 200]` with `message_requests == 2`; count_tokens does not use up the scripted failure; loopback-and-dummy-credential source check); `uv run ruff check tests/skills/` printed `All checks passed!`.
Codegraph context: index_state=fresh checked_at=2026-11-30T21:29:46Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-901 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-901. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the files define new symbols only and change no existing symbol.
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
