# [FEATURE] Add a free lifecycle-matrix test that runs each shipped recurring job's real command in a fresh process

## Issue body

<!-- /sc:issue feature template (simple). Filled from the description and a standard /sc:analyze pass; proposals are not an approved plan. -->

## Feature Summary

Add a free lifecycle-matrix test that runs shipped recurring jobs' real command lines as fresh processes over the binding states they can encounter, starting with the ask-relay automation. Pair it with a short state table and consumer cases based on the sweep producer's output shapes. This issue adds coverage, not the production fix for issue 1263.

## Problem Statement

The existing tests can stay green while a fresh, unbound relay cannot choose a Run (the destination for coordinator messages).

- VERIFIED: `tests/asks/test_asks.py:44-56` fixes the payload builder's Run list at one; its two-Run case at `:334-344` expects the generic failure string as success for that test.
- VERIFIED: `src/superclaude/cli/asks/net.py:17-54` defines a fresh-session automation whose precheck and prompt omit an explicit Run. `src/superclaude/cli/asks/commands.py:38-62` passes the default Run value through the real sweep wiring. `src/superclaude/cli/asks/relay.py:128-132,235-242` accepts exactly one Run and otherwise records `no single Run to send to` for pending asks.
- VERIFIED: the producer already tests unbound output with two Runs and with zero Runs in `tests/sweep/test_ledger_input.py:110-117,146-153`.
- VERIFIED: `tests/paid/harness.py:526-550` adds an explicit Run and replaces the automation precheck and prompt. INFERRED: a successful paid run of that altered command does not prove the unmodified launch path.

VERIFIED as recorded study evidence, not a new replay: `.dev/brainstorms/20261210-1263-process-rca/lenses/05-tests-and-acceptance.md:75-85` reports one-Run success and two-Run failure at the original relay commit and integration, plus zero-Run failure at integration. UNVERIFIED: the study explicitly did not replay zero Runs at the original commit; no historical or live replay was rerun during this drafting pass.

## User Story

As a maintainer, I want the command a recurring job actually launches tested against fresh and restarted session states, so that a one-Run fake cannot hide a production binding failure.

## Proposed Solution

Create `tests/lifecycle/test_launch_paths.py` and `docs/developer-guide/lifecycle-matrix.md`. Read the automation definition from `net.create_args`, including the unchanged `net.PRECHECK` and the command embedded in `net.PROMPT`; execute the precheck and prompt command through the real CLI as separate fresh processes, without appending a Run flag or replacing either command. Do not start the automation's paid agent.

Use a temporary HOME, state directory and checkout, a fake `orca` on PATH, a recorded send log and synthetic ask transcripts. Reuse the captured no-binding reply and the sweep environment's response recipes, including ledger and worker shapes, rather than inventing a second producer contract. VERIFIED implementation detail: `src/superclaude/cli/sweep/probes.py:290-292` defaults to `orca-ide`, not bare `orca`; set `ORCA_CLI_COMMAND` to the temporary fake so the subprocess cannot fall through to real Orca. Isolate both ledger overrides and other inherited paths as well as HOME.

Document and exercise these rows, combining states where useful rather than building an unnecessary full cross-product:

| Row | Starting condition | Required observation |
|---|---|---|
| Fresh session | New process, no inherited binding | The real command delivers the ask or identifies the missing Run and the remedy. |
| Restart | A second fresh process reuses only persisted scratch state | Recovery uses persisted inputs, not process memory; an already delivered ask is not resent. |
| Unbound | Captured no-binding reply from run-current | The ledger's zero-, one- and several-Run shapes reach the real consumer. |
| One Run | One eligible in-project Run and an open ask | Exactly one send to that Run, with the ask content intact. |
| Several Runs | Two eligible Runs and an open ask | Correct delivery if selection is justified, otherwise an actionable diagnostic; never an arbitrary destination. |
| Several projects | Own and foreign project inputs | No foreign ask is delivered or recorded as an own-project ask. |
| Installed copy older than source | A controlled older installed-copy fixture in scratch HOME | Record which copy/command is exercised and require delivery or an actionable diagnostic; do not silently substitute the newer source. |

Assumption: restart here means replaying persisted state in a fresh CLI process, and installed-copy skew is simulated with a local fixture; neither claims a live Orca restart, scheduler execution or a package upgrade. The design must make those limits explicit.

