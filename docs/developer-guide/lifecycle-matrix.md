# Ask-Relay Lifecycle Matrix

This page says how the recurring ask-relay automation is checked from a fresh process, which of seven lifecycle rows each check covers, and what it does not cover. It follows issue 1271. It is for `master` only: it is not in tag `v6.1.0`. The shipped test is the file `test_alt_c.py`; until it is placed under `tests/asks/`, it sits in the evaluation folder of issue 1271.

Terms used here:

- **Ask-relay** is the recurring Orca automation that runs `superclaude asks relay --check` as its precheck and `superclaude asks relay --send` inside its prompt. Both command strings are read from `src/superclaude/cli/asks/net.py` (`PRECHECK` and `PROMPT`).
- A **Run** is one Orca orchestration run. A **sweep** is one run of `superclaude sweep run`, the read-only report on Runs, worktrees and sessions.
- The **matrix** is the process-level test package that was built for this issue: 16 case ids that start the two shipped commands as fresh child processes against a strict fake of the Orca CLI, with no real Orca, no model and no network.

## What was decided

The matrix was built, run and measured against the code before and after the fix of issue 1263 (the unbound session that had no project Run to send to). The adoption rule was written before any result: adopt the matrix only if no cheaper check catches the same defect. A cheaper check did. One in-process test, `test_the_sweep_gets_the_project_run_when_no_run_is_bound` (called ALT-c in the evaluation), stubs the terminal binding, the project lookup and the sweep, and asserts that the sweep is started with the project Run. It is green on the current code and red 3 of 3 on the code from before the fix and on a copy of the current code with the project lookup removed. The matrix package is therefore not part of the shipped set. This page keeps the map of the seven rows so that nothing is implied to be covered that is not.

## The seven rows

"Covered" means covered by the shipped test above. The matrix column names the case that was built and measured; it is not shipped.

| Row | Input | Expected result | Matrix case (built, not shipped) | Covered by the shipped test |
|---|---|---|---|---|
| control (the only case that passes `--run`) | an explicit Run is given and one open ask exists | the ask is sent to that Run, with no `run-current` and no `run-list` call | `test_explicit_run_delivers` | not covered |
| fresh session | no Run bound, one project Run in the Run list, one open ask | the ask is sent once to that Run, and no `--run` is given | `test_fresh_session` | partly: the sweep is started with the project Run; the send itself is not run |
| restart | the same state, a new process pair after a delivery | nothing is sent again | `test_restart_does_not_resend` | not covered |
| unbound | no Run bound, no project Run in the list | a diagnostic that names `--run`, no scan, no send | `test_unbound_without_project_run` | not covered by it; the existing tests in `tests/asks/test_run_discovery.py` assert the zero-Run outcome in-process |
| one Run | the project Run found by the lookup, or the Run bound to the terminal | a recorded send to that Run | `test_one_run_delivers` | partly: the lookup case only, up to the sweep |
| several Runs | two Runs name the project, plus a look-alike project | no send; the diagnostic gives the count and both ids | `test_unbound_with_two_project_runs` | not covered by it; the existing tests in `tests/asks/test_run_discovery.py` assert the several-Run outcome in-process |
| several projects | open asks in a sibling checkout, a foreign project and a look-alike project | the checkout and its sibling are sent; the others never are | `test_foreign_project_ask_is_not_relayed` | not covered; the relay's own project filter is pinned in-process at `tests/asks/test_asks.py:59` |
| installed copy older than source | an older `superclaude` first on `PATH` | the relay and its sweep child use the same first copy | `test_first_superclaude_on_path_serves_both_processes` | not covered |

Limits stated with the rows. Restart means a new process pair over persisted files, not an Orca restart. The installed-copy row proves only which `superclaude` `PATH` picks (`shutil.which` in `src/superclaude/cli/asks/relay.py`); it does not prove a package upgrade or `superclaude install`, and it holds the same result on every tree, so it detects no defect. No test of the matrix or of the shipped set carries an expected-failure mark or a skip.

## Producer-backed cases and the bound-then-binding-lost path

