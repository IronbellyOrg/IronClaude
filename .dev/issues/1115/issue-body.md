<!-- /sc:issue feature template (complex). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Feature Summary

Unify the workflows of `/sc:spec-panel` and `/sc:reflect` where possible and increase reuse of the shared review panel, while keeping each shared component configurable per caller (on or off, tunable) so each can be tuned for its own use case. The work starts with a brainstorm (`/sc:brainstorm`) that looks for every unification opportunity, then designs, plans and implements what survives, with a full eval suite that measures the impact of each unification on quality, cost, speed and reliability, before and after, per caller.

## Problem Statement

spec-panel and reflect both review a document with several reviewers, but each carries its own copy of parts the other has solved. The owner's comparison of 2026-12-03 found components that one caller has and the other lacks (listed under Proposed Solution). Today the two callers share only the panel template, panel resolution and the grading rules; the rest is duplicated or missing, so a fix or an improvement in one caller does not reach the other. Nobody has measured what a unification would do to quality, cost, speed or reliability for either caller, so a change cannot be judged as better or worse. The people affected are the owner and every session that runs `/sc:spec-panel` or `/sc:reflect`.

What is shared today (verified against `origin/integration`, commit `d01a0e726` per the callers document; the local checkout is old, so every path below was read with `git show origin/integration:<path>`):

- The panel template `wonsol`: the default pointer `src/superclaude/cli/review/data/review-default.json` selects it, and reflect's `panel` engine resolves it by name (`src/superclaude/skills/sc-reflect-protocol/SKILL.md`, section 4.3a, panel-mode step (a)).
- `superclaude review panel resolve` (`src/superclaude/cli/review/panel.py`, `resolve`; `panel_cmd.py`). Reflect passes `--hard-exclude-class` and `--strict-distinct`; spec-panel's prompt file does not.
- The grading rules in `findings.GRADING_STATEMENT` (`src/superclaude/cli/review/findings.py`, line 28 onward), with `findings-v1` as the core format and `findings-v2` as reflect's extension.
- Not shared, contrary to the starting list: `review merge`. The merge into the ledger is called by spec-panel only (see draft-notes, Contradictions). Reflect uses `review cluster` and `review verify-citations` and refuses to hand findings-v2 to `review merge` (`docs/reference/review-panel-callers.md` on `origin/integration`, cross-caller test leg C-joint).

## User Story

As the owner of IronClaude, I want `/sc:spec-panel` and `/sc:reflect` to share one set of review components that each caller can switch on or off and tune, so that an improvement is built once, each caller keeps the settings that suit its own use case, and a measured before-and-after result shows whether each unification helped.

## Proposed Solution

Work in this order. Nothing here is a decision; every list item below is input to the brainstorm, and only what survives the brainstorm and the design is built.

1. **Brainstorm first (`/sc:brainstorm`).** Find every unification opportunity, not only the ones in the starting list. The starting list below is the brainstorm's input, reproduced from the owner's comparison of 2026-12-03, not a decision.

   Reflect components spec-panel could use:
   - citation re-read gate (evidence validator; `review verify-citations` already exists in the shared layer)
   - input snapshot and hash drift guard (spec-panel already records the SHA-256 of the candidate and baseline)
   - grounding chain against real code for specs that describe existing code
   - model heterogeneity rule: merge judge and calibrator on a different model class from the reviewers
   - tier decision: a cheap pass first, the full panel only when needed (spec-panel always runs the panel on a first review today)
   - blind calibration (wait for the confidence-calibrator eval, issue 1112)
   - spec-to-requirement coverage map (two-pass requirement extraction)

   Spec-panel components reflect could use (reverse direction):
   - the finding ledger with tracked statuses
   - the reviser brief
   - re-review of only the changed lines
   - the review loop with a fix cap
   - the expert persona lenses as optional reviewer lenses

2. **Design (`/sc:design`), plan (`/sc:workflow`) and implement (`/sc:implement`) what survives.** For each surviving component: one shared implementation in `src/superclaude/cli/review/` (or the shared prompt layer), a per-caller configuration (on or off, and its tunable values), and a default for each caller that keeps today's behaviour until its eval result says otherwise.

3. **Full eval suite, designed as part of the work.** It measures, per caller, quality, cost, speed and reliability, before and after each unification. Per-caller baselines are measured first, then each change is measured on its own against its caller's baseline. No number, threshold or pass bar is set in this issue; the suite's design (the design step) sets what to compare and how, and what counts as better is decided by the owner from the measured results.