Consumer tests should use actual producer-generated JSON shapes for zero, one and several Runs, including the project-pruned empty shape. Change `tests/asks/test_asks.py` only if needed for this payload change. VERIFIED: the existing sweep fake patches an in-process seam (`tests/sweep/conftest.py:121-166`); INFERRED: reuse its data/response recipes, but expose them through a local fake executable for fresh child processes rather than assuming monkeypatches cross process boundaries.

The zero- and several-Run lifecycle assertions are expected to fail until issue 1263 is fixed. Mark only those known behavioral failures as expected failures (`xfail` with issue number 1263 or equivalent), so normal CI remains green. Keep assertions aimed at delivery or a useful remedy, not acceptance of the current generic string. Fixture errors, command-extraction failures, timeouts and unexpected subprocess calls must still fail normally.

## Acceptance Criteria

- [ ] `uv run pytest tests/lifecycle/test_launch_paths.py` exercises the exact commands read from the shipped automation definition in fresh processes, with no injected Run argument and no real Orca, Claude session, paid run or network dependency.
- [ ] The lifecycle document maps all seven rows above to test cases, inputs, expected results and explicit limits; it inventories recurring launch definitions covered, starting with ask-relay, and does not imply untested jobs are covered.
- [ ] The one-Run row proves a recorded send to the expected in-project Run. The several-project row proves no foreign-project delivery. Repeating a delivered row in a fresh process proves no duplicate send.
- [ ] Zero- and several-Run rows contain assertions that fail on the current generic failure, remain visibly marked with issue 1263 while unfixed, and do not turn unrelated setup failures into expected failures. Normal CI stays green; once 1263 is fixed, these same assertions must pass without the expected-failure marks.
- [ ] Producer-backed consumer cases cover the Run-list shapes pinned by sweep tests, including the pruned empty shape; `uv run pytest tests/lifecycle tests/asks tests/sweep tests/paid` passes with only documented expected failures and the existing paid-test skips.
- [ ] Fake responses reuse the captured no-binding reply and producer response recipes; unexpected calls are rejected and all writes and send receipts stay inside the temporary test layout.

- [ ] An eval report under `.dev/issues/1271/` records the chosen eval points, the baseline-versus-treatment results on the pull requests that introduced the defect (fixed run count and threshold), and the result of the one-line alternative, with the decision to adopt the larger change or the one-liner, and the pasted output of the changed command run read-only against the real host (see Evaluation requirement).

## Out of Scope

- Fixing issue 1263 or choosing a new production Run-selection policy.
- Paid-suite parity rules or modifications under `tests/paid/`.
- Reviewer rules, workflow policy changes, release gates, doctor checks or install/update behavior changes.
- Real automations, real Run creation, live restarts, paid model sessions, real user HOME or credentials.
- Other sessions, unrelated working-tree changes, and staging `.claude/` mirrors.

## Components Affected (from `/sc:analyze`)

- VERIFIED: `src/superclaude/cli/asks/net.py:17-54`, `commands.py:38-62` and `relay.py:128-132,200-254` define the launch path and its observable binding behavior; read-only targets by default.
- VERIFIED: `tests/asks/test_asks.py:44-56,334-344` contains the consumer assumptions; conditional edit target.
- VERIFIED: `tests/sweep/test_ledger_input.py:110-153`, `tests/sweep/test_project_scope.py:435-463`, `tests/sweep/conftest.py:121-166`, `tests/sweep/test_probes_allowlist.py:905-922` and `tests/sweep/fixtures/captured-run-current.json` provide producer shapes and no-binding evidence; reuse without editing these files.
- VERIFIED: `tests/paid/harness.py:526-550` explains the coverage gap; read-only context.
- VERIFIED: `pyproject.toml:107-149` discovers tests below `tests`, enforces registered markers and defines the paid marker. `.github/workflows/test.yml:32-47` syncs mirrors and runs the suite in parallel. INFERRED: `tests/lifecycle/` can join the ordinary free suite without CI or marker-config edits; use existing markers where needed and independent temporary directories per row.
- INFERRED new files: `tests/lifecycle/test_launch_paths.py`, optional small helpers/fixtures confined to `tests/lifecycle/`, and `docs/developer-guide/lifecycle-matrix.md`.

Analysis method: standard `/sc:analyze`, no depth override; discovery, scan, impact assessment and recommendations performed with Glob/Grep/Read. Quality: missing process-level producer-consumer state coverage. Security: isolate executable resolution, HOME and ledgers; never send outside the fake. Performance: bound child-process time and keep the matrix small. Architecture: exercise the real CLI/sweep boundary without changing product selection logic. Augment and graph MCP tools were unavailable; dedicated search later failed to spawn, so bounded read-only `rg` calls supplied the search fallback. Codegraph: index_state=fresh, checked_at=2026-12-10T19:16:50Z; degraded: graph:unlisted; access=cli, lookups stayed on Glob/Grep/Read. No tests or live commands were executed in this static pass.

