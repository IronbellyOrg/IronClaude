---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-issue1438HashFre-20261222-200539
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Grader and judge multi-model evaluation, then shared review engine capability

Source: ./source.md
Goal: A hash-frozen evaluation of grader setups (five Opus runs as the gold standard, then single larger models, then panels of one to three smaller models) is run and reported in the owner's order, and the shared review engine gains the evaluated multi-model grading with a rule that a grader and its judge never share a model family, covered for the reflect default Tier 2, workflow plan review and Decide.

## Constraints

- Allowed files are `src/superclaude/cli/review/` and `tests/review/`; evaluation assets live under `tests/review/grader_eval/`. Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed. Work that needs other folders (the skill text of reflect, workflow or the stop-rule skill, `pyproject.toml`) or a GitHub write is listed as a follow-up in the comparison report and is not done in this plan.
- Issue 917's frozen Decide studies refuse to run when a frozen scorer module differs from the installed one (`frozen_differs` in `src/superclaude/cli/review/decide/eval/runner.py`). No file under `src/superclaude/cli/review/decide/` is edited by this plan; new code only imports from it.
- `src/superclaude/cli/review/data/review-tiers.default.json` is not edited, and `superclaude review panel resolve` output stays byte-identical (the golden tests pin it). New panel behaviour is added as new subcommands, not as changes to `resolve`.
- Owner rule for evaluations: scorers, arms and cases are hash-frozen before any scored call, and a change after the first scored call means a rerun, never a rescore. Live model runs named in this plan need no separate cost go. Cost alone never removes an option.
- A named model request is not a pin: every live call records the requested and the served model, and a call whose served model differs or is unknown is INVALID and is reported, never counted as valid.
- Between Task 9 and Task 13 no integration branch is merged into this branch and no hashed file is edited. A commit that changes no hashed file is allowed and never stops a stage.
- No full Claude model id string (for example claude-opus-5-5) appears in any Python file under `src/`; model ids live in `tests/review/grader_eval/arms.json` and in packaged data files, and launch ids come from the gateway alias helper or the arms file. The existing alias-policy test (`tests/skills/test_model_alias_policy.py`) enforces this and is not edited.
- The study's one grading task is the stop-rule claim grader (blind blocking-or-minor grading of review claims under the frozen rubric `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`). The family rule is written for any grader and judge pair.

## Phase 1: Study design

## Task 1: Record the scope decisions and the reuse map

Write `./artifacts/design-decisions.md`. It states what "grader" and "judge" mean in this work. The grader is a blind classifier of review claims under a frozen rubric, as `src/superclaude/agents/finding-grader.md` (`model: sonnet`) is used by `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` (`render_batch` line 721, `parse_grader_reply` line 789). The judge is the model that adjudicates between reviewers' outputs: the Decide pair judge in `src/superclaude/cli/review/decide/eval/judge.py` and the merge judge named in `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (lines 33 and 666). The family of a model is its entry in the `classes` map of `src/superclaude/cli/review/data/review-tiers.default.json`. Search `src/superclaude/skills/sc-decide-protocol/`, `src/superclaude/commands/decide.md` and `src/superclaude/cli/review/decide/` for the issue's premise that Decide's deep judge and a constant grader both run on Sonnet 5.5, and record what the search finds (the accuracy check of the issue found no such setup).

Acceptance criteria:
- `./artifacts/design-decisions.md` has five headed sections: Meaning of grader and judge, Reuse map, Files that must not change, Allowed files and stop triggers, Unverified premise.
- Files that must not change lists every module path returned by `scorer_closure` in `src/superclaude/cli/review/decide/eval/freeze.py` (the command that produced the list is pasted) plus the six `LAUNCHERS` entries of that file, each as a repo-relative path.
- Reuse map names each symbol imported unchanged, at least `wilson` and `bootstrap` from `src/superclaude/cli/review/decide/eval/stats.py`, `read_calls` from `calls.py`, `Supervisor` and `Unit` from `runner_supervisor.py`, `Deps` from `runner_env.py`, and the served-model capture of `evidence.py`, each with the file and line read.
- Unverified premise records the searched paths and the result of each search, and says the study targets the stop-rule grader and the family rule for any pair.

## Task 2: Write the analysis plan with the measures, bounds, threshold and frozen choices

Depends on: Task 1

