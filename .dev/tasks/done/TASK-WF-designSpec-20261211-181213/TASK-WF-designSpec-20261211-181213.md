---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261211-181213
version: "1"
priority: Medium
created_date: "2026-12-11"
---

# Add the process-level lifecycle matrix for the ask-relay automation, its document and its eval (issue 1271)

Source: ./source.md
Goal: `uv run pytest tests/lifecycle` runs the shipped ask-relay automation's own precheck and prompt command as fresh child processes against a strict fake Orca and a real sweep child, covering the seven lifecycle rows and the producer-backed cases; `docs/developer-guide/lifecycle-matrix.md` maps them; `.dev/issues/1271/eval.md` records the baseline-versus-treatment evaluation, the one-line-alternative comparison, the adoption decision and a read-only real-host observation.

## Constraints

- Production code is read-only: change nothing under `src/`. Do not edit `tests/asks/`, `tests/sweep/`, `tests/paid/`, `pyproject.toml`, `.github/` or anything under `.claude/`. Reuse existing helpers by import and captured fixtures by reading them in place.
- Issue 1263 is already fixed (PR 1274, merge commit `f4aa02101`). No new test carries `xfail`, `skip`, `skipif`, `importorskip` or a 1263 mark; the zero- and several-Run rows are plain assertions that pass at HEAD and are red on code from before that fix. The issue text that asks for marked expected failures is superseded by this fact.
- `tests/lifecycle/fake_orca.py` and `tests/lifecycle/launch_superclaude.py` use only the standard library and run on Python 3.10 (the CI version; ruff targets py310 with line length 88). Add no pytest marker (`--strict-markers` is on). Run Python through `uv run`; never use `python -m` or bare `pip`.
- The tests never touch a real Orca, a model session or the network. Every child gets an environment built from scratch, with every write destination under the case's `tmp_path`; no write may land outside it. The selected source tree (`LIFECYCLE_SUPERCLAUDE_SRC`: the real `src/` at HEAD, or an eval tree under the runner's scratch folder) and the Python interpreter are read-only inputs and may lie outside `tmp_path`; `-B` and `PYTHONDONTWRITEBYTECODE=1` keep them unwritten.
- Build order: the eval runner (Task 7) is built right after the first delivery row so that eval point E2 can run early. The logs of eval points E1, E2 and E3 are written under `./artifacts/` by the tasks that reach them and are pasted into the eval report by Task 13.
- Stop rule: if the Task 6 spike cannot make a real sweep child surface the fixture ask (after adding the captured worker-show and tab-map recipes), stop and end the message with a `DECISION NEEDED:` line; never fall back to an in-process stand-in.
- The real-host step is read-only: run only the five commands of Task 12; never run `superclaude asks relay` or `superclaude sweep run` against the host.
- Make no commit and open no pull request as part of this plan. Never print or record a token, password, key or credential; name the file that holds one instead.
- Size: about 570 test and helper lines and about 940 lines in all, about 14 hours (13 to 16); the issue's under-250-lines estimate does not hold. No row is cut to meet an estimate; if the owner holds 15 hours, the cut order is the three ledger cases of Task 11, then row R7 as a document-only limit, then the idle half of R1.
- `tests/lifecycle/test_jobs.py` (about 25 lines) is one file the design did not list; it holds the reader's definition checks.

## Phase 1: Stand-ins every case relies on

## Task 1: Create the job reader `tests/lifecycle/jobs.py` and its checks

Covers: REQ-1271001

Before creating any file, record the baseline of the existing suites: run `uv run pytest tests/asks tests/sweep tests/paid` once and write its passed and skipped counts to `./artifacts/suite-counts-p0.log` (source phase P0).

Create `tests/lifecycle/__init__.py` (empty: `tests/__init__.py`, `tests/asks/__init__.py` and `tests/sweep/__init__.py` exist, and a package marker makes `from tests.asks.test_run_discovery import orca_row, LEGACY_ROW` resolve in later tasks), `tests/lifecycle/jobs.py` and `tests/lifecycle/test_jobs.py` (design sections 4.1 and 9).

`jobs.py` is about 25 lines and imports no pytest, because the eval runner of Task 7 imports it. It holds a frozen dataclass `LaunchedJob(name, precheck, prompt_command)` and `job_from_net_source(src_root)`. The function reads `<src_root>/superclaude/cli/asks/net.py`, parses it with `ast`, takes the module-level assignments to `PRECHECK` and `PROMPT` and evaluates them with `ast.literal_eval`; the two adjacent string literals of `PROMPT` (`src/superclaude/cli/asks/net.py:22-25`) are one constant after parsing and nothing is executed. The prompt command is the single match of `re.findall(r"Run: (superclaude [^.]+)\.", PROMPT)`; zero matches or more than one raise an error. A module constant `ASK_RELAY = job_from_net_source(<tree>)` uses the tree named by the environment variable `LIFECYCLE_SUPERCLAUDE_SRC` when set, else `Path(__file__).resolve().parents[2] / "src"`. This is the only place a shipped command string enters the tests, so an eval tree is judged by its own strings.

`test_jobs.py` holds the definition checks: for the default tree `ASK_RELAY.precheck == net.PRECHECK` and `ASK_RELAY.prompt_command` occurs inside `net.PROMPT` (this guards the reader); both start with `superclaude asks relay` and contain no `--run`; a temporary `net.py` whose prompt holds zero, or two, `Run: superclaude ...` sentences makes `job_from_net_source` raise.

Acceptance criteria:
- `./artifacts/suite-counts-p0.log` holds the passed and skipped counts of `tests/asks tests/sweep tests/paid` taken before any file of this plan was created.
- `uv run pytest tests/lifecycle/test_jobs.py` passes; for the default tree `ASK_RELAY.precheck` is `superclaude asks relay --check` and `ASK_RELAY.prompt_command` is `superclaude asks relay --send`, equal to `net.PRECHECK` and found in `net.PROMPT`.
- The zero-match and two-match temporary sources each raise instead of guessing; the check fails if the reader silently takes the first match.
- `grep -n 'asks relay' tests/lifecycle/*.py` shows only prefix assertions and no retyped command used as an input.
- `jobs.py` imports no pytest and passes `uv run ruff check tests/lifecycle`.
- `src/superclaude/cli/asks/net.py` is unchanged, so its other consumers keep working: `net.install_net` and `net.create_args` (`net.py:31`, `net.py:77`) and the install test that pins the precheck string (`tests/asks/test_asks.py:460`).

## Task 2: Create the strict fake Orca `tests/lifecycle/fake_orca.py` and its self-test

Covers: REQ-1271006

Depends on: Task 1

Create `tests/lifecycle/fake_orca.py` (about 90 lines, standard library only, Python 3.10) and `tests/lifecycle/test_fake_orca.py` (about 40 lines). Design section 4.2 is the specification.

The fake is started as `<python> -B fake_orca.py <argv...>` (a later task writes the two-line `/bin/sh` shim that does this). It reads two environment variables: `FAKE_ORCA_STATE` (a JSON file) and `LIFECYCLE_RECEIPT` (the shared receipt file). A module constant `TEMPLATES` holds the argv table, with the placeholder names `<run>`, `<dispatch>`, `<limit>`, `<cursor>` of `probes`: the twelve `ALLOWED_ORCA` templates (`src/superclaude/cli/sweep/probes.py:62-87`), `orchestration run-list --json`, and the send form of `relay.orca_send` (`src/superclaude/cli/asks/relay.py:277-291`): `orchestration send --to run:<run> --type status --subject <text> --body <text> --json`. Placeholders are validated with the sweep's own shapes: `run_[0-9a-f]{12}`, `ctx_[0-9a-f]{12}`, an integer limit, a non-empty cursor.

