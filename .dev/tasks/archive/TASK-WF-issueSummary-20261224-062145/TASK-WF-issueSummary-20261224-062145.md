---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-062145
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Stop choosing GLM automatically, and stop seating a large model twice (issue 1717)

Source: ./source.md
Goal: No automatic review seat or backup is a GLM model, no panel seats a large model twice, and GLM still works when someone names it.

## Constraints

- The answers below came from the coordinator on 2026-12-24 and settle the questions that source.md leaves open. The full message is in `.dev/issues/1717/decisions.md`. Answers one, three and four are Decide's recommendations (high confidence), not owner decisions.
- GLM rule: "The rule covers every GLM version for automatic choices, in tests too; keep the hard refusal in tests worded for 5.4 as the owner said it; every version still works when named and stays in the picker."
- Second Tier 3 seat: "A panel that needs two Tier 3 seats fills the second from Tier 2: the tier file already supports this through stand_ins, and the result marks it. Never pick a model already on the panel; if no different model is left, stop with a clear message. Update the saved results of the Decide panels but keep those panels switched off."
- Large models: "The older panels refuse a second seat for a large model in normal work too. Do not turn on strict_distinct, which also blocks small models; block repeats of large models only and name the ones that may repeat: Flash models, Muse Ember, GPT Luna and Claude Haiku. In the documents give the owner's rule as \"in tests\" and the wider refusal as an engineering choice."
- Ordinary requests: the owner answered on 2026-12-24, in chat, "yes glm to be used as a last resort". The coordinator's reading of it: in normal work a tier request and the slot route may end at a GLM model only after every other model of the group has failed (always last, never random, never first), and the reply or log shows that GLM answered. It covers normal requests only: tests and review panels never use GLM, as a seat or as a backup.
- Tests make no live model call and use no GLM model for a call. A GLM name used as plain data in an offline test or a fake server is fine. Never run `superclaude install` and never copy a file into `~/.claude`.
- `src/superclaude/skills/ccsession-tag/ccsession-models.json` is not changed: every session start reads it from the release branch.
- The tier lists in `review-tiers.default.json` keep GLM; the selection code leaves it out. Do not edit any study record under `tests/review/grader_eval/`.
- Not covered by this plan, to be named in the pull request: swarm worker slots, the `/sc:implement` retry adviser ladder and the `/sc:reflect` legacy rotation read `T<N>Model0M` environment slots directly, and the gateway's own tier routing outside the ccsession shim is not in this repository.
- Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Files outside the issue's allowed list, each with its reason (all other changed files are on that list):
- `src/superclaude/skills/sc-decide-protocol/panels/decide-quick-t3.json`, `decide-quick-duo.json`, `decide-quick-trio.json`, `decide-standard.json`: their descriptions name GLM; `golden-resolution.json` there: the saved Decide results change.
- `src/superclaude/cli/review/decide/pipeline/resolve.py`: it picks the GLM seat for `direct-t3`.
- `src/superclaude/skills/ccsession-tag/models.py` and `local-gateway-alias-proxy.py`: they order ordinary tier requests and the slot route.
- `tests/review/test_review_panel_live7.py`, `test_review_panel_exclusion.py`, `test_review_cross_caller.py`, `test_review_cli.py` and the files under `tests/review/fixtures/` except the frozen ones: they pin the old seats. The same holds for any other test under `tests/review/` whose saved expectation this changes.
- `tests/review/decide/test_preflight.py` and `tests/review/decide/eval/test_runner.py`: they rely on the GLM seat of `direct-t3`.
- `tests/swarm/test_e2e_real_proxy.py`: its real-call model lists hold GLM.

## Phase 1: Review seats

## Task 1: Keep GLM and doubled large models out of panel resolution

Change `src/superclaude/cli/review/panel.py` (`resolve_slot` and `resolve`) so the rules live in the shared selection code, because reordering a list does not stop a random seat or a backup list from reaching a model, and `@reflect-lite` draws from Tier 2.

- A model whose id contains `glm` (any case, any version) is never a seat and never a backup, for every strategy and for stand-in lists too.
- A model already seated on the panel is not picked again, whatever `distinct_across_slots` says, unless it may repeat: an id containing `flash` or `muse-ember`, a `gpt-<version>-luna` id, or a `claude-haiku` id. Models that may repeat keep today's behaviour (preferred distinct, repeated only when no other candidate exists and the caller passed no exclusion).
- A backup list of any reviewer holds no model that is seated on the panel and may not repeat.
- When these rules leave a seat with no model and the caller passed neither `hard_exclude` nor `strict_distinct`, `resolve` raises `ExclusionExhausted` naming the tier and saying that no different model is left. It does not return a shorter panel. With a caller exclusion the existing skip and `skipped_slots` record stay as they are.