## Related Issues/PRs

Not known yet. The related-issues judgement returned no shortlisted related issues or dependencies; no overlap or duplicate is asserted. Issue 1263 is the user-specified expected-failure reference above, not a newly judged dependency.

## Priority

Medium: planned feature, the Medium trigger in the Priority rule set; this adds free regression coverage rather than fixing the existing command failure.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Allowed files: `tests/lifecycle/` (new), `docs/developer-guide/lifecycle-matrix.md` (new), and `tests/asks/test_asks.py` only if the consumer-payload change needs it; keep the diff under 250 changed lines (an estimate). Assumption: roughly 150 lines of test logic plus fixtures/documentation fit that budget. Edits under `src/superclaude/` are allowed only if unavoidable, after identifying the exact paths and asking first; do not use that exception to fix 1263. Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording. Never stage `.claude/`.

Commands, in order: `/sc:brainstorm` on this coverage request, then `/sc:design`, then `/sc:workflow`, then `/sc:implement` using the resulting plan. These are the medium-feature planning stages, not permission to expand the scope.

Steps, in order:

- Step 1: In the lifecycle document, map the seven starting states to observable outcomes and identify the shipped recurring-job definitions covered, starting with `net.create_args`. Define the simulated restart/skew boundary and retain unresolved production selection decisions for issue 1263.
- Step 2: In `tests/lifecycle/`, reuse the sweep fixtures' captured output and response shapes to build the smallest process-capable fake. Create isolated checkout/HOME/state, ledger and transcript inputs; explicitly select the fake executable, reject unhandled calls, record sends and bound subprocess time. Do not run the automation-create argv against a real runtime.
- Step 3: Add the fresh-process matrix using the unaltered precheck and prompt command extracted from the shipped definition. Assert one-Run delivery, foreign-project exclusion and restart idempotence; keep zero/several-Run behavior as issue-1263 expected failures, narrowly scoped to the known assertions.
- Step 4: Build consumer cases from producer output shapes, editing `tests/asks/test_asks.py` only if required. Keep tests/sweep and tests/paid unchanged. Run the gates below; if unavoidable source edits were approved, run `make sync-dev` and `make verify-sync`, with only the source side eligible for staging.

Drawback: a fake runtime can drift and simulated restart/install skew does not establish live scheduler behavior. Rollback: remove the lifecycle test/helper files and document, and revert only this issue's conditional consumer-payload changes; production behavior is unchanged.

## Test plan

- Tests to add or change: proposed `test_unbound_launch_paths` in `tests/lifecycle/test_launch_paths.py`, parameterized over zero/one/several Runs; `test_restart_does_not_resend_delivered_ask`, `test_foreign_project_is_not_relayed`, and `test_older_installed_copy_launch_path` in the same module, with producer-backed consumer cases there or conditionally in `tests/asks/test_asks.py`. Names are proposals, not existing symbols. The zero/several-Run delivery-or-remedy assertions are the red regression: without 1263's fix they fail, and only those assertions are marked expected failures with issue 1263. Assumption: use strict expected-failure tracking or equivalent so an unexpected pass prompts removal of the mark when the fix lands; keep setup/command checks outside that allowance.
- Regression gate: `uv run pytest tests/lifecycle tests/asks tests/sweep tests/paid`, then `uv run pytest`, `uv run ruff check src/ tests/`, `uv run ruff format --check src/ tests/`, and `make verify-sync`. If source changes were unavoidable and approved, run `make sync-dev` before those gates. Do not enable paid-run switches. The existing paid-test switch gate remains unchanged.
- How a reviewer verifies:
  - [ ] Run `uv run pytest tests/lifecycle/test_launch_paths.py`; one-Run delivery, isolation, restart and project filtering pass, while unfixed zero/several-Run assertions are reported as issue-1263 expected failures, not silently skipped or accepted generic failures.
  - [ ] Run `uv run pytest tests/lifecycle/test_launch_paths.py -k unbound`; inspect the recorded child argv against the values read from the automation definition. Confirm no injected Run argument. In a disposable review copy with just the known expected-failure allowance removed, the zero/several-Run assertions fail before 1263's fix and pass after it.
  - [ ] Run `uv run pytest tests/lifecycle tests/asks tests/sweep tests/paid` and `uv run pytest`; all unrelated tests pass and paid tests stay skipped without opt-in.
  - [ ] Run `uv run ruff check src/ tests/`, `uv run ruff format --check src/ tests/`, `make verify-sync`, and `git diff --cached --name-only`; lint/sync pass and staged paths stay within the allowed files or explicitly approved unavoidable source paths, never `.claude/`.

