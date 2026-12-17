# [BUG] The ask relay cannot find the project's Orca Run from a fresh, unbound session

## Issue body

<!-- /sc:issue bug template (simple). Filled at standard depth. Evidence tags: VERIFIED = source read in this pass; INFERRED = conclusion from those sources; UNVERIFIED = reported or not checked here. -->

## Bug Summary

The ask relay cannot discover the project's Orca Run from a fresh, unbound session. INFERRED from the verified command and sweep paths: a multi-Run sweep leaves the relay without a single destination, while the coordinator's written restart rule does not explain how to identify its project's existing Run.

## Environment (OS, version)

- OS: Not known yet for the reported failure host; not re-inspected during drafting.
- Version: Not known yet for the installed package that failed. Static source checked in the Coordinator checkout on 2026-12-10; the proposed fix targets `integration`.

## Current Behavior

- UNVERIFIED in this drafting pass, reported by the user: on 2026-12-09, `superclaude asks relay --send` exited 1 with `scan: coverage-unknown`, `relayed: []` and two failed rows saying `no single Run to send to`. `orca orchestration run-current` printed `No Run is bound to this terminal.` Supplying the project's Run with `--run` relayed both asks, exited 0 and left `failed: []`.
- VERIFIED: the CLI passes the caller's optional Run directly into the sweep wrapper; without it, the wrapper omits `--run`. The sweep tries the terminal binding, then falls back to ledger Runs when binding fails. Entries without usable worktree identifiers survive the initial scope filter. See the source references below.
- VERIFIED: the automation definition schedules `ironclaude-ask-net` every five minutes, requests `--fresh-session`, and runs relay precheck/send without `--run`. INFERRED: if those sessions have no Run binding, they reach the same missing-destination path when the sweep reports multiple Runs. Binding the coordinator terminal alone does not provide a project lookup for that path.
- VERIFIED: the contract selects an unbound terminal's Run only when the listed Runs contain exactly one entry, and requires restart rebinding without specifying a project lookup. UNVERIFIED here: the user's host-wide list contained 92 Runs; the ledger contained 14 Runs without worktree identifiers; the automation was enabled; the hook log often reported no Run id.
- UNVERIFIED here, reported discovery: exactly one Run objective started with `COORD-IronClaude`, with an update on 2026-12-09 and 16 workers in this project's issue worktrees. These host counts and the current unique match have not been rechecked.

## Expected Behavior

- Keep an explicit `--run` authoritative. Without it, reuse the terminal's bound Run; only when none is bound, derive RepoName from the `origin` remote and read `orca orchestration run-list --json` for the one objective starting with `COORD-<RepoName>`.
- Exactly one matching Run: pass its id explicitly to the sweep and send to that same Run. Zero or several matches: send nothing and explain whether the project Run is missing or ambiguous, with the explicit `--run` workaround rather than the generic `no single Run to send to` message.
- Document the same project lookup before a restarted coordinator uses `run-use`, and require new project Run objectives to start with `COORD-<RepoName>`. Preserve the existing restrictions on creating a Run and on workers changing Run bindings.
- Keep automation recreation and the precheck cost investigation out of scope.

## Acceptance Criteria

- [ ] A fresh session with no binding and exactly one matching project objective can relay a pending ask without caller-supplied `--run`; a mocked command test proves the selected id reaches both the sweep and sender: `uv run pytest tests/asks/test_run_discovery.py -q`.
- [ ] Explicit `--run` and an existing terminal binding keep their precedence; lookup does not choose a foreign project or guess among zero/several matches: `uv run pytest tests/asks/test_run_discovery.py -q`.
- [ ] Missing/ambiguous project selection produces an actionable diagnostic and no send, while precheck errors remain fail-open rather than looking like a complete empty scan: `uv run pytest tests/asks/test_run_discovery.py tests/asks/test_asks.py -q`.
- [ ] The Run rule explains lookup, restart rebinding and the objective naming requirement without weakening existing safety clauses or breaking their wording checks: `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_run_use_procedure.py tests/skills/test_coordinator_startup_contract.py -q`.
- [ ] No change to the automation schedule, recreation, paid precheck policy, general sweep selection, ask content, deduplication or foreign-project filtering: review the diff and run `uv run pytest tests/asks/ tests/sweep/ -q`.

## Steps to Reproduce