In `src/superclaude/cli/review/data/review-tiers.default.json` give the `gateway` environment `stand_ins` for `tier3`: `gpt-6.1-sol`, `grok-4.7`, `muse-wonder-1.0` (Tier 2 without GLM, without the Tier 3 model Qwen 4 Max, and without Muse Spark 1.3, which has no Decide seat file). Say so in the environment's `note` and set the file's `version` to `1.6.0`.

This changes the saved resolutions. Write them again in the same task: `tests/review/fixtures/panel-golden-packaged-tiers.json`, `tests/review/fixtures/consumer-resolutions.json` (with `record_saved_resolutions` in `tests/review/test_review_cross_caller.py`), the two gateway first-review entries of `tests/review/fixtures/panel-golden-default-live7.json` (the frozen tier file has no gateway stand-ins, so the test supplies them for those two keys; the frozen tier file itself is not edited) and `src/superclaude/skills/sc-decide-protocol/panels/golden-resolution.json` (`uv run python -I tests/review/test_decide_panels.py --write`).

The tier file is in the frozen file list of the closed grader study `grader-eval-1438-2`, so the full `superclaude review grader-eval verify` of that study reports this file as changed afterwards; its CI check does not read it. Do not refreeze the study.

Covers: REQ-1717002, REQ-1717003, REQ-1717004

Acceptance criteria:
- A test in `tests/review/test_review_panel.py` fails before the change and passes after it: over many run ids, no packaged panel (`src/superclaude/cli/review/data/review-panel.*.json`) resolves a GLM model as a seat or as a backup, in either environment.
- A test shows that in the `gateway` environment `@live7` and `@classic` seat `qwen4-max` at most once for Tier 3, that the other Tier 3 seat is a different Tier 2 model with `stand_in: true`, and that no model that may not repeat appears on two seats or in a backup list.
- A test shows that small models may still repeat (`@live7` in `anthropic-only` still resolves one Sonnet and six Haiku).
- A test shows that a tier file with no different model left makes `superclaude review panel resolve` exit non-zero with a message that names the tier, and that `--strict-distinct` still records `skipped_slots` as before.
- `resolve_panel` (Decide), `resolve_cmd`, `select_grader` and `shipping_figures` keep working: `uv run pytest tests/review/` passes.
- The frozen tier fixture and the files under `tests/review/grader_eval/` are unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/panel_cmd.py:64

## Phase 2: Decide panels

## Task 2: Remove GLM from the Decide configurations and keep them switched off

Depends on: Task 1

In `src/superclaude/skills/sc-decide-protocol/panels/`, reword the `description` of `decide-quick-t3.json`, `decide-quick-duo.json`, `decide-quick-trio.json` and `decide-standard.json` so none names GLM (name the tiers, and say that a second Tier 3 seat is filled from Tier 2), then write `golden-resolution.json` again with `uv run python -I tests/review/test_decide_panels.py --write`.

In `src/superclaude/cli/review/decide/pipeline/resolve.py`, change the `direct-t3` entry of `DIRECT_SEATS` from `decide-seat-glm-5-4` to `decide-seat-qwen4-max`: it is an automatic choice of GLM for Tier 3. Update the tests that rely on the GLM seat of `direct-t3`: `tests/review/decide/test_preflight.py` builds it by name, and the `direct-seat` case of `test_an_arm_that_seats_glm_is_refused_before_any_call` in `tests/review/decide/eval/test_runner.py` expects a refusal that only a GLM seat gives, so that case puts a GLM seat into `DIRECT_SEATS` itself and still shows the refusal. The GLM seat file `src/superclaude/agents/decide-seat-glm-5-4.md` stays, so it can still be called by name.

Covers: REQ-1717002

Acceptance criteria:
- The golden file shows no `glm` model for any of the seven Decide panels, each panel resolves as many reviewers as its slots ask for, every golden model has a `decide-seat-*.md` file, and `uv run pytest tests/review/test_decide_panels.py tests/review/decide/` passes.
- `NOT_READY` in `src/superclaude/cli/review/decide/contract.py` is unchanged, so these configurations stay switched off.
- `decide-seat-glm-5-4.md` is unchanged.
- `make sync-dev` then `make verify-sync` passes.
- Start state: none, launch path unchanged: src/superclaude/cli/review/decide/pipeline/resolve.py:37