Create `tests/review/grader_eval/analysis-plan.md`, the document the scorers, arms and cases are judged against and that is frozen with them. Defaults to write (the owner confirms them in Task 8). Unit and counts: the grading unit is one rendered stop-rule batch (rubric, up to 6 claims, one blocking canary and one minor canary); each model is called 5 times per batch (the gold standard is 5 Opus runs); each smaller model is called 10 times per batch so that a same-model two-seat panel has two separate calls per seat and repeat. Primary measure: the consistency rate, the share of real (non-canary) claim items whose blocking verdict is identical in every one of the 5 repeats; a repeat that is INVALID, fails the reply check, or (for a panel) has an undecided aggregate counts against consistency, so an undecided verdict is never consistent for the pass test. Reported beside it: agreement with the Opus majority verdict per item, canary accuracy and valid-reply rate, the tie share per arm, median wall seconds per batch (the slowest seat) and median tokens per batch (all seats, in plus out), each rate with its Wilson interval, and a seeded bootstrap difference to Opus. Quality means agreement with the Opus majority plus canary accuracy; the authored labels of Task 4 are used only to balance and validate the cases.

Usable gold reference: an Opus repeat set is usable for an item when at least 3 of its 5 Opus repeats are valid; the reference verdict is the majority of the valid Opus repeats and an item with no majority gets no reference verdict. When fewer than 80 percent of the real items have a usable reference, the study result is "reference unavailable", the study stops and no arm is classified as passing.

Pass rule in integers: with n real items, k_arm consistent items for the arm, k_opus for Opus and a margin of N over D (proposed 5 over 100), an arm passes when k_arm times D is at least k_opus times D minus N times n. The comparison never uses floating point. Only the majority aggregation mode can make an arm pass; the unanimous and average modes are reported and never trigger a branch. A panel repeat with any INVALID or reply-rejected seat is itself INVALID and is never aggregated from the remaining seats.

Arms: one Opus arm; the larger single models claude-sonnet-5-5, gpt-6.1-sol and muse-wonder-full-1.0 (tiers 1a and 1b); and, from the smaller models of tiers 2, 2b, 3, 4 and 5 (glm-5.4, grok-4.7, qwen4-max, muse-wonder-1.0, muse-spark-1.3, gpt-6.1-terra, gpt-6-luna, muse-ember-1.1, claude-haiku-5-5) every solo arm, every same-model two-seat arm, every two-seat arm of two different families, and every three-seat arm of three different families built from the first model of each family in tier order (glm, grok, qwen, muse, gpt, haiku). Each arm carries one accepted effort per model, frozen with the arms; GLM models have recorded refusals for some effort values, so the effort is verified in Task 9 before the freeze. Removing a model removes every arm that seats it and never re-derives the first-model arms.

Panel arms are composed offline from the per-model run pools (seats are independent calls). Seat-to-pool map: distinct-model seats use call r of each model for repeat r; a same-model pair uses calls 2r minus 1 and 2r for repeat r (calls 1 and 2, 3 and 4, 5 and 6, 7 and 8, 9 and 10); solo arms use calls 1 to 5. Aggregation modes are majority (primary), unanimous and average, with a tie recorded as an undecided verdict. Each arm is marked shippable only when a packaged panel template can express its models, seat count and aggregation mode.

Hypotheses and order: the two hypotheses are answered in the owner's order, first whether any single larger model passes, then whether any one-to-three seat panel of smaller models passes and at what time and token cost against Opus; both are always answered. Best passing setup, a total order: highest consistency, then fewest seats, then lower median tokens, then lower median seconds, then arm id; a missing cost value sorts last. Fallback rule: a passing smaller-model setup (GLM and Qwen included) takes the pass branch; the fallback branch applies only when no shippable smaller-model setup passes, and then ships 2 to 3 templates on different families among Sonnet, Sol and Wonder, each equal to a larger-model arm that passed the first hypothesis. Family coverage: for each judge model in the family map the shipped set gives an evaluated passing grader of a different family or a named family-collision refusal; when fewer than two allowed larger families have passing shippable arms the count is recorded, shipping is blocked and the owner is asked; a model is never duplicated and a failed arm is never shipped to make the count.

Numbers the owner may change at Task 8: the margin, the repeat counts, the minimum case count, the 80 percent reference share, the model list and the frozen choices above. State the bootstrap seed value, the study id rule (each study has an id, rows and the freeze carry it, a rerun starts a new study and keeps the old files), and that a change after the first scored call means a rerun. Many arms are compared, so results are reported with intervals and not cherry-picked.

