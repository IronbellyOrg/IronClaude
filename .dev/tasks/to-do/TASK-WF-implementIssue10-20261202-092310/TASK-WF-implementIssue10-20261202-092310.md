---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-implementIssue10-20261202-092310
version: "1"
priority: Medium
created_date: "2026-12-02"
---

# Reflect `--t2-engine panel`, opt-in (issue 1007, RP-10)

Source: ./source.md
Goal: `--t2-engine panel` runs the Tier 2 panel as an opt-in engine of the reflect skill, `legacy` stays the default, contract 1.9.0 and the verdict tests are unchanged, and the G-Q1 decision rule and procedure are written down without any live model run or default flip.

## Constraints

- The engine is skill prose, not Python: `src/superclaude/cli/reflect/` holds no `t2-engine` code and imports nothing from `src/superclaude/cli/review/`, and the rejection of `panel` is the sentence at `src/superclaude/skills/sc-reflect-protocol/SKILL.md` line 87. Do not edit `src/superclaude/cli/reflect/runner.py`, `commands.py` or `config.py`; the issue's file list names them but the accuracy check found no engine concept in them.
- Edit `src/superclaude/`, never `.claude/`; run `make sync-dev` to refresh the dev copies. Nothing under `.claude/` or `.dev/issues/` is staged.
- SKILL.md may change only under sections 3.1 (lines that contain `--t2-engine`), 4.3a, 5.4, 9.1, 9.2 and 17.6, because `tests/cli/reflect/test_shadow_skill_contract.py` (`test_skill_changes_are_confined_to_the_allowed_sections`) fails a diff anywhere else. Contract 1.9.0 stays byte-identical: the block pinned by `tests/cli/reflect/fixtures/stable_contract_1_9_0_block.yaml.txt`, `src/superclaude/cli/reflect/contract.py` and `src/superclaude/cli/reflect/panel_lint.py` are not changed. Every panel field goes under `telemetry:`.
- `tests/cli/reflect/test_verdict_mapping.py` is not edited and keeps its 38 tests.
- Plan decision P1, to be written into section 4.3a and shown to the owner in the pull request body (the issue leaves it open): under `panel` the authoritative parts are reviewer selection (the `superclaude review panel resolve` output, cut to N_eff reviewers, anchor first) and findings capture (a findings-v2 block in every reviewer card, parsed, one re-ask). The verdict stays the legacy Wave 4 debate through `sc-adversarial-protocol`, with legacy calibration, evidence gate and contract builder, so `merge_method` keeps its two legal values and no stable field moves. Clustering and the citation pre-check stay flag-only: flagged citations join the evidence-validator re-read set and nothing else.
- Coordinator limit: no live model run (G-Q1 or G-Q2) starts and the default engine is not flipped. The default stays `legacy`. G-Q1 is carried forward as "not run, no flip" with its decision rule written. The coordinator asks the owner before any live run or flip. G-Q1 and the default flip are deferred by a coordinator limit until the owner approves the live runs (cards D3-b, D7-a and D8-a already allow them); RP-10 delivers the opt-in panel engine either way, and the default stays `legacy` until G-Q1 passes.
- Files outside the issue's own list that this plan touches, to be named in the pull request body for the owner's go: `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md` and `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`.
- Cap: `_REFLECT_MAX_REVIEWERS = 3` at `src/superclaude/cli/review/panel.py` line 73 stays; a panel wider than 3 cannot run in reflect. Keep the diff under 900 changed lines. Post nothing on any issue and delete no worktree or branch.

## Phase 1: Define the opt-in engine in the skill

## Task 1: Accept `panel` in the flag line and the engine audit keys

Edit `src/superclaude/skills/sc-reflect-protocol/SKILL.md` in three places. Section 3.1, line 87: the flag reads `--t2-engine legacy | shadow | panel`, the default stays `legacy`, the `"--t2-engine panel ships in Stage 3; use legacy or shadow."` rejection is removed, any other value still STOPs, and the sentence "With `legacy` the panel code is never called" stays. Section 5.4, lines 453 and 454 (`t2_engine_requested` and `t2_engine_effective`): the value lists become `legacy | shadow | panel | null` and the "`panel` is added in Stage 3" remark is dropped; line 455 (`panel_fallback_reason`) now covers a requested `panel` too. Section 9.2, lines 952 to 954 (the `telemetry:` heading comment and the two engine fields): the comment names `--t2-engine shadow` or `panel` and both fields list `legacy | shadow | panel`.