## Phase 3: Testing and documents

## Task 3: Take GLM out of the live test model lists and prove a call by name still works

In `tests/swarm/test_e2e_real_proxy.py` (opt-in real calls) remove `glm-5.3`: `MODEL_REASONER` becomes `grok-4.7`, `AIENV_POOL_4` takes `muse-wonder-1.0` as its fourth model, `RELIABLE_2` becomes `Qwen3.8-max` and `grok-4.7`, and the comments that name GLM as a model the tests use are brought up to date. Do not run it. The existing refusals of `glm-5.4` in `src/superclaude/cli/review/grader_eval/arms.py`, `src/superclaude/cli/review/decide/eval/runner.py` and the Haiku override in `tests/paid/harness.py` stay as they are.

In `tests/unit/test_ccsession_tiers.py` add an offline fake-server test: a request for `claude-gw-glm-5.4` is answered by `glm-5.4`.

Covers: REQ-1717001, REQ-1717004

Acceptance criteria:
- No model list in `tests/swarm/test_e2e_real_proxy.py` that reaches a real call holds a GLM model, and no list in it holds the same model twice.
- The new named-call test passes against the fake server, and `uv run pytest tests/unit/test_ccsession_tiers.py tests/unit/test_ccsession_tag.py` passes.
- `ccsession-models.json` is unchanged, so `glm-5.4` stays a profile and a picker entry.

## Task 4: Document the seat rules

Depends on: Task 1

Update `docs/reference/review-panel-live7.md`: the `tier3` stand-ins and the `stand_in: true` mark; that a panel needing two Tier 3 seats fills the second from Tier 2; that no automatic seat or backup is a GLM model; that no large model is seated twice and which may repeat; the stop message when no different model is left; and the text of the section on seating models in tests and evals, which today says the panel code does not refuse a doubled seat and gives the `--run-id demo` example. Give the owner's rule as his rule "in tests and evals", and say that refusing a doubled large seat in normal work is an engineering choice, not an owner decision.

Update `docs/reference/model-aliases.md`: GLM is never picked automatically for a review seat, and naming it (picker, `claude-gw-glm-5.4`, `claude-gw-current-glm`, the Decide GLM seat file) still works. Say that ordinary tier requests are not changed by this and still walk the tier list in order.

Covers: REQ-1717003, REQ-1717005

Acceptance criteria:
- Both documents describe the behaviour of the code after Task 1, and every model name, tier and stand-in in them matches `review-tiers.default.json`.
- The two-seat Tier 3 behaviour is stated in one place in `review-panel-live7.md` and linked or repeated correctly elsewhere.
- No sentence attributes the normal-work refusal to the owner.
- `uv run pytest tests/review/ tests/skills/test_model_alias_policy.py` passes.

## Phase 4: Ordinary requests

## Task 5: Make GLM the last resort of ordinary tier requests

Depends on: Task 4

In `src/superclaude/skills/ccsession-tag/models.py`, `stand_in_tier` (the bare slot route) already moves every GLM-family model to the end. Turn that sort into one helper there, and use it in `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` for the two paths that still walk the tier list in slot order: the `claude-gw-tier<N>` request of `_post`, and `named_fallback`, the backup list of a model requested by name.

- A GLM model is tried only after every other model of the group has failed or cannot be used (parked, or too small a window). It is never first in an automatic walk and never picked at random.
- A model the request names stays first, GLM included (`claude-gw-glm-5.4`), and `claude-gw-current-glm` still returns the GLM family.
- The shim's existing `TIER <name>: <slot> -> <model>; answered` audit line shows that GLM answered.

Update the tests in `tests/unit/test_ccsession_tiers.py` and the routing text in `docs/reference/model-aliases.md` (including the sentence Task 4 writes about ordinary tier requests).

Covers: REQ-1717002

Acceptance criteria:
- Offline fake-server tests show, for a tier request and for the backups of a model requested by name, that GLM is tried only after every other model failed, and fail without the change; the existing bare-slot test still passes.
- A test shows that the audit log names the GLM model when it answers as the last resort.
- A request that names a GLM model or the GLM family is still answered by GLM.
- The window-size skip, cool-down and error handling of `_forward_tier` are unchanged, and `compact_settings` still returns a window for every stand-in name.
- `uv run pytest tests/unit/test_ccsession_tiers.py tests/unit/test_ccsession_tag.py` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:671