Acceptance criteria:
- `tests/review/grader_eval/analysis-plan.md` defines every measure above with its formula, the repeat counts, the INVALID rule, the usable-reference rule, the integer pass rule, the seat-to-pool map, the aggregation modes, the arm rules, the best-passing order, the hypothesis order, the fallback and family-coverage rules, the effort rule, the study id rule and the bootstrap seed value.
- The threshold line reads `threshold margin: 0.05 (proposed, awaiting owner confirmation)` so Task 8 can replace the marker with the confirmation.
- The file lists the numbers the owner may change and the files the freeze will hash.

## Phase 2: Aggregation core

## Task 3: Add the consensus and average aggregation module

Depends on: Task 2

Create `src/superclaude/cli/review/grader.py` with pure functions and no model call: `aggregate(seat_verdicts, mode)` takes a mapping of seat id to a mapping of claim id to a blocking boolean and returns, per claim id, the verdict (True, False or None for a tie), the score (the share of seats saying blocking) and the votes; modes are `majority`, `unanimous` and `average` as the analysis plan defines them; `GraderError` is raised for an unknown mode, no seats, or seats that do not grade the same claim ids. The module imports nothing from `src/superclaude/cli/review/decide/`. It is part of the frozen scorer set, so it must be final and formatter-stable (`scripts/ruff.sh format --check` clean) before Task 9. Create `tests/review/test_review_grader.py`.

Covers: REQ-1438002

Acceptance criteria:
- `aggregate` returns the consensus or average verdict for one, two and three seats in each of the three modes, with a tie giving None, and the result does not depend on seat order.
- `tests/review/test_review_grader.py` tests every mode, the tie cases, the three refusals of `GraderError`, and determinism; the file fails with an import error before `src/superclaude/cli/review/grader.py` exists and passes after.
- `uv run pytest tests/review/test_review_grader.py -v` passes and the module has no import from `superclaude.cli.review.decide`.

## Phase 3: Study assets and harness

## Task 4: Author the case set

Depends on: Task 2

Create `tests/review/grader_eval/cases.json` (schema `grader-eval-cases/1`) and the first version of `tests/review/test_grader_evaluation.py`. Items: the 8 real claims of `tests/skills/fixtures/stoprule/ctl-r1/review3-claims.jsonl` (kept with their ids R3-1 to R3-8 and no expected label, because that fixture holds no blocking truth) and at least 28 authored claims, each with `quote`, `span`, `outcome`, `evidence`, an `expected` label (`blocking` or `minor`) and a `why` field naming the rubric clause (B1, B2, B3 or the MINOR list in `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`). Read that rubric and `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json` (8 canaries, 4 blocking and 4 minor) before authoring. The file also holds the batch list: at least 6 batches of at most 6 claims, each with one blocking and one minor canary chosen by a fixed rule that is written in the file. The real-claim ids of the batches partition the case items: every item is in exactly one batch, and the canaries are outside the item denominator. No claim text is copied from the issue text.

Acceptance criteria:
- `tests/review/grader_eval/cases.json` holds at least 36 distinct claim items, at least 14 authored `blocking` and 14 authored `minor`, and at least 6 batches that each hold at most 6 claims and the canary pair.
- `tests/review/test_grader_evaluation.py` loads the file and checks the counts, id uniqueness, label values, batch shape, that every authored item names a rubric clause, and that the batches cover every item exactly once; a test with an item left out and one with an item repeated each fails the check.

## Task 5: Build the batch, arm and scoring modules

Depends on: Task 3, Task 4

Create the package `src/superclaude/cli/review/grader_eval/` with `__init__.py`, `batches.py`, `arms.py` and `scoring.py`. `batches.py` loads `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` by path (as `tests/review/test_review_stoprule_roundtrip.py` does), builds the synthetic ledger records for a batch from `cases.json` and renders the prompt with `render_batch`, checks a reply with `evaluate_reply`, and rejects a batch list that omits or repeats an item. `arms.py` reads `tests/review/grader_eval/arms.json` (created here from the arm rules of the analysis plan, with the accepted effort per model and the shippable mark per arm), validates every model against the `aliases` and `classes` of `src/superclaude/cli/review/data/review-tiers.default.json`, and composes panel repeats offline from per-model run pools with the seat-to-pool map of the analysis plan and `aggregate`. `scoring.py` computes the consistency rate, Opus-majority agreement, canary accuracy, valid-reply rate, tie share, median seconds and tokens per batch (from the `seconds`, `tokens_in` and `tokens_out` fields of `read_calls` rows in `src/superclaude/cli/review/decide/eval/calls.py`), Wilson intervals (`wilson`) and a seeded bootstrap difference to Opus (`bootstrap`) from `src/superclaude/cli/review/decide/eval/stats.py`, the usable-reference rule and the integer pass rule. A panel repeat with an INVALID seat is INVALID and is never passed to `aggregate`. The new files only import from the decide package and never edit it, and contain no full Claude model id string. Run `scripts/ruff.sh format` on them before Task 9 so a later format pass changes nothing.

