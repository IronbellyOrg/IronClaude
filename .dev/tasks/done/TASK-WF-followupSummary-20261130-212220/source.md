# Follow-up summary: #901 coordinator retry on API-error halt (30 Nov 2026)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/901
- Type: feature follow-up. Complexity: simple (one contract file, one test area, one new test module).
- Branch: `clayphi/issue-901-followup`, based on `origin/integration` (02076ed80).

## Why this follow-up exists

Pull request 933 (merged 28 Nov) added the API-error continuation rule to `src/superclaude/core/WORKER-CONTRACT.md` (row S12 in the liveness table and the `**API-error continuation.**` subsection) and static phrase-pin tests in `tests/skills/test_worker_contract.py`. The closeout comment of 29 Nov says the issue is NOT done because two acceptance criteria have no run behind them:

1. A worker halted on an API error is detected within minutes. Nothing runs a coordinator sweep and shows detection.
2. The coordinator sends a retry message and the agent resumes work, shown in a recoverable-error test. Nothing shows a worker receiving the message and resuming.

## What to deliver

A simulated coordinator run, in tests, that shows both criteria with observed output, not only phrase pins.

1. **Detection run (criterion 1).** A test-side coordinator simulation applies the S12 conjunction (terminal API error in the latest completed turn AND every S3 idle-at-prompt condition AND retry/failover completion positively established) to the real retained evidence from PR 933 (`.dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prerequisite-evidence/`: `halt-before.pty`, the halt transcript `.jsonl` with `isApiErrorMessage: true` at line 11, and the busy `failover-inflight.pty` with its transcript) and on a simulated clock. It must show: the halt is detected at the first sweep at or after the contract's deadlines (W floor 10 minutes, sweep at most every 5 minutes, transcript age at least 5 minutes), so detection comes within a stated number of minutes of the error; the busy-failover capture is NOT detected and gets no input; empty input, an old error, silence or a retry event alone is NOT detected. Print the detection time and the deadline arithmetic in the test output.
2. **Recoverable-error run (criterion 2).** A test that runs a real worker process in a pseudo-terminal (the `pty` module, as in `.dev/issues/901/evidence/screen_probe.py`) against a local fake gateway, with a scripted first response that fails with a 500 and a second that succeeds. The simulated coordinator detects the halt (criterion 1 logic, fed from the live screen and transcript), records identity, evidence and the spent allowance before input (the contract's accounting duty), sends the contract's retry message once through the pty, then observes substantive progress (a new assistant turn after the message, not mere input acceptance). It must also show: a second API error after the one message goes to the report path (no second message, no restart), and no input is sent when the worker is busy, unknown or at a person prompt. Use the real `claude` CLI (2.1.332 is installed) when present, with dummy credentials and no network; skip with a clear reason when it is absent. Also ship a deterministic stand-in worker (a small script that prints the retained halt screen, waits for input and then writes a resumed assistant entry) so the run executes on machines without the CLI and in CI.
3. Reuse `.dev/issues/392/e2e/run.py` (tracked) for the fake gateway if practical, or a copy kept small. Do not touch the ccsession proxy.

## Scope limits (unchanged from the story)

- No runtime detector in `src/`, no change to the read-only observer (`src/superclaude/cli/observe/`), no change to the proxy or ccsession failover. The simulation lives under `tests/`.
- No contract edit is expected. If a run exposes a real gap in the S12 rule, record it, fix the contract once in `WORKER-CONTRACT.md` and add the matching pin; preserve the unrelated WC-9 change from PR 912.
- Never type into a real worker session. The pty process is a throwaway local process only.
- Be honest in test names, docstrings and the pull request body: this is a simulated coordinator on a simulated clock with a scripted gateway, not a live production recovery. The scripted OK is request resumption, not model reasoning.

## Verification

- `uv run pytest tests/skills/test_worker_contract.py` and the new test module pass; new tests fail if the S12 veto, the single-message cap or the progress check is removed (include at least one negative control per veto).
- `make lint` clean for touched files.
- Stage `.dev/tasks` (always staged per project rules); do not stage `.claude/`.

## Route

Simple feature: `/sc:workflow .dev/issues/901/followup-summary.md --depth quick --handoff none`, then `/sc:implement <printed plan path>`, then `/sc:pr-submit --monitor 3`.

## Revision 1

- Replaces package: TASK-WF-followupSummary-20261130-211104 (archived under .dev/tasks/archive/TASK-WF-followupSummary-20261130-211104/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-901/.dev/reflect/pre-followupSummary-20261130211334/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