Observations from the codebase pass that bear on the brainstorm (verified on `origin/integration`; none is a decision):

- Findings are anchored differently: findings-v1 (spec-panel) uses a quoted `anchor`; findings-v2 (reflect) uses `citations` with file, line range and quote. `review verify-citations` parses with the findings-v2 parser and reads only files listed in an `input-snapshot.yaml` (`src/superclaude/cli/review/verify_cmd.py`), so a spec-panel citation gate needs a findings-v1 route or a shared check (issues 1041 and 1043 touch this).
- spec-panel already records SHA-256 hashes of the candidate and baseline in the report header (`src/superclaude/commands/spec-panel.md`, Review Loop item 1), and `review merge` stores `doc_sha256` per round, which `review ledger revise` checks before it applies a revision (`src/superclaude/cli/review/ledger.py`, `apply_revision`, "sha256 mismatch"). Reflect has a tree-hash snapshot with an `input_drift` STOP (`SKILL.md`, section 4.0 Step 0.4). The two are different guards; the brainstorm should say whether one can serve both.
- Reflect already has a tier decision rubric (`SKILL.md`, section 5, rows 1 to 8), blind calibration with a disjoint-set calibrator rule (section 11.3), a heterogeneous reviewer rule (sections 7.1 and 11.4) and a two-pass coverage map (`refs/coverage-mapping.md`, Pass 1 regex and Pass 2 quote-pinned inference). spec-panel has none of these.
- spec-panel's merge is a script (`review merge`), not a model, so "merge judge on a different model class" has no spec-panel counterpart today; the brainstorm must decide whether it applies, or whether it depends on issue 1042 (debate as a merge strategy).
- The panel template's `apply_to` field (`["first"]` for `wonsol`) already makes a re-review run only the fixed anchor reviewer (`src/superclaude/cli/review/panel.py`, `resolve`). A "cheap pass first" for spec-panel's first review is therefore a new setting, not a change to re-review.
- A telemetry schema already exists (`review-telemetry/1`, `src/superclaude/cli/review/telemetry.py`) with panel, model, task, output and cost groups (tokens in, cache read, cache write, tokens out, wall seconds) and outcome fields (confirmed true positives, false positives, recall, precision, cost per confirmed true positive). The eval suite should reuse it before inventing a record format.

## Acceptance Criteria

- [ ] The brainstorm (`/sc:brainstorm`) is run first and finds every unification opportunity between `/sc:spec-panel` and `/sc:reflect`, including ones not on the owner's starting list; its output is saved in the issue's task package and posted or linked on this issue.
- [ ] The starting list of reflect-to-spec-panel and spec-panel-to-reflect components is reproduced as the brainstorm's input, not as a decision; each starting item ends with a recorded outcome (kept, dropped or changed) with its reason.
- [ ] The workflows of spec-panel and reflect are unified where possible, and reuse of the shared review components increases (a reviewer can point at each component that moved from one caller into the shared layer).
- [ ] Every shared component is configurable per caller (on or off, and tunable), so spec-panel and reflect can differ, and each caller can be tuned for its own use case without changing the other.
- [ ] Each surviving unification is designed, planned and implemented through the design, workflow and implement steps, one pull request per change set.
- [ ] A full eval suite measures the impact of each unification on quality, cost, speed and reliability, before and after, per caller.
- [ ] Per-caller baselines are measured first, and each change is then measured on its own against its caller's baseline.
- [ ] What is already shared today (the `wonsol` panel template, `review panel resolve` and the grading rules in `findings.GRADING_STATEMENT`) stays working for both callers.
- [ ] The callers document `docs/reference/review-panel-callers.md` is updated to match the unified state, and its cross-caller test `tests/review/test_review_cross_caller.py` passes.

## Out of Scope

Not known yet. The owner's description names no exclusion. Two limits already stand and are not new scope: reflect's stable contract version 1.9.0 is not changed by the shared panel work (`SKILL.md`, section 4.3a), and issue 992's close rule is not changed by this issue.

## Components Affected (from `/sc:analyze`)

All paths on `origin/integration`:

- `src/superclaude/commands/spec-panel.md` (488 lines): the spec-panel command, its Review Loop (lines 256 to 264) and review-loop prompts hard gate (lines 266 to 268).
- `src/superclaude/rules/prompts/document_review_loop_prompts.md` (74 lines): first-review, re-review and revise prompts; the "Review panel" paragraph that runs `review panel resolve`, `review merge` and `review ledger revise`.
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (2007 lines on the integration copy read here) and `src/superclaude/skills/sc-reflect-protocol/refs/` (`coverage-mapping.md`, `reflection-rubric.md`, `reviewer-spec.md`, `cost-profile.yaml` and others): the reflect engine selection (section 4.3a), tier rubric (section 5), grounding chain (section 6), heterogeneity (sections 7.1 and 11.4), blind calibration (section 11.3), evidence validator and citation re-read (sections 11.2 and 11.5).
- `src/superclaude/cli/review/panel.py` (727 lines), `panel_cmd.py`, `data/review-panel.*.json`, `data/review-tiers.default.json`, `data/review-default.json`: panel template, tiers, resolution, `--hard-exclude-class`, `--strict-distinct`.
- `src/superclaude/cli/review/ledger.py` (725 lines), `ledger_cmd.py`, `merge_cmd.py` (118 lines): the finding ledger, statuses, loop decision and merge.
- `src/superclaude/cli/review/findings.py` (587 lines), `findings_v2.py`, `cluster.py`, `cluster_cmd.py`: finding formats, grading statement, clustering.
- `src/superclaude/cli/review/verify_cmd.py` (144 lines): citation pre-check; `manifest.py` (571 lines): input-tree hash and run manifest; `fixcheck.py` (169 lines): mechanical checks over fixed lines; `telemetry.py`, `telemetry_cmd.py`: review telemetry.
- `docs/reference/review-panel-callers.md` (108 lines) and `tests/review/test_review_cross_caller.py`: the callers document and its test.
- `src/superclaude/cli/eval/` (`suites/*.yaml`, `runner.py`, `reporter.py`) and `.dev/eval-workspaces/tasklist-review-panel/`: existing eval harness and the hand-run rig that the eval suite can reuse or learn from.

## Related Issues/PRs

Overlap analysis, from reading each issue's title, state and body (no comments were posted on any of them):

