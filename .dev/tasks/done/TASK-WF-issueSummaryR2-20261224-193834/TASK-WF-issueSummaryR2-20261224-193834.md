---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummaryR2-20261224-193834
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Stop choosing GLM automatically, and stop seating a large model twice (issue 1717)

Source: ./source.md
Goal: No automatic review seat or review backup is chosen as a GLM model (a seat launched as `haiku` can still be answered by GLM when every other Tier 2 model has failed; C1), no panel seats a large model twice, an ordinary tier request reaches GLM only as the last resort, and GLM still works when someone names it.

## Constraints

- The closing sections of source.md hold the answers that settle its open questions. Three are Decide's recommendations, not owner decisions; the GLM last-resort answer is the owner's: "yes glm to be used as a last resort".
- A call by name, the model picker and `claude-gw-current-glm` keep working for every GLM version.
- Tests make no live model call and use no GLM model for a call. A GLM name used as plain data in an offline test or a fake server is fine. Never run `superclaude install` and never copy a file into `~/.claude`.
- The model data file of the ccsession-tag skill (`ccsession-models.json`) is not changed: every session start reads it from the release branch.
- The tier lists in `review-tiers.default.json` keep GLM; the selection code leaves it out.
- Do not edit any record under `tests/review/grader_eval/` and do not refreeze a study.
- The machine is shared: run only the affected test files while building; the full suite runs once, before the commit.
- Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Known limits, to be named in the pull request: the `/sc:implement` retry adviser ladder reads `T2Model02` directly and can name a GLM model; the reflect skill's default panel launches one reviewer as `haiku`, which a tier workspace answers from Tier 2, where GLM is the last backup; two seats can list the same unused large backup; every real swarm run, not only a review, also leaves GLM slots out, so GLM cannot be chosen for one (R2:M7); the gateway's own routing outside the ccsession shim is not in this repository; the other one-model live tests in `tests/swarm/test_e2e_real_proxy.py` already put one large model on several workers.
- Exception (M1), answered KEEP, for normal work only: the owner's words "yes glm to be used as a last resort" cover a review seat launched as `haiku` (the reflect skill's default panel). The pull request names this limit. This is Decide's recommendation relayed by the coordinator, not an owner decision (C1).
- "Review panels never use GLM" is an engineering choice about picking seats, not the owner's rule. The owner's rule without exception is for tests (C2).
- Files outside the issue's allowed list, each with its reason:
- `src/superclaude/skills/sc-decide-protocol/panels/` (four panel descriptions and `golden-resolution.json`): they name GLM or save its seats.
- `src/superclaude/cli/review/decide/pipeline/resolve.py` and `decide/eval/decide_arm.py`: an automatic GLM seat, and a `haiku` helper in an evaluation.
- `src/superclaude/cli/swarm/transports/openai_compat.py`: the worker pool that `superclaude reflect run` and the swarm review lenses seat from.
- `src/superclaude/cli/swarm/commands.py`: the `ModelPoolTooSmallError` message (C3).
- `src/superclaude/cli/eval/claude_process.py` and `tests/cli/eval/test_claude_process_adapter.py`: the `haiku` model of an eval run (C3).
- `src/superclaude/skills/ccsession-tag/` (`models.py`, `local-gateway-alias-proxy.py`, `MODEL-TIERS.md`, `README.md`): request order and the text that describes it.
- Tests and saved results that pin the old seats: `tests/review/` (panel, cross-caller, CLI, grader-evaluation, seat-file and Decide tests and the unfrozen files under `fixtures/`), `tests/swarm/test_coder_tier_env_2026_10.py` and `tests/swarm/test_e2e_real_proxy.py`.

## Phase 1: Review seats

## Task 1: Keep GLM and doubled large models out of panel resolution

Change `resolve_slot` and `resolve` in `src/superclaude/cli/review/panel.py`, so the rules live in the shared selection code: reordering a list does not stop a random seat or a backup list, and `@reflect-lite` draws from Tier 2.

