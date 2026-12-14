# Summary: #1263 Ask relay cannot find the project's Orca Run from a fresh, unbound session

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1263
- Type: bug
- Complexity: complex
- Effort estimate: 5.08 hours
- spec-route: brainstorm — Complex issues always take brainstorm, which then hands off to `/sc:design`; the issue also carries a delivery-safety choice (never guess among zero or several matching Runs) and a naming-boundary choice (`COORD-IronClaude-tools` must not match).

<!-- estimate:begin -->
## Effort breakdown (worker estimate, not measured)

- p1 | code | 1.25 hours | src/superclaude/cli/asks/relay.py | Add read-only Run discovery with explicit then bound then unique project-objective precedence, origin-derived project name, response and id validation, project-name boundaries, and distinct missing or ambiguous diagnostics; never create or bind Runs.
- p2 | code | 0.75 hours | src/superclaude/cli/asks/commands.py | Resolve the Run before the sweep, route sweep and delivery through the same selected id, explain the fallback in help, and preserve precheck fail-open behavior while preventing sends on discovery errors.
- p3 | tests | 1.5 hours | tests/asks/test_run_discovery.py | Add the mocked CLI regression before the fix and cover explicit and bound precedence, unique and foreign project matches, longer-name lookalikes, missing or ambiguous results, invalid responses and read failures, same-id routing, and precheck versus send error handling; assume no live Orca operations are needed.
- p4 | docs | 0.5 hours | src/superclaude/core/WORKER-CONTRACT.md | Explain project Run lookup before restart rebinding and require the objective prefix on newly authorized Runs while preserving the existing permission, one-Run, second-Run and worker-binding safety wording; assume no tracked mirror is required as stated in the issue.
- p5 | validation | 0.5 hours |  | Run the targeted asks, sweep and contract checks, default suite, lint and sync checks, and inspect the scoped diff; assume unrelated failures need recording rather than out-of-scope repairs, and exclude unattended test runtime and human waiting.
- Total: 4.5 hours

- Estimate basis: reference class all types, complex (n=5, p50 5.08, range 4.05-6.74 h, snapshot 2026-11-30 bc5a7a4); allowance total_share 0; agent copy: user-level
<!-- estimate:end -->

## What the issue asks for

`superclaude asks relay --send` fails with "no single Run to send to" when the session has no bound Orca Run and the sweep reads several Runs. The recurring automation `ironclaude-ask-net` starts a fresh session each time and passes no `--run`, so it always takes this path. The fix is a read-only lookup in the relay CLI. An explicit `--run` wins, then the terminal's bound Run, then the single Run listed by `orca orchestration run-list --json` whose objective starts with `COORD-<RepoName>` (RepoName from `origin`). Zero or several matches send nothing and print a diagnostic that names `--run` as the workaround. The Run rule in `WORKER-CONTRACT.md` gets the same lookup for a restarted coordinator and requires new project Run objectives to start with `COORD-<RepoName>`. Automation recreation and the precheck cost are out of scope.

The accuracy check found the issue current at `origin/integration` 8ba750f63: every cited path and line range matches, and no pull request or commit has landed since it was filed.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/asks/commands.py` | `relay_command()` (lines 38-62) builds the sweep callback from `--run`; the new default is resolved here before the callback, and the help text changes |
| `src/superclaude/cli/asks/relay.py` | `run_sweep()` (38-60) forwards `--run` only when given; `single_run()` (128-132) and `send()` (235-242) need exactly one Run; the new read-only lookup goes here, reusing `orca_runner` and `RUN_ID_RE` |
| `src/superclaude/cli/asks/net.py` | Defines the `ironclaude-ask-net` automation (fresh session, every 5 minutes, no `--run`); must stay unchanged |
| `src/superclaude/cli/sweep/commands.py` (548-566), `sweep/scope.py` (123-134) | Terminal binding then ledger fallback; ledger entries without worktree ids are kept; general sweep selection must stay unchanged |
| `src/superclaude/cli/sweep/ledger.py` (line 325), `sweep/probes.py` (line 58) | Existing `run-list --json` call pattern and the `RUN_ID_RE` pattern to reuse |
| `src/superclaude/cli/issue_watch/repos.py` (line 99) | Existing `git remote get-url origin` pattern for deriving RepoName |
| `src/superclaude/core/WORKER-CONTRACT.md` (lines 101-108) | The Run rule: host-list cardinality selection, restart rebinding with no lookup, worker ban; edited source copy only |
| `src/superclaude/commands/coordinator.md` (line 18) | Defines the `COORD-<RepoName>` session name that the objective prefix follows |
| `tests/skills/test_worker_contract.py` (710-723), `tests/skills/test_run_use_procedure.py` (196-213), `tests/skills/test_coordinator_startup_contract.py` | Pin the Run-rule wording and safety clauses; must keep passing unchanged |
| `tests/asks/test_asks.py` (524-535), `tests/sweep/` | Pin the low-level `--run` forwarding and sweep behaviour; regression gate |
| `tests/asks/test_run_discovery.py` (new) | Mocked matrix: one, none, several matches, foreign project, longer-name lookalike, explicit and bound precedence, malformed output, no-send errors |
| `src/superclaude/cli/install_core.py` (36-73), Makefile `sync-dev` | Core documents are installed by `superclaude install`, not by `make sync-dev`; an installed copy of the contract is refreshed separately |
| Orca (`orchestration run-list`, `run-current`, `run-use`), automation `ironclaude-ask-net` | External systems; the relay only reads, and never runs `run-create` or `run-use` |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261210-135541 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261210-135541/)
- Review report: .dev/tasks/archive/TASK-WF-issueSummary-20261210-135541/artifacts/reflect-pre/adversarial/merged-reviewer-card.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
