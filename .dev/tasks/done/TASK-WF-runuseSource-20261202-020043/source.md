# Issue 755, unmet item 4: the `run-use` switch test

Issue: https://github.com/IronbellyOrg/IronClaude/issues/755 (the coordinator made several Orca Runs by itself and a worker question sat unread for about 10 hours).
Owner start order: in chat to the coordinator, 2026-12-01 21:52.
Already merged and out of scope here: the Run rule in `src/superclaude/core/WORKER-CONTRACT.md` (section "Run rule", PRs 977 and 988) and its phrase checks in `tests/skills/test_worker_contract.py`.

## Goal

Answer one open question with a recorded test: can `orca orchestration run-use` switch a bound terminal to another Run and back without losing queued messages? The merged contract rule says a second Run needs the owner to have recorded that this test showed no loss. Nobody has run it (UNVERIFIED), because five workers were mid-run.

This plan delivers (a) a written manual procedure, (b) an isolation design that cannot touch live Runs, (c) a result file that starts as "NOT RUN" and is filled in when someone runs the procedure, and (d) deterministic checks in the test suite for (a) and (c). It does not run the live test in the suite and does not change the Run rule.

## Facts read from the machine on 2026-12-01 (read-only)

- `orca orchestration run-create --help`: "A Run is a namespace and home inbox." `run-list` lists Runs of the runtime the CLI reaches. A Run is therefore NOT scoped to an Orca project: a "throwaway project" inside the live Orca runtime would still show its Run in the live `run-list` and share the live runtime's message store. A project is not an isolation boundary.
- `orca status --json` in this session: runtime id `d5218d1b-e81d-43a0-ac24-d8d966aedc74` (the live runtime), app pid 533. This shell carries `ORCA_TERMINAL_HANDLE`, `ORCA_USER_DATA_PATH`, `ORCA_WORKTREE_ID` and `ORCA_SERVE_RUNTIME`, so any plain `orca` call from it reaches the live runtime and this terminal is itself bound to the live runtime.
- `orca serve --help`: starts a separate headless runtime; takes `--port` (errors if the port is taken) and `--no-pairing`; exits 3 when "another Orca already serves this profile". `--data-root <dir>` is documented only for `--reclaim-stale-lock`. Whether `ORCA_USER_DATA_PATH` alone selects a second profile and runtime for the CLI is UNVERIFIED and is the first thing the procedure must prove.
- `orca orchestration run-use --help`: `--id <run_id>`, `--from <handle>`, `--takeover-legacy`. A worker cannot bind its own or an ancestor Run.
- `orca orchestration check --help`: a bound Run replays the same Delivery (a whole first-in-first-out batch) until `--ack <deliveryId>` or all its messages are marked read; `--peek` and `--all` read without draining. These are the read-only tools for observing "queued messages".
- Live ids that must never appear in the test: Run `run_194a4f5c4a71` (the live coordinator Run) and the three older Runs `run_c6c0e8864967`, `run_3c5063203944`, `run_71871571be85`.

## Isolation design (written before anything is run)

Rule: the test runs against a second, separate Orca runtime with its own data directory, started and driven only from a scrubbed environment. It never runs from this session's shell as-is.

