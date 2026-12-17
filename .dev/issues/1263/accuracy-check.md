## Accuracy check for #1263

**Verdict:** current

Checked against `origin/integration` at 8ba750f63, and the pull requests merged since the issue was opened (0, list truncated: no). No commits landed on the default branch since creation either (`scout.md`). Each cited path and line range was re-read with `git show origin/integration:<path>`.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "`--run` defaults to None; `relay_command()` supplies it to `run_sweep` using a partial" (`commands.py:38-62`; description cites `:53`) | still true | `src/superclaude/cli/asks/commands.py:38-43` (`--run` default None), `:53` (`functools.partial(relay.run_sweep, run_opt)`), `:62` (exit 1 on any failed row) |
| 2 | "`run_sweep()` only adds `--run` when given a Run id" (`relay.py:38-60`) | still true | `src/superclaude/cli/asks/relay.py:44` (`*(["--run", run_id] if run_id else [])`) |
| 3 | "no explicit Run means terminal binding first, then the Run ledger on binding failure" (`sweep/commands.py:548-566`) | still true | `src/superclaude/cli/sweep/commands.py:548-566` (`probes.bind_run`, then `BindingError` falls back to ledger entries filtered by `ledger_entry_in_scope`) |
| 4 | "Entries without usable worktree identifiers survive the initial scope filter" (`scope.py:123-134`) | still true | `src/superclaude/cli/sweep/scope.py:128-133` (non-list ids or no usable paths returns True) |
| 5 | "`single_run()` requires exactly one valid id in `scope.runs`; `send()` records the generic failure" (`relay.py:128-132`, `:235-242`) | still true | `relay.py:128-132` (len == 1 and `RUN_ID_RE` full match); `relay.py:235-241` (`"no single Run to send to"` per pending ask) |
| 6 | "`relay.check()` returns 0 whenever the scan is coverage-unknown" (description point 7, `relay.py:214`) | still true | `relay.py:214` (`return 0 if (pending or not complete) else 1`); `:215-216` fail-open on errors |
| 7 | "the precheck and send omit a Run id; automation creation requests fresh sessions every five minutes" (`net.py:17-25`, `:31-54`) | still true | `src/superclaude/cli/asks/net.py:18` (`*/5 * * * *`), `:19` (`superclaude asks relay --check`), `:22-25` (prompt with no `--run`), `:44` (`--fresh-session`) |
| 8 | "WORKER-CONTRACT.md:101-108 ... host-list cardinality based selection, restart rebinding, explicit permission for creation and a ban on workers creating/rebinding Runs" (description: lines 102-103) | still true | `src/superclaude/core/WORKER-CONTRACT.md:102` (bind with `run-use` only when `run-list` shows exactly one Run), `:103` (rebind "to the project's existing Run" with no lookup stated), `:108` (worker never runs `run-create` or `run-use`) |
| 9 | "`src/superclaude/commands/coordinator.md:18` defines the existing `COORD-<RepoName>` session name" | still true | `src/superclaude/commands/coordinator.md:18` ("the session is named `COORD-<RepoName>`"); no objective-prefix rule exists, as the issue says (`git grep COORD- origin/integration -- src/superclaude/cli` finds nothing) |
| 10 | "`tests/skills/test_worker_contract.py:710-723` pins the preflight wording" | still true | `tests/skills/test_worker_contract.py:710-723` (`run-rule` entry with 8 pinned phrases, including "One Run per project is the policy" and "A worker or launched agent never runs `run-create` or `run-use`") |
| 11 | "`tests/skills/test_run_use_procedure.py:196-213` checks the second-Run sentence" | still true | `tests/skills/test_run_use_procedure.py:196-213` (`_check_contract_link`, `test_contract_still_points_at_the_disposable_test`) |
| 12 | "`tests/asks/test_asks.py:524-535` pins the low-level sweep wrapper's optional forwarding" | still true | `tests/asks/test_asks.py:524-535` (`--run` last two args when given, absent when not) |
| 13 | "`src/superclaude/cli/install_core.py:36-73` installs core Markdown ... `make sync-dev` syncs primitive folders, not core documents ... No `WORKER-CONTRACT.md` plugin mirror was found" | still true | `install_core.py:42,62` (copies `core/*.md` to `~/.claude/`); Makefile `sync-dev` (line 109 onward) loops skills, agents, commands; `git ls-tree` shows `WORKER-CONTRACT.md` only under `src/superclaude/core/` plus `.dev/` experiment snapshots, none under `plugins/` |
| 14 | "`tests/asks/test_run_discovery.py` does not exist yet" | still true | `git ls-tree origin/integration tests/asks/` lists only `__init__.py` and `test_asks.py` |
| 15 | "reusing the existing Orca runner and Run-id validation pattern" | still true | `relay.py:23` imports `orca_runner` from `sweep.ledger`; `sweep/ledger.py:325` already calls `run-list --json` through a runner; `sweep/probes.py:58` defines `RUN_ID_RE = r"run_[0-9a-f]{12}"`. A `git remote get-url origin` pattern exists in `cli/issue_watch/repos.py:99` |
| 16 | Host facts: "92 Runs", "14 Runs without worktree identifiers", automation enabled, hook log often finds no id, one `COORD-IronClaude` objective (`run_194a4f5c4a71`) | not checkable from code | The issue labels these UNVERIFIED host observations; not rechecked here. The hook source (`src/superclaude/hooks/scripts/run-ledger-record.sh`) does state it logs a line when no id is found, which matches the description |

One gap, not a wrong claim: the regression gate names `tests/skills/test_worker_contract.py`, `tests/skills/test_run_use_procedure.py` and `tests/skills/test_coordinator_startup_contract.py`, but other test files also read `WORKER-CONTRACT` (for example `tests/skills/test_confirmation_channels.py`, `tests/issue_pipeline/test_brief.py`, `tests/sweep/test_asks.py`). The full `uv run pytest` step of the test plan covers them.

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| None | None merged since 2026-12-10T07:13:00Z | None | None |

<!-- sc:issue:accuracy-check -->
