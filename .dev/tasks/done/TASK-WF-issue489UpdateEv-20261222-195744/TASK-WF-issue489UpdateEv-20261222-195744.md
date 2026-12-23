---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue489UpdateEv-20261222-195744
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Move the eval-framework spec to the post-488 tier layout (panel t1b, t2, t2b, t3; t4 optional)

Source: ./source.md
Goal: The eval-framework spec (`.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md`) names the settled panel `t1b, t2, t2b, t3` with `t4` as an optional switch that is off by default, shows today's real model order for each tier, labels every older statement with a dated "before #488" note, holds a live-probe record for the five aliases, and is guarded by a test that compares its slot-map example and policy with the deployed tier data.

## Constraints

- The deleted ab5 harness, its `decision.json`, panel template, `tests/test_ab5.py` and the experiment notes are not restored. Commit e866961d8 (2026-12-17) removed them on purpose; they stay readable at `e866961d8^` under `.dev/research/346-review-loop-experiments/`. The dated notes that the issue wants on those records go into the spec, the only place that survives.
- No framework code is written. The `superclaude lab` package from issue 487 does not exist (no `src/superclaude/cli/lab/`), so the `t4` switch and the policy validator stay specified in the spec; this plan adds only a test that guards the spec examples.
- Old text is not rewritten. A statement that was true before issue 488 keeps its words and gets a dated label (date 2026-12-22); only examples that define today's layout (the arm and slot-map blocks) are edited in place.
- Model names come from `src/superclaude/cli/review/data/review-tiers.default.json` (version 1.4.0), never from the issue text: Tier 3 is `glm-5.4` and `qwen4-max`; Tier 2b is `gpt-6.1-terra, glm-5.4, qwen4-max, muse-wonder-1.0`; Tier 4 is `gpt-6-luna, muse-ember-1.1, claude-haiku-5-5, grok-4.7`.
- The implementing session makes no live model call. The probe rows stay `not run: pending coordinator` until the coordinator records real results. Because those results are not recorded by this plan, finishing it does not by itself satisfy every acceptance item of issue 489, so the pull request must refer to the issue and must not close it.
- Fable stays forbidden and Opus 5.5 stays the ceiling. No path under `.claude/` is staged, and nothing under `src/` gains the text `claude-gw-` (the test `tests/skills/test_model_alias_policy.py::test_tier_ids_appear_only_in_allowed_paths` forbids it outside allowed paths).
- Deferred to the issue 487 framework and not built here (R2:F3): the map-only change test (changing only the live map changes only resolved-model and lane labels), the historical-input usability check (old inputs stay usable) and the lane map (token lanes per slot). The spec keeps describing them; this plan adds no code for them.
- Every task edits the same spec file or adds one test file, so the tasks run in order.

## Phase 1: Settled panel in the spec examples

## Task 1: Update the arm example in section B3.2 to the settled panel

Edit the `ab5-full` arm block in section "B3.2 Arm" of `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md` (the YAML block that holds `slots:`, `steps:` and the `panel:` block with `tiers: [t1b, t2, t2b, t3]`). Add `t2b: tier2b` to `slots:`, add a review step `R1.t2b` (slot `t2b`, prompt `first-review@5`, after `lint1`) between `R1.t2` and `R1.t3`, and make the `R1.t4` step conditional with a `when:` expression that reads the panel switch (`panel.optional_tiers.t4`), using the same `when:` mechanism as the `V2` and `R3` steps in that block. Keep `t4: tier4` in `slots:` so the switch has a slot to use. Leave `M1`'s `after: [R1.*]` as it is.

Covers: REQ-489002

Acceptance criteria:
- The B3.2 block lists a `slots` entry and an `R1.<tier>` review step for each of `t1b`, `t2`, `t2b` and `t3`, and the `panel.tiers` list is exactly `[t1b, t2, t2b, t3]`.
- The `R1.t4` step carries a `when:` condition on the panel switch and the block still says `optional_tiers: {t4: false}`, so with the default panel no `t4` reviewer runs.
- The block still parses as YAML (checked by the test of Task 8, which reads this block).
- The experiment pre-registration example in "B3.4" that asks about "the 4-tier panel (ab5)" is left as written, because it describes the historical ab5 experiment.

