<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Feature Summary

Establish a modular process for building and testing complex skill pipelines, using the coordinator skeleton as the first case. Start with a Phase 1 brief here, then evaluate simple placeholders and reusable primitives before full component designs.

## Problem Statement

Complex skills need a repeatable way to compare quality and consistency against time and token use before adding implementation detail. The coordinator skeleton's creation exposed review gaps and conflicting ownership of shared files.

## User Story

As a skill creator, I want a measured, modular creation process so that I can reuse suitable existing primitives and keep more detailed components only when they improve results enough to justify their cost.

## Proposed Solution

The owner's phase text follows verbatim.

Phase 1 - Review the process and brainstorming that happened to create the skeleton we have for the coordinator skill and create the brief for this Phase in the issue as Phase 1

### Phase 1 brief

**What was built.** Issue #782 and merged PR #1124 produced the `sc-coordinator-protocol` skeleton and `/sc:coordinator`: wave 0 is built from #785 and waves 1 to 9 are eight-line scaffolds. The context names `src/superclaude/skills/sc-coordinator-protocol/` and `src/superclaude/commands/coordinator.md` as final files. Those paths are not present in this checkout, so consult the merged changes when beginning work. The issue 782 worktree may be removed; its local issue summary, PR summary and monitor log are not tracked according to the context.

**Process, in order.** The session did not conduct the brainstorm: it drew the layout from `sc-closeout-protocol` and stage S14 / decision D08 in the local unification spec. `/sc:workflow` made a nine-task plan. `/sc:reflect --mode pre` reviewed it with two reviewers, a blind calibrator and evidence validator; a surgical revision fixed three Medium findings and re-review passed. `/sc:implement` ran one task at a time with snapshots, fresh task reviews, a whole-package review and archive. `/sc:pr-submit --monitor 3` requested Augment and Codex reviews, verified and fixed findings, pushed, replied and resolved, retriggered reviews and waited for CI. A collision followed when #785 merged first and created the same files.

**Design decisions to keep.** Use a file and wave table, load refs only at the relevant wave, and create output templates as incomplete stubs first. Check file tables, wave refs, writing-wave templates and error codes in both directions. Use checker functions with negative tests that break copies of the skill. Put activation in the command file. Mark scaffolds and unbuilt commands clearly. Incomplete outputs should retain headings and a completion marker so interrupted work remains readable.

**Review rounds.** Plan review found a wrong named test, a missing check that a writing wave names its template, and an ambiguous entry prefix. Final review 1 found a command wrongly marked built. PR review round 1 found two Medium problems: usage output appeared before skill activation, and trigger text contradicted other places about script invocation. A Low finding, not fixed, was the missing developer guide update to the never-as-worker list.

**What went wrong.** Issues #782 and #785 independently created shared skill, command and routing-test files; a heading test conflicted with the wave-table design. The resolution kept #785's step and code and changed its test. Give shared files one owner and land the layout before the filling work, or make filling work target table rows. A launch guard prevented a force push after rebase, requiring a person to merge integration; the builder's lesson was to integrate early and avoid rebasing a pushed branch in that environment. The builder disclosed hand edits after final review rather than reopening the task, inline PR diagnosis instead of `/sc:troubleshoot`, four test folders instead of `make test`, and an unrelated wide-run test failure that passed alone. Augment did not finish on the final head within ten minutes.

**Measurement.** No token or time baseline exists from issue #782. The context gives rough clock estimates, not measured run timings; it records no per-wave wall time, token usage or run-to-run variance. Define collection before the first evaluation.

**Reuse leads, not yet evaluated.** The original session used `/sc:workflow`, `/sc:reflect`, `/sc:implement`, `/sc:pr-submit`, `/sc:impact`, and the evidence-validator, confidence-calibrator and reflect-reviewer agents. Candidate coordinator integrations include `/sc:closeout`, `/sc:issue`, `/sc:sweep`, `sc-review-ledger`, `sc-spec-panel-stoprule`, `/sc:troubleshoot` and `sc-adversarial-protocol`. Eval leads include `/sc:cli-eval`, `superclaude eval`, the eval-suite-author, eval-docs-loader and eval-run-reporter agents, and `.dev/eval-workspaces/`. Check worker contract WC-8 and WC-13 and the never-as-worker list before reuse.

**Open questions, not decisions.**
1. Where were the wave names and the 0 to 9 list decided, and are they final enough for V.0 placeholders?
2. Which coordinator measures matter most: correct hand-offs, no unapproved merge, time to next action, token cost, or others?
3. Should the process be a new skill, a section in HOW-WE-WORK, or both, and what complexity threshold applies?

Phase 2 (Phase 1 is the Skeleton)
- Next step is to take the skeleton and complete each wave as a V.0 placeholder.  V.0 means that what would be a detailed command/ref/skill is first created as a single line that encompasses everything that wave intends to do.  
- The goal is to be able to run the full pipeline relying 100% on the reasoning and inference of the model before we layer on complexity through refs, scripts, templates or commands
- Once done we create a scoring framework and evals and run it 10-15 times and score the quality and consistency results against time/tokens consumed
 -- A standardized scoring framework to evaluate and score the runs must be brainstormed and designed as a critical component before any evaluations take place
