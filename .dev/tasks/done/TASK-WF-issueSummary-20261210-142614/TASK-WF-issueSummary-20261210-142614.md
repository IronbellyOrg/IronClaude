---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261210-142614
version: "1"
priority: Medium
created_date: "2026-12-10"
---

# Project Run discovery for the ask relay (issue 1263)

Source: ./source.md
Goal: `superclaude asks relay --check` and `--send` find the project's single Orca Run on their own from a fresh, unbound session, send to exactly that Run, and send nothing (with a clear diagnostic that names `--run`) when the project's Run is missing, ambiguous or unreadable; the coordinator Run rule documents the same lookup.

## Constraints

- Allowed files: `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and the new `tests/asks/test_run_discovery.py`. Keep the whole diff near 300 changed lines. Stop and report instead of editing outside these files.
- Read-only toward Orca: the relay never runs `run-create` or `run-use`, and never changes a binding. Orca is reached only through the existing `orca_runner` of `src/superclaude/cli/sweep/ledger.py`; tests use fakes and never call a live Orca.
- Precedence is fixed: explicit `--run`, then the Run bound to the terminal, then the one Run in `orca orchestration run-list --json` whose objective starts with `COORD-<RepoName>`. RepoName is the repository part of the `origin` remote URL, not the worktree folder name and not Orca's stored upstream.
- Unchanged by design: `src/superclaude/cli/asks/net.py` (the `ironclaude-ask-net` definition), the general sweep selection in `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/scope.py`, the Run ledger, ask content, deduplication and foreign-project filtering, and the `relay.check`, `relay.send` and `relay.run_sweep` signatures that `tests/asks/test_asks.py` calls.
- Every file under `src/superclaude/` is the source of truth: edit there, run `make sync-dev`, never stage anything under the project `.claude/` folder. No tracked mirror of the contract exists; do not edit installed copies under the home `.claude/` folder.
- Existing tests that pin wording stay unchanged and must keep passing: `tests/skills/test_worker_contract.py`, `tests/skills/test_run_use_procedure.py`, `tests/skills/test_coordinator_startup_contract.py`.

## Phase 1: Failing regression first

## Task 1: Add the red regression test for the fresh-session relay

Create `tests/asks/test_run_discovery.py`. Drive the real command with click's `CliRunner` against `superclaude.cli.main.main` (`["asks", "relay", "--send", "--ledger", <tmp file>]`, as `tests/asks/test_asks.py` does around its `test_relay_needs_a_mode`), with these stand-ins patched by `monkeypatch`: the terminal binding reports no bound Run; `relay.orca_runner` answers `orchestration run-list --json` with several Runs of which exactly one has an objective starting `COORD-IronClaude: ` and answers `orchestration send` with an accepted reply; `relay.run_sweep` is replaced by a recorder that returns a payload holding one pending ask (build it with the `payload_of`, `an_ask` and `sweep_of` helpers and the `files` fixture already in `tests/asks/test_asks.py`, importing them or copying the few lines needed) whose `scope.runs` lists that one id; the `origin` lookup returns an IronClaude GitHub URL. Because `relay.send` binds `orca_send` at definition time, patch `relay.orca_runner` (which `orca_send` calls), not `orca_send`. Assert that the recorded sweep call received the matching Run id, that the send went to `run:<that id>`, and that the summary lists the ask under `relayed`. The module also holds an autouse fixture that sets the `SUPERCLAUDE_RUN_LEDGER` environment variable (via `monkeypatch.setenv`) to a file under `tmp_path`, so the scan's Run-ledger writes never reach the developer's real state folder; it applies to every test in the module, including the red run and the Task 4 cases (B1). Run it against the unmodified code and save the output.

Acceptance criteria:
- `tests/asks/test_run_discovery.py` holds one test named for the fresh unbound single-match case and it fails against the current code because the sweep recorder is called without a Run id (or the summary shows `no single Run to send to`); the failing output is saved at ./artifacts/t1-red.log.
- The test uses only fakes: no real `orca`, `git` call outside the patched seams, or network access, and no file outside `tmp_path` is created or changed (`--ledger` moves only the ask ledger; the Run ledger is moved by the autouse fixture) (B1).
- `tests/asks/test_asks.py` still passes unchanged (`uv run pytest tests/asks/test_asks.py -q`).

## Phase 2: Read-only Run discovery in the relay module

## Task 2: Add project Run discovery to relay.py

Depends on: Task 1

In `src/superclaude/cli/asks/relay.py` add a read-only resolver beside `single_run` and `orca_send`. It reuses `orca_runner` (already imported from `superclaude.cli.sweep.ledger`) and `run_ledger.RUN_ID_RE`, and it reads the repository name from `git remote get-url origin` parsed with `parse_origin` of `src/superclaude/cli/issue_watch/launch.py` (the existing pattern also seen in `src/superclaude/cli/issue_watch/repos.py`; confirm the import creates no cycle, else copy the two-line parse). It returns either one validated Run id or a typed failure with a plain diagnostic. Rules:

- Name boundary: an objective matches when it starts with `COORD-` plus the repository name followed by the end of the text or a character that is not a letter, digit, `.`, `_` or `-`. So `COORD-IronClaude: relay` and `COORD-IronClaude` match and `COORD-IronClaude-tools` does not. Matching is case-sensitive on the exact origin name; record that choice in the function docstring.
- Validate the external answers the way `_call` in `src/superclaude/cli/sweep/ledger.py` does: exit code 0, JSON object with `ok` true, a `result.runs` list, every row a dict with a string `id` that fully matches `RUN_ID_RE` (a matching row with a bad id is an error, not a skip) and a string or missing `objective`. An unreadable or non-GitHub `origin`, a timeout, a non-zero exit, malformed JSON or a malformed row is a failure.
- Outcomes are distinct: exactly one match returns its id; zero matches is reported as project Run missing; two or more is reported as ambiguous with the matching ids; a read failure is reported as unreadable with its cause. Each diagnostic ends by naming `--run <id>` as the workaround.
- Nothing here runs `run-create`, `run-use` or `run-current`, writes a file, or changes `single_run`, `_scan`, `check` or `send`.

Acceptance criteria:
- The new function is importable from `superclaude.cli.asks.relay` and, given a fake `orca_runner` and origin, returns the id for one match and a typed failure with distinct missing, ambiguous and unreadable diagnostics, each containing `--run`.
- An objective `COORD-IronClaude-tools: x` does not match origin name `IronClaude`; `COORD-IronClaude: x` does.
- Existing callers keep working unchanged: `relay.check`, `relay.send`, `relay.run_sweep`, `relay.single_run` and `relay.orca_send` keep their signatures and behaviour, and `src/superclaude/cli/asks/net.py` is untouched (`uv run pytest tests/asks/test_asks.py -q` passes).
- `uv run ruff check src/superclaude/cli/asks/relay.py` is clean.

## Phase 3: Wire the command

## Task 3: Resolve the Run in relay_command and update the help text

Depends on: Task 2

In `relay_command()` of `src/superclaude/cli/asks/commands.py`, before the line that builds `functools.partial(relay.run_sweep, run_opt)`, resolve the Run when `--run` is absent:

- Bound Run second: ask the terminal for its binding through the existing `probes.bind_run(probes.Budget())` of `src/superclaude/cli/sweep/probes.py` (it raises `BindingError` when none is bound or Orca cannot answer). When a Run is bound, leave `run_opt` as `None` so the sweep binds it exactly as today and general sweep behaviour is unchanged.
- Tell the two `BindingError` cases apart without editing `probes.py`: `bind_run` raises the message starting `no Run bound` only for a confirmed no-binding answer; any other `BindingError` (its message starts `Orca unavailable`) is an unreadable binding (B2). Test the start of the message with `str(exc).startswith("no Run bound")` (B2).
- Only on a confirmed `no Run bound` call the Task 2 resolver. On a single match set `run_opt` to that id so the same id reaches the sweep (via `relay.run_sweep`) and delivery (`relay.single_run` reads the sweep scope, which now holds that one Run).
- On a missing, ambiguous or unreadable result, or on an unreadable binding (the resolver is not called then, so no send can reach the project Run) (B2): with `--send`, do not run the sweep and send nothing; print the summary JSON with `scan` `failed`, empty `relayed`, `failed` and `skipped`, and a `reason` holding the diagnostic, and exit 1 (the existing exit rule for a failed scan). With `--check`, keep the fail-open policy: write the diagnostic to stderr and exit 0 so the agent runs; never exit 1 for a discovery problem.
- Update the `--run` option help to say: explicit Run id wins, then the Run bound to this terminal, then the one Run whose objective starts with `COORD-<repo>` read from `origin`.

Acceptance criteria:
- The Task 1 test now passes: `uv run pytest tests/asks/test_run_discovery.py -q`.
- With `--run run_aaaaaaaaaaaa` given, no `run-list` or binding call is made and the sweep recorder receives that id.
- `uv run pytest tests/asks/ -q` passes, including `tests/asks/test_asks.py` (`test_run_sweep_passes_the_run_id_to_the_sweep`, `test_send_with_no_single_run_sends_nothing_and_says_so`, `test_relay_needs_a_mode`).
- Dependents of `relay_command` still import and register: `src/superclaude/cli/asks/__init__.py` and `src/superclaude/cli/main.py` (the `test_the_asks_group_is_registered_and_install_net_dry_run_prints_the_command` test passes).
- `uv run superclaude asks relay --help` shows the new fallback sentence.

## Phase 4: Complete the test matrix

## Task 4: Extend tests/asks/test_run_discovery.py to the full matrix

Depends on: Task 3

Add mocked cases to `tests/asks/test_run_discovery.py`, all with fakes and no live Orca:

- Precedence: explicit `--run` wins over a bound Run and over a matching objective; a bound Run wins over a matching objective and no `run-list` call is made.
- Project match: exactly one match is used for both the sweep and the send; a Run whose objective names another project (`COORD-Other: x`) is never chosen; a longer lookalike (`COORD-IronClaude-tools: x`) is not a match; two matches are ambiguous and zero are missing, each sending nothing and printing a diagnostic that contains `--run`, with distinct wording for missing and ambiguous.
- Bad input: invalid Run id in a matching row, malformed `run-list` JSON, `ok` false, non-zero exit, a timeout, and an unreadable or non-GitHub `origin` each produce no send and a diagnostic.
- Modes: under `--check` every discovery failure exits 0 (fail open, never 1) and the sweep is not mistaken for a complete empty scan; under `--send` every failure exits 1 with `scan` `failed` and `relayed` empty.
- Binding read failure: the binding stand-in raises `BindingError` with the real `Orca unavailable (...)` message while `run-list` would return one matching Run; nothing is sent, `run-list` is never called, `--send` exits 1 with `scan` `failed`, and `--check` writes stderr and exits 0 (B2).
- Binding message pin: a case raises the real `bind_run` no-binding message by driving `probes.bind_run` with a fake `run-current` answer for no binding (not a hand-written string), and asserts discovery then runs; a future wording change of `no Run bound` fails this test (B2).
- Read-only: the fake `orca_runner` fails the test if it is ever asked for `run-create` or `run-use`.

Acceptance criteria:
- `uv run pytest tests/asks/test_run_discovery.py -q` passes with at least one test per bullet above.
- Removing the boundary check from the resolver in `src/superclaude/cli/asks/relay.py` makes the lookalike test fail (confirm once locally, then restore it).
- `uv run pytest tests/asks/ tests/sweep/ -q` passes; the dependents of `relay.py` named in the codegraph record (`tests/paid/test_terminal_asks_real.py`, `tests/sweep/test_report.py`) still collect and pass without edits.
- `uv run ruff check tests/asks/test_run_discovery.py src/superclaude/cli/asks/` is clean and `uv run ruff format --check` on the same paths passes.

## Phase 5: Contract documentation

## Task 5: Update the Run rule in WORKER-CONTRACT.md

In `src/superclaude/core/WORKER-CONTRACT.md`, section `### Run rule` (the bullets that start with "One Run per project is the policy"), make two additions and keep every existing sentence that `tests/skills/test_worker_contract.py` (the `run-rule` entry) and `tests/skills/test_run_use_procedure.py` pin:

- In the restart bullet ("After every restart or resume ..."), add that before binding with `run-use` the coordinator first looks for the project's Run in `orca orchestration run-list` by the objective prefix `COORD-<RepoName>` (RepoName is the repository part of the `origin` remote), the same lookup `superclaude asks relay` uses when no Run is bound; the lookup only finds the Run, `run-use` stays the coordinator's duty and the relay never binds.
- In the bullet that lets the coordinator run `run-create` on the person's instruction, require that a newly authorized project Run's objective starts with `COORD-<RepoName>` so the lookup can find it, and say an existing Run whose objective lacks the prefix is reported to the person, not renamed or replaced.

Do not alter the one-Run policy, the permission wording for `run-create`, the second-Run sentence, the rollover rule, the Task title rule or the worker ban on `run-create` and `run-use`.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_run_use_procedure.py tests/skills/test_coordinator_startup_contract.py -q` passes with those test files unchanged.
- `git diff` of `src/superclaude/core/WORKER-CONTRACT.md` shows additions only inside the Run rule section and deletes none of the eight phrases pinned in the `run-rule` entry of `tests/skills/test_worker_contract.py`.
- `make sync-dev` then `make verify-sync` report no difference, and `git status --short` shows no change under the project `.claude/` folder other than what sync-dev leaves ignored.
- The whole change touches only the four allowed files; `git diff --stat` stays near 300 changed lines.
