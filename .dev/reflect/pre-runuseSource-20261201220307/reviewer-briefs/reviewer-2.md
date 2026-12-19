## T1 card excerpt

## Coverage and acceptance findings (qa slice)

- C-05 [claim] Seven union rows do not reach the 0.6 containment threshold: INF-005 (mktemp workspace), INF-015 (`--ack` step), INF-019 (queued messages lost), INF-021 (fenced caller sees), INF-023 (verdict values), INF-026 (suite must not start Orca), INF-029 (no hook, no sweep change). Reading the plan by hand: INF-005, INF-015, INF-019, INF-021 and INF-023 are present in Task 1 and Task 2 in different words; INF-026 and INF-029 are in `## Constraints` and in acceptance criteria of Tasks 3 to 5, which the matcher does not read as one task. No source requirement was found that is absent from the plan.
- C-06 [claim] Task 2 criteria do not say what the file must hold in the `Date:` and `Orca version:` fields when the verdict is `NOT RUN`; Task 4 requires them only for `PASS` or `FAIL`. Consistent. No gap.
- C-07 [claim] Task 4 requires the `Live runtime id:` and `Disposable runtime id:` to differ for `PASS` or `FAIL`; it does not require the same check for `INCONCLUSIVE`, which the source allows when isolation fails. Not a gap.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-01T21:56:08Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-755-runuse projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-755-runuse

### .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:1-73

````markdown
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
````

### .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/TASK-WF-runuseSource-20261201-215551.md:47-55

````markdown
## Task 2: Create the result file docs/developer-guide/orca-run-use-test-result.md with verdict NOT RUN

Create `docs/developer-guide/orca-run-use-test-result.md` (new file). It starts with a header block of `Key: value` lines: `Verdict: NOT RUN`, `Date:`, `Orca version:`, `Disposable runtime id:`, `Live runtime id:`, `Procedure:` (a relative link to `orca-run-use-test.md`), then `## Observations` with a table whose rows are `O1` to `O5` (the five observations of the source: switch and back, messages lost, what `check` says after a switch, what a fenced caller sees, live runtime unchanged) and the columns `Observation`, `Command`, `Output excerpt`, `Reading`, all empty. A short `## How to fill this in` section says: set the verdict only to one of the four values, fill every header field before using `PASS` or `FAIL`, paste raw output, and never paste a live Run id.

Acceptance criteria:
- `docs/developer-guide/orca-run-use-test-result.md` exists, its first `Verdict:` line reads `NOT RUN`, and the six header keys are present.
- The observation table has rows `O1`, `O2`, `O3`, `O4`, `O5` and four columns.
- The file contains none of the four live Run ids and no `d5218d1b` text in the `Disposable runtime id:` line.

````

### .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/TASK-WF-runuseSource-20261201-215551.md:69-79

````markdown
## Task 4: Add the result-file and contract-link checks to tests/skills/test_run_use_procedure.py

In the same file add `_check_result(text)` and `_check_contract_link(text)`. `_check_result` requires: exactly one `Verdict:` line whose value is one of `PASS`, `FAIL`, `INCONCLUSIVE`, `NOT RUN`; the six header keys; the rows `O1` to `O5`; none of the four live Run ids anywhere; and, when the verdict is `PASS` or `FAIL`, a non-empty `Disposable runtime id:` and `Live runtime id:` that differ from each other, all five observation rows with a non-empty `Output excerpt` cell, and a `Date:` in `YYYY-MM-DD` form. `_check_contract_link` reads `CONTRACT_PATH = _REPO / "src" / "superclaude" / "core" / "WORKER-CONTRACT.md"` and requires the sentence `A second Run is made only on the owner's decision given in chat` to be followed on the same line by `a disposable test showed \`run-use\` loses no queued messages`, so the contract keeps pointing at the test this plan documents. Two tests call the checkers on the real files.

Acceptance criteria:
- `uv run pytest tests/skills/test_run_use_procedure.py -v` passes with the result file of Task 2 (verdict `NOT RUN`) and the unchanged contract.
- `_check_result` rejects a copy whose verdict is `PASS` while `Disposable runtime id:` is empty or equals `Live runtime id:`, and a copy that contains `run_194a4f5c4a71`.
- `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py` are unchanged by this task.

Depends on: Task 2, Task 3

````

### .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/TASK-WF-runuseSource-20261201-215551.md:80-90