- Next we fan out with parallel agents to invoke sc:analyze and evaluate the skeleton and its components against all available skills/commands/agents/primitives in the Ironclaude and determine where we can insert other skills or primitives directly in lieu of building anything else.   Not copy and modify but call the other primitives directly, with the option of modifying them slightly with options/flags to make them more relevant in this pipeline.  This can include other skills/commands/agents or engines like Review Panel that might warrant re-architecting this skill if it is deemed valuable enough of a component that meets a threshold of overlap and compatibility in terms of functoinality and intent 
- If there are candidates, a quick brainstorm is invoked to propose 2 implementation strategiees to replace a component of the skeleton that are speced, designed and then implemented
 -- Explore if shadow run, as a tool, can be used to test the 2 proposals in a single eval run, if not then a duplicate skeleton is created and run in parallel to eval both proposed pipelines with the re-used component and compared against the base run and the best proposed implementation wins. 
 -- If the re-used component delivers better consistent results at a positive ROI against additional token/time, then it is kept, if not then it is discarded
- This is repeated for all components where an existing primitive is deemed a candidate for re-use
- If no re-use candidates are found then the v.0 version is considered complete and is used as a baseline for all future evals.

Phase 3 
- sub-issues are created for the design and implementation of v.1 versions of all of the waves/components.  These are the actual intended full designs
-- One a time, each v.0 component(excluding accepted re-used components from Phase 2), is replaced wiht it's v.1 version and the eval suite is run on the whole pipeline to determine the impact and cost of that v.1 .
- If the ROI is negligable or negative then the design is refactored and tested again, up to 3 times, until a threshhold of improvement is met along the KPI's most important to the skill/pipeline
 -- If the ROI does not improve then the design is discarded, the findings and evals are kept, summarized and given to a new brainstorm agent, running --depth deep this time and the process repeats
- If on the 2nd brainstorm there is no improvement to the ROI then the v.0 is kept as the accepted component/wave


- This should be the default process for all new skill creation where the complexity is above a threshold that warrants multiple components or primitives working together in a pipeline.  
- This can also be the process to evaluate existing skills that we port over to IronbellyOrg/Ironflow

**Shadow-run check.** The inspected `/sc:reflect` shadow mode adds panel telemetry beside an authoritative legacy review; it is not shown to execute two alternative skill pipelines in one evaluation. The `shadow-model-combos` experiment compared model combinations through separately launched runs, not two pipeline variants in one run. Whether another shadow tool supports the requested comparison remains unverified. Investigate before choosing between that tool and the owner's parallel duplicate-skeleton fallback.

Phase 2 and Phase 3 sub-issues are not created yet.

## Acceptance Criteria

- [ ] Phase 1 brief records the process, decisions, reviews, setbacks, unverified reuse leads, absent baseline and open questions.
- [ ] The owner's Phase 2 and Phase 3 rules remain intact, including the scoring framework before evaluations, reuse comparisons, fallback and retry rules.
- [ ] Phase 2 and Phase 3 sub-issues are not created as part of this draft.

## Out of Scope

Creating Phase 2 or Phase 3 sub-issues now. Phase 1 is a brief, not a build task.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/skills/sc-coordinator-protocol/` and `src/superclaude/commands/coordinator.md`: named in the builder's context, absent in this checkout; inspect the merged PR before implementation.
- `src/superclaude/commands/cli-eval.md` and `src/superclaude/cli/eval/commands.py`: suite authoring and evaluation execution entry points.
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md`: existing review shadow mode, which records panel telemetry alongside legacy review.
- `.dev/eval-workspaces/shadow-model-combos/PLAN.md` and `FINDINGS.md`: previous model-combination experiment, separate runs and descriptive results.
- Quick analysis used Glob, Grep and Read; codegraph lookup and Auggie MCP tools were unavailable. Codegraph: index_state=fresh, checked_at=2026-12-03T15:33:12Z; degraded: graph:unlisted (CLI status only; no MCP lookup access).

## Related Issues/PRs

- #782 and #1124: coordinator skeleton; #785: wave 0 and overlapping files.
- Possible related work, not confirmed duplicates: #531 shadow run module, #487 reusable spec-task eval framework, #550 tasklist experiment designs, #920 model combinations, #924 automated eval pipeline, #992 reusable review panel, #1115 shared review panel, #290 skill change process, #716 coordinator follow-up, #917 decide skill, and #520 centralized review panel.

## Priority

Medium: Planned feature, the Medium trigger in the priority rules.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration (assumption: use the project's development PR base; check the current base before planning).

Commands, in order: `/sc:brainstorm` to settle the open process and scoring design, `/sc:workflow` to plan the approved scope, `/sc:implement` to implement it, then `/sc:pr-submit --monitor 3` for review. Assumption: these later commands apply only after the Phase 1 brief and the owner's decisions; do not create sub-issues now.

Steps, in order:

- Step 1: Preserve this Phase 1 brief and resolve the open questions; inspect the merged #1124 coordinator files because this checkout lacks the named directory.
- Step 2: Design the scoring framework before any evals, using `src/superclaude/commands/cli-eval.md` and `src/superclaude/cli/eval/` as existing leads; define quality, consistency, time and token measurements.
- Step 3: In later approved work, follow the owner's Phase 2 and Phase 3 sequence, inspect `src/superclaude/skills/sc-reflect-protocol/SKILL.md` and the shadow experiment before choosing a comparison method, and use direct primitive calls where suitable.

## Test plan

- Tests to add or change: Assumption: once the chosen implementation and scoring schema exist, add focused checks alongside `tests/cli/eval/test_eval_run.py` for the chosen eval integration and coordinator skill contract tests for placeholder and template rules; exact test names depend on the design.
- Regression gate: Run `make test`, `make lint`, and `make verify-sync` after implementation.
- How a reviewer verifies: Read this brief against the owner text, confirm the three questions remain open and no sub-issues have been created, then review the scoring design and results of the focused checks and regression gate. Assumption: the focused test command is `uv run pytest tests/cli/eval/test_eval_run.py -v` if that integration is changed; a passing run and passing gates are required.

<!-- sc:issue:create template=issue-feature-simple -->