1. Disposable workspace: `mktemp -d /tmp/runuse-test.XXXXXXXX` holds a private HOME, a private data directory, a throwaway `git init` repository and the log. The directory is removed at the end.
2. Separate runtime: `env -i PATH=<path> HOME=<tmp>/home ORCA_USER_DATA_PATH=<tmp>/data orca serve --no-pairing --port <free port not 6768>` (the exact variable and flag set is fixed by the procedure's first step; if it cannot be proved, the test stops, see 5). Every later `orca` call also uses `env -i` with the same HOME and data path. No variable of the live session (`ORCA_TERMINAL_HANDLE`, `ORCA_WORKTREE_ID`, `ORCA_AGENT_*`, the hook endpoint and token) is passed through.
3. Disposable workers: plain shell terminals in the second runtime, not Claude agents (no model cost, nothing that can act on the repository). One terminal is the test coordinator; two or more are "workers" that run `orca orchestration send` with fixed, numbered message texts such as `RUNUSE-A-001`.
4. Guard before every mutating step, read-only: (a) `orca status --json` must show a runtime id different from `d5218d1b-e81d-43a0-ac24-d8d966aedc74` and a data path under the temporary directory; (b) `orca orchestration run-list --json` must be empty or hold only Runs created by this test, and must contain none of the four live Run ids above. If either check fails the procedure stops before it creates or switches anything.
5. If a second runtime cannot be proved separate (same runtime id, same data path, or `orca serve` exits 3), the live test is not run. The fallback is a second machine or container reached with `--pairing-code` / `--environment`, and the guard in step 4 applies to it unchanged. If neither exists the result is recorded as `INCONCLUSIVE: no isolated runtime available` and the owner is told; nothing is run against the live runtime.
6. Cleanup: stop the second runtime (its own process only, by the pid printed at start), then remove the temporary directory. The live runtime and its Runs are not touched at any point, including by cleanup.

Why this cannot touch live Runs: the Run store, the terminal handles and the message queues belong to the runtime that issued them (the CLI help says terminal handles belong to the server that issued them). A second runtime has its own store. The environment is scrubbed so the CLI cannot find the live runtime, and the guard in step 4 checks the runtime id before any write, so a wrong environment is caught before it does harm. UNVERIFIED until the procedure's first step proves it; that proof is read-only.

## Test steps the procedure must contain

1. Prove isolation (guard in step 4 of the design).
2. In the second runtime, the test coordinator terminal creates Run A (`run-create`), then Run B.
3. Bind to Run A. Workers send N known messages into Run A's inbox (including at least one multi-message batch). Record with `check --peek` and `--all`: Run id, message ids and texts.
4. Without acknowledging, `run-use --id <Run B>`. Record `run-current`. Workers send known messages into Run B. Record `check --peek`.
5. `run-use --id <Run A>` again. Record `run-current`, then `check` (plain) and `check --peek`, and compare with step 3.
6. Acknowledge the batch with `--ack` and confirm the next batch and the end of the queue.
7. Fenced caller: from a terminal that is not the bound coordinator (a worker terminal), run `check` and `run-use` against Run A and record the exact error shape (`consumer_fenced` or other). Also record what a second terminal gets when two terminals ask to hold the same Run.
8. Repeat steps 3 to 5 once with a restart of the second runtime in between (INV-003 and INV-007 of the 755 analysis), if the runtime restarts cleanly.

## Observations to record (each as a row: command, raw output excerpt, reading)

1. Does `run-use` switch a bound terminal to another Run and back (run id from `run-current` before, after the switch, after the switch back).
2. Are queued messages lost: message ids and texts visible before the switch, after switching back, and whether any batch was replayed or reordered.
3. What `check` says right after each switch (the Delivery id, the batch contents, empty or not, which Run it reads).
4. What a fenced caller sees: the exact error text and code, and whether it changes any Run state.
5. Whether anything in the live runtime changed: `run-list` of the live runtime read before and after (read-only, from the live session), identical or not.

Verdict values: `PASS` (no loss, switch and return work, no live change), `FAIL` (loss, reorder or replay found, or any live change), `INCONCLUSIVE` (isolation could not be proved, or a step could not be completed), `NOT RUN`.

## Deliverables

1. Manual procedure, tracked: `docs/developer-guide/orca-run-use-test.md`. Contains the isolation design, the guard commands, the steps above and a cleanup section, with exact commands.
2. Result file, tracked: `docs/developer-guide/orca-run-use-test-result.md`. Ships now with verdict `NOT RUN` and an empty observation table; whoever runs the procedure fills it. Header fields: date, Orca version, runtime id of the disposable runtime, runtime id of the live runtime, verdict, one row per observation above.
3. Deterministic tests, added to the existing suite (for example `tests/skills/test_run_use_procedure.py`, following the style of `tests/skills/test_worker_contract.py`). They check only text and structure, never Orca: the procedure contains the guard step and the four live Run ids as "must not appear"; it contains `env -i`, a cleanup section and each of the five observations; the result file has all header fields and one of the four verdict values; a verdict of `PASS` or `FAIL` requires a filled disposable runtime id that differs from the live runtime id and no live Run id anywhere in the file; the WORKER-CONTRACT.md second-Run sentence still names this test. The suite must not start Orca, call `orca`, or need network.
4. Nothing else: no new hook, no sweep change, no change to the Run rule text unless a deterministic check shows the contract points at a file that does not exist.

## Out of scope

- Running the live test. It is a manual step after the plan is approved and `/sc:implement` has created the two documents.
- The other two conditions the Run rule names before a second Run (closeout and observer handling several Runs, one coordinator holding a live wait on each Run), the stray-Run detector, the unread-question age check, and the owner's decision on the three old Runs.
- Any `.claude/` change, any commit, push or merge, anything on SuperClaude-Org.

## Hard rules for whoever runs the procedure

- Never create, switch, close or reset a Run, worker or terminal in the live runtime or in Run `run_194a4f5c4a71`; never touch any existing Run. `orca orchestration reset` is never used.
- The guard in the design must pass before every mutating step; a failed guard ends the test.
- The test is run only on the owner's say-so recorded in chat (given 2026-12-01 21:52 for starting the work; the live run itself waits for the coordinator's go after `/sc:implement`).

## Revision 1

- Replaces package: TASK-WF-runuseSource-20261201-215551 (archived under .dev/tasks/archive/TASK-WF-runuseSource-20261201-215551/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-755-runuse/.dev/reflect/pre-runuseSource-20261201220307/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-runuseSource-20261202-002217 (archived under .dev/tasks/archive/TASK-WF-runuseSource-20261202-002217/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-755-runuse/.dev/reflect/rereview-1-runuseSource-20261202/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-runuseSource-20261202-002517 (archived under .dev/tasks/archive/TASK-WF-runuseSource-20261202-002517/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-755-runuse/.dev/reflect/rereview-2-runuseSource-20261202/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
