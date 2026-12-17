<!-- /sc:issue bug template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Bug Summary

The review panel does not consistently default to the gateway environment. Its default can select Anthropic-only and Claude stand-ins, and reflect explicitly selects Anthropic-only.

## Environment (OS, version)

- OS: Linux, 6.8.0-151-generic.
- Version: Audit of `origin/integration`; reproduction used the issue 1007 worktree at commit `8c7b36b63`.

## Current Behavior

With neither `SUPERCLAUDE_REVIEW_ENV` nor `T3Model01` set, a `@wonsol` resolve chooses Anthropic-only and returns Sonnet plus two Haiku seats. With `--strict-distinct`, it returns Sonnet and Haiku, with `stand_in: true` for Haiku, and skips the third seat. With `--env gateway`, it returns `muse-wonder-1.0`, `gpt-6.1-sol` and `muse-ember-1.0`. The gateway results have null launch values.

The first G-Q1 runs for #1007 used Anthropic-only, so the new engine arm tested Sonnet plus Haiku, not the intended wonsol model mix.

## Expected Behavior

The owner rule of 2026-12-02 is that the review panel environment must always be `gateway` unless someone explicitly requests another environment. It must never default to Anthropic-only or Claude stand-in models.

Acceptance criteria:

- `select_env` defaults to gateway, removes the `T3Model01` branch, and has an accurate docstring and CLI help text.
- The reflect skill no longer hard-codes Anthropic-only. Anthropic-only is reachable only by explicit `--env anthropic-only` or `SUPERCLAUDE_REVIEW_ENV` selection.
- Update the named tests and golden fixtures, and add a test pinning gateway as the default. Retain explicit Anthropic-only coverage if that environment remains available.
- Panel descriptions and documentation state that gateway is the default. A search for environment defaults finds no place that defaults to Anthropic-only.
- The plan answers the fallback and gateway launch and model-identity questions below with evidence, and records the G-Q1 decision.

Owner decision (2026-12-02, in chat): the tier5a Claude fallback stays, "falling back is not the same as defaulting". So `review-tiers.default.json` keeps `claude-sonnet-5-5` after `muse-wonder-1.0`. The plan adds one requirement: when the fallback is used, the panel manifest and the run telemetry must say so (requested model, served model, fallback used), so a panel result can never silently be a Claude result.

Open questions for the plan, not decisions:

1. (Answered above: keep the fallback and record its use.)
2. How should reflect's panel engine launch non-Claude reviewers when gateway has an empty launch map, and how will the served model be proven? Options include a verified direct model-name launch or a proven mapping and identity check. A 2026-12-02 probe reported that the gateway served `muse-wonder-1.0`, `gpt-6.1-sol` and `muse-ember-1.0` under their own names; this does not itself prove reflect dispatch.
3. Should Anthropic-only remain available as an explicit opt-in, as recommended? Should G-Q1 set A retain its deliberate Anthropic-only setting for model parity, or be rerun or otherwise handled separately for the gateway comparison?

## Debugging record from the issue 1007 G-Q1 runs (owner order: every step needed to run the tests properly is recorded here, and its fix is part of this issue)

Source of truth: the debug log `/home/coder/workspaces/worktrees/IronClaude/issue-1007/.dev/research/review-panel-unify/rp-10-gq1-results/debug-log.md`, copied into this section as entries are added; each entry has the symptom, the evidence file, the cause, the step or fix that made it work, and whether the fix belongs in the repo or only in a sandbox. The plan must turn every entry marked "repo" into a numbered requirement with a test, and the implementation is checked against each one before this issue closes. Known so far (2026-12-02):

