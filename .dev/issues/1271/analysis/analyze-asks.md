# Analysis for #1271: the ask-relay launch path (`src/superclaude/cli/asks`)

Command run: `/sc:analyze src/superclaude/cli/asks --depth deep` (all four domains), followed by `~/.claude/commands/sc/analyze.md`. Code read from `origin/integration` at b4417681b5ae1d09757e048220f87e6b4bea5437 with `git show`, on 2026-12-11. The checkout is on branch `Coordinator`, so no working-tree file was used as evidence.

Codegraph: index_state=none (no codegraph tool is available to this worker; `codegraph_status` was not called), checked_at=2026-12-11T13:16:30Z; degraded: graph:unavailable. Every step ran on Grep, Read and `git show`. No tests or live commands were run; this is a static pass.

## 1. What the launch path is today

The recurring automation (`net.py`) runs two things as separate fresh processes, each started by Orca with no inherited binding:

1. Precheck: `superclaude asks relay --check` (`net.PRECHECK`, `net.py:19`), killed after `PRECHECK_TIMEOUT_S` = 120 s. Exit 0 means "run the paid agent", exit 1 means "complete scan, nothing to relay".
2. Agent prompt (`net.PROMPT`, `net.py:22-25`): "Run: superclaude asks relay --send. Report its output. Change nothing else ...". The command is embedded in a sentence and ends with a full stop, so a test must extract it with a pattern, not take the whole prompt.

`relay_command` (`commands.py:63-115`) resolves the Run first (`_resolve_run`, `commands.py:38-55`):

| Step | Orca or git call | Outcome |
|---|---|---|
| explicit `--run` | none | id handed to the sweep |
| `probes.bind_run` | `orchestration run-current` | bound: no id passed, the sweep binds itself |
| text starts `no Run bound` | none (captured text `No Run is bound to this terminal.`) | go on to the project lookup |
| any other binding error | none | diagnostic; `--check` exits 0 on stderr, `--send` prints a failed summary and exits 1 |
| project lookup `relay.discover_project_run` (`relay.py:193-258`) | `git remote get-url origin`, then `orchestration run-list --json` | exactly one row whose objective starts with `COORD-<RepoName>`: found; zero: `missing`; two or more: `ambiguous`; unreadable answer: `unreadable`. Each message names `--run`. |

Then `relay.run_sweep` starts `superclaude sweep run [--run <id>]` as a child process (`relay.py:42-67`; the executable comes from `shutil.which("superclaude")`), `own_project_asks` filters foreign-project asks (`relay.py:104-132`), and `send` delivers each pending ask once with `orchestration send --to run:<id> --type status` (`relay.py:277-305`, `345-387`), recording state in the ask ledger (`SUPERCLAUDE_ASK_LEDGER`, `store.py:32-36`).

## 2. Findings

