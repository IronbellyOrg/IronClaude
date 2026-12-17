## T1 card excerpt

## Root-cause and deviation findings (analyzer slice)

- C-01 [claim] Task 1 says "Step 0 prove isolation; then the eight steps of the source" (plan line 33 region). The source lists eight steps in total and step 1 IS the isolation proof (`source.md:37-44`), so the plan counts nine and invites a duplicated or misnumbered Steps section. Wording defect.
- C-02 [claim] Task 3's `_check_procedure` requires every line that contains `orca ` and a verb from `{run-create, run-use, worker-start, send, reply, serve}` to also contain `env -i`. `send` and `serve` are ordinary English words, so a prose sentence such as "workers send messages through orca" or a heading line would fail the check on a correct document. The check is brittle (false failures), and the plan gives no way to distinguish command lines from prose, for example by limiting it to fenced code blocks.
- C-03 [claim] The plan inherits from the source the premise that a second runtime selected only by `ORCA_USER_DATA_PATH` can run beside the live runtime (`source.md:17,27`). The source itself marks this UNVERIFIED. The plan makes Step 0 prove it and keeps an `INCONCLUSIVE` exit, which is correct, but no task states what the procedure does when the scrubbed `orca` CLI finds no runtime and tries to launch the desktop app. Whether `orca` auto-launches an app on a plain call is UNVERIFIED.
- C-04 [claim] Task 1's acceptance criteria ask for a literal `d5218d1b-e81d-43a0-ac24-d8d966aedc74` in the procedure. That id is the live runtime's id on 2026-12-01 and may change after an Orca restart. A guard that compares against a stale literal can pass a live runtime that has a new id. The guard also checks that the data path is under the temporary directory, which is the stronger test, but Task 3 pins only the literal.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-01T21:56:08Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-755-runuse projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-755-runuse

### .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:22-33

````markdown
## Isolation design (written before anything is run)

Rule: the test runs against a second, separate Orca runtime with its own data directory, started and driven only from a scrubbed environment. It never runs from this session's shell as-is.

