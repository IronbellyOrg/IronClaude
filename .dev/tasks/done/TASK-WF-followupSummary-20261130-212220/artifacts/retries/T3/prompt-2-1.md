9a6cac81374d396bc204db7d83d28f41c7c0d686
Review one task for spec compliance.

Task brief: ## Task 3: Add the detection-run test

Depends on: Task 2

Create `tests/skills/test_api_error_detection_run.py`, which feeds the fixtures of Task 1 to `Coordinator` on a simulated clock starting at the error record's timestamp (`2026-11-28T21:51:43.450Z`, line 11 of the halt transcript) and prints the run: each sweep time, the deadline arithmetic (last progress plus W, transcript age) and the detection time. Cases: the halt fixtures (`halt-before.pty` with the halt transcript truncated at the error record) are detected at the first sweep at or after 10 minutes and the test asserts detection is no later than 15 minutes after the error, which is the stated meaning of "within minutes"; at the sweeps before that, no send happens. Negative cases, each asserting no send and a named reason: `failover-inflight.pty` with the failover transcript (busy, interrupt indicator, no error record); the halt screen with the error record removed (empty prompt alone); an old error followed by a later completed assistant turn; a `system/api_retry` record after the error; a pending ask; a person or permission prompt on screen; a screen with an interrupt indicator but an error record in the transcript; stale evidence (transcript age under 5 minutes, or less than W since progress). Run with `-s` shows the printed arithmetic; the test also writes the printed lines to the pytest `tmp_path` and asserts they contain the detection minute.

Acceptance criteria:
- T3.AC1: `uv run pytest tests/skills/test_api_error_detection_run.py -v -s` passes and prints a line of the form `detected at +10 min after the error (first sweep at or after W=10)` taken from the run, not typed into the test.
- T3.AC2: Each negative case in the list above is its own test function and asserts `send_allowed` is false and no `send` call happened.
- T3.AC3: A test that sets the evidence age to under 5 minutes proves detection waits for the next sweep, so the 10-minute and 15-minute bounds are exercised, not just asserted.
Global constraints: - Tests and fixtures only. No runtime detector in `src/`, no change to `src/superclaude/cli/observe/`, the ccsession proxy (`src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`) or `tests/unit/test_ccsession_tiers.py`.
- `src/superclaude/core/WORKER-CONTRACT.md` is read by the new tests and is not expected to change. If a run exposes a real gap in row S12 or the `**API-error continuation.**` subsection, fix the contract once there, add the matching pin in `tests/skills/test_worker_contract.py` and keep the unrelated WC-9 text from PR 912 intact.
- The simulated coordinator never types into a real worker session: the only process that receives input is a throwaway local process started by the test.
- Names, docstrings and test output say plainly that this is a simulated coordinator on a simulated clock with a scripted gateway. A scripted OK shows request resumption, not model reasoning.
- Run Python through `uv run` only.
Start sha: 9a6cac81374d396bc204db7d83d28f41c7c0d686
Diff against the start snapshot: The task wrote one new untracked file, `tests/skills/test_api_error_detection_run.py` (about 28 tests; read it from the repository), and edited the Task 2 helper `tests/skills/api_error_coordinator_sim.py` (untracked; the delta of the helper against the start snapshot is the file `/tmp/wf901/T3-helper.diff`). Task 1's fixtures are an input. The fix pass after the first review changed only the test file: `assert_silent` and the other negative tests now assert `send_allowed` is false next to `sent == []`; the empty-prompt case now uses the halt transcript minus the error record; two separate stale-evidence negative tests were added.
Orchestrator measurements (parent-run, you may re-run them): `uv run pytest tests/skills/test_api_error_detection_run.py tests/skills/test_worker_contract.py -q` printed `836 passed`; `uv run ruff check tests/skills/` printed `All checks passed!`; `grep -c send_allowed tests/skills/test_api_error_detection_run.py` printed 8 (it was 0 before the fix).
Codegraph context: index_state=fresh checked_at=2026-11-30T21:29:46Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-901 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-901. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: only test functions changed.
Delta diff from the previous reviewed tree (empty on the first review): The delta from the previous pinned reviewed tree (r1-1) to the current tree, for the files the fix pass touched, is the file /tmp/wf901/T3-delta2.diff (131 lines, read it): the test file only; the helper is unchanged since r1-1.
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T3.AC2 at=tests/skills/test_api_error_detection_run.py:151 anchor="asserts `send_allowed` is false and no `send` call happened" chk=y,n,n,n family=negative-assert-send-allowed fix=assert not any(d.send_allowed) next to sent == [] in assert_silent and the inline negatives first=A1 origin=new: send_allowed appears nowhere in the test file (grep count 0); negative tests only check sent == [] and state names.
Saved-probe re-check hit locations (may be empty): tests/skills/test_api_error_detection_run.py:154 tests/skills/test_api_error_detection_run.py:185 tests/skills/test_api_error_detection_run.py:198 tests/skills/test_api_error_detection_run.py:252 tests/skills/test_api_error_detection_run.py:271 tests/skills/test_api_error_detection_run.py:274 tests/skills/test_api_error_detection_run.py:284 tests/skills/test_api_error_detection_run.py:287 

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
