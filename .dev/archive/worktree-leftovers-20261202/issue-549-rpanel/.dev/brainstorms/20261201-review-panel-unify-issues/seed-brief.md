---
topic: "Best way to refactor, unify or recreate GitHub issues 549, 520 and 487 in IronbellyOrg/IronClaude into ONE parent issue for one re-usable Review Panel, with ordered sub-issues and test or eval gates at checkpoints"
domain: process
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-01T07:00:00Z
---

# Seed Brief: review-panel-unify-issues

## Problem Statement

The Review Panel work is spread over three open issues that overlap and contradict each other: #549 (programme tracker, process close rule), #520 (feature definition, six acceptance criteria) and #487 (an XL measurement framework, nothing built). Their bodies carry stale facts (contract 1.8.0, merge to `master`, cli-portify, a tasklist module), no plan exists (549 AC3), and nothing says which work runs first. Agents cannot claim the work safely, so one parent issue with ordered sub-issues and checkpoint gates is needed now.

## Known Context (dialogue answers, sourced from the six Task 1 reports in `.dev/issues/review-panel-unify/`)

- Current process: #549 tracks, #520 defines, #487 specifies a `superclaude lab` package; #550 is the only sub-issue (of 549). Status comments of 11-17, 11-24 and 12-01 found but did not restructure.
- Done: shared kernel `src/superclaude/cli/review/` (PRs #490, #498, #519, #582, #623); run-1/run-2 research and merge (status partial, PR #581); tasklist branch merged (PR #873); wonsol evidence (PR #886, confirm test missed bar, owner kept it); spec-panel variant outcomes (PR #940: stoprule keep-and-commit, diffgate fold, three retired; OQ-7 handed to "the #549 plan owner"); 520 AC2 escalation and four AC5 test behaviours; workflow Wave 4 records `reflect_*` and stays advisory (PR #903).
- Not built: unification plan; one shared finding model (spec-panel `findings-v1`+`review-ledger/1`, reflect shadow `findings-v2`+`review-panel/1`, stoprule sealed ledger); reflect `panel` engine (default `legacy`, `cli/reflect/` never imports `cli/review/`); workflow reaching the panel; cross-caller integration check; entry-point document; all of 487.
- Stale: contract is 1.9.0 (38 verdict tests); base branch `integration` (PR #824); cli-portify removed (#629); tasklist retired (#632/#633); `data/review-panel.default.json` gone; tier models now glm-5.4 / qwen4-max (#947).
- Affected people: coordinator and worker agents who claim work; the owner, who answers decisions.
- Owner answer 2026-12-01 (via coordinator): parent uses issue 921 Full template (body + decision-cards first comment); sub-issues use 921 Standard.

## Constraints

- Every gh call names `--repo IronbellyOrg/IronClaude`; never touch SuperClaude-Org.
- No code, commits, pushes or PRs in this task; GitHub writes only to 549, 520, 487 and new issues; no labels or assignees beyond the template.
- Decisions stay OPEN until the owner answers in chat; no agent may label an agent pick "decided".
- Sub-issues run one at a time in a fixed order; each states preconditions, base branch `integration`, how to verify the previous step, what not to touch.
- #487 has its own unanswered owner gate (headless-Claude backlog rule) and must not stall deterministic gates.
- Evidence already merged must be linked, not redone.

## Success Criteria

- One parent issue in 921 Full format exists; every sub-issue exists, is linked as a GitHub sub-issue, and is listed in execution order with dependencies.
- Each checkpoint sub-issue names its gate (command or eval) and what passes it.
- Every item of 549, 520 and 487 is mapped: done (with PR), moved to a sub-issue, kept separate, or dropped as stale with a reason.
- 549, 520 and 487 each get a comment linking the replacement; closed only if fully superseded.

## Open Questions (debate seeds)

- Recreate a new parent, or promote #549 (or #520) to parent and edit it in place?
- Is #487 a sub-issue of the parent, a sibling track linked as a dependency, or split (shared policy/telemetry pieces into the parent, `lab` engine left in 487)?
- Close 549 and 520 as fully superseded, or keep them open as sub-issues / historical records? What happens to #550 (keep as a sub-issue, re-parent)?
- Granularity: how many sub-issues (about 6 to 12), and where do decision-only steps (finding model, engine default) sit: as sub-issues or as parent decision cards?
- Which gates are deterministic (pytest, `panel_lint`, contract 1.9.0 fixtures, verdict tests) versus quality evals (blind scoring, concurrent baseline), and who hosts the quality eval if 487 stays blocked?
- Where does the 549 worktree closeout (13 `shadow-runs` commits, AC5/AC6) go?
- Ambiguity: domain is process, but the sub-issues are code work; proposals should keep both views.

## Enrichment Context

- Codebase enrichment: skipped (domain `process`, no `--codebase`). Code evidence comes from the six Task 1 reports, read against origin/integration `2eba2d81f` on 2026-12-01: `.dev/issues/review-panel-unify/issue-{549,520,487}-{pr-impact,cross-compare}.md`. Proposal agents must read those six files and the issue copies in `.dev/issues/review-panel-unify/task2/src/` (`issue-549.*`, `issue-520.*`, `issue-487.*`, `issue-550.*`, `issue-921.*`) before proposing.
- Research enrichment: skipped (no external framework named).
- Orders already proposed by Task 1 (inputs, not decisions): 549 cross-compare section 5 (9 sub-issues, finding model first, worktree closeout last, 487 separate); 520 cross-compare section 5 (make #549 the parent, 487 sibling, 10 items); 487 cross-compare section 5 (487 as its own measurement track under the parent, shared policy check and telemetry extension inside the core, engine and automation later).