Two cases cover the shapes the Run list can take: `test_unreadable_run_list` (the lookup exits 7) and `test_match_then_malformed_row` (a valid match followed by a row that is not an object). Neither is covered by the shipped test.

The Run-ledger shapes (zero, one, several and pruned-empty) reach the unmodified command only through one path. A Run is bound, so the relay starts the sweep with no `--run`. The sweep's own first `run-current` call then fails, so it falls back to the Run ledger. The three cases of `test_bound_then_binding_lost` (zero, several, pruned-empty) drive that path with a scripted pair of replies. Each ends with exit 1 and the reason "no single Run to send to", and sends nothing. A fourth shape, a ledger that names only one Run, was run once and recorded, not asserted: the relay delivered to that ledger Run, which was not the Run the terminal had been bound to. That observation is handed to issue 1272. None of these cases is covered by the shipped test.

## The seven acceptance criteria of the issue

| What the criterion asks | Met by |
|---|---|
| The shipped commands run in fresh processes with no injected Run and no real Orca | the matrix (all cases); the shipped test is in-process and does not meet this |
| This page maps the rows to cases, inputs, expected results and limits | this page |
| One Run gives a recorded send; several projects give no foreign delivery; a repeat sends nothing | the matrix rows above; the shipped test covers none of the three, because it stops at the sweep and records no send |
| The zero-Run and several-Run rows fail on the old failure and pass on today's code, with no expected-failure marks | the matrix rows `unbound` and `several Runs` (red on the code before the fix, green now); the existing in-process tests keep the assertions on the shipped code |
| The Run-list shapes are covered and the free suite passes with the existing paid-test skips | the producer-backed cases; `uv run pytest tests/lifecycle tests/asks tests/sweep tests/paid` gave 1396 passed and 8 skipped with the matrix in place (1345 passed and the same 8 skips without it) |
| Fake replies reuse the captured replies, unexpected calls are rejected, every write stays in the temporary layout | the fake and the row fixture of the matrix |
| An evaluation report records the eval points, the baseline-versus-treatment results, the alternatives, the decision and the real-host output | the evaluation report of issue 1271 |

## Coverage inventory

Ask-relay is the only recurring job covered. This page makes no claim about any other recurring Orca automation or any other launch definition.

## Limits

- How Orca's precheck runner executes the command string (the timeout and the shell) is not verified here (`src/superclaude/cli/asks/net.py`, `PRECHECK_TIMEOUT_S`).
- The environment of the real automation (the variable `ORCA_CLI_COMMAND` unset, `orca-ide` versus `orca`, `superclaude` missing from `PATH`) and the folder it launches from are handed to issue 1272.
- The real-host observation was read-only: the run-current binding, the Run list shape, the origin remote and the `superclaude` on `PATH`. It shows that the lookup is compatible with the real Run list. It does not show a delivery.
- The sweep drops transcripts of other projects before the relay's own filter sees them, so the matrix row for several projects cannot reach that filter. That is why the filter is pinned in-process at `tests/asks/test_asks.py:59`.

## Isolation, runtime and how to run the matrix

The matrix builds its environment from scratch for every case: a linked checkout under the test's temporary folder, a private home, state and ledger folders, a `PATH` that holds only shims, and a fake Orca that rejects any call outside its allowlist and records every call. Every write lies under that folder; the source tree under test and the interpreter are read-only inputs. Each process has a 20 second limit (to be raised to 30 seconds only if CI shows timeouts, with a note here).

Measured: the module `tests/lifecycle/test_launch_paths.py` runs in about 26 seconds, and the whole free suite (`tests/lifecycle`, `tests/asks`, `tests/sweep`, `tests/paid`) in about 36 seconds.

To run the matrix where it exists: `uv run pytest tests/lifecycle`. The variable `LIFECYCLE_SUPERCLAUDE_SRC` names the `src` folder of the tree to test (default: this checkout); `LIFECYCLE_EVIDENCE_DIR`, when set, makes each case copy its receipts and process outputs into a folder of that name.