Covers: REQ-1438002

Acceptance criteria:
- `tests/review/grader_eval/arms.json` lists the Opus arm, three larger single-model arms and every smaller-model arm of the analysis plan, each with its seats, models, tier, effort, aggregation mode and shippable mark; `arms.py` rejects a model that is missing from the tier file.
- For one batch, the prompt built by `batches.py` equals what `render_batch` in `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` produces for the same records, and a reply with a wrong canary answer is rejected by the same check; tests for both are in `tests/review/test_grader_evaluation.py`.
- Tests in `tests/review/test_grader_evaluation.py` check the consistency, agreement, interval and threshold calculations on small invented result sets, including a repeat that is INVALID counting against consistency, a tie counting as inconsistent for the pass test, an exact tie of the pass rule at 40 items with margin 5 over 100 (and one with a changed margin) passing in integer arithmetic, and the all-INVALID gold case giving "reference unavailable" with no arm passing.
- Composition tests show that same-model seats use two distinct call ids per repeat, that a same-model pair yields exactly five composed repeats from ten calls, and that one INVALID seat in a two-seat and in a three-seat panel makes the repeat INVALID with no exception and the arm still listed.
- `git status` shows no change under `src/superclaude/cli/review/decide/`, and `uv run pytest tests/review/decide -q` still passes.

## Task 6: Build the freeze and verify module

Depends on: Task 5

Create `src/superclaude/cli/review/grader_eval/freeze.py`. `freeze` writes `tests/review/grader_eval/freeze.json` with a study id and these groups: cases (the sha256 of `cases.json` and of each rendered batch prompt); scorers (the sha256 of every `grader_eval/*.py` file, `src/superclaude/cli/review/grader.py`, `stoprule.py`, `refs/rubric.md`, `refs/canaries.json`, `analysis-plan.md`, the decide modules `stats.py`, `calls.py`, `evidence.py` and `runner_supervisor.py`); arms (the sha256 of `arms.json` and of the tier file); and an environment group (the git head, the Python version, the `uv.lock` digest and the digests of `process.py`, `runner_env.py` and `runner_judge.py`) that is recorded and reported and never gates. The root hash is built with `sha256_json` from `src/superclaude/cli/review/panel.py` over the three gated groups only, and is stored in `freeze.json`. The full `verify` recomputes the cases, scorers and arms groups and names the first group and item that differs; it prints an environment difference as a report line and never fails on it. `run` reads its freeze root from the stored `freeze.json` and never recomputes it. A CI variant checks only the stored hashes of `cases.json`, `arms.json` and `analysis-plan.md` and that every result row's freeze root equals the stored root; it regenerates no prompt and hashes no scorer source, so later edits to `stoprule.py` by others do not break unrelated builds. `freeze` refuses when `results.jsonl` already holds a scored row of the same study id; a new study id starts new storage and keeps the old files.

Covers: REQ-1438001

Acceptance criteria:
- Tests in `tests/review/test_grader_evaluation.py` tamper with each gated group in turn (a case, an arm, a scorer file including `evidence.py`, the analysis plan, the tier file) and show that the full `verify` fails naming that group, that the CI variant fails only for the cases file, the arms file, the analysis plan or a row's freeze root, and that `freeze` is refused when a scored row of the same study exists.
- A test changes the git head (a commit that changes no gated input) and shows that `verify` reports the new head without failing and that a resumed stage raises no freeze-root error; a second study id starts new storage and leaves the first study's files unchanged.
- The root hash is the same for two runs over the same inputs and changes when any gated item changes.
- The committed `freeze.json` is not written yet (Task 9 writes it); the module and its tests pass with `uv run pytest tests/review/test_grader_evaluation.py -v`.

## Task 7: Build the live runner and the grader-eval command

Depends on: Task 5, Task 6

