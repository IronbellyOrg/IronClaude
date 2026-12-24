review: 2 of 4

# Re-review of the repaired plan for issue 1735 (the engine misses the coordinator's Run when it is not on the first page)

**Result:** all three earlier blocking findings are repaired. I found no new blocking finding, one new Medium and one Note.

**Files**
- CANDIDATE: `/home/coder/workspaces/worktrees/IronClaude/issue-1735/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-053129/TASK-WF-issueSummary-20261224-053129.md`
- BASELINE: `/home/coder/workspaces/worktrees/IronClaude/issue-1735/.dev/tasks/archive/TASK-WF-issueSummary-20261224-050910/TASK-WF-issueSummary-20261224-050910.md`
- PRIOR: `/home/coder/workspaces/worktrees/IronClaude/issue-1735/.dev/reflect/pre-TASK-WF-issueSummary-20261224-050910/REPORT.md`
- SOURCE: `/home/coder/workspaces/worktrees/IronClaude/issue-1735/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-053129/source.md`

Other paths below are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1735`.

## Step 1: evidence block

Copied from the supplied `/tmp/sc-workflow-revise.7os5p8ip/review2.diff`.

### BEFORE (baseline)

```text
< slug: TASK-WF-issueSummary-20261224-050910
< Goal: The worker-question check, change watcher, sweep inbox read, `asks relay`, `coordinator-standing owned` and `sweep ledger` see every Orca Run, not only the first page, and `superclaude engine status` prints one warning line for a module that has not succeeded for an hour or more.
< In `src/superclaude/cli/engine/allowlist.py` add `RUN_CURSOR_RE` (the same pattern as `CURSOR_RE` in `src/superclaude/cli/sweep/probes.py`; the engine may not import the sweep package) and a `Policy` named `RUN_LIST` with exactly two templates: `orchestration run-list --json --limit 100` and the same followed by `--cursor <cursor>`.
< In `src/superclaude/cli/engine/orca.py` add `RUN_PAGE_LIMIT = 100`, `MAX_RUN_PAGES = 20`, `NO_TIME = "not enough time left"`, the exception `RunListError` and `read_run_list(runner, ready=...)`. It builds the argv as a list literal (with the cursor added by `+=`), calls `runner` once per page, follows `result.nextCursor` until a reply has none, and returns all rows of `result.runs`. A row whose string `id` was already returned by an earlier page is dropped. It raises `RunListError`, never returning a part list, when a reply has a non-zero exit, is not JSON, has no `ok` true or no `result.runs` list, when a cursor is not a string, repeats or does not match `RUN_CURSOR_RE`, when more than `MAX_RUN_PAGES` pages are needed, or when `ready()` is false before a second or later page. The error texts for a bad reply are the ones `project_run_from_reply` in `src/superclaude/cli/asks/relay.py` uses today. Errors raised by `runner` itself pass through unchanged.
< In `src/superclaude/cli/asks/relay.py`, `discover_project_run` reads with `read_run_list(read_runner)` and turns `RunListError` into `unreadable`. Replace `project_run_from_reply(code, out, name)` with `project_run_from_rows(rows, name)`, which keeps the matching rules (legacy-row skip, malformed row or id is `unreadable`, zero is `missing`, two or more is `ambiguous`). In `src/superclaude/cli/coord_watch/target.py`, `find_coordinator_run` uses the same two functions and passes `ready` so that no further page starts with less than the Orca timeout left; `NO_TIME` comes from `engine/orca.py` and stays importable from `target`, because `src/superclaude/cli/sweep/inbox_source.py` compares it.
< ## Task 4: Print one warning line in `engine status` after an hour without success
< In `src/superclaude/cli/engine/state.py` give `ModuleState` an optional `degraded_since: str | None = None` (no schema version change, so older records still read). `finish_attempt` sets it on the first `degraded` or `failed` attempt, keeps it while attempts keep ending that way and clears it on `success`; `start_attempt` carries it over; `interrupt_leftover` keeps it or sets it. `_problem` refuses a value that is neither null nor a time. In `src/superclaude/cli/engine/cli.py`, `_status` adds `warning` to a tick module's row when `degraded_since` is 3600 seconds old or more, and `_echo_rows` prints it as one line of its own that starts `WARNING:` and names the module, the time it started, the whole minutes and the reason code. The threshold is a constant. No new job, model, setting or message is added.
< - A change of reason code between two degraded attempts keeps the start time; a record without `degraded_since` reads as before.
```

### AFTER (candidate)

```text
> slug: TASK-WF-issueSummary-20261224-053129
> Goal: The worker-question check, change watcher, sweep inbox read, `asks relay`, `coordinator-standing owned` and `sweep ledger` see every Orca Run, not only the first page, and `superclaude engine status` prints one warning line for a module degraded an hour or more ago with no success since (F3).
> In `src/superclaude/cli/engine/allowlist.py` add a `Policy` named `RUN_LIST` with exactly two templates: `orchestration run-list --json --limit 100` and the same followed by `--cursor <cursor>`. It imports `RUN_CURSOR_RE` and `RUN_PAGE_LIMIT` from `engine/orca.py` (F1).
> In `src/superclaude/cli/engine/orca.py`, which never contains the word "allowlist" (F1), add `RUN_CURSOR_RE` (the same pattern as `CURSOR_RE` in `src/superclaude/cli/sweep/probes.py`; the engine may not import the sweep package), `RUN_PAGE_LIMIT = 100`, `MAX_RUN_PAGES = 20`, `NO_TIME = "not enough time left"`, the exception `RunListError` and `read_run_list(runner, ready=...)`. It builds the argv as a list literal (with the cursor added by `+=`), calls `runner` once per page, follows `result.nextCursor` until a reply has none, and returns all rows of `result.runs`. A row whose string `id` was already returned by an earlier page is dropped. It raises `RunListError`, never returning a part list, when a reply has a non-zero exit, is not JSON, has no `ok` true or no `result.runs` list, when a cursor is not a string, repeats or does not match `RUN_CURSOR_RE`, when more than `MAX_RUN_PAGES` pages are needed, or when `ready()` is false before a second or later page. The error texts for a bad reply are the ones `project_run_from_reply` in `src/superclaude/cli/asks/relay.py` uses today. Errors raised by `runner` itself pass through unchanged.
> In `src/superclaude/cli/asks/relay.py`, `discover_project_run` reads with `read_run_list(read_runner, ready=...)` and turns `RunListError` into `unreadable`; its `ready` lets a second or later page start only while the pages so far took under `RUN_PAGES_WINDOW_S = 10`, a new constant in `relay.py`, so the worst-case lookup grows by 10 s (F2). Replace `project_run_from_reply(code, out, name)` with `project_run_from_rows(rows, name)`, which keeps the matching rules (legacy-row skip, malformed row or id is `unreadable`, zero is `missing`, two or more is `ambiguous`). In `src/superclaude/cli/coord_watch/target.py`, `find_coordinator_run` uses the same two functions and passes `ready` so that no further page starts with less than the Orca timeout left; `NO_TIME` comes from `engine/orca.py` and stays importable from `target`, because `src/superclaude/cli/sweep/inbox_source.py` compares it.
> - In `tests/asks/test_run_discovery.py`, a slow first page (10 s or more) with a `nextCursor` gives `unreadable` with no second call, and `test_the_worst_case_lookup_leaves_the_sweep_a_usable_budget` adds `relay.RUN_PAGES_WINDOW_S` to its worst case (F2).
> ## Task 4: Print one warning line in `engine status` after an hour degraded (F3)
> In `src/superclaude/cli/engine/state.py` give `ModuleState` an optional `degraded_since: str | None = None` (no schema version change, so older records still read). `finish_attempt` sets it only when an attempt ends `degraded` and none is set, and clears it on `success`; a `failed` attempt, `start_attempt` and `interrupt_leftover` keep an existing value and never start one (F3). `_problem` refuses a value that is neither null nor a time. In `src/superclaude/cli/engine/cli.py`, `_status` adds `warning` to a tick module's row when `degraded_since` is 3600 seconds old or more, and `_echo_rows` prints it as one line of its own that starts `WARNING:` and names the module, the time it started, the whole minutes and the reason code. The threshold is a constant. No new job, model, setting or message is added.
> - A change of reason code between two degraded attempts keeps the start time; a record without `degraded_since` reads as before; failed, interrupted and running attempts keep an existing value and start none (F3).
```

## Prior blocking findings

| Prior id | Status | Why |
|---|---|---|
| F1: a forbidden word in `engine/orca.py` would fail an existing test | resolved | The cursor pattern and page limit now live in `engine/orca.py`, and the allowlist file imports them (CANDIDATE:31, CANDIDATE:33). That meets the guard at `tests/engine/test_callsite_inventory.py:197-199`. There is no import loop, because `engine/orca.py` imports nothing from the engine (`src/superclaude/cli/engine/orca.py:6-13`). The import-rule tests do not forbid the new direction. The call-site walker can also read the page limit now, because the constant is in the same file as the call (`tests/engine/callsites.py:63-91`). |
| F2: the manual `asks relay --check` could overrun its time limit | resolved | A later page starts only while the pages so far took under 10 s, and one call lasts at most 30 s. The page reads therefore take at most 40 s, against 30 s today. The full worst case is 10 + 10 + 30 + 10 = 60 s of the 90 s budget. That leaves exactly the 30 s minimum for the sweep (`src/superclaude/cli/asks/commands.py:49-53`, `tests/asks/test_run_discovery.py:515-527`). The guard test now counts the new constant (CANDIDATE:57). |
| F3: failures and interruptions started the "degraded" clock | resolved | Only an attempt that ends `degraded` can start the clock (CANDIDATE:82, CANDIDATE:88). The example in the prior finding, 59 minutes of failure followed by one minute degraded, no longer warns. The reverse order is new finding N1 below. |

## Deviations

| # | Category | Location | What diverged | Evidence (file:line) | Severity |
|---|---|---|---|---|---|
| N1 (origin=changed) | Drift | CANDIDATE:82, CANDIDATE:88 | Medium: a `failed` attempt keeps a running degraded clock. One degraded attempt followed by an hour of failed attempts therefore prints a warning, although the module was degraded only briefly. | SOURCE:33 and SOURCE:56 ask for a warning when the state "stays degraded"; `src/superclaude/cli/engine/state.py:85` lists `degraded` and `failed` as separate states | MEDIUM |
| N2 (origin=changed) | Drift | CANDIDATE:48 | Note: the code comment that explains the 120 s budget still says the Run lookup takes up to 30 s for `run-list`. The plan does not say to update it to 40 s. | `src/superclaude/cli/asks/commands.py:40-47` | LOW |

**Why N1 is not blocking:**
- The source does not say what a failed attempt does to a degraded stretch.
- Clearing the clock on failure has its own cost: one failed attempt would hide a long degraded stretch.
- The extra warning appears only for a module that has had no success for an hour. No required warning is lost.
- Calling this wrong needs a guess about which reading the owner wants, so it falls short of the blocking test.

**Suggested fix for N1:** state the choice in one sentence. Either say that a failed attempt continues the stretch and why, or print the warning only when the last finished attempt was `degraded`.

## Adherence summary

- Spec units audited: 5 (REQ-1735001 to REQ-1735005), for the changed text only.
- Fully adherent: 4
- Authorized expansion: 0 | Necessary deviation: 0 | Drift: 1 unit (REQ-1735005, through N1) | Regression: 0
- N2 is a stale code comment and belongs to no unit.

## Follow-up candidates

- N1 and N2 above.
- The prior Medium findings F4 (say that a null `nextCursor` ends the read), F5 (the runbook still shows the one-page command) and F6 (a running attempt has no reason code to print) were not in this repair. I did not re-grade them.

## Coverage and limits

- **Read:** the changed lines, plus the code and tests they touch: the Orca runner, allowlist, state record, status command, ask relay, change watcher lookup, sweep inbox source, and the call-site and import-rule tests.
- **Not done:** I could not run commands, so I did not check the two sha256 values or run any test. A text search confirmed key phrases from the AFTER lines in CANDIDATE and from the BEFORE lines in BASELINE, so the roles are not swapped.
- **Remaining risk:** the 60 s worst case leaves no spare time. Any later increase to one of those limits will fail the guard test, as intended.

## Verdict

verdict: PASS

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "N1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "a `failed` attempt, `start_attempt` and `interrupt_leftover` keep an existing value and never start one (F3)", "refs": ["REQ-1735005"], "claim": "One degraded attempt followed by an hour of failed attempts prints the degraded warning although the module was degraded only briefly, and the plan does not say why a failure continues the stretch."}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "so the worst-case lookup grows by 10 s (F2)", "refs": ["REQ-1735002"], "claim": "The budget comment in asks/commands.py still says the run-list step takes up to 30 s, and the plan does not say to update it to 40 s."}
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
```