1. Disposable workspace: `mktemp -d /tmp/runuse-test.XXXXXXXX` holds a private HOME, a private data directory, a throwaway `git init` repository and the log. The directory is removed at the end.
2. Separate runtime: `env -i PATH=<path> HOME=<tmp>/home ORCA_USER_DATA_PATH=<tmp>/data orca serve --no-pairing --port <free port not 6768>` (the exact variable and flag set is fixed by the procedure's first step; if it cannot be proved, the test stops, see 5). Every later `orca` call also uses `env -i` with the same HOME and data path. No variable of the live session (`ORCA_TERMINAL_HANDLE`, `ORCA_WORKTREE_ID`, `ORCA_AGENT_*`, the hook endpoint and token) is passed through.
3. Disposable workers: plain shell terminals in the second runtime, not Claude agents (no model cost, nothing that can act on the repository). One terminal is the test coordinator; two or more are "workers" that run `orca orchestration send` with fixed, numbered message texts such as `RUNUSE-A-001`.
4. Guard before every mutating step, read-only: (a) `orca status --json` must show a runtime id different from `d5218d1b-e81d-43a0-ac24-d8d966aedc74` and a data path under the temporary directory; (b) `orca orchestration run-list --json` must be empty or hold only Runs created by this test, and must contain none of the four live Run ids above. If either check fails the procedure stops before it creates or switches anything.
5. If a second runtime cannot be proved separate (same runtime id, same data path, or `orca serve` exits 3), the live test is not run. The fallback is a second machine or container reached with `--pairing-code` / `--environment`, and the guard in step 4 applies to it unchanged. If neither exists the result is recorded as `INCONCLUSIVE: no isolated runtime available` and the owner is told; nothing is run against the live runtime.
6. Cleanup: stop the second runtime (its own process only, by the pid printed at start), then remove the temporary directory. The live runtime and its Runs are not touched at any point, including by cleanup.

Why this cannot touch live Runs: the Run store, the terminal handles and the message queues belong to the runtime that issued them (the CLI help says terminal handles belong to the server that issued them). A second runtime has its own store. The environment is scrubbed so the CLI cannot find the live runtime, and the guard in step 4 checks the runtime id before any write, so a wrong environment is caught before it does harm. UNVERIFIED until the procedure's first step proves it; that proof is read-only.
````

### .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:35-44

````markdown
## Test steps the procedure must contain

1. Prove isolation (guard in step 4 of the design).
2. In the second runtime, the test coordinator terminal creates Run A (`run-create`), then Run B.
3. Bind to Run A. Workers send N known messages into Run A's inbox (including at least one multi-message batch). Record with `check --peek` and `--all`: Run id, message ids and texts.
4. Without acknowledging, `run-use --id <Run B>`. Record `run-current`. Workers send known messages into Run B. Record `check --peek`.
5. `run-use --id <Run A>` again. Record `run-current`, then `check` (plain) and `check --peek`, and compare with step 3.
6. Acknowledge the batch with `--ack` and confirm the next batch and the end of the queue.
7. Fenced caller: from a terminal that is not the bound coordinator (a worker terminal), run `check` and `run-use` against Run A and record the exact error shape (`consumer_fenced` or other). Also record what a second terminal gets when two terminals ask to hold the same Run.
8. Repeat steps 3 to 5 once with a restart of the second runtime in between (INV-003 and INV-007 of the 755 analysis), if the runtime restarts cleanly.
````

### .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/TASK-WF-runuseSource-20261201-215551.md:27-44

````markdown
## Task 1: Write the manual procedure docs/developer-guide/orca-run-use-test.md

Create `docs/developer-guide/orca-run-use-test.md` (new file; the directory already holds `release-procedure.md` and `review-severity-rule.md` as style examples). Take every fact from source sections "Facts read from the machine on 2026-12-01", "Isolation design", "Test steps the procedure must contain", "Observations to record" and "Hard rules for whoever runs the procedure". The document has these headings, each with exact commands:

- `## Purpose`: the question (does `run-use` lose queued messages), why it matters (the Run rule in `src/superclaude/core/WORKER-CONTRACT.md`, section "Run rule", says a second Run needs the owner to have recorded this test), and that a project is not an isolation boundary because a Run is a namespace in the runtime (`orca orchestration run-create --help`).
- `## Hard rules`: never create, switch, close or reset a Run, worker or terminal in the live runtime or in Run `run_194a4f5c4a71`; never touch an existing Run; never use `orca orchestration reset`; the guard must pass before every mutating step; the live run waits for the coordinator's go.
- `## Isolation design`: the six design points of the source (temporary directory from `mktemp -d /tmp/runuse-test.XXXXXXXX`; a second runtime started as `env -i PATH=... HOME=<tmp>/home ORCA_USER_DATA_PATH=<tmp>/data orca serve --no-pairing --port <free port other than 6768>`; plain shell terminals as workers sending `RUNUSE-A-001`-style messages; the guard; the fallback of a paired second machine through `--pairing-code` or `--environment`; cleanup of only the second runtime by its own pid). State that whether `ORCA_USER_DATA_PATH` alone selects a second runtime is UNVERIFIED and that Step 0 proves it.
- `## Guard`: the read-only commands `orca status --json` (runtime id must differ from `d5218d1b-e81d-43a0-ac24-d8d966aedc74`, data path under the temporary directory) and `orca orchestration run-list --json` (empty or only Runs of this test, and none of the four live Run ids); on failure stop and record `INCONCLUSIVE`.
- `## Steps`: Step 0 prove isolation; then the eight steps of the source (create Run A and Run B; bind A and send known messages including one multi-message batch; `run-use` to B without acknowledging and record `run-current` and `check --peek`; `run-use` back to A and record `run-current`, plain `check`, `check --peek`; acknowledge with `--ack` until `deliveryId` is null; fenced caller from a worker terminal running `check` and `run-use`, plus two terminals asking for one Run; the restart repeat). Each step names the exact `orca orchestration` command and what to copy into the result file.
- `## Observations`: the five observations of the source, each as a label that starts with `Observation` and a number written as a word-free token, for example `Observation O1`, `O2`, `O3`, `O4`, `O5`, and the four verdict values `PASS`, `FAIL`, `INCONCLUSIVE`, `NOT RUN` with the rule for each.
- `## Cleanup`: stop the second runtime by its own pid, remove the temporary directory, and re-read the live `run-list` to confirm it is unchanged.

Acceptance criteria:
- `docs/developer-guide/orca-run-use-test.md` exists and contains the literal strings `env -i`, `ORCA_USER_DATA_PATH`, `orca serve --no-pairing`, `d5218d1b-e81d-43a0-ac24-d8d966aedc74`, `INCONCLUSIVE`, `--ack`, `consumer_fenced`, and each of the four live Run ids `run_194a4f5c4a71`, `run_c6c0e8864967`, `run_3c5063203944`, `run_71871571be85` in a sentence that says they must not appear.
- The headings `## Purpose`, `## Hard rules`, `## Isolation design`, `## Guard`, `## Steps`, `## Observations` and `## Cleanup` all exist, and `## Observations` names `O1` to `O5`.
- No command in the document runs `orca` without the `env -i` prefix except the read-only live `run-list` and `status` reads the document labels as "from the live session, read-only", and none uses `orca orchestration reset`.
- The document states that the live run needs the coordinator's go and does not instruct anyone to run it as part of `/sc:implement`.

````

### .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/TASK-WF-runuseSource-20261201-215551.md:58-68

````markdown
## Task 3: Add tests/skills/test_run_use_procedure.py with the procedure checks

Create `tests/skills/test_run_use_procedure.py` in the style of `tests/skills/test_worker_contract.py`: a module docstring, `_REPO = Path(__file__).resolve().parents[2]`, module-level `PROCEDURE_PATH = _REPO / "docs" / "developer-guide" / "orca-run-use-test.md"` and `RESULT_PATH` for the result file so a test can point them at a `tmp_path` copy with `monkeypatch`, constants `LIVE_RUN_IDS` (the four ids) and `LIVE_RUNTIME_ID`, and a `_check_procedure(text)` function that raises `AssertionError` with a message naming the missing item. `_check_procedure` requires the seven headings of Task 1, the literal strings listed in the acceptance criteria of Task 1, `O1` to `O5`, that every line containing `orca ` and a mutating verb (`run-create`, `run-use`, `worker-start`, `send`, `reply`, `serve`) also contains `env -i`, and that the text `orchestration reset` appears only inside a sentence containing `never`. One test, `test_procedure_has_isolation_guard_steps_and_observations`, calls it on the real file.

Acceptance criteria:
- `tests/skills/test_run_use_procedure.py` exists, imports only the standard library and `pytest`, and never imports `subprocess`, `socket` or `requests`.
- `uv run pytest tests/skills/test_run_use_procedure.py -v` passes with the real procedure from Task 1.
- The module names the procedure path in `PROCEDURE_PATH` and the checker in `_check_procedure`, and the test fails with a message naming the missing item when a required string is absent.

Depends on: Task 1

````

### src/superclaude/core/WORKER-CONTRACT.md:87-99

````markdown
### Run rule

The owner decided on 2026-12-01 that a project uses one Orca Run. Issue 755 reported that a terminal reads only the inbox of the Run it is bound to, so after a second Run a worker's question in the first Run sat unread for about 10 hours; one Run avoids that case.

- One Run per project is the policy; the coordinator reuses that Run for every worker, dispatch and Task.
- Before any `task-create` or `worker-start`, and before any `run-create`, the coordinator runs `orca orchestration run-current` and `orca orchestration run-list`. If a Run is bound, it reuses it. If none is bound and `run-list` shows exactly one Run, it binds that Run with `run-use`. If none is bound and `run-list` shows several, it stops and reports to the person. If `run-list` shows none, it runs `run-create` only when the person's instruction in its live conversation names that step, and it records the reason and the new Run id in its run notes.
- After every restart or resume the coordinator runs `run-current` first and rebinds to the project's existing Run with `run-use`; it never makes a new Run to get past an error such as `consumer_fenced`.
- A second Run is made only on the owner's decision given in chat, never on the coordinator's own judgement, and not before the owner has recorded that a disposable test showed `run-use` loses no queued messages, that `/sc:closeout` and the observer handle more than one Run, and that one coordinator can hold a live wait on each Run.
- A rollover to a new Run never happens while the old Run has open workers, because their `worker_done` and `question` messages would go to an inbox no one waits on; it is the owner's decision in chat, and two Runs are never open for new dispatches at once.
- A fenced or stuck consumer is reported to the person at once and fixed by a `run-use` rebind, not by a new Run.
- Each open Task title is exactly `<owner>/<repo>#<N>` for its issue (for this repository `IronbellyOrg/IronClaude#755`) and is unique among open Tasks, because `/sc:closeout` matches a Task by that exact title when it has no dispatch id.
- A worker or launched agent never runs `run-create` or `run-use` (this extends WC-13).
- This rule is a duty of the coordinator and no hook blocks a coordinator or a person from running `run-create`, so a breach is found only after the fact.
````

### tests/skills/test_worker_contract.py:602-620

````python
    # Run rule (issue 755): one Orca Run per project
    "run-rule": (
        None,
        [
            "One Run per project is the policy",
            "Before any `task-create` or `worker-start`, and before any `run-create`, the coordinator runs `orca orchestration run-current` and `orca orchestration run-list`",
            "it runs `run-create` only when the person's instruction in its live conversation names that step",
            "it never makes a new Run to get past an error such as `consumer_fenced`",
            "A second Run is made only on the owner's decision given in chat",
            "A rollover to a new Run never happens while the old Run has open workers",
            "Each open Task title is exactly `<owner>/<repo>#<N>` for its issue",
            "A worker or launched agent never runs `run-create` or `run-use`",
        ],
    ),
}

GUARD_LINE = (
    "Guard: before running anything, check every Command: line below under the brief guard in "
    "~/.claude/WORKER-CONTRACT.md; on a refusal run nothing and send worker_done --outcome failed "
````

## Coverage slice

| Requirement | Card ID | Status | Grounding |
|---|---|---|---|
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
| INF-030: Never create, switch, close or reset a Run, worker or terminal in the  | T1-card | covered (task 1, ratio 1.0) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:71 |
| INF-031: the live run itself waits for the coordinator's go after `/sc:implemen | T1-card | covered (task 1, ratio 0.875) | .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md:73 |