Create `src/superclaude/cli/review/grader_eval/runner.py` and `src/superclaude/cli/review/grader_eval_cmd.py`, and add `grader_eval_cmd` to the module list in `src/superclaude/cli/review/__init__.py` (line 19). The runner builds one `Unit` per model, batch and repeat in the judge layout (`role="judge"`, `arm_kind="judge"`, both values already allowed by `ROLES` in `src/superclaude/cli/review/decide/eval/calls.py`, modelled on `_judge_unit` in `src/superclaude/cli/review/decide/eval/runner_judge.py` line 143), taking the launch id from the gateway alias helper of `src/superclaude/cli/review/decide/eval/evidence.py` or from `arms.json` and the effort from `arms.json`. It runs them with `Supervisor` from `runner_supervisor.py`, parses each reply with `batches.py`, and appends to `tests/review/grader_eval/results.jsonl` exactly one terminal row per model, batch and repeat (study id, stage, scored flag, start time, freeze root, case, model, repeat, call id, requested and served model, status, seconds, tokens in and out, per-claim verdicts, reply validity; a valid row carries all of them, an invalid row carries the requested model, the status and the failed rule); every attempt goes to a separate attempt log under `.dev/evals/grader-eval-1438/`. The command group `superclaude review grader-eval` has `preflight`, `freeze`, `verify`, `run --stage gold|h1|h2` and `score`. `run` refuses unless the full `verify` passes, refuses a model that is not in `arms.json`, and refuses stage h1 before the gold stage is complete and stage h2 before h1 is complete. The call counts of every stage are derived from the confirmed frozen configuration of `analysis-plan.md` and `arms.json` (the five gold runs stay explicit); stage h2 therefore runs every smaller model the confirmed number of times per batch (10 by default). `preflight` uses its own private folder with a placeholder freeze root, writes to its own unscored file and deletes nothing, so the first frozen run succeeds after it.

Covers: REQ-1438001, REQ-1438002

Acceptance criteria:
- Tests in `tests/review/test_grader_evaluation.py` use the fakes in `tests/review/decide/eval/fixtures/runner_fakes.py` (no live call) to show: a run refused before `freeze.json` verifies, a stage refused out of order, a terminal row count equal to batches times repeats times models, a served-model mismatch written as an INVALID row, a retry plus a resume adding no duplicate terminal row, preflight followed by the first frozen run succeeding, and a non-default smaller-model repeat count giving the matching call count.
- `uv run superclaude review grader-eval --help` lists the five subcommands, and `uv run pytest tests/review tests/skills/test_model_alias_policy.py -q` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/__init__.py:19

## Phase 4: Gate and freeze

## Task 8: Record the owner's confirmation of the threshold, the matrix and the frozen choices

Depends on: Task 7

Show the owner the built study (case count, arm count, call count per stage, the proposed threshold margin, the repeat counts, the offline panel composition with its seat-to-pool map, the primary aggregation mode, the usable-reference rule, the undecided-verdict rule, the best-passing order and the fallback and family-coverage rules, all from `tests/review/grader_eval/analysis-plan.md` and `arms.json`) and ask for confirmation or changes. Record the answer in `./artifacts/threshold-confirmation.md` with the owner's own words quoted, the date and the channel (chat, dashboard answer or a coordinator relay that quotes the owner). The file names which numbers the owner changed. If the owner changes a number, edit `analysis-plan.md` and `arms.json` and every task count and check that derives from it (the runner and run tasks read the confirmed configuration), and rebuild the tests before the freeze. This task is complete only with that record; without it the run stops and ends its message with a `DECISION NEEDED:` ask, infers no approval, and nothing downstream runs.

Covers: REQ-1438001

Acceptance criteria:
- `./artifacts/threshold-confirmation.md` quotes the owner's words, names the threshold margin, the repeat counts and the arm and frozen-choice rules they cover, and gives the date and channel.
- The threshold line of `tests/review/grader_eval/analysis-plan.md` no longer says `awaiting owner confirmation` and its number equals the confirmed one; the tests pass with the confirmed counts.

## Task 9: Run the preflight and freeze scorers, arms and cases

Depends on: Task 8

Run `uv run superclaude review grader-eval preflight`: one tiny unscored call per model in `arms.json` with its frozen accepted effort, recording the requested and the served model in `./artifacts/preflight.md`. Stop before the freeze, record the reason in `./artifacts/preflight.md` and ask the coordinator, when claude-opus-5-5 cannot be served, when no larger model can be served, when no smaller model can be served, or when no live call can be made at all (gateway or `claude` command unavailable). An effort refusal is reported separately from an unservable model; a retry at another effort is allowed before the freeze only with a verified value. Any other model that cannot be served is removed from `arms.json` together with every arm that seats it; the pruned list, the reason and the new call counts go to `./artifacts/preflight.md`, and the run stops for the owner's confirmation of the pruned matrix before the freeze. Then run the format check `scripts/ruff.sh format --check` on the new mutable Python files only (the frozen decide modules are excluded by the existing project configuration and are checked by hash and an empty diff instead; the formatter configuration is not changed), run `uv run superclaude review grader-eval freeze`, and `uv run superclaude review grader-eval verify`.