Acceptance criteria:
- `grep -n "ships in Stage 3" src/superclaude/skills/sc-reflect-protocol/SKILL.md` prints no line from sections 3.1, 5.4 or 9.2 (the section 4.3a hits are Task 2).
- `uv run pytest tests/cli/reflect/test_shadow_skill_contract.py tests/cli/reflect/test_panel_contract_lint.py -q` passes: the diff stays inside the allowed sections and the 1.9.0 block still equals the pinned fixture.
- The 3.1 diff touches only lines that contain `--t2-engine`.

## Task 2: Write the `panel` engine into section 4.3a

Depends on: Task 1

Edit section 4.3a of `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (lines 309 to 349 today) and nothing outside it. Change the sentences that say `panel` is future: line 311 (add that `--t2-engine panel` runs the panel as the reviewer set for UC-1, only after the final tier is 2, with the legacy Wave 4 debate and contract builder unchanged), line 313, the D3 rule at line 319 (drop "which ships in Stage 3": the `t2_floor_unmet` effects apply when the effective engine is `panel`) and the table row at line 328 ("Only with `--t2-engine shadow` or `panel`"; `legacy` never). Add a block named `**Panel-mode steps (UC-1, effective engine `panel`).**` after shadow step 10 and before the `### 4.5 Wave 5` heading. It holds a small authority table (reviewer selection, findings capture, clustering and pre-check, debate and verdict, contract; each marked panel-authoritative, flag-only or legacy-unchanged as in Plan decision P1) and the differences from shadow steps 1 to 10, which it references by number instead of repeating them: (a) `manifest init` takes `--t2-engine-requested panel --t2-engine-effective panel`; (b) the resolved payload has `reviewers_requested` = N_eff (D5) and `reviewers_resolved` = the reviewers dispatched, never above `reviewers_requested` (`src/superclaude/cli/review/manifest.py` rejects that); (c) the dispatched reviewers are the first N_eff entries of `panel/resolution.json`, each launched on its resolved model and written to `reviewer-cards/reviewer-<N>-card.yaml`, the same path the legacy cards use and the one the unchanged Wave 4 call reads (`--compare <output>/reviewer-cards/reviewer-1-card.yaml,...` at SKILL.md line 677, required to exist by `src/superclaude/skills/sc-adversarial-protocol/SKILL.md`), with the shadow `panel/cards/reviewer-<N>.md` copies for the cluster command, and no parity step or `panel_parity` value; (d) briefs are the legacy briefs plus the findings-block line of `refs/reviewer-spec.md`, and the calibrator line of shadow step 5 is reused by reference (the literal sentence appears once in the file); (e) D4 applies: a cell the panel cannot serve (gateway, null `launch`, unmapped model) runs the legacy rotation, records `t2_engine_effective: legacy` and `panel_fallback_reason`; (f) shadow steps 7 to 10 (debate, evidence validator, identity, publish) are unchanged, `<output>/adversarial/merged-verdict.yaml` is still written, and every panel field is nested under `telemetry:`. Shadow steps 1 to 10 keep their current text so the needles of `test_shadow_skill_contract.py` still match.

Acceptance criteria:
- `grep -c "ships in Stage 3" src/superclaude/skills/sc-reflect-protocol/SKILL.md` prints 0 and `grep -c "Panel-mode steps" ...` prints 1.
- The new block names the authoritative card path as `reviewer-cards/reviewer-<N>-card.yaml` (the path the Wave 4 `--compare` call at SKILL.md line 677 reads) and nowhere says the panel saves its authoritative cards as `.md`.
- The calibrator sentence `Also report one confidence from 0 to 1 ...` still occurs exactly once in SKILL.md (`test_the_calibrator_line_is_shadow_only_and_its_example_is_read_by_the_cluster_command`).
- `git diff HEAD -U0 -- src/superclaude/skills/sc-reflect-protocol/SKILL.md` shows hunks only under sections 3.1, 4.3a, 5.4 and 9.2.
- `uv run pytest tests/cli/reflect/test_shadow_skill_contract.py -q` passes without any edit to that test file.