| # | Severity | Domain | Finding | Evidence |
|---|---|---|---|---|
| F1 | High | Quality (plan validity) | The issue's expected-failure plan is stale. Zero and several project Runs now return an actionable diagnostic; one Run is delivered. A strict `xfail` on those rows turns into a CI failure (unexpected pass), a non-strict one hides a real regression. | PR #1274; `tests/asks/test_run_discovery.py:259-270`; issue 1263 closed 2026-12-10T21:06:27Z |
| F2 | High | Quality | The ledger shapes (zero, one, several, pruned empty `scope.runs`) can no longer reach `relay.send` from the unmodified command when unbound, because the relay passes an explicit `--run` and the sweep skips the ledger for an explicit Run. The remaining way `single_run` returns None from the CLI is a fake or a future sweep change. Acceptance criterion 5 is written for the old path. | `commands.py:38-55`; `tests/sweep/test_ledger_input.py:124-132`; `sweep/commands.py:548-586` |
| F3 | Medium | Quality | The remaining gap is process-level, not the Run rule: `tests/asks/test_run_discovery.py` runs `CliRunner` in the test process and monkeypatches `probes.bind_run`, `relay.orca_runner`, `relay.run_sweep` and `subprocess.run` (`Fakes`, lines 51-150). No test starts the string read from `net.PRECHECK` and `net.PROMPT` as a child process, runs the real `superclaude sweep run`, or runs a second fresh process over the same ledger. | `tests/asks/test_run_discovery.py:51-150`; `tests/sweep/conftest.py:121-166` (in-process seam) |
| F4 | Medium | Architecture | Three separate switches decide which program is "orca": `probes.orca_binary()` (`ORCA_CLI_COMMAND`, else `orca-ide`; `probes.py:296-298`), `ledger.orca_binary_path()` (`ORCA_CLI_COMMAND` only when set, else `orca-ide`, then bare `orca`; `ledger.py:195-224`) and `shutil.which("superclaude")` for the sweep child. With `ORCA_CLI_COMMAND` unset a test can reach a real `orca`; with it set to a name that is not found, `orca_binary_path` returns None and the relay raises `FileNotFoundError`. Use an absolute path to the fake and put a `superclaude` shim first on PATH. | `ledger.py:195-224`; `relay.py:48` |
| F5 | Medium | Quality | The fake `orca` must serve more than the relay's own calls once the sweep child runs: the allowlist is `run-current`, `worker-list` (plain and paged), `worker-show`, `task-list` (ready and all), `worktree ps/list/current --json`; the relay adds `run-list --json` and `send`. The real `run-list` holds a `run_legacy_local` row (`ledger.LEGACY_RUN_ID`, `ledger.py:30`) that a hand-written fixture will miss unless it is copied in. Captured fixtures exist for worker-list, worker-show (1-5, running), task-list, worktree list/ps/current and run-current. | `probes.py:62-87`; `tests/sweep/fixtures/` listing; `tests/asks/test_run_discovery.py:319-395` |
| F6 | Medium | Quality | Since #1291 a worker ask in a transcript is joined to its worker row by the pane key as well as the terminal handle (`classify.py` `_row_keys`): the tab-map file is named by `assigneePaneKey` with ":" as "+". Fixtures that built the tab map by terminal handle only may stop joining. Tab files are read from `$XDG_STATE_HOME/ccsession/orca-tabs` (`sweep/commands.py`, output-path guard), so the temporary state dir must hold them. | PR #1291 diff; `captured-tab-map-1..5.json` |
| F7 | Medium | Security | The relay and sweep write to: the ask ledger (`SUPERCLAUDE_ASK_LEDGER` or `--ledger`), the Run ledger (`SUPERCLAUDE_RUN_LEDGER`, written by `record_scan`, which never creates one), the XDG state folder, `<checkout>/.dev/sweeps/` (report and `latest.json`), and the transcripts folder read under `~/.claude/projects`. Overriding only HOME is not enough: set `SUPERCLAUDE_ASK_LEDGER`, `SUPERCLAUDE_RUN_LEDGER`, `XDG_STATE_HOME`, `HOME`, `ORCA_CLI_COMMAND`, PATH, and run in a temporary git checkout whose `origin` URL is a GitHub URL (the project lookup parses the name from it). A real host can be reached by any missed override. | `store.py:32-36`; `ledger.py:388-410`; `commands.py:88-89`; `sweep/commands.py` `_publish` |
| F8 | Medium | Security (eval step) | The "real host, read-only" requirement cannot be met by running `asks relay --check` or `--send`: both scan with a sweep that publishes reports and records into ledgers. The read-only parts are `orchestration run-current`, `orchestration run-list --json` and `git remote get-url origin` (what `discover_project_run` does, as #1274 verified live: it returned `run_194a4f5c4a71`). | `relay.check`, `relay.send`, `sweep/commands.py` `_publish` |
| F9 | Medium | Performance | Each child process pays interpreter start plus the sweep's own bounded work. The sweep budget is 90 s, `SWEEP_TIMEOUT_S` is 110 s and the precheck budget leaves at least `MIN_SWEEP_S` = 30 s (`commands.py:23-31`). With a fake that answers at once, a row should take seconds, but each subprocess call needs its own timeout (the issue asks for bounded time) and the matrix runs under `pytest -n auto`, so each row needs its own temp dir and a distinct fake receipt file. | `commands.py:23-31`; `.github/workflows/test.yml:40-47` |
| F10 | Low | Quality | The issue's "older installed copy" row maps onto a real hazard: the automation resolves `superclaude` from PATH while the worker contract says installed copies are refreshed by `superclaude install`, not by `make sync-dev` (PR #1274 body, "Not proven live"). A shim under a temporary PATH that prints an older behaviour can show which copy ran; it cannot show a package upgrade. | PR #1274 description |
| F11 | Low | Quality | Docs lag the code: `docs/developer-guide/orchestration-cli-internals.md:50` still describes "no single Run to send to" and not the project lookup. Out of scope here; the new lifecycle document should not copy that sentence. | `docs/developer-guide/orchestration-cli-internals.md:50` |
| F12 | Low | Process | The eval requirement names PR #977 as an arm; #977 predates the relay (first added in 49014b66e on 2026-12-03) and changed only `.dev` files, so no shipped command exists there. | `git log --diff-filter=A` on `relay.py`; `gh pr view 977 --json files` |

## 3. Impact on each acceptance criterion

| Criterion | Still meaningful | What changes |
|---|---|---|
| 1. Exact commands from the automation definition, fresh processes, no injected Run, no real Orca or paid run | Yes | Must put a `superclaude` shim and the fake `orca` first on PATH, and extract the prompt command with a pattern. |
| 2. Lifecycle document maps seven rows to cases, inputs, results and limits | Yes | Rewrite the zero/several rows around `run-list` matches (missing, ambiguous) and say the ledger shapes are not reached from the relay. |
| 3. One-Run recorded send, several-project no foreign delivery, no duplicate on repeat | Yes | Unchanged. "One Run" now means one `COORD-<RepoName>` row in `run-list` (unbound) or a bound Run. |
| 4. Zero/several-Run rows fail on the generic failure and carry issue 1263 marks | No | Delete. The assertions are plain asserts now (delivery, or a reason that names the Run and `--run`). They are red only on pre-#1274 code, which is the eval's baseline-versus-treatment evidence. |
| 5. Producer-backed consumer cases for ledger shapes incl. pruned empty | Partly | Use `run-list` rows (incl. `run_legacy_local`, other project, lookalike `COORD-IronClaude-tools`) as the producer shape; keep a ledger-shape case only for a bound or direct sweep path, and say so. |
| 6. Reuse captured no-binding reply, reject unexpected calls, writes stay in temp | Yes | See F4, F5, F7 for the override list. |
| Eval report | Yes | Arms at 49014b66e/#1111 are executable; #977 is not (F12); the treatment arm must now fail on those arms for the zero/several rows because of the missing project lookup, and pass at integration. |

## 4. Recommendations

1. Re-plan before building. Treat the zero/several rows as plain regression assertions that pass on integration and fail on 49014b66e, and drop the expected-failure marks (F1).
2. Keep the matrix small: one real-process path (precheck and send) for each of: fresh unbound with one project Run; fresh unbound with zero; with two; bound; foreign-project ask; second fresh process after delivery; older-copy shim. Share one fake `orca` executable driven by a per-row JSON state file in the row's temp dir.
3. Build the fake from the captured fixtures and the `orca_row` shape; add `run_legacy_local` to its `run-list` reply; log every call to a receipt file in the temp dir; exit non-zero with a recorded line for any argv not in the allowlist (F5, F7).
4. Give each row `HOME`, `XDG_STATE_HOME`, `SUPERCLAUDE_ASK_LEDGER`, `SUPERCLAUDE_RUN_LEDGER`, `ORCA_CLI_COMMAND` (absolute), a PATH of `<fake dir>:<dir holding the real superclaude>`, and a temporary git repo with a GitHub-style `origin` URL (F4, F7).
5. For the eval's real-host step run only the read-only reads (F8) and paste them; run the whole relay only with every state path redirected to scratch.
6. For the historical arms put a `superclaude` shim in front of PATH that runs the old tree's entry point (for example `uv run --project <old tree> superclaude`), because `relay.run_sweep` finds `superclaude` on PATH (`relay.py:48`).

## 5. Metrics

- Production files read: 3 in `src/superclaude/cli/asks/` (net 121 lines, commands 144, relay 387), plus `sweep/probes.py`, `sweep/ledger.py`, `sweep/commands.py` excerpts.
- Test files read: `tests/asks/test_asks.py`, `tests/asks/test_run_discovery.py`, `tests/sweep/test_ledger_input.py`, `test_project_scope.py`, `test_probes_allowlist.py`, `conftest.py`, `tests/paid/harness.py`.
- Existing in-process coverage of the new project lookup: about 497 lines of tests in `test_run_discovery.py`; fresh-process coverage of the unmodified command: none.