State file schema: `run_current` (a list of replies; the n-th call gets item n and the last item repeats), `run_list` (one reply), `send` (one reply, default `{"stdout": "{\"ok\": true, \"result\": {\"id\": \"msg_1\"}}"}`) and `replies` (a map from the argv joined by single spaces to a reply, for every sweep read). A reply is `{"stdout": str, "exit": int}` with `exit` defaulting to 0. The position of the ordinal list lives in a JSON file named `<state file>.counters`, rewritten atomically after each served call. Each call appends one receipt line `{"kind": "orca", "argv": [...], "pid", "ppid", "accepted", "exit", "why": "ok" | "rejected: <reason>"}` to `LIFECYCLE_RECEIPT`, opened with `O_APPEND`, written in one `write` call and under 4096 bytes. Fail closed: an argv outside `TEMPLATES`, a valid template with an extra or a missing operand, or a valid template with no configured reply prints `unexpected fake call: <argv>` on stderr, writes a rejected receipt line and exits 97. No sleep, no network, no clock.

`test_fake_orca.py` checks: every `probes.ALLOWED_ORCA` template, expanded with valid sample values, plus `run-list` and `send`, is accepted when configured; `set(fake_orca.TEMPLATES) >= set(probes.ALLOWED_ORCA)`; an invalid verb exits 97 and writes a rejected line; a valid verb with an extra operand exits 97; a valid but unconfigured verb exits 97; three `run-current` calls on a two-item ordinal list `[A, B]` return A, B, B.

Acceptance criteria:
- `uv run pytest tests/lifecycle/test_fake_orca.py` passes, covering the six checks above, and fails if a template is removed from `TEMPLATES`.
- Drift in the allowlist turns this test red before any matrix case: `probes.ALLOWED_ORCA` is consumed by `probes.check_orca_argv` (`src/superclaude/cli/sweep/probes.py:308`) and pinned by `tests/sweep/test_probes_allowlist.py:420` and `:429`, which keep passing because nothing under `src/` or `tests/sweep/` changes.
- `fake_orca.py` imports only the standard library and passes `uv run ruff check tests/lifecycle`; every rejected call leaves a rejected receipt line and exit code 97.
- The fake serves exactly what the state file holds: no reply is invented, so the no-binding text and the sweep envelopes of later tasks come from the captured fixtures.

## Task 3: Create the launcher `tests/lifecycle/launch_superclaude.py`

Covers: REQ-1271001

Create `tests/lifecycle/launch_superclaude.py` (about 40 lines, standard library plus the selected tree's `superclaude`). Design section 4.3 is the specification.

Call form: `launch_superclaude.py --shim-id <id> <superclaude argv...>`. Environment: `LIFECYCLE_SUPERCLAUDE_SRC` (default `Path(__file__).resolve().parents[2] / "src"`) and `LIFECYCLE_RECEIPT`. Steps: strip `--shim-id <id>` from the argument list; put the selected `src` at `sys.path[0]`; import `superclaude`; append one receipt line `{"kind": "superclaude", "shim": id, "argv", "module_file": superclaude.__file__, "pid", "ppid"}`; for `sweep run` only, tee `sys.stdout` into a buffer; call `superclaude.cli.main.main(args=argv, prog_name="superclaude")` in click's default standalone mode (so exit codes and usage errors are unchanged) and catch `SystemExit`; for `sweep run`, parse the buffer and append `{"kind": "sweep-result", "pid", "exit", "scope_root", "scope_runs", "ask_ids", "coverage_complete"}` (a parse failure writes `"parse": false`); re-raise `SystemExit` with the same code. Receipt lines are opened with `O_APPEND`, written in one `write` call and kept under 4096 bytes, so a sweep summary holds ids and counts and never the whole JSON. The identity `<id>` is a literal argument, never an environment variable, because `relay.run_sweep` passes no `env` (`src/superclaude/cli/asks/relay.py:50-56`) and a variable would reach the grandchild whichever executable `shutil.which` picked.

Acceptance criteria:
- Running `uv run python tests/lifecycle/launch_superclaude.py --shim-id head --version` with `LIFECYCLE_RECEIPT` set to a scratch file prints the same text as `uv run superclaude --version` and appends exactly one `superclaude` line whose `module_file` lies under `src/` and whose `shim` is `head`.
- With `LIFECYCLE_SUPERCLAUDE_SRC` pointing at another source tree, `module_file` lies under that tree.
- What a parent reads on stdout and stderr, and the exit code, are identical to a direct `superclaude` run; this matters because `relay.run_sweep` parses the sweep's stdout JSON (`src/superclaude/cli/asks/relay.py:61-66`) and treats a non-zero exit as a failed scan (`relay.py:59-60`), and `relay_command` resolves the entry through `pyproject.toml:70-71` (`superclaude.cli.main:main`).
- The file imports only the standard library and the selected tree, and passes `uv run ruff check tests/lifecycle`.

## Phase 2: Row fixture and the first delivery

## Task 4: Build the row layout, environment, shims and process runner in `tests/lifecycle/conftest.py`

Covers: REQ-1271001, REQ-1271006

Depends on: Task 1, Task 2, Task 3

Create `tests/lifecycle/conftest.py` (the core of about 175 lines; Task 5 adds the rest) and create `tests/lifecycle/test_launch_paths.py` holding two layout tests. Design section 4.4 is the specification.

Layout under the case's `tmp_path`: `proj/IronClaude/` is the main repo (`git init` with no commit, a `.git/` directory, `git remote add origin https://github.com/IronbellyOrg/IronClaude.git`); `proj/IronClaude/.git/worktrees/issue-1/` is a hand-written admin directory with the files `HEAD` (`ref: refs/heads/main`), `commondir` (`../..`) and `gitdir` (the checkout's `.git` path); `proj/worktrees/IronClaude/issue-1/` is the checkout (the working directory of every command; its `.git` is a file reading `gitdir: <main>/.git/worktrees/issue-1`); `proj/worktrees/IronClaude/issue-2/` is a sibling checkout; `other/worktrees/OtherProject/issue-5/` is a foreign project; `other/worktrees/IronClaude-tools/issue-5/` is a look-alike project; `home/`, `state/`, `bin/`, `bin-old/` and `receipts/` sit outside `proj/`. The checkout's parent folder holds only the checkout and its siblings. A linked checkout is required because the sweep scope is `{root, main, <main.parent>/worktrees/<main.name>}` (`src/superclaude/cli/sweep/scope.py:35-43`, `63-110`) while the relay keeps every folder beside the root (`src/superclaude/cli/asks/relay.py:115-123`); a plain `git init` checkout would put siblings outside the sweep scope. If git or `project_scope` rejects the hand-written admin directory, fall back inside this task to `git worktree add` after a seed commit whose author comes from `GIT_AUTHOR_*` and `GIT_COMMITTER_*` variables set only in the fixture; if neither works, stop and send a `DECISION NEEDED:` line.

