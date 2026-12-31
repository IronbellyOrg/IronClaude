# Paid Real-Model Tests (`tests/paid`)

This page explains the one part of the test suite that costs real money: `tests/paid`. It is for maintainers who run it or change it. The ordinary suite (`make test`) never spends anything here, because every paid test is skipped unless two switches are both on.

Every statement comes from the code at tag `v6.4.0` (commit `f06c16c61`), from `tests/paid` in this checkout, or from a free run of those tests. The recorded-spend table takes its figures from the run records under `.dev/tasks/`. Nothing on this page was verified by a paid run: a paid run starts real Claude sessions, and none was made for this page. The folder `tests/paid` is not in tag `v6.1.0` (checked with `git ls-tree`); it is in tag `v6.4.0`.

## What is in the folder

| File | What it holds |
|---|---|
| `budget.py` | The two switches, the cost and call counter, and every cap. It starts no session and spends nothing |
| `harness.py` | The mechanics of a paid run: a scratch Orca worktree, a throwaway Orca Run, a coordinator session, workers, an isolated `HOME`, and a timer |
| `overlay.py` | Copies the files edited in the checkout into the scratch worktree before any session starts, then reads each copy back by hash |
| `cleanup.py` | Stop-signal handling, the guarded suite lifetime, bounded cleanup of what a run made, and `cleanup.json` |
| `timing.py` | Reads delivery times and evidence from session transcripts, never from a claim |
| `test_terminal_asks_real.py` | The real cases: a pilot (C0) and six more (C1 to C6), seven tests in all |
| `test_budget.py`, `test_harness.py` | Free tests of the pure parts (budget rules, Orca reply parsing, command building) |
| `test_cleanup.py` | Free tests of stop signals, cleanup and the launch command, against a stand-in for Orca |
| `test_gate_canary.py` | A free canary that proves the gate itself works |