| Issue | Overlap / dependency / related | What to coordinate |
|---|---|---|
| [#992](https://github.com/IronbellyOrg/IronClaude/issues/992) Review Panel: one re-usable panel for spec-panel, reflect and workflow (open) | Dependency (parent programme) | This issue extends the kernel that #992's RP-1 to RP-14 built. Do not reopen its settled owner answers (D1 core format findings-v1 plus ledger, D5 `wonsol` stays default but provisional). This issue is not part of #992's close rule. Read #992's first comment (cards D1 to D12) before the brainstorm. |
| [#1043](https://github.com/IronbellyOrg/IronClaude/issues/1043) Parser consolidation: one findings parser (open) | Overlap | Any shared citation gate or ledger use by reflect reads findings through these two parsers. Land or align with the parser consolidation first, or write the new shared pieces against its target shape, so they are not rewritten. |
| [#1041](https://github.com/IronbellyOrg/IronClaude/issues/1041) Decide as a required engine module: decide lens and shared hard-fail citation check (open) | Overlap | Its second pull request lifts `verify_cmd._check` into a shared citation check with a `hard_fail` switch. The "citation re-read gate for spec-panel" item must reuse that check, not build a second one. Agree who lands it first. |
| [#1040](https://github.com/IronbellyOrg/IronClaude/issues/1040) Phase 2: code review on the shared finding core, file-aware ledger (ledger/2) (open) | Overlap | Giving reflect the finding ledger (starting-list item) touches the same `ledger.py` schema as the planned `ledger/2`. Coordinate the schema version and the file-aware span so reflect rows are not stored twice. |
| [#1042](https://github.com/IronbellyOrg/IronClaude/issues/1042) Adversarial debate as an engine merge strategy (open) | Overlap | The "merge judge on a different model class" item and reflect's Wave 4 debate are the same area; #1042 names spec-panel's review loop as the first caller. Decide in the brainstorm whether the merge-judge item is built here or by #1042. |
| [#487](https://github.com/IronbellyOrg/IronClaude/issues/487) Re-useable Spec-Task Eval Framework (open) | Overlap | It asks for a reusable eval framework for spec and task review loops (declarative designs, concurrent baselines, defect ledger scoring, a corpus with a hold-out). This issue's eval suite must reuse it or say why not; avoid building two eval frameworks. |
| [#924](https://github.com/IronbellyOrg/IronClaude/issues/924) Automated Eval pipeline when new models drop (open) | Related | It plans to drive review-panel evals with one fixed command plus new model names. Keep the unification eval runnable the same way (fixed command, per-run variables) so it can later be driven by that pipeline. |
| [#974](https://github.com/IronbellyOrg/IronClaude/issues/974) Make /sc:reflect requirement matching reproducible (open) | Dependency (soft) | The "spec-to-requirement coverage map" item for spec-panel reuses reflect's matcher (`refs/coverage-mapping.md`). #974 pins its tokenizer, stopwords and task-text boundary; build on its result or the baseline will move under the eval. |
| [#1112](https://github.com/IronbellyOrg/IronClaude/issues/1112) Confidence Eval (open) | Dependency | The owner's list says blind calibration waits for this eval. Do not move blind calibration to spec-panel until #1112 reports. |
| [#1011](https://github.com/IronbellyOrg/IronClaude/issues/1011) RP-14 closeout of #549 transition items (open) | Related | Carries #549's leftover items and the branch and worktree record. No work shared; do not delete worktrees or branches as part of this issue. |
| [#917](https://github.com/IronbellyOrg/IronClaude/issues/917) Decide Skill (open) | Related | Adds a `decide` lens to the engine and uses the shared citation check. Keep this issue's lens configuration compatible with a new lens name. |
| [#692](https://github.com/IronbellyOrg/IronClaude/issues/692) Reflect reviewers miss ties not sorted before the top-N cut (open) | Related | A known reflect detection miss with recorded measurements. Its case can be a reflect quality probe in the baseline; do not fix it here. |
| [#890](https://github.com/IronbellyOrg/IronClaude/issues/890) wonsol evidence (PR 886): blocking recall overstated, joint report cannot be rebuilt (open) | Related | A warning for the eval design: scoring that is not rebuildable from committed data, and a recall formula that counts non-blocking defects, made earlier evidence weak. Commit what is needed to rebuild every reported figure. |
| [#1086](https://github.com/IronbellyOrg/IronClaude/issues/1086) The review panel environment does not default to gateway everywhere (open) | Dependency | The owner rule of 2026-12-02 is that the panel environment is always `gateway` unless explicitly set otherwise. Baselines taken under `anthropic-only` would test Sonnet plus Haiku, not the intended models. Fix or pass `--env gateway` explicitly before baselines. |
| [#603](https://github.com/IronbellyOrg/IronClaude/issues/603) Incorporate spec-panel into the end of sc:design (open) | Related | A further caller of the spec-panel review loop. Changes to the loop's configuration must keep that caller's behaviour; add it to the blast radius check. |
| [#877](https://github.com/IronbellyOrg/IronClaude/issues/877) Re-review the five installed-only spec-panel variants (closed) | Related | The variants (including the stoprule and ledger ones) hold ideas and a second ledger shape. Read it in the brainstorm; do not port a variant here. |

## Success Metrics

Per caller, measured before and after each unification, using the same cards, inputs and models for both runs:

- Quality: findings that match known defects (recall), false positives (precision), blocking findings, agreement between repeated runs.
- Cost: tokens in, cache read, cache write and tokens out, and the money cost, per run and per confirmed true positive.
- Speed: wall-clock time per run and per review round.
- Reliability: runs that fail, return an invalid findings block, or fall back; spread across repeated runs of the same input.

The measures reuse the fields of `review-telemetry/1` where they exist. No target value is set here; the owner judges each result. The issue is a success when every kept unification has a before-and-after result per caller and every dropped one has a recorded reason.

## Architecture Impact

- A per-caller configuration layer for the shared components: a place where spec-panel and reflect each declare which components are on and with which values. Where it lives (panel template fields, a new data file, or command and skill flags) is a design decision, not made here.
- Shared components move from reflect's skill text or spec-panel's prompt text into `src/superclaude/cli/review/` commands, each with per-caller switches.
- Findings flow: citations (findings-v2) and anchors (findings-v1) need one shared check or a documented mapping, in line with issues 1041 and 1043.
- The callers document and the cross-caller test change with the new caller routes.
- Reflect's stable contract (1.9.0) and its default engine behaviour are not changed by the shared panel layer (`SKILL.md`, section 4.3a).

## Dependencies

- Issue 1112 (Confidence Eval) before blind calibration moves to spec-panel (owner's list).
- Issue 1086 (gateway default) before baselines, so baselines run on the intended models.
- Issues 1041 and 1043: align on the shared citation check and the parser before building a spec-panel citation gate.
- Issue 487 and the existing `superclaude eval` harness (`src/superclaude/cli/eval/`): decide reuse for the eval suite.
- Live model runs for baselines and each change need the gateway models to be served; a model that is not served makes a run INVALID under the tier file's own eval rule (see Risks).

## Documentation Needs

- Update `docs/reference/review-panel-callers.md` (caller table, shared layer table, cross-caller test table).
- Update `src/superclaude/commands/spec-panel.md` and `src/superclaude/rules/prompts/document_review_loop_prompts.md` for any component spec-panel now switches on, then run `make sync-dev` and `make verify-sync`.
- Update `src/superclaude/skills/sc-reflect-protocol/SKILL.md` and its refs for any component reflect now takes from the shared layer; keep contract documentation consistent.
- A short per-caller configuration reference (which switches exist, their defaults per caller), placed next to the callers document.
- The eval suite's own readme: what is measured, how to run it, how to rebuild every reported figure.
- Do not hardcode `src/superclaude/...` paths in installed primitives; use the installed paths (project CLAUDE.md rule).

## Alternatives Considered

- Unify by copying text between the two callers (no shared code): rejected in the owner's goal, which asks for reuse with per-caller configuration; copies drift.
- Unify everything on the starting list without measuring: rejected by the owner's requirement for a full eval suite per change.
- Add the work to issue 992 or its children: not chosen; 992's close rule is fixed and this work is a follow-up, as issues 1040 to 1043 already are.
- Other unification shapes (for example one merged command for both callers): not known yet; this is what the brainstorm is for.

## Impact Analysis (Blast Radius, Integration Impact)

- Blast Radius: every `/sc:spec-panel` run, every `/sc:reflect` Tier 2 run (the `panel` engine), workflow Wave 4 (it calls reflect), cli-eval W2 (it calls spec-panel) and `/sc:design` once issue 603 lands (`docs/reference/review-panel-callers.md`, caller table). A per-caller default that differs from today's changes review behaviour for all of them.
- Integration Impact: `src/superclaude/commands/spec-panel.md`, `src/superclaude/rules/prompts/document_review_loop_prompts.md`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md` and refs, `src/superclaude/cli/review/` modules and data files, the callers document, `tests/review/` and `tests/skills/test_spec_panel_review_loop.py`, and the plugin mirror and `.claude/` copies (through `make sync-dev` and `make sync-plugin-repo`, never staged by hand).

## Risks & Mitigation

- A shared component helps one caller and hurts the other. Mitigation: per-caller switches and per-caller before-and-after results; a component stays off for a caller until its result is accepted.
- Eval results are not trusted (as in issue 890: recall counted non-blocking defects, a report could not be rebuilt). Mitigation: commit the scorer, the answer key and the score files; run baselines concurrently with the changes (issue 487 found stored baselines drift); record requested and observed model identity separately.
- A run is on the wrong or a substituted model. Mitigation: the tier file's own rule applies, "Eval scoring stops as INVALID for unserved, substituted or unknown served identity" (`src/superclaude/cli/review/data/review-tiers.default.json`, gateway environment note); run the environment as `gateway` (issue 1086).
- Reflect's contract or default engine is changed by accident. Mitigation: keep contract 1.9.0 fixtures and `tests/cli/reflect/` green; the callers document and the skill disagree today on the default engine (see draft-notes), so check the real default before any change.
- Two eval frameworks appear (issue 487 and this one). Mitigation: decide reuse in the design step.
- Cost of live model runs for baselines and each change. Mitigation: size the run count in the design step; this issue sets no number.
- Rework from open overlaps (1040, 1041, 1042, 1043). Mitigation: the overlap table above; check each issue's state when the design starts.

## Effort Estimate (hours) and Complexity

- Effort Estimate (hours): 80 (assumption; see draft-notes). Rough split: brainstorm and design about 16, shared components and per-caller configuration about 32, eval suite and baselines about 32.
- Complexity: complex, because it spans more than one subsystem (two callers, the shared review layer, the eval harness) and is over 16 hours (rubric in `~/.claude/skills/sc-issue-protocol/refs/claim.md`).

## Priority

Medium: a planned feature (trigger of the Medium row in the Priority rule set, `refs/create.md`); both callers work today and nothing is blocked on it.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:brainstorm`, then `/sc:design`, then `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`. Pull requests target `integration` and open only through `/sc:pr-submit --monitor 3` (project CLAUDE.md).

Steps, in order:

- Step 1 (`/sc:brainstorm`): Read `docs/reference/review-panel-callers.md`, issue 992's first comment, and the overlap table above. Take the owner's starting list as input, compare spec-panel and reflect component by component (`src/superclaude/commands/spec-panel.md`, `src/superclaude/rules/prompts/document_review_loop_prompts.md`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md` and refs, `src/superclaude/cli/review/`), and find every further opportunity. Record each starting item and each new one as kept, dropped or changed, with a reason. Output goes to the issue's task package; ask the owner for any choice the brainstorm cannot settle.
- Step 2 (`/sc:design`): For each surviving opportunity, design the shared implementation, the per-caller configuration (on or off, tunable values, each caller's default) and where the configuration lives. Design the eval suite in the same step: per-caller baseline set (inputs, models, repeats), the measures from Success Metrics, the order (baselines first, then each change on its own), reuse of `review-telemetry/1`, `src/superclaude/cli/eval/` and the issue 487 design. Settle the overlaps with issues 1040, 1041, 1042, 1043 and 974 before implementation.
- Step 3 (`/sc:workflow`): Turn the design into an ordered task plan, one pull request per change set, with the eval suite and baselines first. The plan states which items wait on issue 1112 and issue 1086.
- Step 4 (`/sc:implement`, eval suite and baselines first): Build the eval suite (under `src/superclaude/cli/eval/` or the location the design picks, with tests under `tests/`) and run the per-caller baselines for spec-panel and reflect on the `gateway` environment. Commit the scorer and the data needed to rebuild every figure.
- Step 5 (`/sc:implement`, one change set at a time): For each surviving unification, move the component into `src/superclaude/cli/review/` (or the shared prompt layer), add its per-caller switches, wire spec-panel (`spec-panel.md`, `document_review_loop_prompts.md`) and reflect (`SKILL.md`, refs) to it, keep each caller's default at today's behaviour, then run the eval suite for that change against its caller's baseline and record before and after for quality, cost, speed and reliability. Run `make sync-dev` and `make verify-sync` after editing `src/superclaude/` primitives.
- Step 6 (`/sc:implement`, closing): Update `docs/reference/review-panel-callers.md`, the per-caller configuration reference and the cross-caller test `tests/review/test_review_cross_caller.py`. Post the per-change results; the owner decides which defaults change.
- Step 7 (`/sc:pr-submit --monitor 3`): Open each pull request against `integration` with `/sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."`; stage `.dev/tasks` (always) and never `.claude/` copies.

## Test plan

- Tests to add or change: a test per shared component and per-caller switch under `tests/review/` (for example next to `tests/review/test_review_ledger.py` and `tests/review/test_review_verify_citations.py`), checking that off keeps today's behaviour for each caller and on applies the component; an extension of `tests/review/test_review_cross_caller.py` for the new routes; `tests/skills/test_spec_panel_review_loop.py` for spec-panel prompt changes; `tests/cli/reflect/` for reflect changes, with contract 1.9.0 fixtures unchanged. The eval suite itself gets self-tests (scorer on a fixed answer key, rebuild of a reported figure from committed data). Exact test names are set in the design step (assumption).
- Regression gate: `uv run pytest` (full suite), `make lint`, `make verify-sync`, and the existing review and reflect tests unchanged in outcome.
- How a reviewer verifies: run `uv run pytest tests/review/ tests/skills/test_spec_panel_review_loop.py tests/cli/reflect/ -q` and the callers-document test (`uv run pytest tests/review/test_review_cross_caller.py -q -rs`; a pass means all legs pass with none skipped); read the eval suite's per-caller report and check that every figure rebuilds from the committed data with one command, that each change has a before and after row per caller for quality, cost, speed and reliability, and that the caller defaults still match today's behaviour until the owner accepts a change.

<!-- sc:issue:create template=issue-feature-complex -->