1. The `claude` command is a ccsession wrapper that overrides the three alias variables, so `opus`, `sonnet` and `haiku` mean the gateway tier models, not the pinned ids. Running the real binary `/opt/nvm/versions/node/v24.22.2/bin/claude` directly, with `ANTHROPIC_AUTH_TOKEN` taken from `LITELLM_API_KEY` and `ANTHROPIC_DEFAULT_OPUS_MODEL`, `ANTHROPIC_DEFAULT_SONNET_MODEL` and `ANTHROPIC_DEFAULT_HAIKU_MODEL` set to `claude-opus-5-5`, `claude-sonnet-5-5` and `claude-haiku-5-5`, makes the aliases mean the pinned models (probe log `.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/probe/probe.log`). Repo or sandbox: to be decided by the plan (a documented launch route for evaluation runs).
2. A launched session at launch level full cannot start headless Claude processes (the launch-level guard), so the live runs must be started by the coordinator from a terminal in the worktree (issue #1082).
3. The legacy engine's third reviewer is `opus`; `--reviewers 2` leaves sonnet and haiku. The calibrator and the debate still use opus in both arms, so "sonnet and haiku only" holds for the reviewers, not for every model call.
4. The new engine run r01 ended with no `REPORT.md` after 39 minutes: the session finished normally (end_turn, exit 0, 13 turns) after "Wave 4 is done, next is Wave 5". The engine itself worked (panel resolved 2 reviewers, 40 findings merged into 32); the model stopped between waves.
5. `@wonsol` resolves to sonnet plus haiku (third seat skipped) under the default and under `--env anthropic-only`, so a "panel" arm run there does not test wonsol. Gateway resolves wonder, sol and ember, and the gateway served each under its own name in a probe, but their `launch` values are null.
6. `sc-reflect-protocol/SKILL.md` lines 340 and 362 hard-code `--env anthropic-only`, so `SUPERCLAUDE_REVIEW_ENV=gateway` does not reach the panel engine's resolve step.
7. The rig's sandbox builder builds old commits that lack the panel engine and leaves the answer key in place, so a sandbox from the current commit with `.dev` removed and a throwaway HOME holding this tree's skills was used (installed older copies in `~/.claude` would shadow the new engine).
8. Running 88 grading calls at once failed with "claude: No such file or directory" and empty output files; the pool must start jobs only when fewer than 2 are running, reading the job list from the current shell.

## Steps to Reproduce

1. In the issue 1007 worktree, run `env -u SUPERCLAUDE_REVIEW_ENV -u T3Model01 superclaude review panel resolve --template @wonsol --run-id audit-default --strict-distinct`.
2. Repeat with `--env gateway`. Compare the environment, models, stand-in flag, skipped slots and launch values.
3. For the non-strict case, omit `--strict-distinct`; both Haiku slots are returned rather than the third being skipped.

## Impact Assessment (Severity, Blast Radius)

- Severity: high, because the comparison and a potential default flip depend on which models actually ran.
- Blast Radius: panel resolution callers, reflect shadow and panel engines, spec-panel callers, tests, fixtures and model comparison results.

## Error Messages

```text
no model available for tier5c after exclusion
```

This is the skipped-slot reason in the strict-distinct reproduction, not a process failure.

## Codebase Context (from `/sc:analyze`)

- `src/superclaude/cli/review/panel.py:505-514` chooses an explicit argument, then the environment override, then gateway only when `T3Model01` is set, else Anthropic-only. `src/superclaude/cli/review/panel_cmd.py:37` advertises that rule.
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md:340` hard-codes `--env anthropic-only` in shadow mode. The panel-engine step in the issue 1007 worktree, same file at line 362, does the same and requires Claude launch aliases. That panel-engine step is not present at that line in the Coordinator checkout.
- `src/superclaude/cli/review/data/review-tiers.default.json:11` lists `claude-sonnet-5-5` after `muse-wonder-1.0` in tier5a. Lines 30-40 define an empty gateway launch map and Haiku stand-ins for tier2, tier2b, tier3, tier4, tier5b and tier5c in Anthropic-only. The tier5a fallback and tier5b and tier5c stand-ins entered with commit `7f93c0d9f` on 2026-11-17, in PR #623, which made wonsol the provisional default.
- `src/superclaude/cli/review/data/review-panel.reflect-pre.json:5`, `review-panel.reflect-pre-x2.json:5`, and `review-panel.live7.json:5` describe Anthropic-only as a reference case. `docs/reference/review-panel-live7.md:58-65` puts its example first without stating the environment default.
- `tests/review/test_review_panel.py:331-341` and `tests/review/test_review_cli.py:103-109` pin the old selection rule. `tests/cli/reflect/test_shadow_skill_contract.py:246` and `tests/cli/reflect/test_shadow_exit_script.py:27` pin the explicit flag. Golden fixtures including `tests/review/fixtures/panel-golden-default-live7.json:2` use `<template>|anthropic-only|<kind>` keys; gateway keys already exist in that fixture.
- The G-Q1 runner in the issue 1007 worktree sets the explicit environment at `.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/run-all.sh:39` and its preflight at line 61.
- Quick analysis used Read and Grep. Codegraph: index_state=fresh, checked_at=2026-12-02T16:23:52Z; degraded: graph:unlisted. Codegraph lookup and Auggie tools were unavailable.

## Related Issues

None of these is a duplicate.

- [#992](https://github.com/IronbellyOrg/IronClaude/issues/992): Review panel unification across callers.
- [#1001](https://github.com/IronbellyOrg/IronClaude/issues/1001): Unification decisions and provisional wonsol default.
- [#1007](https://github.com/IronbellyOrg/IronClaude/issues/1007): Reflect panel engine and G-Q1 comparison.
- [#1082](https://github.com/IronbellyOrg/IronClaude/issues/1082): Guarded worker launch handoff and related launch issues.
- [#915](https://github.com/IronbellyOrg/IronClaude/issues/915): Gateway model IDs and served-model verification.
- [#916](https://github.com/IronbellyOrg/IronClaude/issues/916): Agent model-line migration and gateway policy.
- [PR #623](https://github.com/IronbellyOrg/IronClaude/pull/623): Historical change making wonsol provisional default.

## Priority

High: other work is blocked or misleading because the G-Q1 comparison and any default flip depend on the actual panel environment.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: `integration`.

Commands, in order: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Plan the fallback, gateway launch and served-model proof, and G-Q1 set A choices with evidence. Examine `review-tiers.default.json`, `sc-reflect-protocol/SKILL.md`, and the issue 1007 runner. Preserve explicit overrides unless the plan records a different owner decision.
- Step 2: Change `src/superclaude/cli/review/panel.py` and `panel_cmd.py` to default to gateway without `T3Model01`; fix both reflect resolve steps and the associated launch checks in `src/superclaude/skills/sc-reflect-protocol/SKILL.md` as the plan directs.
- Step 3: Apply the fallback decision in `review-tiers.default.json`; update the three panel descriptions, `docs/reference/review-panel-live7.md`, affected tests and golden fixtures. Keep explicit Anthropic-only cases where applicable.
- Step 4: Run the regression gate and inspect all remaining Anthropic-only default references. Assumption: the issue 1007 panel-engine changes are present on the implementation base; if not, coordinate their integration before changing that step.

## Test plan

- Tests to add or change: `tests/review/test_review_panel.py::test_select_env_precedence`, `tests/review/test_review_cli.py::test_panel_resolve_gateway_when_t3model01_is_set`, `tests/cli/reflect/test_shadow_skill_contract.py`, `tests/cli/reflect/test_shadow_exit_script.py`, and affected `tests/review/fixtures/panel-golden-*.json`. Pin gateway with neither override nor `T3Model01`, check explicit overrides and both `T3Model01` states, and cover reflect launch and served identity according to the plan.
- Regression gate: `make sync-dev`, `make verify-sync`, `make lint`, and `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`; `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` must be at least 38. Also run the full test suite with `uv run pytest`.
- How a reviewer verifies: repeat both reproduction commands after the fix and confirm gateway is selected without overrides, explicit Anthropic-only remains intentional, and the recorded launch evidence proves the served models. Search default-related uses of `anthropic-only` and inspect each result for an unintended default. Assumption: live launch verification requires an available gateway and is recorded separately from deterministic tests.

<!-- sc:issue:create template=issue-bug-simple -->