Reported reproduction; UNVERIFIED against the live host during this pass. Do not create or rebind Runs merely to reproduce it.

1. Use a fresh/unbound session in the affected project with pending asks and a ledger whose resulting sweep scope contains several Runs.
2. Read the terminal binding with `orca orchestration run-current`. The reported result is `No Run is bound to this terminal.`
3. Run `superclaude asks relay --send`. This is not read-only: it scans, updates local relay state and can send messages. The reported result is exit 1, unknown coverage and a failed row per pending ask with `no single Run to send to`.
4. Compare with `superclaude asks relay --send --run <project-run-id>`, using an independently identified project Run. This also updates relay state and sends messages; the user reports it relayed both asks successfully.

Re-check: prefer the mocked reproduction proposed in `uv run pytest tests/asks/test_run_discovery.py -k fresh_unbound -q`; write it before the fix so it fails because today's CLI does not select the project Run, not because an unimplemented helper cannot be imported. No live send was performed while drafting.

## Impact Assessment (Severity, Blast Radius)

- Severity: high — INFERRED: the documented relay command can fail to deliver pending worker questions when run without a binding and with multiple sweep Runs. The reported explicit-Run workaround exists, but the recurring fresh-session job does not supply it.
- Blast Radius: INFERRED: fresh relay sessions and restarted coordinators that must recover a project's Run; incorrect selection could send questions to the wrong project's coordinator, so ambiguity must never select a destination. This issue does not change general sweep scope or worker supervision rules.
- UNVERIFIED cost note (description point 7): unknown coverage may cause the paid Sonnet session to start every five minutes even when nothing is waiting. Actual starts, charges and frequency have not been checked against Orca run history; this is not a basis for the fix or priority and remains out of scope.

## Error Messages

VERIFIED literal relay failure text in source; the two-row occurrence and exit status are user-reported and UNVERIFIED in this pass.

```text
no single Run to send to
```

UNVERIFIED live output, quoted from the user's observation:

```text
No Run is bound to this terminal.
```

## Codebase Context (from `/sc:analyze`)

Static pass at standard depth, with no `--depth` argument, scoped to `src/superclaude/cli/asks/`, `src/superclaude/cli/sweep/` and `src/superclaude/core/WORKER-CONTRACT.md`; inspected adjacent tests and sync/install rules for impact. No dynamic reproduction or test run was performed.

Codegraph: index_state=fresh, checked_at=2026-12-10T00:13:20Z; degraded: graph:unlisted. Access was CLI only; MCP lookup tools and Augment/auggie were unavailable, so discovery, call tracing and impact checks used Glob, Grep and Read.

- VERIFIED — `src/superclaude/cli/asks/commands.py:38-62`: `--run` defaults to None; `relay_command()` supplies it to `run_sweep` using a partial, invokes check/send and maps failed delivery to exit 1. This is the CLI integration point for resolving a default without changing low-level sweep forwarding.
- VERIFIED — `src/superclaude/cli/asks/relay.py:38-60`: `run_sweep()` only adds `--run` when given a Run id; it handles process failure and validates the returned asks list.
- VERIFIED — `src/superclaude/cli/sweep/commands.py:548-566`: no explicit Run means terminal binding first, then the Run ledger on binding failure. `src/superclaude/cli/sweep/scope.py:123-134` keeps ledger entries with no usable worktree paths at the initial filter. INFERRED: a ledger is not a unique project-to-Run mapping; later sweep collection can still narrow its reported Runs.
- VERIFIED — `src/superclaude/cli/asks/relay.py:128-132` and `:235-242`: `single_run()` requires exactly one valid id in `scope.runs`; `send()` records the generic failure for pending asks when none is available.
- VERIFIED — `src/superclaude/cli/asks/net.py:17-25` and `:31-54`: the precheck and send omit a Run id; automation creation requests fresh sessions every five minutes. This verifies the definition, not the current installed automation or all Orca launch paths.
- VERIFIED — `src/superclaude/core/WORKER-CONTRACT.md:101-108`: one Run per project, host-list cardinality based selection, restart rebinding, explicit permission for creation and a ban on workers creating/rebinding Runs. `src/superclaude/commands/coordinator.md:18` defines the existing `COORD-<RepoName>` session name; applying that prefix to Run objectives is the user's proposed requirement, not an already verified objective-creation rule.
- VERIFIED — `tests/skills/test_worker_contract.py:710-723` pins the preflight wording and safety clauses; `tests/skills/test_run_use_procedure.py:196-213` checks the second-Run sentence still names the disposable test. Preserve these checks and phrases; changing their requirements is outside the allowed fix.
- VERIFIED — `tests/asks/test_asks.py:524-535` pins the low-level sweep wrapper's optional forwarding, including omission of `--run` when called directly without an id. Prefer resolving the CLI default before that wrapper so this existing contract remains intact.
- VERIFIED — `src/superclaude/cli/install_core.py:36-73` installs core Markdown from its source into the Claude configuration directory. The inspected `make sync-dev` recipe syncs primitive folders, not core documents; do not assume it refreshes an already installed worker contract. No `WORKER-CONTRACT.md` plugin mirror was found by Glob. Keep installed refresh separate from this source fix and do not edit shared installed files during implementation without the required permission.

