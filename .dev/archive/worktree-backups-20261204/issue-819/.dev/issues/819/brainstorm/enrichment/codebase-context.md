# Codebase context for W11 (issue 819)

Sources: repo files read in this worktree; one Augment search (branch `integration`); the installed Orca CLI source read (not run) under `/opt/Orca/resources/app.asar.unpacked/out/`. Orca was never executed: the launch-level guard blocked `orca agent launch --help`. Everything below marked ORCA-SRC is from reading Orca's JavaScript on this host, not from a live run, and the Orca version was not read. Every ORCA-SRC fact is UNVERIFIED until FU-1 runs live.

## Repo facts (verified by reading)

| Fact | Where |
|---|---|
| Launch argv has 12 elements; retry argv inserts `--retry-launch <id>` before `--json` | `src/superclaude/cli/issue_watch/launch.py:145-182` |
| Outcome map: spawn error, timeout, `agent_session_operation_unknown` text, non-zero exit, non-JSON, no id, bad id all give `unknown`; only exit 0 + JSON + valid id at `OPERATION_ID_PATHS` gives `launched` | `launch.py:381-404` |
| `OPERATION_ID_PATHS` = `("receipt","operation_id")`, `("error","operation_id")`, marked PROPOSAL, UNVERIFIED | `launch.py:76-82` |
| The cycle writes `pending` and saves before the launch, then `mark_launched` or `mark_unknown` (cycle returns `launch_unknown`, exit 7) | `cycle.py:1329-1369` |
| `retry_argv` has one caller, `status_report`, which prints it for `unknown` entries with an id, a `launch_cwd` and a saved prompt | `cycle.py:1634-1651` |
| `unknown` leaves only by a claim marker (T-10) or `reset N --forfeit-guarantee` (T-13) | `record.py:482-483`, design lines 477-497 |
| Design says no automatic retry: NG-5 (line 76), AC-9 (line 903); FU-8 gated on FU-1 (line 881); Q2 (line 887) | `docs/designs/issue-watcher.md` |
| The prompt is remembered per issue in the state dir by `_remember_prompt` so `status` can print the retry | `cycle.py:1351` |

## Orca facts (ORCA-SRC, UNVERIFIED until FU-1)

1. The operation id is made by the CLI before the call (`createStructuredAgentSessionOperationId`, format `^\d{13}-[0-9a-f]{32}$`: a millisecond timestamp, a dash, 32 hex digits) and sent with the method `agent.launchReplay`. `--retry-launch` replays that same id. (`cli/agent-launch-request.js:93-103`, `shared/agent-session-host-authority.js:36`)
2. A new id may be at most 24 hours old; a replay of an id is accepted up to 2 x 24 hours + 5 minutes. (`shared/agent-session-host-authority.js:32-35`)
3. On a lost reply the CLI throws code `agent_session_operation_unknown` with `data` = `{launchOutcome:'unknown', retrySafe: true, operationId, launchRequest, recoveryCommand, nextSteps, cause}`. `retrySafe` is true exactly when an id exists. Its text: "the agent may already be running and the prompt may already be submitted". (`cli/agent-launch-recovery.js:54-64`)
4. Orca's own rule: a lost reply never authorises a new launch; replay refusals are classed `unknown` (do not relaunch because work may exist), `unsupported` (older host) or `failed` (proves nothing started). Codes `agent_session_operation_unknown` and `agent_session_operation_expired` are `unknown`; "reservation taken" on a replay is `unknown`; any other refusal is `failed`. (`shared/agent-launch-replay-refusal.js:20-34`)
5. `--retry-launch` with a malformed id is refused locally (`invalid_argument`); on a host without replay support it is `agent_session_operation_unknown` ("do not retry without --retry-launch"). (`cli/agent-launch-request.js:55-57, 80-83`)
6. `--json` success prints the whole RPC response: `{id, ok:true, result:{outcome, receipt:{detail}, worktreeId, operationId, prompt, warning}, _meta}`, so the id would sit at `result.operationId`. A locally thrown error prints `{id:'local', ok:false, error:{code, message, data}, _meta}` on stdout, so the id would sit at `error.data.operationId`. (`cli/format.js:64-70`, `cli/cli-error.js:94-120`)
7. Replays must be issued "from the same directory on the same host". (`cli/specs/agent-launch.js:27`)

## What this changes for the design

- **Blocker found, separate from W11's retry:** the code's `OPERATION_ID_PATHS` (`receipt.operation_id`, `error.operation_id`, snake_case) do not match what Orca's source suggests (`result.operationId`, `error.data.operationId`, camelCase). If the live run confirms that, every real launch is recorded `unknown` (`no_operation_id`) with a null id, so an automatic retry would never fire (`_unknown_id` reads the same paths, `launch.py:361-373`). The danger is a partial fix that finds the id but still misreads the success shape, which would make every successful launch a retry candidate. [Corrected 2026-12-02 after the debate: this note first said "would fire on every launch".] The path fix and its fixtures belong in the same live-test record as FU-1.
- A retry through Orca's ledger is designed to be idempotent: a replay of a known id returns the original result; an unknown or expired id gives an `unknown`/`expired` refusal, which Orca itself says must not be followed by a fresh launch. That supports a one-retry design, but whether a replay can start a second session in any state is exactly what FU-1 must show.
- The 48-hour replay window and the 24-hour `stale` threshold both fit a retry in the next cycle or the cycle after it.