Covers: REQ-1438001

Acceptance criteria:
- `./artifacts/preflight.md` lists every model with requested and served identity and effort, every excluded model with its reason, and any pruned arms with the new counts; `tests/review/grader_eval/arms.json` holds only served models, still holds the Opus arm, and still holds at least one larger and one smaller model.
- Tests with the fakes cover the three stop cases (no Opus, no larger model, no smaller model) while other models stay available.
- `tests/review/grader_eval/freeze.json` exists with the cases, scorers and arms groups, the environment group, the study id, `frozen_at` and the root hash, and `uv run superclaude review grader-eval verify` exits 0; the format check passes on the new mutable files and `git status` shows no change to a frozen decide module.
- `tests/review/grader_eval/results.jsonl` holds no scored row at this point.

## Phase 5: Scored runs

## Task 10: Run the five Opus gold-standard repetitions

Depends on: Task 9

Run `uv run superclaude review grader-eval run --stage gold`: claude-opus-5-5 on every batch, 5 repeats. Calls that end INVALID after the supervisor's retries stay in the results as INVALID rows; they are reported, and the stage is rerun only for infrastructure faults, never to change a scorer. Write `./artifacts/gold-summary.md` with the terminal row counts, the INVALID count, Opus canary accuracy and valid-reply rate, the share of items with a usable reference, and the Opus consistency rate with its Wilson interval; when the usable-reference rule gives "reference unavailable" the run stops and the coordinator is asked.

Covers: REQ-1438002

Acceptance criteria:
- `tests/review/grader_eval/results.jsonl` holds one terminal Opus row per batch and repeat (batches times 5); every valid row carries requested and served model, seconds and tokens, every invalid row carries the requested model, status and the failed rule, and every call started after `frozen_at` of `freeze.json`.
- `uv run superclaude review grader-eval verify` still exits 0 after the stage.
- `./artifacts/gold-summary.md` reports the Opus consistency rate, its interval, the usable-reference share and the INVALID count.

## Task 11: Run the single larger models (first hypothesis)

Depends on: Task 10

Run `uv run superclaude review grader-eval run --stage h1`: claude-sonnet-5-5, gpt-6.1-sol and muse-wonder-full-1.0 on every batch, 5 repeats each, as `arms.json` lists them. Write `./artifacts/h1-summary.md` with the terminal row counts, INVALID counts and, per model, consistency, agreement with the Opus majority, median seconds and tokens against the threshold; it states the first-hypothesis answer from the frozen rule without changing any scorer.

Covers: REQ-1438002

Acceptance criteria:
- `tests/review/grader_eval/results.jsonl` holds batches times 5 terminal rows for each served larger model, and `uv run superclaude review grader-eval verify` exits 0.
- `./artifacts/h1-summary.md` gives each larger model's consistency against the integer pass rule and a yes or no answer to whether a larger model reaches Opus consistency.

## Task 12: Run the smaller-model pools (second hypothesis)

Depends on: Task 11

Run `uv run superclaude review grader-eval run --stage h2`: every served smaller model from `arms.json`, the confirmed number of repeats per batch (10 by default: 5 for its solo arm and 10 for the same-model two-seat arm). Then compose every panel arm of `arms.json` offline with the three aggregation modes and the seat-to-pool map. Write `./artifacts/h2-summary.md` with the terminal row counts, INVALID counts and, per arm, consistency, Opus-majority agreement, tie share, median seconds and tokens against the threshold.

Covers: REQ-1438002

Acceptance criteria:
- `tests/review/grader_eval/results.jsonl` holds batches times the confirmed repeat count of terminal rows for each served smaller model, and `uv run superclaude review grader-eval verify` exits 0.
- `./artifacts/h2-summary.md` lists every composed arm with its three-mode result and says which arms pass in the majority mode and which do not.

## Phase 6: Results and report

## Task 13: Score the study and write the comparison report

Depends on: Task 12