- A model whose id contains `glm` (any case) is never a seat and never a backup, for every strategy and for stand-in lists.
- A model already seated is not picked again, whatever `distinct_across_slots` says, unless it may repeat: an id containing `flash` or `muse-ember`, a `gpt-<version>-luna` id, or a `claude-haiku` id. Models that may repeat keep today's behaviour.
- No backup list holds a seated model that may not repeat.
- When these rules leave a seat empty and the caller passed neither `hard_exclude` nor `strict_distinct`, `resolve` raises `ExclusionExhausted`; it never returns a shorter panel. The message names the tier and says that `environments.<env>.stand_ins.<tier>` in the tier file is where another model is added. With a caller exclusion the existing skip and `skipped_slots` record stay.
- A direct `resolve_slot` call whose list and stand-ins hold only seated models that may not repeat raises `ExclusionExhausted`, which `resolve` turns into that message; `tests/review/test_review_panel.py` lines 215-216 change with it (R2:M3).

In `src/superclaude/cli/review/data/review-tiers.default.json` give the `gateway` environment `stand_ins` for `tier3`: `gpt-6.1-sol`, `grok-4.7`, `muse-wonder-1.0`. Say in the environment's `note` that these are Tier 2 models without GLM, without Qwen 4 Max and without Muse Spark 1.3 (it has no Decide seat file). Set the file's `version` to `1.6.0`.

Update the tests that pin the old behaviour:

- `tests/review/test_review_panel.py` (lines 196-203), `tests/review/test_review_panel_live7.py` (lines 158-160) and `tests/review/decide/test_eval_templates.py` (lines 79-92) expect GLM seats and are changed to expect none (R2:M2).
- `tests/review/test_grader_evaluation.py`: `decide-eval-solo-t3` now seats Qwen 4 Max, so the test that compares with the closed study's `shipping.json` passes `shipping_figures` the packaged panels without `decide-eval-solo-t3`, and a separate assertion shows that the full set also counts `qwen4-max`.
- `tests/review/test_review_cross_caller.py`: first change the stand-in, panel and grader rules (a Muse Wonder stand-in seat has no packaged grader, so its grader is refused), then write `fixtures/consumer-resolutions.json` again with `record_saved_resolutions`.
- `tests/review/test_review_panel_exclusion.py`: a grader panel with two Tier 3 seats is now always refused because one is a stand-in; move that case to another tier. For the two gateway first-review keys of `fixtures/panel-golden-default-live7.json`, the test supplies the gateway stand-ins to the frozen tier file, which is not edited, and those two saved results are recorded again (R2:M2).
- `tests/review/test_decide_seat_files.py`: the saved Decide results name one model fewer, the Opus seat stays unshipped, and `decide-seat-glm-5-4.md` is allowed as a seat kept for calls by name.
- `tests/review/fixtures/panel-golden-packaged-tiers.json` and `src/superclaude/skills/sc-decide-protocol/panels/golden-resolution.json` (`uv run python -I tests/review/test_decide_panels.py --write`).

The tier file is in the frozen list of the closed grader study `grader-eval-1438-2`, so that study's full `verify` and `score` commands refuse to run afterwards; its CI check does not read the file.

Covers: REQ-1717002, REQ-1717003, REQ-1717004

Acceptance criteria:
- A test in `tests/review/test_review_panel.py` fails before the change and passes after it: over many run ids, no packaged panel resolves a GLM model as a seat or a backup, in either environment. The reflect panels are resolved in `gateway` with a copy of the tier file that has gateway launch values, and the test asserts that every packaged panel was resolved.
- A test shows that in `gateway` `@live7` and `@classic` seat `qwen4-max` at most once, that every other Tier 3 seat is a stand-in with `stand_in: true`, and that no seated model that may not repeat is on a second seat or in a backup list.
- A test shows that `@live7` in `anthropic-only` still resolves one Sonnet and six Haiku.
- A test shows that a tier file with no different model left makes `superclaude review panel resolve` exit non-zero with the message above, and that `--strict-distinct` still records `skipped_slots`.
- `uv run pytest tests/review/` passes, and nothing under `tests/review/grader_eval/` or the frozen tier fixture changed.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/panel_cmd.py:64

## Task 2: Leave GLM slots out of the worker pool

`superclaude reflect run` and the swarm review lenses seat their workers from the `T2Model0N` environment slots in order (`read_env_for_pool` in `src/superclaude/cli/swarm/transports/openai_compat.py`, used by `_resolve_run_transport_factory` and the reflect fallback ladder). Make `read_env_for_pool` skip every slot whose model id contains `glm`. When no slot is left it raises the existing `TransportEnvError`, and its message says that GLM slots are not used. A pool that is now smaller than the worker count keeps raising `ModelPoolTooSmallError`, whose message now says that GLM slots are not counted (R2:M6). Do not change `SwarmConfig.from_env`, which only reports the settings.

