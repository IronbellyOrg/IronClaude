---
topic: "Which of /sc:issue claim, /sc:reflect, or both should change so reflect can review a plan made from an issue using the issue's acceptance criteria, without requiring special terms in the issue; and how reflect's tier choice fits one centralized depth and complexity classification system (issues 923, 721, 930)"
domain: architecture
strategy: systematic
depth: deep
proposals_target: 3
handoff_target: none
created: 2026-12-01T04:40:00Z
issue: 899 (IronbellyOrg/IronClaude)
---

# Seed Brief: issue-899 reflect and acceptance criteria

## Problem Statement

`/sc:reflect --mode pre` (the plan checker) reads requirement IDs only in the forms `R-n`, `REQ-n`, `SPEC-n`, `T-n`. A plan made from a GitHub issue has none of these, and reflect is never handed the issue's acceptance criteria as such: it gets `source.md`, a snapshot of the claim summary (`.dev/issues/<N>/issue-summary.md`), which has no acceptance-criteria section. So reflect infers requirements from the summary prose (Pass 2), finds more inferred than parsed rows, sets `coverage_degraded: parsed-sparse`, and that flag forbids stopping at Tier 1. Plans from simple issues therefore get the slow Tier 2 panel review.

The task is a decision, not code: which side changes (claim, reflect, or both), with reasoning and evidence, answering six questions (see Open Questions), plus how reflect's tier choice fits the owner's single central depth and complexity classification system rather than adding a second rule. The same run then builds the decided change (parts that do not need issue 923's framework first).

## Known Context (verified by reading the files on 2026-12-01 on `origin/integration` 2eba2d81f)

Reflect side:
- `ID_REGEX = r"\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b"` at `src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md:211`; fenced code is skipped. Pass 1 is regex-only and authoritative; Pass 2 (inference, `coverage-mapping.md:32-42`, `SKILL.md:278`) already enumerates "acceptance criteria, constraint bullets, enumerated deliverables" as `INF-NNN` rows, each needing a verbatim quote and a `file:line`. Inferred rows are matched to tasks by a deterministic word-containment rule (threshold 0.6, best single task); parsed rows by exact token match. A tasklist line must contain the literal ID for an exact match.
- Step 1B.2b (`SKILL.md:284`): `inferred_count > parsed_count` sets `coverage_degraded: parsed-sparse`, a table-wide pre-filter on the tier rubric (`SKILL.md:432`): no STOP row may fire. Explicit pins `--tier 1`, `--depth quick`, `--no-escalate` override it with a WARN. Hard overrides (`SKILL.md:394-399`): `--depth quick` stops at Tier 1, `--depth deep` always goes to Tier 2.
- Rubric rows (`SKILL.md:418-428`): row 4 `S_domains >= 3`, row 5 `S_dev_density > 0.20`, row 6 calibrated confidence `C < 0.85` each escalate independently of the flag. `S_dev_density` for plans (UC-1) is unmapped requirement rows over total rows, using the union of parsed and inferred rows.
- Contract is 1.9.0. Evolution rules (`SKILL.md:992-1017`): minor = purely additive new fields; major = any rename, retype or semantic change (for example gate condition tightening); consumers must ignore unknown fields. A consumer map is in section 9.3.
- Tests: no test pins `ID_REGEX` or the parsed-sparse guard (per the issue; `tests/cli/eval/test_eval_id_regex.py` is about eval ids). Contract tests: `tests/cli/reflect/test_panel_contract_lint.py`, `test_shadow_skill_contract.py` with `fixtures/stable_contract_1_9_0_block.yaml.txt`, `test_verdict_mapping.py`. Eval workspace: `.dev/eval-workspaces/sc-reflect/`.

Claim and workflow side:
- Claim Wave 4 (`src/superclaude/skills/sc-issue-protocol/refs/claim.md:54-64`) has a worker write `issue-summary.md` from `templates/issue-summary.md`: what the issue asks, cheatsheet, type, complexity, hours, one `spec-route: design|brainstorm` line. The template has no acceptance-criteria section. The claim reads "a stated acceptance criterion" only to choose the `spec-route` line.
- Chains (`refs/chains.md:11-16`): simple feature = `/sc:workflow <S> --depth quick --handoff none` then `/sc:implement`; medium and complex feature = `/sc:brainstorm "<topic> @<S>"`, then `/sc:design`, then `/sc:workflow <design doc>`; simple bug = `/sc:troubleshoot --depth quick` then `/sc:implement` (no workflow, no reflect); complex bug = `/sc:troubleshoot --depth deep --fix` which offers a workflow package.
- Workflow Wave 4 (`src/superclaude/skills/sc-workflow-protocol/SKILL.md:91`) calls `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md`, "defaults for every other flag". Issue 898 (separate, running now in worktree issue-898) fixes depth propagation on that call. Do not edit that call here.

Evidence re-measured on disk on 2026-12-01 (the issue's own counts, 110 of 122 `parsed-sparse` and 114 in Tier 2 for 2026-11-26, cannot be reproduced because the issue does not say how a "distinct pre run" was counted; they are quoted as taken from the issue):
- 7,233 `tier_decision.yaml` files under `/home/coder/workspaces`; 430 sit in a pre-run layout (`reflect/pre` or `reflect-pre`); only 38 are distinct by content (the rest are copies across worktrees and eval fixtures). Of the 38: 14 `parsed-sparse`, 35 Tier 2. Only 2 are issue-derived (their `source.md` starts `# Summary: #<N> `): issue 915 and issue 926 plans in the issue-963 worktree. Both are `parsed-sparse` and Tier 2, and both also fire rule 4 or 5 on their own: `S_dev_density` 0.75 and 0.5745, calibrated confidence 0.58 and 0.68. So clearing the flag alone would not have given Tier 1 for either.
- The problem is wider than issues: plans whose specs label requirements `AC-0.4`, `P1/D1/FR-/ST-/OB-` or have 55 inferred and 0 labeled rows (for example `.dev/reflect/pre-TASK-WF-mergedRequiremen-20261126173757`, `pre-TASK-WF-scIssueClaimPipe-20261107-063237`) also show 0 parsed rows.
- Open issues: 145 open on 2026-12-01 (132 on 2026-11-26). By my classification: 56 have an `Acceptance Criteria` heading with checkbox items, 72 use `Done when`, 17 are neither (the issue reported 40, 76 and 16 of 132; the totals moved because 13 issues were added, and the exact rules for each shape are not recorded in the issue). Bug templates have Expected Behavior and Steps to Reproduce, no acceptance section.

Central classification direction (owner Clay, 30 Nov, on issues 923, 899, 898, 930, 721):
- One centralized depth and complexity classification system that every consumer uses. Issue 923 delivers a written scoring framework first (D1-a), where it lives is decided after its evaluation (D2-c, possibly its own skill other skills call), scripts first, a small LLM or the Jev decision model only if it beats the scripts baseline on a hand-labelled set (D3-c). Issue 721 (claim estimate and complexity, hours rule at `claim.md:66-72`), issue 930 (the `/sc:implement` size trigger; "`/sc:implement` must not score; one evaluator only") and issue 898 are consumers. Today complexity is decided in several unconnected places: the claim hours rubric, the GitHub Complexity field set from `--depth`, and reflect's own rubric.
- Reflect already has an input port for a depth word: `--depth quick|standard|deep` (hard overrides above). It does not yet have a way to receive criteria.

## Constraints

- No terms, labels or characters added to issues only to satisfy reflect (option D, labels in `/sc:issue --create`, is leaned against). The change must make the existing open issues work without any edit, in all three shapes (Acceptance Criteria heading, Done when heading, free-form).
- Reflect's matching loop stays deterministic (no LLM in matching); Pass 2 inference stays quote-pinned. Contract 1.9.0 follows the additive-only rule for minor bumps; a semantic change to `coverage_degraded` or `coverage_pct` is a major bump. Prefer new fields or sources over changing existing field meaning.
- Do not build issue 923's framework or a second scorer here; do not edit workflow's reflect call (issue 898). Anything that truly needs 923 first is filed as one linked build issue.
- Claim summaries are written by a model worker, so "copy the criteria" is not deterministic: prefer a deterministic extraction or a quote-pinned check.
- Source of truth is `src/superclaude/`; `.claude/` copies are never staged; installed primitives must not name `src/superclaude/` paths.

## Success Criteria

- A written `decision.md` in this directory names which of claim, reflect or both changes and why, compares options A to D (D with the reason it is or is not rejected), cites the re-measured and the taken-as-given counts, answers questions 1 to 6, states the contract bump kind, and states how reflect's tier choice uses the one central depth system (no second rule).
- The decision is concrete enough to build in the same run: files, tests, evals, and which parts wait for issue 923.
- Existing open issues in all three shapes yield a usable criteria input with no edit; bugs have a defined path.

## Open Questions

1. Where do acceptance criteria come from today (`/sc:issue --create` templates, written by a person, `/sc:brainstorm` output) and is that consistent enough to build a structured path on?
2. Which side owns the difference between issue shapes and reflect's input: claim normalizes into one fixed summary section, reflect learns issue shapes, both (claim owns issue shapes, reflect owns one document shape), or something else (for example a deterministic extraction script both call, or workflow carrying the criteria)?
3. Is the `parsed-sparse` Tier 2 pre-filter right at all for plans from issues, given both measured issue-derived runs also fire the density and confidence rows?
4. How are bugs handled (no acceptance section; simple bugs bypass workflow and reflect entirely)?
5. What changes in reflect's contract (bump kind), tests and evals?
6. How does the medium and complex path (brainstorm, design, workflow) carry the criteria into the plan reflect reads?
7. How does reflect's tier choice fit the one central depth and complexity system of issues 923, 721 and 930: what does reflect consume from it, what does reflect keep as its own review-risk rubric, and what must not be duplicated?
8. Which parts can be built now, and which need issue 923's framework first?

## Enrichment Context

Codebase enrichment ran through Augment code search plus direct reads (quality tier: primary); full notes in `enrichment/codebase-context.md`. Research enrichment was skipped under `--unattended` (research-deep is not run unattended; the topic names no outside library, so research-light was not routed). Key additions: plans whose specs use other label families (`AC-`, `P1/D1/FR-`) also reach 0 parsed rows, so the label gap is not issue-specific; one run (`scIssueClaimPipe`) reached 0.9107 union coverage with containment matching alone, so matching can work when tasks restate requirements; the claim skill already ships deterministic helper scripts under `src/superclaude/skills/sc-issue-protocol/scripts/`, and `src/superclaude/cli/issue_pipeline/` holds Python that already reads issue-shaped data.