Run `uv run superclaude review grader-eval score`, which writes `tests/review/grader_eval/scores.json`. Write `tests/review/grader_eval/comparison.md` with sections: Method as run, Gold standard, First hypothesis (larger models), Second hypothesis (smaller-model panels with time and token cost against Opus), Feasibility, Quality, Reliability, Advantages, Limits (authored claims, offline panel composition, many arms compared, INVALID counts, the tie share), Fallback decision (which branch of the rule in the analysis plan applies, using the frozen best-passing order, with the numbers and the list of judge families without an evaluated passing grader), and Follow-ups outside the allowed files (the reflect, workflow, stop-rule and Decide skill text that would adopt the new command, and the grader model default of `finding-grader.md`). It quotes the freeze root hash and the committed results file.

Covers: REQ-1438001, REQ-1438003

Acceptance criteria:
- `tests/review/grader_eval/scores.json` exists and its numbers equal what the scorers compute from `results.jsonl` when run again.
- `tests/review/grader_eval/comparison.md` has every section above, answers the first hypothesis before the second, reports feasibility, quality, reliability, advantages, elapsed time and token cost, and names the fallback branch with the family-coverage list.

## Phase 7: Engine capability

## Task 14: Add the family-separation and grader selection module

Depends on: Task 3

Create `src/superclaude/cli/review/grader_select.py`: `model_family(model, tiers)` reads the `classes` map of the tier file and raises `UnknownFamily` for a model that has no entry (fail closed); `check_family_separation(grader_models, judge_models, tiers)` returns the list of collisions; `select_grader(candidates, judge_models, tiers, env, run_id, evaluated)` takes an explicit environment, reads the evaluated passing arms (models, seat multiplicity and aggregation mode) from the data file `src/superclaude/cli/review/data/review-grader-evaluated.json` unless a path is given, resolves each candidate panel template with `resolve` from `src/superclaude/cli/review/panel.py` using `hard_exclude` set to every model id of the judge's families (and `strict_distinct` only for a template that declares distinct seats, never for one that declares repeated seats), rejects with a named reason any resolution that holds a stand-in seat or does not equal an evaluated passing arm, rechecks separation on the result, and returns the first candidate that passes together with the reasons the earlier ones were rejected; when none passes it raises `FamilyCollision`. It does not edit `panel.py` and holds no full Claude model id string. Add tests to `tests/review/test_review_panel.py` and `tests/review/test_review_panel_exclusion.py` using a fixture evaluated-arms file.

Covers: REQ-1438004

Acceptance criteria:
- Tests parametrized over every family in the `classes` map of the tier file (opus, sonnet, haiku, fable, gpt, muse, glm, grok, qwen) show that `select_grader` never returns a grader model of the judge's family, and a test with candidates that all sit in the judge's family raises `FamilyCollision`.
- Tests show that a winning same-model two-seat arm is returned unchanged, that a resolution that differs from every evaluated passing arm is refused with a reason, and that a stand-in seat in the `anthropic-only` environment is refused with a named reason.
- A judge or grader model missing from `classes` raises `UnknownFamily`; at least one new test fails before the module exists.
- `uv run pytest tests/review/test_review_panel.py tests/review/test_review_panel_exclusion.py -v` passes, including `test_no_exclusion_is_byte_identical_to_golden`.

## Task 15: Expose grader selection and aggregation through the panel command

Depends on: Task 14

In `src/superclaude/cli/review/panel_cmd.py` add two subcommands to the `panel` group (next to `resolve_cmd` line 64 and `validate_cmd` line 135) and leave `resolve` and `validate` unchanged. `panel grader --judge-model <id> (repeatable) --candidates <@name,...> --run-id <id> [--env] [--tiers] [--evaluated]` calls `select_grader` and prints a `review-grader-resolution/1` JSON object (judge models and families, the environment, the selected template, its `review-panel-resolution/1` resolution and the rejected candidates with reasons), exiting non-zero with the collision message when none passes; `--env` defaults to `gateway`; without `--candidates` it uses every packaged template whose id starts with `grader-`, in name order. `panel aggregate --mode <majority|unanimous|average> <seat file>...` reads one JSON seat-verdict file per seat and prints the `aggregate` result from `src/superclaude/cli/review/grader.py`. Add CLI tests to `tests/review/test_review_panel.py` with `CliRunner`.

Covers: REQ-1438004