## Task 2: Update the slot map in section B3.3 and the policy sentence in section B5

Depends on: Task 1

In section "B3.3 Slot map" of the same spec, edit the `env: mock` YAML block and the paragraph under it. In the block set `tier3` to `live_model: glm-5.4` (was `glm-5.3`) and `tier4` to `live_model: gpt-6-luna` with a comment that Tier 4 holds four models today and the answering model is recorded per run. Keep `tier1b`, `tier2` and `tier2b` and the `policy:` line (`forbidden: [fable, tier0], ceiling: opus-5.5, opus_roles_allowed: []`) as they are, since that policy line covers every alias in the map. In the paragraph below the block, keep the existing sentences, except that the parenthetical "Tier 3 leads with GLM 5.3" is edited in place to "Tier 3 leads with GLM 5.4" (R2:F2: it gets no before-#488 label, because that sentence says post-#488 layout), and append: `live_model` is the model the tier leads with in the deployed data file `src/superclaude/cli/review/data/review-tiers.default.json` (checked 2026-12-22), not proof of what answers; the answering model is recorded per run from the proxy log or transcript (the rule of the open question that quotes the issue 392 record). Also append a dated note to the sentence that begins "Until #488 is deployed the experiments use the earlier layout": issue 488 was deployed (pull request 493, merged 2026-11-11), and as of 2026-12-22 the layout `t1b, t2, t3, t4` is history. In section "B5. Models, slots and policy", add one sentence to R-POL-1: tier ids are data and may carry letters (`tier2b`, slot `t2b`, environment names `T2bModel01` to `T2bModel04` in `src/superclaude/skills/ccsession-tag/ccsession-models.json`), so no validator or parser may assume a tier id is only digits.

Covers: REQ-489002, REQ-489003, REQ-489005

Acceptance criteria:
- The B3.3 block names `glm-5.4` for `tier3`, no longer contains `glm-5.3`, and its `tier4` `live_model` is a name that appears in Tier 4's model list in `review-tiers.default.json`.
- The paragraph under the block says `live_model` is the expected lead model and that the answering model is recorded per run; the sentence about the earlier layout carries a dated note naming pull request 493 and 2026-12-22.
- The `policy:` line still forbids `fable` and `tier0` and keeps the `opus-5.5` ceiling with `opus_roles_allowed: []`, so the settled panel aliases `tier1b, tier2, tier2b, tier3` and the optional `tier4` all fall under the same rejection of Fable and of anything above the Opus ceiling.
- R-POL-1 in B5 states that tier ids may carry letters and must not be parsed as digits.
- The B3.3 closing paragraph reads "Tier 3 leads with GLM 5.4", carries no before-#488 label on that sentence, and no `GLM 5.3` is left in section B3.3 (R2:F2).

## Phase 2: Stale tier statements elsewhere in the spec

## Task 3: Label the old tier mapping in sections A4, A5, B1 and B17

Depends on: Task 2

Edit these four places in `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md`. In section A4 the bullet "Model tier table" ends with the gateway aliases `claude-gw-tier1a|1b|2|3|4[1m]`: add `2b` to that list. In section A5 the bullet "Panel mock vs live" says `tier3`=GPT-6.1 Terra (likely GLM-5.3) and `tier4`=GPT-6 Luna: keep that sentence but wrap it in an explicit label "before #488 (text of 2026-11-10)", and add after it the mapping as deployed (checked 2026-12-22): `tier1b`=Sonnet 5.5, `tier2`=GPT-6.1 Sol, `tier2b`=GPT-6.1 Terra, `tier3`=GLM 5.4 with Qwen 4 Max second, `tier4` off by default and leading with GPT-6 Luna; keep "Going live must be a one-map change." In section B1 the "Slot" definition lists `t1b`, `t2`, `t3`, `t4`: add `t2b` and say `t4` is optional. In the B17 phase table, the P5 exit criterion reads "a live panel with tier2/3/4 models completes a run": change it to name tier2, tier2b and tier3 models (tier4 when its switch is on).

Covers: REQ-489003

Acceptance criteria:
- A search of the spec for `Terra` finds no sentence that puts Terra at `tier3` without the label "before #488" and a date.
- The A5 bullet shows both the labelled 2026-11-10 mapping and the mapping as deployed, with `tier2b` leading with GPT-6.1 Terra.
- The A4 alias list, the B1 slot definition and the B17 P5 exit criterion each name the new tiers, and the B17 row still reads as one table row.

## Task 4: Update the open question about the claude-binary route (section B19, question 3)

Depends on: Task 3

In section "B19. Open questions", question 3 ("Which backend carries live non-Anthropic slots first") ends with "Not yet confirmed: tier3 (Terra or GLM-5.3), tier4 (Luna), tier1b." Keep the issue 392 evidence (run of 2026-11-09, shim line `TIER tier2: T2Model01 -> gpt-6.1-sol`, answering model `gpt-6.1-sol`) and the sentence that the alias mapping is environment configuration, as written. Replace only the stale "Not yet confirmed" clause by a dated note (2026-12-22) that says: after issue 488 Terra is at `tier2b` and `tier3` is GLM 5.4 and Qwen 4 Max; no probe of `tier1b`, `tier2b`, `tier3` or `tier4` after issue 488 is recorded yet; the five-alias probe record is in Appendix D. Do not state any of these as confirmed.

Covers: REQ-489003

Acceptance criteria:
- Question 3 still quotes the issue 392 shim line and the answering model `gpt-6.1-sol` unchanged.
- The old clause naming `tier3 (Terra or GLM-5.3)` is gone from question 3 and replaced by a note dated 2026-12-22 that points to the Appendix D probe record, and the note says no post-488 probe result exists yet.
- The sentence about the 404 in environments without the tier gateway is still present.

## Phase 3: History, the t4 decision and the probe record in Appendix D

## Task 5: Add the dated record-status note and the deployed model order to Appendix D

Depends on: Task 4

Append to "Appendix D. Tier layout changes tracked outside this spec" a dated block (heading text `Update of 2026-12-22`) after the existing bullets, leaving those bullets unchanged. The block holds three items. First, the status of the experiment records: `p18/ab5/harness.py`, `p18/ab5/decision.json`, `p18/ab5/frozen/review-panel.ab5.json`, `p18/ab5/READY.md`, `p18/ab5/tests/test_ab5.py`, `p17/LEDGER-RESULTS.md`, `p18/debate/BRIEF.md` and `p18/seams/DESIGN-AB6.md` (all under `.dev/research/346-review-loop-experiments/`) were deleted from the tree by commit e866961d8 on 2026-12-17, were added by commit ec259f1b7 (pull request 500), and are readable at `e866961d8^`; the results in them keep the labels of their time (panel `t1b, t2, t3, t4`, one reviewer each, where `tier3` meant the Tier 3 of before #488 with Terra first) and are not relabeled; the settled panel is the separately versioned definition in B3.2. Second, a table `| tier | models in order |` with one row for each of `tier1b`, `tier2`, `tier2b`, `tier3` and `tier4`, copied from `src/superclaude/cli/review/data/review-tiers.default.json` (version 1.4.0, checked 2026-12-22), with the sentence that the file is the authority and the table is a dated copy. Third, a note that the model names in the 2026-11-10 bullets (GLM 5.3, Qwen 3.8, Grok 4.7 in Tier 3) were changed by pull request 947 (2026-11-30); the note says in so many words that the four bullets dated 2026-11-10 above are text "before #488" (they name Terra as "today's Tier 3") and are history.

Covers: REQ-489003

Acceptance criteria:
- The block lists all eight old record paths and states that they are recoverable at `e866961d8^`, and says the old results are not relabeled.
- The table has exactly five rows and each row's model list matches the list in `review-tiers.default.json` for that tier, in the same order (the test of Task 8 compares them).
- The four existing Appendix D bullets dated 2026-11-10 are unchanged; the new block comes after them and labels them as text "before #488", so no sentence of the spec puts Terra at `tier3` without that dated label.

## Task 6: Record whether the t4 slot stays in the panel

Depends on: Task 5

In the same "Update of 2026-12-22" block of Appendix D, add a short note headed `t4 slot`. It records that `t4` stays out of the default panel and stays available as a switch (`panel.optional_tiers.t4` in the arm file, or `--with-t4`), as the owner decided in issue 489 on 2026-11-10, and that no new owner decision is claimed. It gives the facts the question asked about: Tier 4 now holds `gpt-6-luna`, `muse-ember-1.1`, `claude-haiku-5-5` and `grok-4.7`; Claude Haiku 5.5, the model that stands in for non-primary slots in mock runs, is now also a real Tier 4 model, so a mock `t4` answer and a live `t4` answer can come from the same model. It states the consequence already required by rule R-POL-3: every run keeps `stand_in` and the resolved model as separate fields, so a Haiku answer at `t4` is never counted as a Luna answer.

Covers: REQ-489004

Acceptance criteria:
- The note says in plain words that `t4` is not in the default panel and is an optional switch, and names both ways to turn it on.
- The note lists the four Tier 4 models and says Haiku 5.5 is both the mock stand-in and a live Tier 4 model.
- The note cites rule R-POL-3 for the separate `stand_in` and resolved-model fields and does not describe a new owner decision.

## Task 7: Add the five-alias live probe record to Appendix D

Depends on: Task 6

In the "Update of 2026-12-22" block of Appendix D, add a subsection `Live probe record (after #488)`. It holds a table with the columns `requested alias | return code | shim log line | answering model | date | status` and one row for each of `claude-gw-tier1b`, `claude-gw-tier2`, `claude-gw-tier2b`, `claude-gw-tier3` and `claude-gw-tier4`. Every row has status `not run: pending coordinator` unless a real result exists; the implementing session runs no model call and invents no result. The `claude-gw-tier2` row quotes the earlier record as history, labelled "before #488": run of 2026-11-09 for issue 392, return code 0, shim line `TIER tier2: T2Model01 -> gpt-6.1-sol`, answering model `gpt-6.1-sol`, with the evidence files `.dev/issues/392/e2e/live-final-tier-summary.json` and `.dev/issues/392/e2e/live-final-proxy.log`. Under the table describe how the coordinator fills the rows, in the style of the issue 392 record: ask the model for a one-word answer through `claude --bare -p ... --model <alias>`, record the process return code, and copy the answering model from the proxy log line `TIER <tier>: <slot> -> <model>`, never from the alias; a failure or a mismatch is recorded as seen. Add two open lines: whether Tier 2b works through the `claude` binary, and whether the swarm `openai_compat` transport is needed for it.

Covers: REQ-489001

Acceptance criteria:
- The table has exactly five rows for the five aliases named in the issue, each with a status, and none claims a result that was not observed. The rows are delivered as not-run records, so the live probe requirement stays open for the coordinator (R2:F5).
- The `claude-gw-tier2` row keeps the issue 392 result labelled as before #488 and cites the two evidence files, and the post-488 status of that row is still `not run: pending coordinator`.
- The subsection says which log line to copy the answering model from and that the alias is never trusted, and it lists the Tier 2b binary-route and swarm-transport questions as open.
- No live model call is made by this task, and the final report of the implementing session says that the probe results are still to be recorded by the coordinator.

## Phase 4: Test that guards the layout

## Task 8: Add a test that compares the spec examples and policy with the deployed tier data

Depends on: Task 2, Task 5, Task 7

Create `tests/cli/eval/test_panel_slots.py`. It reads `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md`, extracts the YAML blocks of sections "B3.2" and "B3.3" and the Appendix D tier-order table, and reads `src/superclaude/cli/review/data/review-tiers.default.json` and `src/superclaude/skills/ccsession-tag/ccsession-models.json`; use `yaml.safe_load` and plain `json`, and locate paths from `Path(__file__)` like `tests/skills/test_model_alias_policy.py` does. Tests, written with model names read from the data and not hard-coded in the logic: (a) the arm panel is exactly `t1b, t2, t2b, t3` with `optional_tiers` `{t4: false}`, each panel tier has a slot and an `R1.<tier>` step, and the `R1.t4` step has a `when` key; (b) every slot-map tier id exists in the `tiers` block of `ccsession-models.json` (so `tier2b` is accepted) and its alias equals the alias in `review-tiers.default.json`; (c) every name in a slot's `live_model` is in that tier's model list and the first name is the tier's first model; (d) the Appendix D table has the five tiers and each row equals the data file's list in the same order; (e) a policy check, defined inside the test file with a comment that the issue 487 validator replaces it, returns no violation for the real map and returns a violation for each of `tier1b, tier2, tier2b, tier3, tier4` when that slot's `model` is replaced by `claude-fable-5-1` and when it is replaced by `claude-opus-5-5` while `opus_roles_allowed` is empty, and when it is replaced by a model above the ceiling while `opus_roles_allowed` is empty (F1: the data file has no such model, so the test adds the synthetic id `claude-opus-9-9` with class `opus-above-ceiling` to its in-memory copy of `classes` and never writes it to a file), and, with `opus_roles_allowed` set to a non-empty list, returns no violation for `claude-opus-5-5` and still returns a violation for `claude-opus-9-9` (R1:N1: only this case tells a real ceiling comparison from a blanket no-Opus rule, so the empty-roles cases alone do not test the ceiling), and returns a violation when `tier0` appears as a slot, and returns a violation for a model id with no entry in `classes` (F1). The check maps the policy ceiling `opus-5.5` to the model id `claude-opus-5-5` by one rule (F1): prefix `claude-` and replace the dot with a hyphen; a model is above the ceiling when its class is `opus-above-ceiling`, or its class is `opus` and its id is not that ceiling id. The check calls the existing code in `src/superclaude/cli/review/panel.py` (`_is_fable` for Fable; `validate_reflect_profile` for `tier0` and a missing `classes` entry, where its inputs fit) and does not copy it (F1), so the new logic in the test is the ceiling comparison, plus a small adapter from the slot-map dict to the slot list that `validate_reflect_profile` takes and a local check that a slot's model is in `classes` (R1:N2); (f) no model listed under `tier1b, tier2, tier2b, tier3, tier4` in the data file has class `fable`. Keep the file compatible with Python 3.10 (the CI selection job in `scripts/ci_selection.py` runs on 3.10), and do not put the text `claude-gw-` into any file under `src/`.

Covers: REQ-489002, REQ-489005, REQ-489006

Acceptance criteria:
- `uv run pytest tests/cli/eval/test_panel_slots.py -v` passes, and each policy case fails if its replacement is removed from the check (the test shows that a Fable model or an Opus model in any of the five aliases is rejected).
- `uv run pytest tests/skills/test_model_alias_policy.py` and `make lint` still pass, which shows that no `claude-gw-` text was added under `src/` and that the new file is clean.
- The test fails when `glm-5.4` in the B3.3 block is changed back to `glm-5.3` and when a row of the Appendix D table is reordered, so the two YAML blocks and the Appendix D table cannot drift from the data silently. The label and name repairs in spec prose (Tasks 2 to 5) are checked only by the search criteria of those tasks (R2:F4).
- `git status --short` at the end of the task lists no path under `.claude/`; the changed product files are the spec file and the new test file.