Environment, built from scratch and never copied from the pytest process: `PATH` is `bin/` only (`bin-old/:bin/` for row R7), where `bin/` holds symlinks to `git` and `sh` plus two-line `#!/bin/sh` shims named `superclaude` (`exec "<sys.executable>" -B "<launcher>" --shim-id <id> "$@"`, mode 0755) and `orca` (`exec "<sys.executable>" -B "<fake_orca.py>" "$@"`); there is no `/usr/bin:/bin` tail. `HOME` is `home/` and `XDG_STATE_HOME` is `state/` (the sweep reads both, `src/superclaude/cli/sweep/commands.py:532-533`); `SUPERCLAUDE_ASK_LEDGER` is `state/asks.json` and `SUPERCLAUDE_RUN_LEDGER` is `state/run-ledger.json` (`src/superclaude/cli/asks/store.py:32`, `src/superclaude/cli/sweep/ledger.py:402-405`); `ORCA_CLI_COMMAND` is the absolute path of `bin/orca`, so both `probes.orca_binary()` (`probes.py:296-298`) and `ledger.orca_binary_path()` (`ledger.py:193-205`) resolve to the fake; `GIT_CONFIG_GLOBAL` is an empty scratch file and `GIT_CONFIG_NOSYSTEM` is `1`; `PYTHONDONTWRITEBYTECODE` is `1` and the shims pass `-B` (not `-I`, which would ignore the variable); `LC_ALL` is `C.UTF-8`; `FAKE_ORCA_STATE` is `receipts/state.json`, `LIFECYCLE_RECEIPT` is `receipts/receipt.jsonl` and `LIFECYCLE_SUPERCLAUDE_SRC` is the selected tree.

A `Row` object (the test-facing handle) asserts at construction that every path-valued variable except `LIFECYCLE_SUPERCLAUDE_SRC` starts with `str(root)`, and that `LIFECYCLE_SUPERCLAUDE_SRC` names an existing directory. `Row.run(argv_or_command, shell=False)` starts the child with `subprocess.Popen(..., start_new_session=True, cwd=checkout, env=<the environment>)`, waits with `communicate(timeout=20)`, kills the whole process group on timeout, reaps it and fails the test, and fails when a case exceeds 60 seconds in total; it deletes `<state file>.counters` first and returns a `Proc` with `returncode`, `stdout` and `stderr`. Row also offers `receipt()` (the parsed receipt lines in file order; the file order is the sequence), `explain()` (the row id and the tail of the receipt, used in assertion messages) and a teardown check, `Row.check_receipts()`, run when the fixture is torn down: every path found in the receipts (except the `module_file` of `superclaude` lines, which must lie under the selected tree as Tasks 3 and 6 check), both ledgers, their lock sidecars and a sweep `report_path` lies under `root`, the receipts hold no `rejected` line, and a module-level fixture shows the real checkout's `.dev/sweeps/` listing did not change.

The two layout tests in `test_launch_paths.py`: `test_row_layout_is_a_linked_checkout` (inside the checkout `git rev-parse --show-toplevel` and `git remote get-url origin` succeed with the row's `PATH`; `.git` is a pointer file; `project_scope(checkout)` is known; the checkout's parent holds only the checkout and its sibling) and `test_row_environment_is_built_from_scratch` (every path-valued variable other than `LIFECYCLE_SUPERCLAUDE_SRC` lies under `str(root)`; `PATH` holds only the private folders; with the outer `SUPERCLAUDE_ASK_LEDGER` and `SUPERCLAUDE_RUN_LEDGER` set to non-existent sentinel paths in the pytest process, both sentinels are still absent after a child ran).

Acceptance criteria:
- `uv run pytest tests/lifecycle/test_launch_paths.py -k "layout or environment"` passes, and `git remote get-url origin` inside the checkout prints the fork URL so that `relay.origin_repo_name` (`src/superclaude/cli/asks/relay.py:157-177`) will read the name `IronClaude`.
- `project_scope` (`src/superclaude/cli/sweep/scope.py:73-110`) returns a known scope for the hand-written checkout, and `_find_root` (`src/superclaude/cli/sweep/commands.py:91-97`) finds the checkout from the working directory, so the sweep child inherits the right root.
- A child that never exits is killed with its whole process group within the 20 second limit and the test fails with `Row.explain()` output; a write-destination override outside `tmp_path` (for example `HOME` or `SUPERCLAUDE_RUN_LEDGER`) makes `Row` construction fail, while `LIFECYCLE_SUPERCLAUDE_SRC` pointing at a tree outside `tmp_path` (the real `src/`, or a scratch tree as the Task 7 runner sets it) is accepted.
- Run twice at once with `uv run pytest tests/lifecycle -k "layout or environment" -n 2` or as two concurrent processes, the cases do not interfere (each uses its own `tmp_path`).
- `uv run ruff check tests/lifecycle` is clean and no file under `src/` changed.

## Task 5: Add the world builders, the three oracles and the evidence hook to `tests/lifecycle/conftest.py`

Covers: REQ-1271005, REQ-1271006

Depends on: Task 4

Extend `tests/lifecycle/conftest.py` (about 60 more lines) and add three fixture self-checks to `tests/lifecycle/test_launch_paths.py`. Design sections 4.4 and 7.3 are the specification.

`World` is a frozen dataclass: `run_current` (a tuple of ordinal replies for `orchestration run-current`, default the no-binding reply), `run_list` (rows, or one raw reply for the unreadable cases; default the legacy row only), `ledger_runs` (tuple of `LedgerRun(id, tied=True, outside_scope=False)`), `ledger_present` (write `state/run-ledger.json` or leave it absent), `asks` (tuple of `AskSpec(name, where="own|sibling|foreign|lookalike", question)`), `seeded_asks` (ask-ledger rows to seed, such as a pending row with `run_id` of another Run), `shims` (default one `ShimSpec("head", "bin")`; row R7 puts `ShimSpec("old", "bin-old")` first) and `src` (the selected tree). Fixed names: Run ids `P` = `run_0123456789ab`, `Q` = `run_ffffffffffff`, `X` = `run_111111111111`; the host legacy row id is `run_legacy_local`; default `run-list` is `[LEGACY_ROW, P with objective "COORD-IronClaude: relay", X with objective "COORD-Other: relay"]`, built with `orca_row` and `LEGACY_ROW` imported from `tests.asks.test_run_discovery` (`tests/asks/test_run_discovery.py:319`, `:334`; import only those two names).