````markdown
## Task 5: Add the negative-case tests that prove each checker fails when its content is removed

In `tests/skills/test_run_use_procedure.py` add parametrized tests that write mutated copies into `tmp_path`, point `PROCEDURE_PATH`, `RESULT_PATH` and `CONTRACT_PATH` at them with `monkeypatch.setattr`, and assert the matching checker raises `AssertionError`: remove each required heading of the procedure one at a time; remove `env -i` from a mutating command line; add a line `orca orchestration reset --all` without `never`; remove one of the four live Run ids from the procedure; set the result verdict to `PASS` with an empty disposable runtime id; set it to `PASS` with equal runtime ids; set an unknown verdict `MAYBE`; add a live Run id to the result file; delete the `a disposable test showed` clause from a copy of the contract. This follows the pattern of `test_rule_check_fails_when_rule_removed` in `tests/skills/test_worker_contract.py`.

Acceptance criteria:
- Each mutation above has its own parametrized case id, and `uv run pytest tests/skills/test_run_use_procedure.py -v` passes with every case raising `AssertionError` from the checker.
- No test writes under `docs/`, `src/` or `.dev/`; mutated copies live only under `tmp_path`.
- Running the file does not start any process other than pytest itself (no `orca`, no `git`).

Depends on: Task 3, Task 4

````

### .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/TASK-WF-runuseSource-20261201-215551.md:93-103

````markdown
## Task 6: Link the procedure and result file in docs/developer-guide/README.md and documentation-index.md

In `docs/developer-guide/README.md` add one bullet next to the `Review Severity Rule` and `Release Procedure` bullets: `- [Orca run-use Test](orca-run-use-test.md): isolated manual test of switching a bound terminal between Runs, with the [result record](orca-run-use-test-result.md)`. In `docs/developer-guide/documentation-index.md` add the same two links as one bullet beside the `Release Procedure` entry in the list that holds `review-severity-rule.md` and `release-procedure.md`. `tests/org_rulesets/test_page.py` reads `docs/developer-guide/documentation-index.md` (its `INDEX` constant, line 154) and must keep passing; check whether it or `tests/docs/test_release_procedure.py` pins the exact content or link count of either index file before editing.

Acceptance criteria:
- Both index files link `orca-run-use-test.md` and `orca-run-use-test-result.md`, and both link targets exist.
- `uv run pytest tests/docs tests/org_rulesets tests/skills/test_run_use_procedure.py tests/skills/test_worker_contract.py -q` passes.
- No other line of the two index files changes.

Depends on: Task 1, Task 2

````

### .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/TASK-WF-runuseSource-20261201-215551.md:1-24

````markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-runuseSource-20261201-215551
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Issue 755 item 4: the run-use switch test (manual procedure, result record, deterministic checks)

Source: ./source.md
Goal: A tracked manual procedure that tests `orca orchestration run-use` in a separate Orca runtime that cannot reach live Runs, a tracked result file that starts as `NOT RUN`, and text-only checks in the test suite that keep both honest. The live test itself is not run by this plan.

## Constraints

- The suite never starts Orca, never calls `orca`, and needs no network. Every new check reads text files only.
- No change to the Run rule text in `src/superclaude/core/WORKER-CONTRACT.md` and no change to `tests/skills/test_worker_contract.py`.
- The procedure and the result file are maintainer documents under `docs/developer-guide/`. They are not installed primitives, so the rule against `src/superclaude/` paths in installed primitives does not apply to them.
- The live Run ids that must appear only as "must not appear" entries are `run_194a4f5c4a71` (the live coordinator Run), `run_c6c0e8864967`, `run_3c5063203944` and `run_71871571be85`. The live runtime id read on 2026-12-01 is `d5218d1b-e81d-43a0-ac24-d8d966aedc74`.
- Out of scope: running the live test, the other two second-Run conditions (closeout and observer with several Runs, one coordinator waiting on each Run), the stray-Run detector, the unread-question age check, the owner's decision on the three old Runs, any hook or sweep change, any `.claude/` change.

````

## Coverage slice

