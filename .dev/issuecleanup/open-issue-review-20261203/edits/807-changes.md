- Added the "Updated 2026-12-03" block at the top | relevance review /tmp/fu/relevance/807.md
- Replaced "local files, not pushed" for the plan files and section analyses with "in the repository on integration" | `git ls-tree origin/integration` lists .dev/brainstorms/20261120-pr686-unify/spec/SPEC.md, DECISIONS.md, spec/FOLLOW-UPS.md, debates/D07/VERDICT.md and .dev/implement/reference-our-research-a-3463b8ef/sections/section-12.md and section-14.md
- Removed "not pushed" from the Pick-up note and pointed it at open decisions 2 and 4 | same listing
- Added a "Related issues" line naming #782, #785, #772, #954, #771 and #837 and what to coordinate | gh issue view: 782, 785, 772, 837 open; 954, 771 open; #716 comment 2026-12-02 (recorded by PR 1079) approves 782 and 785
- Marked S12-F18 as already covered by CI | .github/workflows/test.yml:106 (ruff format --check src/ tests/) and :123 (make verify-deps); .github/workflows/README.md:18,20; the "UNVERIFIED whether CI runs these" line replaced with the answer
- Marked S12-F20 as already built | .github/workflows/contract3-generator-constraint-lint.yml:6, :33 (check name Generator-Constraint Considered (Contract #3))
- Marked S12-F4 as already the routing rule, leaving one PR-template ledger line as the remainder | src/superclaude/core/HOW-WE-WORK.md:17 (level 3); .github/PULL_REQUEST_TEMPLATE.md has no ledger line (git grep -i ledger returned nothing)
- Added a note to S14-F1 that no /sc:coordinator file exists yet and that #782 and #785 own it; named docs/designs/issue-pipeline-fu1.md as the model | git ls-tree shows docs/designs/issue-pipeline-fu1.md; no coordinator skill file; #716 comment 2026-12-02
- Added a note to S14-F3 that it needs repositories outside this repo and an owner decision | classify/807.md [outside_repo]
- Added "(already enforced by the workflow above)" to the Contract #3 done-when line | contract3 workflow on origin/integration
- Added "Open decisions for the owner" (4 questions with options) | relevance recommended_action and unverified list
not applied:
- Remove S12-F18 and S12-F20 outright: not applied as removals, because the brief says not to drop a requirement; both are kept with a status line saying they are covered.
- Drop S12-F4 as a separate item: not applied as a drop, kept with the reduced remainder; the owner decides in open decision 1.
- Reword S14-F1 and S14-F3 without S14, S15, MC-1 to MC-12 and T1 to T13: not applied, because SPEC.md on integration still defines MC-1 to MC-12 and T13 (SPEC.md:210-290) and whether the plan was rolled back could not be verified; moved to open decisions 2 and 4.
- Keep the throwaway-repos part as its own small item: not applied (no splitting); raised as open decision 1 and 3.
- "Plan was rolled back": not stated in the text, not verifiable from origin/integration.
open decisions:
- Does C26 still apply as written (shrink, keep whole, or drop)?
- How should the S14 and S15 gate be worded now that the coordinator skill is #782 and the Orca guide load is #785?
- Are throwaway repositories in several organizations still wanted?
- Are MC-1 to MC-12 and T1 to T13 still the current checks?
title: keep