Builders: `transcript(where, question)` writes one `assistant` record whose text holds a `DECISION NEEDED:` line into `home/.claude/projects/<key>/<session>.jsonl`, with `key = re.sub(r"[^A-Za-z0-9]", "-", str(path.resolve()))` (`src/superclaude/cli/asks/relay.py:100-101`; the sweep reads the same folder at `src/superclaude/cli/sweep/probes.py:2317-2318`), the record shape copied inline from `tests/paid/test_harness.py:164-170` (that module is skipped as a whole, so it cannot be imported), and a timestamp five minutes before now (the sweep reads the real clock inside a 6 hour window, `sweep/commands.py:39` and `:527`). `run_ledger(...)` writes `{"version": 1, "generated_at": <now>, "orca": {...}, "counts": compute_counts(runs), "runs": [{"id", "source", "reasons", optionally "live_worktree_ids"}]}`; `compute_counts` is imported from `superclaude.cli.sweep.ledger` (`ledger.py:153`) and the shape follows `tests/sweep/test_ledger_input.py:83-103` (reuse the shape, not the function, because that helper needs pytest's `monkeypatch`). `worker_rows(ledger_runs)` gives each counted ledger Run one `worker-list` row with the keys `dispatchId`, `taskId`, `runId`, `dispatchStatus` and `resource.worktreeId` set to `<uuid>::<checkout path>` (`probes.py:563-567`; row keys as `tests/sweep/test_ledger_input.py:40-46`), so the tie rule keeps the Run (`probes.py:1496`, `1514-1525`). `worktree_ps(...)` lists the checkout and its siblings from the envelope of `tests/sweep/fixtures/captured-worktree-ps.json`. The no-binding reply is the `stdout` field of `tests/sweep/fixtures/captured-run-current.json` verbatim; the bound reply has no capture, so it is synthesized (one text holding exactly one Run id, the rule of `probes.py:336-345`) and labelled synthesized in the fixture. Sweep replies are the captured envelopes of `tests/sweep/fixtures/` (`captured-worker-list.json`, `captured-task-list.json`, `captured-worktree-ps.json`) with their row lists replaced; those files are read in place and never edited.

Oracles, written once and used by every row; they check meaning, never full sentences. DELIVER: `--check` exits 0 with empty stdout; `--send` exits 0 with JSON `scan == "complete"`, `relayed` equal to the expected ask ids and `failed == []`; the launcher's `sweep-result` lists the expected ids in `ask_ids` before delivery is asserted (so a broken join cannot pass as idle); exactly one `orchestration send --to run:<P> --type status --subject "Ask relay" ...` per relayed ask whose body first line is `[ASK-RELAY] <ask_id>` (`relay.py:264`); the ledger row has `delivery == "delivered"` (`store.py:194`). STOP(kind): `--check` exits 0 with empty stdout and non-empty stderr (`src/superclaude/cli/asks/commands.py:94-96`); `--send` exits 1 with JSON `{"scan": "failed", "relayed": [], "failed": [], "skipped": [], "reason": ...}` (`commands.py:97-99`); for `missing` the reason holds `COORD-IronClaude` and `pass --run <id> to choose the Run`, for `ambiguous` it holds the count, both ids in producer order and `pass --run <id> to choose one` (`relay.py:249-258`); never `no single Run to send to`; no `sweep run` receipt and no send; both ledgers byte-identical or absent, with no lock sidecar. IDLE: `--check` exits 1 (`relay.py:340`); `--send` exits 0 with `scan == "complete"` and `relayed == []`; no new send. Every case asserts the receipt holds no `rejected` line, even when production fails open and returns 0: `Row` teardown runs this check for every case, so it also covers R6, R7 and L1 to L3, which use no shared oracle; every failure message starts with the row id and `Row.explain()`.

Evidence hook: when the environment variable `LIFECYCLE_EVIDENCE_DIR` is set, teardown copies `receipts/` and each `Proc`'s argv, exit code, stdout and stderr into `<dir>/<test node id>/`; without the variable nothing is copied.

The three self-checks: `test_teardown_fails_a_rejected_receipt_line` (calls `Row.check_receipts()` on a receipt holding one `rejected` line and expects its assertion error to name the row id, even when the child exit code was 0), `test_run_ledger_fixture_is_readable_by_the_sweep` (`ledger.read_ledger` returns a dict, not None, for the written ledger) and `test_oracles_name_the_row_when_they_fail` (a deliberately wrong expectation fails with the row id in the message).

Acceptance criteria:
- `uv run pytest tests/lifecycle/test_launch_paths.py -k "ledger_fixture or oracles_name"` passes; the written ledger is accepted by `read_ledger` (`src/superclaude/cli/sweep/ledger.py:411`), and `ledger_entry_in_scope` (`src/superclaude/cli/sweep/scope.py:123-134`) keeps a Run whose worktree ids lie in scope and drops one whose ids all lie outside.
- The no-binding reply served by the fake equals `captured-run-current.json` `stdout` byte for byte, and the synthesized bound reply is labelled so in the code and parses as exactly one Run id under the `probes.py:336-345` rule.
- `uv run pytest tests/lifecycle/test_launch_paths.py -k rejected_receipt_line` passes: `Row.check_receipts()` on a receipt holding one `rejected` line raises an assertion error that names the row id, even when the child exit code was 0, and the fixture teardown calls the same method for every case.
- Setting `LIFECYCLE_EVIDENCE_DIR` produces one folder per test node holding the receipt and the process outputs; leaving it unset copies nothing.
- `tests/asks/test_run_discovery.py` is imported only for `orca_row` and `LEGACY_ROW`: pytest collects no extra test from `tests/lifecycle/`, and `git diff --stat -- tests/asks tests/sweep tests/paid src` is empty.
- `uv run ruff check tests/lifecycle` is clean.

## Task 6: Run the sweep spike, then add the control case and the fresh-session row

Covers: REQ-1271001, REQ-1271005

Depends on: Task 5

Add to `tests/lifecycle/test_launch_paths.py` (design sections 6 and 9, phase P2; eval point E1 after the spike). Names: Run `P` = `run_0123456789ab`, `Q` = `run_ffffffffffff`; asks `ASK_OWN` is a transcript ask in the checkout's own project folder.

First the spike, as a permanent harness check `test_sweep_child_surfaces_the_own_ask`: build the default world with `ASK_OWN` and run `superclaude sweep run --run <P>` through the row's shim and fake. Required: the launcher's `sweep-result` shows exactly one ask id, `scope_root` equals the checkout, `ask_coverage.complete` is true (a missing project folder is "no folder" with `unscanned` None and does not make coverage incomplete: `src/superclaude/cli/sweep/report.py:899-919`, `src/superclaude/cli/sweep/probes.py:2339-2341`, `src/superclaude/cli/sweep/models.py:350-354`), and the exit code is 0. If the sweep needs a worker row or a tab-map file to surface the ask, add the captured worker-show and tab-map recipes (`tests/sweep/fixtures/captured-worker-show-*.json`, `captured-tab-map-*.json`; the tab-map file is named by `dispatch.assigneePaneKey` with ":" written as "+", PR 1291) and record the added lines in `./artifacts/e1-spike.log`. If there is still no ask, apply the stop rule of the Constraints.

Then the control `test_explicit_run_delivers` (the only case allowed to pass `--run`; it uses `Row.run_explicit("--send", P)`): world with `ASK_OWN`; expected DELIVER to `P`, and the receipt holds no `run-current` and no `run-list` call (an explicit Run makes no Orca call, `src/superclaude/cli/asks/commands.py:46-47`).

Then row R1 `test_fresh_session`: no-binding reply; `run-list` = legacy row + `P` ("COORD-IronClaude: relay") + `X` ("COORD-Other: relay"); Run ledger present with `P` and `Q`, both tied by in-scope `worker-list` rows; `ASK_OWN` pending; run the precheck (`jobs.ASK_RELAY.precheck`, argv via `shlex.split`) and then the prompt command (via `["/bin/sh", "-c", command]`). Expected: DELIVER to `P`. Receipt order: `superclaude(asks relay)` < `orca run-current` < `orca run-list` < `superclaude(sweep run --run P)` < sweep reads < `sweep-result` < `orca send --to run:P`; no `--run` in the `asks relay` argv; every receipt `module_file` lies under the selected tree and every `asks relay` line has a `pid` different from the pytest process.

Write the E1 log `./artifacts/e1-spike.log`: the command line and output of the spike, `test_fake_orca.py` and the control case on HEAD.

Acceptance criteria:
- `uv run pytest tests/lifecycle/test_launch_paths.py -k "sweep_child or explicit_run or fresh_session"` passes at HEAD, three runs in a row, with the receipt showing the order above and the send going to `P`, never to `Q`.
- The spike result is recorded in `./artifacts/e1-spike.log` with the exact asserts it met (one ask, `scope_root`, `coverage_complete`), and, if recipes were added, the files and line counts.
- `_resolve_run` (`src/superclaude/cli/asks/commands.py:38-55`) calls `relay.discover_project_run` (`relay.py:193-258`) exactly as before and `relay.run_sweep` (`relay.py:42-67`) starts the sweep grandchild through the first `superclaude` on `PATH`: both run unmodified in the child, and the receipt proves it.
- No test uses `xfail`, `pytest.skip`, `mark.skip`, `skipif` or `importorskip`, none mentions 1263, and no `asks relay` command line holds `--run` except in the control case (the sweep child's own `sweep run --run <P>` receipt line is expected).

## Phase 3: Eval runner and the first detection check

## Task 7: Create the eval runner `.dev/issues/1271/eval/run_arms.py` and run eval point E2

Covers: REQ-1271007

Depends on: Task 6

Create `.dev/issues/1271/eval/run_arms.py` (about 120 lines; run as `uv run python .dev/issues/1271/eval/run_arms.py`; `.dev/` is outside ruff). Design section 7 is the specification.

It builds the targets: `HEAD` (the working tree `src/`; frozen as `git rev-parse HEAD:src` plus a sha256 over the sorted `(path, sha256)` list of `tests/lifecycle/**`, because the new tests are uncommitted); `T-49014b66e` and `T-pre1274` unpacked with `git archive 49014b66e src` and `git archive e5f44a46b src` (a `git archive` pipe done from Python: no shell, no worktree, no git state change) into a scratch folder given as an argument; and four mutants made from a HEAD export, each by string replacement that fails with an error naming the anchor unless the anchor text occurs exactly once: M1 in `own_project_asks` replaces `            if key in own:` (`src/superclaude/cli/asks/relay.py:128`) with `            if True:`; M2 in `finish_relay` replaces `        row["delivery"] = "delivered" if ok else "uncertain"` (`src/superclaude/cli/asks/store.py:194`) with `        row["delivery"] = "open"`; M3 in `_resolve_run` replaces the two lines `found = relay.discover_project_run()` and `return found.run_id, found.message` (`src/superclaude/cli/asks/commands.py:53-54`) with `return None, ""`; M4 in `pending_relays` drops the filter `and r.get("run_id") in (None, run_id)` (`store.py:158`). PR 977 is recorded as "not executable: predates `asks/relay.py`" (it changed only `.dev` files) and replaced by `T-pre1274` and M3.

It runs a cell (an arm and a target) three times each: process arms with `LIFECYCLE_SUPERCLAUDE_SRC=<tree>/src` and `LIFECYCLE_EVIDENCE_DIR=<scratch>/evidence/<cell>/<run>`, in-process arms with `PYTHONPATH=<tree>/src` and `LIFECYCLE_EVIDENCE_DIR=<scratch>/evidence/<cell>/<run>`, through `uv run pytest <selection> -p no:cacheprovider --junitxml=<scratch>/...`. Before the first run on a tree it prints `superclaude.__file__` with the same environment as proof the tree answered. It reads each tree's commands with `jobs.job_from_net_source`. Validity (source section 7.3), applied mechanically from the evidence files: a red counts as a detection only if T0 is green on the same tree; the tree's precondition holds (T0 green proves the ask is in the `sweep-result`); the receipts show the defect signature, meaning the `asks relay` process started a `sweep run` child without `--run` in a case whose command had no `--run` and whose binding reply was no-binding; for ALT-c, which starts no child, the signature is its own record `alt-c-stub.json` in that run's evidence folder, showing that the command had no `--run`, that `probes.bind_run` was configured to raise the no-binding error and that the `run_sweep` stub received `None`, and a missing or incomplete record earns no credit; ALT-c's tree conditions are read from A1's T0 cell on the same tree; and no `rejected` line exists. Three more rules of source section 7.3 apply: a cell needs at least one completed historical scan on its tree before it can earn detection credit; the L1 to L3 cases are left out of the historical arithmetic; and an invalid result, or a case that cannot qualify on that tree, counts as no information, never as a miss. A collection error, an import error, a missing attribute or a rejected call is invalid; more than one invalid run of three makes the cell inconclusive; a tree whose expected-green cells go red, or that cannot import or scan the ask, is `HARNESS_BLOCKED`. Verdicts: red 3 of 3 is detects, green 3 of 3 is misses, mixed is unstable (fix the test or fake and rerun the whole cell; two unstable rounds in one cell stop the eval and go to the owner). It writes only under the scratch folder and `.dev/issues/1271/eval/`, and emits `results.json` and a Markdown table.

Eval point E2: run R1 (`test_fresh_session`) and the control on HEAD, `T-pre1274` and M3, three runs each, and write the verdicts to `./artifacts/e2-r1.md`. If R1 is invalid or blocked on `T-pre1274` or on M3, stop and send a `DECISION NEEDED:` line to re-plan.

Acceptance criteria:
- Pointing the runner at a copy of `src/superclaude/cli/asks/store.py` where the M2 anchor occurs twice, or zero times, fails with an error that names the anchor; with the real files all four mutants build and each differs from HEAD in exactly the anchored lines.
- `./artifacts/e2-r1.md` lists the three trees with `n/3` verdicts, the validity notes, and the printed `superclaude.__file__` per tree; R1 is green 3 of 3 on HEAD.
- The runner leaves the repository untouched: `git status --short` shows no change under `src/`, `tests/asks/`, `tests/sweep/` or `tests/paid/`, and the unpacked trees exist only under the scratch folder.
- The mutated anchors still match the code they were written from: `relay.py:128`, `store.py:194`, `commands.py:53-54` and `store.py:158` (callers that keep working untouched: `relay._scan` at `relay.py:308`, `relay.send` at `relay.py:345`, `relay_command` at `commands.py:82`).

## Phase 4: The remaining matrix cases

## Task 8: Add the restart, one-Run and several-project rows to `tests/lifecycle/test_launch_paths.py`

Covers: REQ-1271003

Depends on: Task 6

Add three tests (design section 6). Names as in Task 5: Runs `P`, `Q`, `X`; asks `ASK_OWN` (checkout), `ASK_SIB` (the sibling checkout `proj/worktrees/IronClaude/issue-2/`), `ASK_FOREIGN` (the foreign project folder) and `ASK_LOOK` (the look-alike `IronClaude-tools` project folder), and `ASK_H`, a pending ask-ledger row seeded with `run_id` of `X`. The default `run-list` is legacy row + `P` ("COORD-IronClaude: relay") + `X` ("COORD-Other: relay").

- R2 `test_restart_does_not_resend`: start from R1's world, run the delivery, then start new precheck and new prompt-command processes over the same two ledgers and the same fake state. Expected: IDLE (the precheck exits 1, the send exits 0 with `relayed == []`), and the total number of `orchestration send` receipts across both passes is 1. The stated limit for the document: a new process pair over persisted files, not an Orca restart.
- R4 `test_one_run_delivers[discovered, bound]`: discovered is R1's world (the two-Run ledger is present and ignored because `--run <P>` is passed, `src/superclaude/cli/sweep/commands.py:548`); bound sets `run_current` to a reply naming `P` on both calls and `run_list` to an ambiguous pair that must not be read. Expected: DELIVER to `P`; for bound the receipt holds no `run-list` call (`src/superclaude/cli/asks/commands.py:46-55`).
- R6 `test_foreign_project_ask_is_not_relayed`: R1 plus `ASK_SIB`, `ASK_FOREIGN`, `ASK_LOOK` and the seeded `ASK_H`; the fake's `worktree ps` lists the checkout and the sibling. Expected: exactly two sends (own and sibling), the foreign and look-alike question text appears in no send body and not in the ask ledger, and `ASK_H` is still pending and unsent (`src/superclaude/cli/asks/store.py:137` and `:158`). The sweep drops out-of-scope transcripts first (`src/superclaude/cli/sweep/probes.py:2052`), so the transcript half also guards the sweep; say so in a comment.

Acceptance criteria:
- `uv run pytest tests/lifecycle/test_launch_paths.py -k "restart or one_run or foreign"` passes at HEAD, three runs in a row; each failure message names its row, and R6's receipt holds no `rejected` line.
- R2 proves no duplicate send across a process boundary: its second pass leaves the send count at 1 and the ask-ledger row `delivered` (`store.py:194`) unchanged.
- R6 proves no foreign-project delivery for both a foreign and a look-alike project, using `relay.own_project_asks` (`src/superclaude/cli/asks/relay.py:104-132`, called from `_scan` at `relay.py:318`) and the ledger Run filter (`store.pending_relays`, `store.py:150-160`) unmodified.
- The R4 bound case reaches DELIVER with `sweep-result.scope_runs == [P]` and no `run-list` receipt.
- None of `xfail`, `pytest.skip`, `mark.skip`, `skipif`, `importorskip` or 1263 appears in `tests/lifecycle/` (the oracle key `"skipped"` is data, not a mark).

## Task 9: Add the unbound zero-Run, several-Run and unreadable-list cases to `tests/lifecycle/test_launch_paths.py`

Covers: REQ-1271004, REQ-1271005

Depends on: Task 8

Add four tests (design section 6; each runs the precheck and the prompt command, with `ASK_OWN` pending and the no-binding reply):

- R3 `test_unbound_without_project_run[ledger_absent, ledger_empty]`: `run-list` = legacy row + `X` only; the Run ledger absent in one parameter, and present with no Runs in the other. Expected STOP(missing), stricter than "names `--run`": the reason has the `COORD-IronClaude` no-match wording, there is no `sweep run` receipt, and the `--check` stderr is non-empty. Reason for the strictness: old code with an absent ledger also exits 1 with `--run` in its reason (`src/superclaude/cli/sweep/commands.py:553-559`).
- R5 `test_unbound_with_two_project_runs[order_pq, order_qp]`: `run-list` = legacy row + `P` + `Q` (both objective "COORD-IronClaude: ...") + the look-alike row with objective "COORD-IronClaude-tools"; two orders as two parameters; Run ledger as in R1. Expected STOP(ambiguous): count 2, both ids in producer order, the look-alike not counted (`src/superclaude/cli/asks/relay.py:180-190`, `:246-258`).
- P1 `test_unreadable_run_list`: `run-list` is a reply with exit code 7. Expected STOP with the cause "`orchestration run-list` exited 7" (`relay.py:216-217`).
- P2 `test_match_then_malformed_row`: `run-list` = a valid project row for `P` followed by a non-object row (the number 3). Expected STOP with "returned a malformed Run row" (`relay.py:229-234`), even though a match came first.

Acceptance criteria:
- `uv run pytest tests/lifecycle/test_launch_paths.py -k "without_project_run or two_project_runs or unreadable or malformed"` passes at HEAD, three runs in a row.
- The zero-Run and several-Run cases are plain assertions: `rg -n -e xfail -e 'pytest\.skip' -e 'mark\.skip' -e skipif -e importorskip -e 1263 tests/lifecycle` prints nothing, and each STOP case shows no `sweep run` receipt and no send.
- In every STOP case both ledgers are byte-identical to their starting state or absent, with no lock sidecar, because no ledger code runs before the stop (`src/superclaude/cli/asks/commands.py:92-99`).
- The cases consume `relay.discover_project_run` (`relay.py:193-258`) through the unmodified `relay_command` (`commands.py:82`), and the legacy row `run_legacy_local` is present in every `run-list` reply (shape of `orca_row`, `tests/asks/test_run_discovery.py:319-336`).

## Task 10: Add the installed-copy row to `tests/lifecycle/test_launch_paths.py`

Covers: REQ-1271001

Depends on: Task 6

Add R7 `test_first_superclaude_on_path_serves_both_processes` (design section 6; shim design in section 4.3). World: `shims = (old, head)`, so `PATH` is `bin-old/` then `bin/`, both holding launcher shims with literal `--shim-id` values `old` and `head` (the identity is written into each shim's text, never into an environment variable). Run the prompt command. Expected: the `asks relay` receipt line and its `sweep run` grandchild line both record `shim == "old"`; the row asserts identity only, so its result is the same on every tree and it is not a detector for the fixed defect. Stated limits for the document: it proves that the relay and its sweep resolve the same first `superclaude` on `PATH` (`src/superclaude/cli/asks/relay.py:48`, `shutil.which("superclaude")`); a package upgrade and `superclaude install` are not exercised.

Acceptance criteria:
- `uv run pytest tests/lifecycle/test_launch_paths.py -k first_superclaude` passes at HEAD, three runs in a row, and the receipt holds no `rejected` line.
- If the grandchild resolved the second shim (`head`), the test fails; check it by temporarily placing the `head` shim first in a scratch copy of the row and seeing the assertion flip.
- `relay.run_sweep` (`src/superclaude/cli/asks/relay.py:42-67`) is unmodified and passes no `env`, which is why the identity is a shim literal and not an inherited variable.
- No file outside `tests/lifecycle/` changed.

## Task 11: Add the bound-then-binding-lost ledger cases and run eval point E3 and the suite gate

Covers: REQ-1271005

Depends on: Task 9, Task 10

Add `test_bound_then_binding_lost[zero, several, pruned_empty]` to `tests/lifecycle/test_launch_paths.py` (design sections 5 and 6, phase P4). This is the only way the Run-ledger shapes reach the unmodified command: with a bound Run the relay starts `sweep run` with no `--run` (`src/superclaude/cli/asks/commands.py:55`, `:100`), and if the sweep child's own first `run-current` call fails, the child reads the Run ledger (`src/superclaude/cli/sweep/commands.py:553-566`; a first Orca call that exits non-zero is "unavailable", `src/superclaude/cli/sweep/probes.py:472-475`, and `bind_run` raises, `probes.py:485-488`). World for each parameter: `run_current = (bound reply for P, a reply with exit code 3)`; `ASK_OWN` pending; one `--send` of the prompt command per case (one command per ordinal-scripted case, because the fake's counters are reset before each command). The ledger per parameter: `zero` has no Runs; `several` has `P` and `Q`, both tied by in-scope `worker-list` rows; `pruned_empty` has one Run whose `live_worktree_ids` all lie outside the sweep scope (`src/superclaude/cli/sweep/scope.py:123-134`). Expected for all three: exit 1, `failed[0].reason == "no single Run to send to"`, no send, and the receipt shows two `run-current` calls with the second non-zero and holds no `rejected` line (each world configures a reply for every Orca read the sweep child makes, so a rejected exit 97 cannot pass as the expected failure).

The "one" shape (the ledger names only `Q`, tied) is run once on HEAD, not asserted, and its result written to `./artifacts/e3-one-shape.md` as an observation for issue 1272: a lost binding falls back to a ledger Run that can differ from the bound one (trail `commands.py:55` and `:100`, `relay.py:51`, `sweep/commands.py:553-566`, `relay.py:135-139` and `:367-381`, `store.py:128-129`).

Eval point E3: run `test_bound_then_binding_lost` three times on HEAD with `LIFECYCLE_EVIDENCE_DIR` set and write the verdicts to `./artifacts/e3-ledger-cases.log`.

Acceptance criteria:
- `uv run pytest tests/lifecycle/test_launch_paths.py -k binding_lost` passes at HEAD three runs in a row, and `./artifacts/e3-ledger-cases.log` and `./artifacts/e3-one-shape.md` exist.
- The ledger shapes zero, several and pruned-empty are exercised through `relay.single_run` (`src/superclaude/cli/asks/relay.py:135-139`) and `relay.send` (`relay.py:367-374`) unmodified, and the tie rule keeps the `several` Runs (`probes.py:1496`, `1514-1525`).
- `uv run pytest tests/lifecycle tests/asks tests/sweep tests/paid` passes with no failure and with the same number of skipped tests as the P0 baseline of `./artifacts/suite-counts-p0.log` (only the existing paid-test skips, no expected failures); the counts are written to `./artifacts/suite-counts.log`.
- Phase checkpoint: `tests/lifecycle/test_launch_paths.py` holds the 16 matrix case ids (the control, R1 to R7 with their parameters, the two producer cases, and the three ledger cases) plus the layout, environment, spike, fixture and oracle self-checks, and `rg -n -e xfail -e 'pytest\.skip' -e 'mark\.skip' -e skipif -e importorskip -e 1263 tests/lifecycle` prints nothing.

## Phase 5: Real-host observation and the evaluation decision

## Task 12: Run the read-only real-host observation and create `.dev/issues/1271/eval.md` with its section

Covers: REQ-1271007

Depends on: Task 11

Create `.dev/issues/1271/eval.md` with the section skeleton (Eval points, Arms and cells, Results, Predictions versus observed, Decision, Deviations, Real-host read-only run) and fill only the real-host section now (design section 8). Run, once each, from the repository checkout, these five commands and no others: `${ORCA_CLI_COMMAND:-orca-ide} orchestration run-current`; `${ORCA_CLI_COMMAND:-orca-ide} orchestration run-list --json` (the same read as `src/superclaude/cli/asks/relay.py:209`); `git remote get-url origin` (the read at `relay.py:163`); `command -v superclaude`; `superclaude --version`. Never run `superclaude asks relay` or `superclaude sweep run` against the host: they publish under `<checkout>/.dev/sweeps/` and write ledgers.

Paste the outputs into the section, labelled "redacted transcript: command, exit code and non-sensitive text exact". Redact every home path (any `/home/<name>` prefix and `$HOME`) to `~`, user and host names to `<user>` and `<host>`, terminal handles `term_...` to `term_<redacted>`, and objective text beyond `COORD-<Repo>`; list the substitutions by category and keep Run ids (the shape is the evidence). Compare each real `run-list` row's key set with the keys of `orca_row` (`id`, `objective`, `coordinator_handle`, `consumer_generation`, `legacy`, `created_at`, `updated_at`; `tests/asks/test_run_discovery.py:319-331`) and record a match or a mismatch. A new key, a new `objective` form or another legacy-like row is saved, redacted, as `tests/lifecycle/fixtures/captured-run-list.json`; the fake then serves it as an added row beside each case's own rows in the `run-list` reply of rows R3 to R5, keeping those cases' own Run ids and counts (a captured row never replaces a row Task 9 fixes), and the matrix cases that use it are re-run; with no difference no fixture is added. If the host is bound, its redacted `run-current` text replaces the synthesized bound reply. If the host Orca CLI is unreachable from this session, record the gate as BLOCKED (adoption incomplete), never as skipped. Commands 4 and 5 are the only host evidence for row R7.

Acceptance criteria:
- The real-host section holds the five command blocks with the date, the exit codes and the Orca executable path used, the label above, the list of substitutions, and a recorded match or mismatch with `orca_row`.
- `rg -n -e '/home/' -e "$HOME" -e 'term_[0-9a-f]' -e "$USER" .dev/issues/1271/eval.md` prints nothing before the file is saved as final (the source's `/home/` scan, plus the current home for hosts where it is not under `/home/`).
- No send, bind or write happened on the host: `git status --short` shows no new file under `.dev/sweeps/` and no ledger file outside the repository changed because of this task.
- If `tests/lifecycle/fixtures/captured-run-list.json` was added, `uv run pytest tests/lifecycle` still passes at HEAD and the fixture holds no real handle, path or user name.

## Task 13: Add the competitor tests, run the full evaluation and record the decision in `.dev/issues/1271/eval.md`

Covers: REQ-1271004, REQ-1271007

Depends on: Task 7, Task 12

Create `.dev/issues/1271/eval/alt_tests/` with the scratch competitor tests (not under `tests/`; design section 7.2): ALT-f is a copy of `test_send_with_no_single_run_sends_nothing_and_says_so` (`tests/asks/test_asks.py:377-388`) with its assertion flipped to `assert out["relayed"] == [payload["asks"][0]["ask_id"]]` (it imports `an_ask`, `payload_of`, `sweep_of`, `NOW` and `RUN` from `tests.asks.test_asks` and builds its two ledger paths inline from `tmp_path`; it must not import the `files` fixture of `tests/asks/test_asks.py:147-148`, because importing a fixture function registers it twice and breaks `pytest --fixtures`, as `tests/sweep/test_ledger_input.py:58-59` records); ALT-c is one `CliRunner` test at the defective layer: `probes.bind_run` stubbed to raise the no-binding error, `relay.discover_project_run` stubbed with `raising=False` to return a `SimpleNamespace(kind="found", run_id=<P>, message="")` (so it also runs on trees without `Discovery`), `relay.run_sweep` stubbed to record its first argument, the test writing that record, the command's arguments and the configured no-binding outcome to `alt-c-stub.json` in the folder named by `LIFECYCLE_EVIDENCE_DIR` before asserting it received `<P>` (on 49014b66e `relay_command` passes `run_opt`, which is `None`, to the sweep: `functools.partial(relay.run_sweep, run_opt)`). ALT-u is the existing test, unchanged. The instruction-sentence alternative is not measured, because it needs a paid model run scored by judgment.

Run all cells with the runner of Task 7: 5 arms (A0 today's `tests/asks` plus `tests/sweep/test_ledger_input.py` and `tests/sweep/test_project_scope.py`; A1 `tests/lifecycle`; ALT-u; ALT-f; ALT-c) by 7 targets (HEAD, `T-49014b66e`, `T-pre1274`, M1 to M4), three runs per cell, at most 35 cells and 105 runs, the counts and thresholds fixed in the runner before any result. Fill `.dev/issues/1271/eval.md`: the four eval points E1 to E4 with one line of reason each (E1 after the fake, launcher and spike, from `./artifacts/e1-spike.log`; E2 after R1, from `./artifacts/e2-r1.md`; E3 after the ledger cases, from `./artifacts/e3-ledger-cases.log`; E4 the whole matrix); the arms and cells with `n/3` verdicts; the printed `superclaude.__file__` per tree, with any home path redacted to `~`; the changed lines of each mutant as a diff; the observed tree-by-case table against the expectation table of `merged-requirements.md` section 9.4 as restated in the source section 7.3 (not edited after the first run; contradictions go in Deviations); the predictions versus observed (ALT-u green everywhere, ALT-f red everywhere including HEAD, ALT-c green on HEAD and red on `T-49014b66e`, A0 inconclusive on `T-49014b66e`); the observation of the ledger "one" shape from `./artifacts/e3-one-shape.md`; PR 977 recorded "not executable: predates `asks/relay.py`"; and the suite gate counts from `./artifacts/suite-counts.log` with wall times.

Decision rule, written into `.dev/issues/1271/eval.md` before the first cell of the full run starts: adopt the matrix if and only if HEAD is 3 of 3 green for every A1 case, A1 detects on `T-pre1274` or on M3 with the validity rules met, and no competitor meets the same threshold (detects on the same targets and is 3 of 3 green on HEAD). If a competitor meets it, adopt the cheapest such competitor instead: the decision line names it and the table cells it rests on, and the shipped set is that competitor plus the document, not the matrix (this plan makes no commit, so list in eval.md which files are shipped and which are not, and delete nothing). If no option qualifies, the decision line states NO ADOPTION with the exact unmet criterion and the cells it rests on; no threshold is lowered. Whichever option ships keeps the zero- and several-Run assertions. If M1 turns out to be an expected miss (the sweep drops out-of-scope transcripts before the relay filter sees them, `src/superclaude/cli/sweep/probes.py:2052`), keep the foreign-transcript line in row R6 as a smoke assertion and record in the Deviations section that the relay filter is pinned in-process (`tests/asks/test_asks.py:59`).

Acceptance criteria:
- `.dev/issues/1271/eval.md` records the chosen eval points and why, the baseline-versus-treatment results on `T-49014b66e` and `T-pre1274` with the fixed run count (3) and the thresholds, the result of each one-line alternative, the adoption decision (the matrix, the cheapest qualifying competitor, or NO ADOPTION with the exact unmet criterion) with the cells it cites, and the redacted real-host block of Task 12.
- A1's zero- and several-Run cases (R3, R5) are green 3 of 3 on HEAD; their verdicts on `T-pre1274` and on M3 are recorded as observed against the expectation (red with validity met), a valid green there is a result for the decision rule and not a failure of this check, and a contradicted expectation goes in Deviations; any cell that is invalid or `HARNESS_BLOCKED` is reported as such, never as a detection.
- The gates pass and are recorded with counts: `uv run pytest tests/lifecycle/test_launch_paths.py`; `uv run pytest tests/lifecycle tests/asks tests/sweep tests/paid` (skips equal the P0 baseline count of `./artifacts/suite-counts-p0.log`); `uv run pytest tests/lifecycle -n auto` where `pytest-xdist` exists (CI installs it, `.github/workflows/test.yml:26-29`; it is not in `uv.lock`), otherwise two concurrent `uv run pytest tests/lifecycle` processes; `make lint`; the no-marks scan of Task 11 (`rg -n -e xfail -e 'pytest\.skip' -e 'mark\.skip' -e skipif -e importorskip -e 1263 tests/lifecycle`) prints nothing; and the Task 12 redaction scan prints nothing on the final `.dev/issues/1271/eval.md`.
- `git diff --stat origin/integration -- src tests/asks tests/sweep tests/paid` is empty, and the runner left no unpacked tree or mutant outside its scratch folder.

## Phase 6: Developer document

## Task 14: Write `docs/developer-guide/lifecycle-matrix.md`

Covers: REQ-1271002

Depends on: Task 13

Create `docs/developer-guide/lifecycle-matrix.md` (about 90 lines; plain English, in the style of the sibling page `docs/developer-guide/orchestration-cli-internals.md`). Design section 9, phase P7 is the specification. Follow the decision line of Task 13: if the matrix is adopted, write the page as below; if a competitor is adopted, the page maps the seven rows to that competitor's checks and says which rows it does not cover; if the outcome is NO ADOPTION, do not run Tasks 14 and 15 and record that in eval.md (the source names a shipped document only for the matrix and competitor outcomes). Content:

- The table of the cases of design section 6: for the control and each of the seven rows (fresh session, restart, unbound, one Run, several Runs, several projects, installed copy older than source) the test id, the input, the expected result and the stated limit, in the same words the tests use. Add the producer-backed cases and the three bound-then-binding-lost cases.
- A case-to-acceptance crosswalk table: each of the seven acceptance criteria of the issue named by what it asks in words and mapped to the cases and the eval report that meet it (no ID strings are needed in the page).
- An inventory line: ask-relay is the only recurring job covered, and the page makes no claim about any other job.
- The statement that the Run-ledger shapes (zero, one, several, pruned-empty) reach the unmodified command only through the bound-then-binding-lost path, and that "no single Run to send to" is therefore described only there; do not copy the sentence of `docs/developer-guide/orchestration-cli-internals.md:50` and do not describe the old unbound failure as current.
- The limits: restart means a new process pair over persisted files, not an Orca restart; row R7 proves only which `superclaude` `PATH` picks, not a package upgrade or `superclaude install`; how Orca's precheck runner executes the command string is not verified (`src/superclaude/cli/asks/net.py:46-47`); the environment shape (`ORCA_CLI_COMMAND` unset, `orca-ide` versus `orca`, `superclaude` missing from `PATH`) and the launch directory are handed to issue 1272; the real-host observation shows read-only lookup compatibility only.
- Isolation guarantees (environment from scratch, everything under `tmp_path`), the measured runtime of the module from `.dev/issues/1271/eval.md`, the per-process time limit of 20 seconds (raised to 30 seconds only if CI shows timeouts, with a note on the page), and how to run it: `uv run pytest tests/lifecycle`, with `LIFECYCLE_SUPERCLAUDE_SRC` and `LIFECYCLE_EVIDENCE_DIR` explained. If the eval showed the foreign-transcript check misses a defect in the relay's own project filter (mutant M1), say that the filter is pinned in-process at `tests/asks/test_asks.py:59`.

Acceptance criteria:
- `grep -c` finds all seven row names (fresh session, restart, unbound, one Run, several Runs, several projects, installed copy older than source) in the page, each mapped to a test id that exists in the adopted option's test file (`tests/lifecycle/test_launch_paths.py` when the matrix is adopted) or marked as not covered by it.
- The text "no single Run to send to" appears only inside the bound-then-binding-lost description, and the page names ask-relay as the only recurring job covered without implying coverage of any other.
- Every limit listed above is present, and the page states that no test carries an expected-failure mark.
- The page lies under `docs/` (outside ruff) and contains no absolute path, host name, user name or credential.

## Task 15: Link the new page from the developer-guide indexes

Depends on: Task 14

Edit `docs/developer-guide/README.md` and `docs/developer-guide/documentation-index.md` to list the new page the same way their sibling pages are listed: add one line beside the entries for `orchestration-cli-internals.md` and `paid-tests.md` in `docs/developer-guide/README.md` (lines 64-65) and one line beside the entries at `documentation-index.md` lines 120-121, plus a second line in the testing group beside `documentation-index.md` line 175 (the paid-tests entry). Use the page title and a one-sentence description such as "the free process-level test of the ask-relay automation and its limits (on `master`, not in tag `v6.1.0`)" matching the neighbours' wording style. This is a design addition beyond the issue's file list; it is its own task so that it can be dropped on its own.

Acceptance criteria:
- Both index files contain a working relative link to `lifecycle-matrix.md` and the three added lines (one in the README, two in the documentation index) read like their neighbours.
- No other line of either file changes, and no test enforces these indexes, so none is expected to change (`git diff --stat -- docs/developer-guide/README.md docs/developer-guide/documentation-index.md` shows only the added lines).
- `uv run ruff check .` and `make lint` stay clean, and `docs/` is outside ruff.