UNVERIFIED / not checked, retained from the description:

- Whether Orca or ccsession automatically binds a Run on some launch paths; Orca's own implementation was not read.
- Orca run history for the automation and how often the paid session actually started.
- Whether `ask_coverage` ever reports complete on this host.
- The live ledger, hook log, installed automation and current unique objective match. The hook's recording mechanism was inspected, but its runtime success rate was not.

User-supplied diagnostic evidence location, not read during this pass: `.dev/troubleshoot/bug-asks-relay-send-no-single-run-20261209231225/REPORT.md` in the coordinator checkout (not committed).

## Root Cause (from /sc:analyze)

INFERRED from VERIFIED `src/superclaude/cli/asks/commands.py:53`, `src/superclaude/cli/sweep/commands.py:548-566` and `src/superclaude/cli/asks/relay.py:128-132,235-242`: the relay delegates missing-Run selection to a sweep that can return multiple Runs, but delivery requires exactly one, with no project-objective lookup between them.

## Related Issues

- Overlaps #655 (closed): its design covers one Run per orchestrator reused after restart; that overlaps coordinator recovery, but does not specify discovery of the project's Run for fresh relay sessions.
- Overlaps #716 (open, item C5): coordinator Run creation/reuse and restart recovery are already covered there; this issue adds the concrete project lookup and fixes relay delivery from fresh, unbound automation sessions.

The judged recommendation is to post with both overlaps stated and keep this issue focused on the observed delivery failure and missing lookup rule. No dependency was ruled.

## Priority

High: the rule-set trigger is "A documented command or gate fails" — the documented relay command fails on the reported unbound/multiple-Run path; the explicit `--run` workaround prevents an Urgent no-workaround classification, but does not lower the highest matching trigger.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Allowed files: `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md`, and the proposed new `tests/asks/test_run_discovery.py` next to the existing asks tests. A contract mirror is allowed only if the repository's sync rules require it; none was found in the plugin tree during this pass. Do not edit shared installed copies as part of this source patch. Assumption: keep the diff under 300 changed lines, including tests and documentation (an estimate). Stop and ask first if the work would leave these allowed files, needs a GitHub write outside the separately authorized submission step, or breaks a test that pins existing wording.

Commands, in order: `/sc:troubleshoot "asks relay cannot find a single project Run in a fresh unbound session" --scope src/superclaude/cli/asks/ --fix`, then `/sc:implement <actual tasklist path printed by the planning step>`, then `/sc:pr-submit --monitor 3`. The troubleshooting remediation uses `/sc:workflow` to produce the checked written plan; read its result before implementation, and do not regenerate an adequate approved plan. These are proposed future steps, not commands run or authorization to publish in this drafting pass.

Steps, in order:

- Step 1: In new `tests/asks/test_run_discovery.py`, write a mocked CLI regression first: absent `--run`, unbound terminal, unrelated ledger Runs, one matching project objective and a pending ask. Assert that the matching id reaches the sweep and send. Run it against today's code and retain the failing assertion before implementing the fix.
- Step 2: In `relay.py`, add only the necessary read-only Run resolution, reusing the existing Orca runner and Run-id validation pattern; wire it into `commands.py` before constructing the sweep callback. Preserve explicit Run first, bound Run second, unique project objective last. Read the repo name from `origin`, not the worktree folder or Orca's stored upstream identity. Use the chosen id for both sweep and delivery; never call `run-create` or `run-use` from the relay. Keep general sweep, the Run ledger, the hook and the automation definition unchanged.
- Step 3: In those same CLI files, report missing and ambiguous project matches separately, suggest explicit `--run`, validate external responses and fail without sending on unreadable origin, invalid ids, malformed output or Orca read errors. Preserve `--check`'s fail-open exit policy on errors/unknown coverage rather than hiding an incomplete scan as nothing waiting. Update CLI help to explain the new fallback.
- Step 4: Update only the Run rule in source `WORKER-CONTRACT.md`: explain project-objective selection before coordinator `run-use` after restart/resume, and require the prefix on newly authorized project Run creation. Keep the one-Run policy, creation permission requirement, second-Run safeguards and worker binding ban. Preserve the phrases pinned by the existing contract tests rather than weakening those tests.
- Step 5: Extend the new test matrix for one/no/several matches, a foreign project, explicit/bound precedence, malformed responses and no-send errors. Assumption: a longer project name such as `COORD-IronClaude-tools` must not count as this project's marker merely because it shares a raw text prefix; use a project-name boundary compatible with the reported `COORD-IronClaude: ...` objective and test it. A missing legacy objective is diagnosed, not silently renamed or replaced.
- Step 6: Make distributable edits under `src/superclaude/`, run `make sync-dev` and `make verify-sync`, and run the regression gates below. Never stage `.claude/`. The current sync recipe does not install core documents globally; any necessary installed refresh is a separately authorized operation, not a new tracked mirror or a broad installation in this fix.

Drawback: objective-based discovery depends on a naming convention and will need explicit `--run` when a legacy objective is missing, ambiguous or no longer matches the origin repo name. Rollback: revert the scoped source/test/doc patch and continue using the already reported explicit-Run workaround; do not recreate the automation or change existing Run bindings as rollback.

## Test plan

Assumption: `tests/asks/test_run_discovery.py` is the new regression file name; it does not exist yet. All new tests use fake Orca/git/subprocess responses and temporary ledgers, never a real message send, Run binding, automation creation or paid session.

- Tests to add or change:
  - [ ] First write `test_fresh_unbound_relay_discovers_project_run` in the new file and run `uv run pytest tests/asks/test_run_discovery.py -k fresh_unbound -q` before the fix. It must fail on today's missing project selection, then pass after the fix with the same matching Run used for sweep and sender.
  - [ ] Run `uv run pytest tests/asks/test_run_discovery.py -q` for unique/no/multiple matches, another project, a longer-name lookalike, explicit Run precedence, bound Run precedence and invalid/unreadable lookup data. Missing/ambiguous matches and lookup errors send nothing and explain the remedy.
  - [ ] Run `uv run pytest tests/asks/test_run_discovery.py tests/asks/test_asks.py -q` to check both precheck and send routing, precheck fail-open behavior, existing low-level forwarding, delivery receipts, question/options ordering, duplicate suppression and foreign-ask filtering.
- Regression gate:
  - [ ] `uv run pytest tests/asks/ tests/sweep/ tests/skills/test_worker_contract.py tests/skills/test_run_use_procedure.py tests/skills/test_coordinator_startup_contract.py -q` passes with the existing wording checks unchanged.
  - [ ] `uv run pytest` passes the full default suite; record skips rather than claiming any skipped paid/live test ran.
  - [ ] `make lint` passes.
  - [ ] `make sync-dev` followed by `make verify-sync` passes; these sync development copies and do not install a shared core contract.
- How a reviewer verifies:
  - [ ] `uv run pytest tests/asks/test_run_discovery.py -v` passes, and the saved before-fix result shows an assertion failure for the fresh/unbound case, not a missing import. Inspect the mocked sweep and sender assertions for the same Run id and the no-send ambiguity checks.
  - [ ] `git diff -- src/superclaude/cli/asks/relay.py src/superclaude/cli/asks/commands.py src/superclaude/core/WORKER-CONTRACT.md` shows only project lookup, diagnostics/help and the Run-rule update; there is no automation recreation, binding mutation or cost-policy change.
  - [ ] `git diff --cached --name-only` lists only the allowed source/test files for this fix (and any separately required `.dev/tasks/` plan package under the repository's standing rule), never generated `.claude/` content; the tests, lint and sync commands above have recorded passing results.

[masked line]

## Comments

(none)

## Merged pull requests

(none)

## Commits

(none)