## Evaluation requirement (set by the owner, 2026-12-10)

Before this issue's plan is final, the claimant (the agent that plans and implements it) must do three things and record them in an eval report under `.dev/issues/1271/` (not in the product diff unless the plan says so):

1. **Choose the eval points.** Decide where in the implementation an eval is worth running: after the fake-orca fixture exists, after the first matrix row passes and fails as designed, after the producer-backed consumer cases, and once on the whole matrix. Say why each point was chosen or skipped.
2. **Design evals that show the change catches the defect consistently.** The baseline arm is the suite as it stood when the defect shipped; the treatment arm adds the lifecycle matrix. Run both against the code at the commits and pull requests that introduced it: `49014b66e` and PR #1111 (issue 980 relay), and PR #977 (issue 755 Run rule). The treatment arm must fail on the zero- and several-Run rows there and pass on the one-Run row, over repeated runs with no flakiness; the baseline arm must stay green, which is the miss being shown. Fix the number of runs and the pass threshold before running. Where a model writes or reviews a test, eval that step too with several runs per arm.
3. **Test the simpler alternative.** Also eval the cheapest version: one added line or case, for example making `payload_of` in `tests/asks/test_asks.py` accept a list of Runs and adding a two-Run delivery assertion, or one sentence in the test-writing instruction ("test a producer-backed input at 0, 1 and many"). Use the same arms, runs and threshold. Adopt the full lifecycle package only where the one-liner measurably fails (for example it cannot run the shipped automation command line in a fresh process); where it passes, ship the smaller change and record why the package was not needed.

4. **Run the changed command against the real host before calling it done.** Whatever this issue adds or changes that reads live Orca or ledger data, run it read-only once against the real host (no send, no bind, no write) and paste the exact output in the eval report. Fake-backed tests cannot show real-data shapes: on issue 1263 the first fix passed 2,436 tests and still failed live, because the real `orca orchestration run-list --json` holds a row with id `run_legacy_local` that no fixture had. Record any real shape found as a fixture. Eval this gate as one more one-line alternative, and keep it whether or not the larger change is adopted.

[masked line]

## Comments

(none)

## Merged pull requests

- #1294 | refactor(closeout): settle two items and drop the work report entry step | 2026-12-11T13:08:53Z | none
- #1293 | docs(issue-watcher): close the open review items of the gap coverage document | 2026-12-11T13:08:14Z | none
- #1292 | docs(closeout): make wording match the code | 2026-12-11T12:15:25Z | none
- #1291 | fix(sweep): join Orca workers to their transcripts through the tab map | 2026-12-11T12:14:58Z | none
- #1289 | fix(ccsession): write the Orca tab entry first | 2026-12-11T02:46:49Z | none
- #1288 | docs(observer): fix two leftovers from PR 1280 | 2026-12-11T02:18:11Z | none
- #1283 | feat(release): add the branch roles file and its reader | 2026-12-11T01:10:15Z | none
- #1280 | docs(observer): record the v0.3 real-traffic validation run | 2026-12-11T01:09:37Z | none
- #1274 | fix(asks): find the project's Run when no Run is bound (issue 1263) | 2026-12-10T21:06:25Z | none
- #1265 | fix(swarm): populate saved references at shared reduction boundary | 2026-12-10T20:05:50Z | none
- #1260 | Add Muse Ember 1.1 to Tier 4 and move MODEL-TIERS.md to Intelligence Index v5.0.2 | 2026-12-10T22:12:23Z | none
- #1259 | fix(sweep): read 4 MiB of each transcript | 2026-12-10T20:02:12Z | none
- #1258 | docs(post-release): bring docs, install path and test guides current | 2026-12-10T20:03:02Z | docs/developer-guide/, docs/getting-started/, docs/guides/, docs/reference/, docs/swarm/, docs/testing/master-51f0c9a1/
- #951 | fix(adversarial): validate complete thirty-criterion scoring | 2026-12-10T20:06:33Z | debate-protocol.md

## Commits

(none)