The suite checks one thing: that the real relay path (`superclaude asks relay`, see [Orchestration CLI internals](orchestration-cli-internals.md#superclaude-asks)) delivers an open worker ask, with the first line `[ASK-RELAY] <ask id>`, once, to the Run coordinator's mailbox within 10 minutes. The docstring of `test_terminal_asks_real.py` says it proves arrival in the mailbox, not that a person saw it.

The seven cases are named in the file: `test_c0_pilot`, `test_c1_marker_ask_without_dispatch`, `test_c2_selection_ask`, `test_c3_no_relay_for_suggestion_or_quote`, `test_c4_dispatch_worker_ask`, `test_c5_real_automation_with_coordinator_busy` and `test_c6_two_asks_crash_and_concurrency`.

## The two switches

A test marked `paid_real` (the marker is declared in `pyproject.toml`) runs only when both of these are set:

- the pytest option `--paid-run`, added in `tests/conftest.py` (`pytest_addoption`), and
- the environment variable `IRONCLAUDE_PAID_RUN=1`.

With neither, or with only one, `pytest_collection_modifyitems` in `tests/conftest.py` skips every `paid_real` test with the message "paid_real tests start real model sessions that cost money: they need BOTH the --paid-run option and the environment variable IRONCLAUDE_PAID_RUN=1". A `--collect-only` run still lists them whatever the switches are.

## What you can run for free

From the repository root:

```bash
uv run pytest tests/paid -q -p no:cacheprovider
```

At tag `v6.4.0` that run reports `164 passed, 8 skipped` (the earlier figures were `158 passed, 8 skipped` on `integration` and `157 passed, 8 skipped` at commit `51f0c9a1`; the delta added 180 lines to `tests/paid/test_harness.py`). The free tests pass and the canary plus the seven real cases are skipped. The count will change when tests are added.

## The caps

The caps are in `tests/paid/budget.py`. They apply to the whole suite, not to one case.

| Rule | Value |
|---|---|
| Hard stop on cost | 25 USD |
| Hard stop on model calls | 600 (retries included) |
| A case may start only if spent + expected cost is at most (the suite passes no in-flight reserve) | 22 USD |
| A case may start only if the calls so far are under | 540 |
| Failed cases that stop the suite | 2 |
| Retries in the whole suite (harness failures only) | 2 |
| Opus | Any model id containing `opus` stops the suite |
| Unknown cost | Stops the suite (it fails closed) |

Cost and model ids are read from the session transcript. The cost is the last `cost-state` record's `totalCostUSD`. While a session is still running and has no such record, the cost is estimated from each assistant record's token counts with a deliberately high price table (`PRICE_PER_MTOK`), so the estimate can only overcount. The expected cost used for admission is a fixed table per case (`EXPECTED_USD` in `harness.py`: C0 0.5, C1 1.0, C2 2.0, C3 1.0, C4 1.5, C5 2.0, C6 2.0).

Five limits can be changed by environment variable, read each time a limit is checked (added for issue 1118): `IRONCLAUDE_PAID_CAP_USD`, `IRONCLAUDE_PAID_CAP_CALLS`, `IRONCLAUDE_PAID_ADMIT_USD`, `IRONCLAUDE_PAID_ADMIT_CALLS` and `IRONCLAUDE_PAID_MAX_FAILED_CASES`. An unset or empty value keeps the default. A value that is not a finite number raises an error that names the variable. The retry limit and the no-Opus rule have no override.

### How the suite refuses

1. Spend is added up from the session transcripts at the start of each case, and at its end only when the case passed (`case()`, `tests/paid/test_terminal_asks_real.py:90-92`). A failed case's spend is therefore added only if a later case starts, and a session whose transcript was never looked up is not counted at all (`check_budget`, `tests/paid/harness.py:920-944`).
2. Before a case starts, admission refuses when the spend so far plus the case's expected cost is over 22 USD, or the calls reach 540 (`Budget.admit`, `tests/paid/budget.py`). The suite passes no in-flight reserve, so that term is zero.
3. The 25 USD and 600 call hard caps are checked while spend is added up (`Budget.record`), so running sessions can pass them before the stop.
4. A refusal or a cap stops the suite: later cases are skipped as `OPEN BLOCKER`, which is not a pass. The second failed case also stops it.
5. The overrides that exist are the five limit variables above and the two carried-spend variables `IRONCLAUDE_PAID_SPENT_USD` and `IRONCLAUDE_PAID_SPENT_CALLS`, which add an earlier attempt's spend to the totals. Naming them here authorizes no spend and no override.

### Recorded spend of earlier runs

These figures are estimates from the deliberately high `PRICE_PER_MTOK` table in `budget.py`, not invoices. "At least" marks a total that is known to leave spend out. W49 and W50 are `.dev/tasks/done-archive/2026-W49.tgz` and `2026-W50.tgz`; a record path after them is a member under `.dev/tasks/done/` in that archive.

| USD | Date, source | Covers | Leaves out | Record |
|---|---|---|---|---|
| 10.54 | 2026-12-03, pull request 1145 | attempt 1 of the 2026-12-03 work up to the end of case 0 (coordinator, case 0 worker, case 0 sender) | everything spent after case 0 | W49 `TASK-WF-issueSummary-20261203-083803/artifacts/paid-run/C0.json:38` |
| at least 36.88 | 2026-12-03, pull request 1145 | attempt 1 of that work plus the sum attempt 2 recorded | attempt 1's case 4 worker (no log saved, spend unknown) and, in attempt 2, both case 6 sessions and the coordinator's and case 4 worker's spend after that last sum | W49 `TASK-WF-issueSummary-20261203-083803/artifacts/paid-run/attempt-2/C6.json:43` |
| at least 60.16 (107 calls) | 2026-12-03, pull request 1145 | the recorded sums of attempts 1, 2, 3 and 3b | everything 36.88 leaves out and, in attempt 3, the case 5 sessions (worker and three automation sessions) and the coordinator's and case 4 worker's spend after the last completed sum | W50 `TASK-WF-issueSummary-20261208-163528/artifacts/paid-run/results.md:63` (a later record quoting it) |
| 49.67 (66 calls) | 2026-12-08, issue 1118, pull request 1257 | every saved session log of both attempts of 2026-12-08 | no saved log | W50 `TASK-WF-issueSummary-20261208-163528/artifacts/paid-run/results.md:59` |
| at least 11.27 | 2026-12-08, issue 1142 | the coordinator, case 0 worker, case 0 sender and case 1 worker | the case 2 worker | W50 `TASK-WF-designSpec-20261204-231345/artifacts/rerun-report.md:27` |
| at least about 30.8 | 2026-12-08, pull request 1259 | run one, cases 0 to 3 (complete), and run two, cases 4 and 5 | in run two, the case 5 worker session and the coordinator's spend after the last sum | W50 `TASK-WF-c1C3Source-20261208-180345/artifacts/rerun-report-c4-c6.md:31` |
| 24.66 | 2026-12-22, pull request 1648 (default caps) | the seven sessions of cases 0 to 3 at the case 4 budget check, as its record lists them | not re-checked | `.dev/tasks/done/TASK-WF-issue1332RunTheE-20261222-190926/artifacts/results.md:9` |
| 46.30 (59 calls) | 2026-12-23, pull request 1721 (caps raised) | the 12 session logs of the one green full run, as its record says | not re-checked | `.dev/tasks/done/TASK-WF-fixC4C5Brief-20261223-070222/artifacts/third-run-results.md:14` |

The default caps have not been shown to complete the seven cases.

24.66 and 46.30 are stated as recorded and were not added up again, because their session logs are not in git. 36.88 USD is not the cost of one pass of all seven cases: it is a running total of two attempts.

## What a paid run does

From the docstring of `harness.py`:

- It creates one scratch Orca worktree without an agent, so the overlay can be copied in before any session starts, and one throwaway Orca Run bound to the coordinator terminal.
- It starts one coordinator Claude session (`sonnet`) whose brief only loops on `orchestration check` and acknowledges each delivery, and workers (`haiku`; `sonnet` for the selection case).
- Every session runs with `HOME` set to an isolated folder whose `.claude` holds the edited worker contract.
- A background ticker runs `superclaude asks relay --send` every 5 minutes (`RELAY_EVERY_S = 300`) as a stand-in for the real automation, whose creation needs the owner's go.
- It stops at the first harness error, any Opus model id, an unknown cost, the cost or call cap, or the second failed case. A case that cannot run is skipped with `OPEN BLOCKER`; a skip is never a pass.

Start a paid run only with this command, on Linux, from the repository root. Any pytest run with both switches spends money, and this is the only supported form. It starts the run detached, so the run keeps going when the shell or tool that launched it ends:

```bash
E="$PWD/.dev/eval-runs/paid-$(date -u +%Y%m%dT%H%M%SZ)"; mkdir -p "$E"
IRONCLAUDE_PAID_RUN=1 IRONCLAUDE_PAID_EVIDENCE="$E" setsid sh -c \
  'uv run pytest tests/paid --paid-run -v -p no:cacheprovider; echo $? > "$IRONCLAUDE_PAID_EVIDENCE/exit-status"' \
  < /dev/null > "$E/output.log" 2>&1 &
```

That command starts real model sessions through Orca and spends real money, up to the caps above. It needs a working Orca and the `superclaude` CLI, and the base ref of the scratch worktree is `origin/integration` (`BASE_REF` in `harness.py`). Run it only on purpose. It carries no credential and no `-n`: a paid run is one process. The evidence folder `$E` is under `.dev/eval-runs/`, which git ignores and which outlives pytest's temporary folders. It holds `output.log`, `run.pid` (the pytest process id and its start time), `exit-status` (written when the run ends), `created-names.json` and `cleanup.json`.

### Stop a run

With `E` set to the run's evidence folder, in this order:

1. Confirm that `$E/exit-status` does not exist. If it exists, the run has ended.
2. Take the id from the first line of `$E/run.pid` and confirm with `ps -ww -o lstart=,args= -p <id>` that it is this pytest run: the start time equals the second line of the file and the command is pytest. Keep `-ww`: without it `ps` can cut the command off before it shows pytest.
3. `kill -TERM <id>`.

A launch from a script or a tool ignores interrupt and quit, and one typed into a shell may not. TERM is the stop signal either way. A stop can take several minutes: the current case unwinds first, then cleanup has up to 180 seconds.

After a stop signal no further case starts, and cleanup removes, in this order, the throwaway automation, the terminals of the scratch worktree and the worktree. pytest then exits with status 2. A signal that arrives while the normal final cleanup runs lets it finish, and the run fails.

A forced kill (`SIGKILL`), loss of the host or a crash of the Python interpreter skip cleanup and leave the sessions running, and spending. The Orca Run record always stays.

### Read `cleanup.json`

Each entry of `resources` is one thing the run made: `kind` (`automation`, `terminals` or `worktree`), `outcome`, `detail`, `name` and, when unresolved, `manual`, the command to run by hand.

- `removed`: the remove call succeeded and a whole list no longer shows the thing.
- `absent`: the remove call failed and two whole lists in a row do not show it.
- `unresolved`: nothing proves it is gone. A run that ends with one of these fails and prints the command.

The other keys are `run_kept` (the Orca Run that stays), `signals`, `uncosted_sessions` (started, never costed), `recorded_usd` and `recorded_calls`, `lower_bound` (true after a stop signal: the run spent at least that much) and `may_still_spend`. That last list holds every session with no terminal handle, such as the automation's, for which an empty terminal list proves nothing, and every unresolved thing.

### Find and remove leftovers

`$E/created-names.json` holds the worktree and automation names, each written before its create call, so they are there even after a forced kill. List first. Take an id or a path only from a row whose full recorded name matches exactly (the automation's `name`, the last part of a worktree's `path`), and stop when no row or several rows match. A list that is marked truncated proves nothing. Then remove in this order:

1. `orca-ide automations list --json`, then `orca-ide automations remove <id>`.
2. `orca-ide worktree list --limit 10000 --json` to find the path, then `orca-ide terminal close --worktree path:<path> --all`.
3. `orca-ide worktree rm --worktree path:<path> --force`.

### Checks for the next approved paid run

Free tests use a stand-in for Orca, so the next approved paid run must check two things: that Orca names the worktree folder after the requested name, and that `cleanup.json` matches what Orca really shows. Writing this down authorizes no run.

A first paid run (issue 1118, 2026-12-08) halted case C5 because `automations runs <id>` failed; the harness now passes the id as `--id` (`Suite.net_runs`, `tests/paid/harness.py`).

UNVERIFIED: whether the launch command completes on a given machine (no paid run was made for this page), and the pass and fail evidence table of each case, which the test file points to in `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/` (that folder is now at `.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322` in this checkout; it was not read for this page). The docstring of `harness.py` itself lists three more things it treats as unverified until the pilot runs: that `orca-ide` works under the isolated `HOME`, that a fresh isolated `.claude.json` skips every first-run prompt, and that the gateway writes `cost-state` records.