Update `tests/swarm/test_coder_tier_env_2026_10.py`: its transport pool no longer holds its `glm-5.3` slot.

Covers: REQ-1717002

Acceptance criteria:
- A test fails before the change and passes after it: a pool whose second slot is a GLM model yields the other models only, so a three-reviewer ensemble seats no GLM model.
- A test shows that a pool of GLM slots only raises `TransportEnvError`.
- `env -u T2ProxyKey uv run pytest tests/swarm/ tests/cli/reflect/` passes; the full suite before the commit also runs with `env -u T2ProxyKey`, so no live swarm call is made (R2:M5).
- Start state: none, launch path unchanged: src/superclaude/cli/swarm/transports/openai_compat.py:183

## Phase 2: Decide

## Task 3: Remove GLM from the Decide configurations and its evaluation

Depends on: Task 1

In `src/superclaude/skills/sc-decide-protocol/panels/`, reword the `description` of `decide-quick-t3.json`, `decide-quick-duo.json`, `decide-quick-trio.json` and `decide-standard.json` so none names GLM, then write `golden-resolution.json` again with `uv run python -I tests/review/test_decide_panels.py --write`.

In `src/superclaude/cli/review/decide/pipeline/resolve.py`, change the `direct-t3` entry of `DIRECT_SEATS` to `decide-seat-qwen4-max`. Update `tests/review/decide/test_preflight.py`, which builds that seat by name, and the `direct-seat` case of `test_an_arm_that_seats_glm_is_refused_before_any_call` in `tests/review/decide/eval/test_runner.py`, which puts a GLM seat into `DIRECT_SEATS` itself and still shows the refusal. `decide-seat-glm-5-4.md` stays.

In `src/superclaude/cli/review/decide/eval/decide_arm.py`, the evaluation's collector and reader agents are launched as `haiku`, which a tier workspace can answer with GLM: set `ANTHROPIC_DEFAULT_HAIKU_MODEL` to `case_audit.READER_MODEL` (`claude-haiku-5-5`, so no new model literal) in the session environment, as `tests/paid/harness.py` does. In `tests/review/decide/test_decide_arm.py` line 354, which asserts that no `ANTHROPIC_DEFAULT_` name is set, allow this one (R2:M4).

Covers: REQ-1717001, REQ-1717002

Acceptance criteria:
- The saved results show no GLM model for any of the seven Decide panels, each panel resolves as many reviewers as its slots ask for, and every saved model except Claude Opus has a `decide-seat-*.md` file.
- A test shows that the evaluation's session environment names `claude-haiku-5-5` for `haiku`.
- `NOT_READY` in `src/superclaude/cli/review/decide/contract.py` is unchanged.
- `uv run pytest tests/review/test_decide_panels.py tests/review/decide/` passes, and `make sync-dev` then `make verify-sync` passes.
- Start state: none, launch path unchanged: src/superclaude/cli/review/decide/pipeline/resolve.py:37

## Phase 3: Testing and documents

## Task 4: Take GLM out of the live test model lists and prove a call by name still works

In `tests/swarm/test_e2e_real_proxy.py` (opt-in real calls, not run here) remove `glm-5.3`: `MODEL_REASONER` becomes `gpt-6-luna` (it runs on several workers, so it must be a model that may repeat; whether that proxy serves it is not verified), `AIENV_POOL_4` takes `muse-wonder-1.0` as its fourth model, `RELIABLE_2` becomes `Qwen3.8-max` and `grok-4.7`, and the comments are brought up to date.

In `tests/unit/test_ccsession_tiers.py` add an offline fake-server test: a request for `claude-gw-glm-5.4` is answered by `glm-5.4`.

Eval runs can reach GLM through `haiku`. In `src/superclaude/cli/eval/claude_process.py`, set `ANTHROPIC_DEFAULT_HAIKU_MODEL` to `case_audit.READER_MODEL` (`claude-haiku-5-5`, so no new model literal; F1) in both `ClaudeProcessAdapter._build_process` and `ClaudeProcessAdapter.build_env`, over the value inherited from the workspace; a value passed in `extra_env` still wins. Import `case_audit` inside those two methods, not at the top of the file, because it loads `fcntl` (F5). The three suites that launch `haiku` are `adversarial_merge_consistency.yaml`, `model_capability_matrix.yaml` and `frontier_vs_cheap_combo.yaml` in `src/superclaude/cli/eval/suites/`. Today `superclaude eval run` starts no child process (`_resolve_executor_factory` in `src/superclaude/cli/eval/commands.py` returns `_NullLifecycleExecutor`), so the pin protects the launch path for when it is wired (C3).