## Task 3: Extend the findings-block brief line to `panel` in `refs/reviewer-spec.md`

Depends on: Task 2

Edit line 39 of `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md` (the `#### `## T1 card excerpt`` section): the extra instruction line is appended when the effective `--t2-engine` is `shadow` or `panel` (SKILL.md section 4.3a), and the closing sentence that the orchestrator writes `persona:`, `model_class:` and `model:` at the top of each saved card says "shadow or panel run". The quoted instruction text between the backticks (starting `End your card with the exact heading line`) is not changed, and "A legacy run's briefs do not carry this line and are unchanged" stays.

Acceptance criteria:
- `uv run pytest tests/cli/reflect/test_shadow_skill_contract.py -q` passes, including `test_the_brief_template_has_exactly_three_sections` and `test_the_reviewer_brief_line_carries_the_schema_and_its_example_parses`.
- `git diff HEAD --stat -- src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md` shows one changed line pair at most, and the line still contains `A legacy run's briefs do not carry this line`.

## Phase 2: Pin the behavior with tests

## Task 4: Add `tests/cli/reflect/test_panel_engine.py`

Depends on: Task 3

Create `tests/cli/reflect/test_panel_engine.py`, following the style and helpers of `tests/cli/reflect/test_shadow_skill_contract.py` (module path constants, `CliRunner`, `from superclaude.cli.main import main`). Tests: (a) section 3.1 line accepts `panel`, no `ships in Stage 3` text remains anywhere in SKILL.md, and the default is still stated as `legacy`; (b) legacy never calls the panel: every `superclaude review ` command in SKILL.md sits at or after the `**Shadow-mode steps` heading and before `### 4.5 `, no module under `src/superclaude/cli/reflect/` imports `superclaude.cli.review` (parse each file with `ast`), and section 4.3a still contains "the panel code is never called"; (c) the `**Panel-mode steps` block names the differences of Task 2 (`--t2-engine-requested panel`, N_eff, the first N_eff entries of `panel/resolution.json`, the authoritative card path `reviewer-cards/reviewer-<N>-card.yaml` that the Wave 4 `--compare` call reads, the legacy fallback with `panel_fallback_reason`, `telemetry:`) and says the legacy debate stays authoritative; (d) the manifest recipe runs as the skill writes it with `--t2-engine-requested panel --t2-engine-effective panel` through `resolved`, `dispatched`, `collected`, `calibrated`, `clustered`, `debated`, `validated`, `published`, and a resolved payload with `reviewers_resolved` above `reviewers_requested` is refused; (e) a panel run directory built by copying `tests/cli/reflect/fixtures/panel_lint_legacy` and adding a `panel/manifest.json` made by that recipe passes `superclaude.cli.reflect.panel_lint.lint_panel_contract` with no failure line, and the same directory with one added top-level contract key fails with the L2 line (so a panel run cannot leak a field outside `telemetry:`); (f) the engine values `legacy`, `shadow` and `panel` of `superclaude.cli.review.manifest.ENGINES` are exactly the three values SKILL.md section 3.1 lists.

Acceptance criteria:
- `uv run pytest tests/cli/reflect/test_panel_engine.py -q` passes and each of tests (a) to (f) fails when its matching SKILL.md or fixture text is reverted (check each by reverting the line in the working tree once, then restoring it).
- `uv run pytest tests/cli/reflect/test_panel_contract_lint.py tests/cli/reflect/test_verdict_mapping.py -q` passes with neither file edited, and `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` prints at least 38.

## Phase 3: Write the G-Q1 decision rule and procedure

## Task 5: Write `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`

Depends on: Task 2

Create `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md` (next to `rp-1-baseline-and-evidence-accounting.md`) from a header stub, then fill it section by section. It is a written rule and procedure only: no run is started, no model is called and no score is computed. Sections: (1) Status line: "written 2026-12-02 before any run; G-Q1 not run; default stays `legacy`; the owner and the coordinator give the go for a run and for a flip separately". (2) What is compared: reflect UC-1 Tier 2 under `--t2-engine legacy` against `--t2-engine panel` on the same inputs (the S1 spec and its 44-defect ledger v1 under `.dev/research/346-review-loop-experiments/p17/score/`, plus the plan inputs the hand-run rig `.dev/eval-workspaces/tasklist-review-panel/` already holds), run concurrently in alternating blocks. (3) Ledger re-grade before any run: each of the 44 defects is re-graded under the post-#582 consequence rule (blocking only for Decision, Missing or Safety consequence, as in the stop rules of `/sc:spec-panel-stoprule`), by two independent graders, disagreements listed for the owner, the result stored beside the ledger as a new file and the old ledger left untouched. (4) Run design: runs per arm and block order shuffled by a recorded seed; model pins taken from the tier file; a run on an unserved, substituted or unknown model is INVALID and re-run, never counted; reviewer and scorer models fixed in advance; Fable and Tier 0 never; blind scoring (arm labels removed, scorer sees only the report and the ledger, the key file is held by the coordinator until scoring ends), on the hand-run rig (card D7-a), reflect live runs allowed (card D8-a). (5) Metric and thresholds: the primary metric is ledger defects caught and carried to the final report as blocking under the re-graded rule; the secondary metrics are false-blocking findings, verdict agreement with the re-graded ledger, and tokens. The section states the formula for runs per arm from the standard deviation the earlier runs measured (about 2 defects per spec, `.dev/research/346-review-loop-experiments/p18/debate/BRIEF.md`), the non-inferiority margin, the minimum detectable effect that the chosen run count gives, and the three outcomes. (6) Outcomes: PASS means panel is not worse than legacy beyond the margin and the result is above the minimum detectable effect, and the coordinator then asks the owner for the flip as a separate change; FAIL, inconclusive (under the minimum detectable effect) and INVALID all leave `legacy` as the default and close RP-10 engine-only. G-Q1 never blocks a merge. (7) The default-flip change list, written but not made: SKILL.md lines 87, 311, 313, 328, 453 to 455 and 952 to 954, the pinned expectations in `tests/cli/reflect/test_shadow_skill_contract.py`, and the new `legacy`-is-selectable test. (8) Cost: run count from section 5 times the per-run cost, written as "Not known yet" until the coordinator measures one run; the owner approves the run count and cost before the first run.

Acceptance criteria:
- `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md` exists, has the eight sections above in that order, and contains the strings `not run`, `INVALID`, `inconclusive`, `Not known yet` and `D7-a`.
- Every number in section 5 is derived in the file from a figure that the file cites by path (the BRIEF.md standard deviation, the chosen run count), and no result, score or model call from a G-Q1 run appears anywhere in it.
- `git status --short` shows no change under `.dev/eval-workspaces/` and no file written by a model run.

## Phase 4: Gate and hand-off text

## Task 6: Run the G-A gate and write the pull request body paragraph

Depends on: Task 4, Task 5

Run the G-A gate from the repo root in this order and save the combined output to `./artifacts/g-a.log`: `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`, then `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`. Also run `git diff origin/integration -- src/superclaude/cli/reflect/contract.py src/superclaude/cli/reflect/panel_lint.py` (G-contract) and `git diff --stat origin/integration` and save both to `./artifacts/g-contract.log`. Write `./artifacts/pr-body-notes.md` with the text the pull request body needs: what changed (the three SKILL.md edits, the reviewer-spec line, the new test file, the decision-rule file), Plan decision P1 stated in plain English for the owner, the two files outside the issue's list and why, the line "G-Q1: not run, no flip, carried forward; decision rule written at `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`", and the G-A result with the integration commit it ran on.

Acceptance criteria:
- `./artifacts/g-a.log` shows `make sync-dev` and `make verify-sync` exit 0 with no drift, `make lint` clean, pytest with zero failures and zero errors (RP-1's record at `ef96fe409` was 1326 passed, 1 skipped), and the `grep -c` line printing at least 38.
- `./artifacts/g-contract.log` shows no diff for `contract.py` and `panel_lint.py`, and the stat lists only: `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md`, `tests/cli/reflect/test_panel_engine.py`, `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md` and the package under `.dev/tasks/` (plus the `.claude/` copies, which are ignored).
- `./artifacts/pr-body-notes.md` contains the exact phrase `G-Q1: not run, no flip, carried forward`.