| Requirement | Card ID | Status | Grounding |
|---|---|---|---|
| INF-001: Answer one open question with a recorded test: can `orca orchestration | T1-card | covered (task 1, ratio 0.737) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:9 |
| INF-002: This plan delivers (a) a written manual procedure, (b) an isolation de | T1-card | covered (task 1, ratio 0.706) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:11 |
| INF-003: It does not run the live test in the suite and does not change the Run | T1-card | covered (task 1, ratio 0.667) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:11 |
| INF-004: the test runs against a second, separate Orca runtime with its own dat | T1-card | covered (task 1, ratio 0.692) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:24 |
| INF-005: Disposable workspace: `mktemp -d /tmp/runuse-test.XXXXXXXX` holds a pr | T1-card | unmapped-by-matcher (task 1, ratio 0.529) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:26 |
| INF-006: Every later `orca` call also uses `env -i` with the same HOME and data | T1-card | covered (task 1, ratio 0.778) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:27 |
| INF-007: Disposable workers: plain shell terminals in the second runtime, not C | T1-card | covered (task 1, ratio 0.667) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:28 |
| INF-008: Guard before every mutating step, read-only: (a) `orca status --json`  | T1-card | covered (task 1, ratio 0.905) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:29 |
| INF-009: `orca orchestration run-list --json` must be empty or hold only Runs c | T1-card | covered (task 1, ratio 0.812) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:29 |
| INF-010: If a second runtime cannot be proved separate (same runtime id, same d | T1-card | covered (task 1, ratio 0.714) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:30 |
| INF-011: Cleanup: stop the second runtime (its own process only, by the pid pri | T1-card | covered (task 1, ratio 0.727) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:31 |
| INF-012: In the second runtime, the test coordinator terminal creates Run A (`r | T1-card | covered (task 1, ratio 0.875) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:38 |
| INF-013: Without acknowledging, `run-use --id <Run B>`. Record `run-current`. | T1-card | covered (task 1, ratio 1.0) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:40 |
| INF-014: `run-use --id <Run A>` again. Record `run-current`, then `check` (plai | T1-card | covered (task 1, ratio 0.9) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:41 |
| INF-015: Acknowledge the batch with `--ack` and confirm the next batch and the  | T1-card | unmapped-by-matcher (task 1, ratio 0.571) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:42 |
| INF-016: Fenced caller: from a terminal that is not the bound coordinator (a wo | T1-card | covered (task 1, ratio 0.714) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:43 |
| INF-017: Repeat steps 3 to 5 once with a restart of the second runtime in betwe | T1-card | covered (task 1, ratio 0.714) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:44 |
| INF-018: Does `run-use` switch a bound terminal to another Run and back | T1-card | covered (task 1, ratio 0.714) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:48 |
| INF-019: Are queued messages lost: message ids and texts visible before the swi | T1-card | unmapped-by-matcher (task 1, ratio 0.533) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:49 |
| INF-020: What `check` says right after each switch (the Delivery id, the batch  | T1-card | covered (task 1, ratio 0.75) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:50 |
| INF-021: What a fenced caller sees: the exact error text and code, and whether  | T1-card | unmapped-by-matcher (task 1, ratio 0.583) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:51 |
| INF-022: Whether anything in the live runtime changed: `run-list` of the live r | T1-card | covered (task 1, ratio 0.7) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:52 |
| INF-023: `PASS` (no loss, switch and return work, no live change), `FAIL` (loss | T1-card | unmapped-by-matcher (task 1, ratio 0.444) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:54 |
| INF-024: Manual procedure, tracked: `docs/developer-guide/orca-run-use-test.md` | T1-card | covered (task 1, ratio 0.909) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:58 |
| INF-025: Result file, tracked: `docs/developer-guide/orca-run-use-test-result.m | T1-card | covered (task 2, ratio 0.824) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:59 |
| INF-026: The suite must not start Orca, call `orca`, or need network. | T1-card | unmapped-by-matcher (task 3, ratio 0.333) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:60 |
| INF-027: a verdict of `PASS` or `FAIL` requires a filled disposable runtime id  | T1-card | covered (task 4, ratio 0.846) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:60 |
| INF-028: the WORKER-CONTRACT.md second-Run sentence still names this test | T1-card | covered (task 1, ratio 0.889) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:60 |
| INF-029: Nothing else: no new hook, no sweep change, no change to the Run rule  | T1-card | unmapped-by-matcher (task 1, ratio 0.333) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:61 |
| INF-030: Never create, switch, close or reset a Run, worker or terminal in the  | T1-card | covered (task 1, ratio 1.0) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:71 |
| INF-031: the live run itself waits for the coordinator's go after `/sc:implemen | T1-card | covered (task 1, ratio 0.875) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:73 |