Covers: REQ-1717001, REQ-1717004

Acceptance criteria:
- No model list or constant in `tests/swarm/test_e2e_real_proxy.py` holds a GLM model, and no list holds one model twice.
- The named-call test passes, and `uv run pytest tests/unit/test_ccsession_tiers.py tests/unit/test_ccsession_tag.py` passes.
- A test in `tests/cli/eval/test_claude_process_adapter.py` fails before the change and passes after it: with the parent environment naming another `haiku` model, both the built environment and the `env_vars` handed to `ClaudeProcess` name `claude-haiku-5-5`, and `uv run pytest tests/cli/eval/test_claude_process_adapter.py tests/evidence/test_capture.py` passes (C3, F5).
- Start state: none, reads no runtime id at start: src/superclaude/cli/eval/claude_process.py:284

## Task 5: Document the seat rules

Depends on: Task 1

Both documents say, word for word: "GLM is never chosen as a review seat; a seat launched as haiku can still be answered by GLM when every other Tier 2 model has failed." (C4)

Update `docs/reference/review-panel-live7.md`: the `tier3` stand-ins and the `stand_in: true` mark; a panel needing two Tier 3 seats fills the second from Tier 2; no large model is seated twice and which may repeat; the stop message, and that an older custom tier file needs `environments.gateway.stand_ins.tier3`; only seats are guaranteed distinct, and a seated Qwen 4 Max can have no backup; and the section on seating models in tests and evals, which today says the panel code does not refuse a doubled seat. Give the owner's rule as his rule "in tests and evals", and call the refusal in normal work an engineering choice.

Update `docs/reference/model-aliases.md`: naming GLM still works (C4).

Covers: REQ-1717003, REQ-1717005

Acceptance criteria:
- Both documents match the code after Task 1 and every model, tier and stand-in in them matches `review-tiers.default.json`.
- No sentence attributes the normal-work refusal to the owner.
- Both documents hold the sentence quoted above word for word, and no other sentence promises that no automatic seat or backup can ever be answered by GLM, or contradicts it (C4).
- `uv run pytest tests/review/ tests/skills/test_model_alias_policy.py` passes.

## Phase 4: Ordinary requests

## Task 6: Make GLM the last resort of ordinary tier requests

Depends on: Task 5

In `src/superclaude/skills/ccsession-tag/models.py`, `stand_in_tier` (the bare slot route) already moves every GLM-family model to the end. Turn that sort into one helper there.

In `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`:

- The `claude-gw-tier<N>` request of `_post` walks the tier with GLM moved last, so GLM is tried only after every other model failed or cannot be used.
- `named_fallback`, the backup list of a model requested by name, leaves GLM out unless the requested model is a GLM model. Review seats are called by name, so this is what keeps GLM from backing one up. That a model called by name never falls back to GLM is an engineering choice, not the owner's rule (C5).
- A request that names a GLM model or the GLM family is answered by GLM, as today. A reply that says the request is too large still goes straight back to the caller.
- The existing `TIER <name>: <slot> -> <model>; answered` audit line shows that GLM answered.

Update `tests/unit/test_ccsession_tiers.py`, the routing text in `docs/reference/model-aliases.md`, and add to `MODEL-TIERS.md` and `README.md` of the skill that GLM is tried last on tier and slot requests whatever its list position, and is no backup of another model called by name.

Covers: REQ-1717002

Acceptance criteria:
- Offline fake-server tests fail before the change and pass after it: a tier request reaches GLM only after every other model failed; the backups of a non-GLM model requested by name never include GLM; a request naming a GLM model is still answered by it. The existing bare-slot test still passes.
- A test shows that the audit log names the GLM model when it answers as the last resort.
- The window-size skip, cool-down and error handling of `_forward_tier` are unchanged.
- `uv run pytest tests/unit/test_ccsession_tiers.py tests/unit/test_ccsession_tag.py` passes, and `make sync-dev` then `make verify-sync` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:671
