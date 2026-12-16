# Paid Real-Model Tests (`tests/paid`)

This page explains the one part of the test suite that costs real money: `tests/paid`. It is for maintainers who run it or change it. The ordinary suite (`make test`) never spends anything here, because every paid test is skipped unless two switches are both on.

Every statement comes from the code at tag `v6.4.0` (commit `f06c16c61`), from `tests/paid` in this checkout, or from a free run of those tests. Nothing on this page was verified by a paid run: a paid run starts real Claude sessions, and none was made for this page. The folder `tests/paid` is not in tag `v6.1.0` (checked with `git ls-tree`); it is in tag `v6.4.0`.

## What is in the folder

| File | What it holds |
|---|---|
| `budget.py` | The two switches, the cost and call counter, and every cap. It starts no session and spends nothing |
| `harness.py` | The mechanics of a paid run: a scratch Orca worktree, a throwaway Orca Run, a coordinator session, workers, an isolated `HOME`, and a timer |
| `overlay.py` | Copies the files edited in the checkout into the scratch worktree before any session starts, then reads each copy back by hash |
| `timing.py` | Reads delivery times and evidence from session transcripts, never from a claim |
| `test_terminal_asks_real.py` | The real cases: a pilot (C0) and six more (C1 to C6), seven tests in all |
| `test_budget.py`, `test_harness.py` | Free tests of the pure parts (budget rules, Orca reply parsing, command building) |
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
| A case may start only if spent + expected cost + the in-flight reserve is at most | 22 USD |
| A case may start only if the calls so far are under | 540 |
| Failed cases that stop the suite | 2 |
| Retries in the whole suite (harness failures only) | 2 |
| Opus | Any model id containing `opus` stops the suite |
| Unknown cost | Stops the suite (it fails closed) |

Cost and model ids are read from the session transcript. The cost is the last `cost-state` record's `totalCostUSD`. While a session is still running and has no such record, the cost is estimated from each assistant record's token counts with a deliberately high price table (`PRICE_PER_MTOK`), so the estimate can only overcount. The expected cost used for admission is a fixed table per case (`EXPECTED_USD` in `harness.py`: C0 0.5, C1 1.0, C2 2.0, C3 1.0, C4 1.5, C5 2.0, C6 2.0).

Five limits can be changed by environment variable, read each time a limit is checked (added for issue 1118): `IRONCLAUDE_PAID_CAP_USD`, `IRONCLAUDE_PAID_CAP_CALLS`, `IRONCLAUDE_PAID_ADMIT_USD`, `IRONCLAUDE_PAID_ADMIT_CALLS` and `IRONCLAUDE_PAID_MAX_FAILED_CASES`. An unset or empty value keeps the default. A value that is not a finite number raises an error that names the variable. The retry limit and the no-Opus rule have no override.

## What a paid run does

From the docstring of `harness.py`:

- It creates one scratch Orca worktree without an agent, so the overlay can be copied in before any session starts, and one throwaway Orca Run bound to the coordinator terminal.
- It starts one coordinator Claude session (`sonnet`) whose brief only loops on `orchestration check` and acknowledges each delivery, and workers (`haiku`; `sonnet` for the selection case).
- Every session runs with `HOME` set to an isolated folder whose `.claude` holds the edited worker contract.
- A background ticker runs `superclaude asks relay --send` every 5 minutes (`RELAY_EVERY_S = 300`) as a stand-in for the real automation, whose creation needs the owner's go.
- It stops at the first harness error, any Opus model id, an unknown cost, the cost or call cap, or the second failed case. A case that cannot run is skipped with `OPEN BLOCKER`; a skip is never a pass.

The command to start a paid run is the two switches together, for example:

```bash
IRONCLAUDE_PAID_RUN=1 uv run pytest tests/paid --paid-run -v -p no:cacheprovider
```

That command starts real model sessions through Orca and spends real money, up to the caps above. It needs a working Orca and the `superclaude` CLI, and the base ref of the scratch worktree is `origin/integration` (`BASE_REF` in `harness.py`). Run it only on purpose.

A first paid run (issue 1118, 2026-12-08) halted case C5 because `automations runs <id>` failed; the harness now passes the id as `--id` (`Suite.net_runs`, `tests/paid/harness.py`).

UNVERIFIED: whether this exact command completes on a given machine (no paid run was made for this page), and the pass and fail evidence table of each case, which the test file points to in `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/` (that folder is now at `.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322` in this checkout; it was not read for this page). The docstring of `harness.py` itself lists three more things it treats as unverified until the pilot runs: that `orca-ide` works under the isolated `HOME`, that a fresh isolated `.claude.json` skips every first-run prompt, and that the gateway writes `cost-state` records.