Acceptance criteria:
- `uv run superclaude review panel grader --help` and `uv run superclaude review panel aggregate --help` document every option; both commands exit non-zero with a clear message on a collision, an unknown model, an unknown mode or mismatched seat files, and `panel grader` run with the `anthropic-only` environment prints the named stand-in refusal.
- `superclaude review panel resolve` output is byte-identical to before for every golden case in `tests/review/test_review_panel_exclusion.py` and `tests/review/test_review_panel_reflect_profile.py`, which pass unmodified.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/panel_cmd.py:39

## Task 16: Ship the grader templates the evaluation supports

Depends on: Task 13, Task 15

Write `./artifacts/fallback-decision.md` quoting the fallback branch of `tests/review/grader_eval/comparison.md`, the numbers it rests on from `tests/review/grader_eval/scores.json`, the best-passing order applied, and the judge families that have no evaluated passing grader. Create `src/superclaude/cli/review/data/review-grader-evaluated.json`, listing each evaluated passing shippable arm (models, seat multiplicity, aggregation mode, tiers, study id and the freeze root). If a shippable smaller-model arm passed in the majority mode, create the templates `src/superclaude/cli/review/data/review-panel.grader-a.json` (and `-b`, `-c` as needed) so that each equals an evaluated passing arm and the set covers at least two families. If no shippable smaller-model arm passed, create 2 to 3 templates among Sonnet, Sol and Wonder, each equal to a larger-model arm that passed the first hypothesis and each on a different family; when fewer than two such families exist, ship nothing, record the count, mark this task and Task 17 not complete and ask the owner. A template's seats are expressed with tier names only, and `superclaude review panel resolve` on each shipped template must return exactly its evaluated arm in the `gateway` environment. Do not name the templates with the prefix `decide-eval-` (a test globs that prefix) and do not edit the tier file.

Covers: REQ-1438004

Acceptance criteria:
- `./artifacts/fallback-decision.md` states which branch applies, quotes the numbers and lists the uncovered judge families; the template files and `review-grader-evaluated.json` match that branch.
- Every created template passes `uv run superclaude review panel validate <file>`, `panel resolve` on it equals its evaluated arm, and for every judge model in the `classes` map `superclaude review panel grader` returns a grader whose resolution equals an evaluated passing arm of a different family, or fails closed with the family-collision refusal; a test in `tests/review/test_review_panel.py` covers a covered family, an uncovered family and the zero, one, two and three qualifying-family counts.
- `uv run pytest tests/review tests/skills/test_model_alias_policy.py -q` passes without editing any pinned fixture or golden file.

## Phase 8: Consumer coverage

## Task 17: Cover the reflect, workflow and Decide consumers of the review engine

Depends on: Task 15, Task 16

Extend `tests/review/test_review_cross_caller.py` and `tests/review/test_review_panel_reflect_profile.py`. The tests read the resolve command out of each consumer's own instruction file, as `_resolve_args` in `tests/review/test_review_cross_caller.py` (line 56) does: the document review loop (`src/superclaude/rules/prompts/document_review_loop_prompts.md` line 72, which the spec-panel and plan review loops use) and reflect's default Tier 2 (`src/superclaude/skills/sc-reflect-protocol/SKILL.md` lines 340 and 362). Workflow plan review has no resolve command of its own: its test reads the Wave 4 `/sc:reflect --mode pre` call of `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, reusing the pattern at `tests/review/test_review_cross_caller.py` lines 413 to 421, then reads reflect's resolve command, and fails if the workflow line stops naming that call. For each consumer the test shows that the resolution is unchanged by the new code and, stating the environment it runs in, that `panel grader` with a judge from the consumer's own resolved family returns an evaluated passing grader of a different family or the named refusal (a covered family and an uncovered family are both tested), that the `anthropic-only` environment used by the consumers gives the named stand-in refusal, and that reflect's limit of 3 reviewers (`_REFLECT_MAX_REVIEWERS` in `src/superclaude/cli/review/panel.py`) still holds. For Decide, the four `review-panel.decide-eval-*.json` templates still resolve as before and `uv run pytest tests/review/decide -q` passes with no file under `src/superclaude/cli/review/decide/` edited.

Covers: REQ-1438005

Acceptance criteria:
- The new tests in `tests/review/test_review_cross_caller.py` and `tests/review/test_review_panel_reflect_profile.py` cover the document review loop, reflect default Tier 2, workflow plan review (through the reflect call) and the Decide templates, and each fails if its consumer's resolution changes or a same-family grader is returned.
- `uv run pytest tests/review -v` passes with no pinned fixture edited, and `git diff --stat` shows no change under `src/superclaude/cli/review/decide/`.
