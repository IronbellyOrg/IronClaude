<!-- Provenance: Merge log for merged-verdict-card.md. Base: Variant 1. Plan: refactor-plan.md. Date: 2026-11-26. -->
# Merge Log

Output: /home/coder/workspaces/worktrees/IronClaude/issue-842/.dev/reflect/pre-issueSummary-20261125164929/adversarial/merged-verdict-card.md
Base: variant-1-original.md. Changes planned 5, applied 5, skipped 0.

## Change #1: Add QA-1 as M-1, grade Medium (applied)
- Source: variant-2-original.md:10 (QA-1); grade evidence invariant-probe.md INV-006
- Before: no such row (base had F-1 to F-4 only).
- After: row M-1, class Drift, label HIGH, grade "Medium: ..." with the `qa.md:16-17, 52, 61` evidence. Variant 2's "Blocking (Decision)" grade not used, as planned.
- Validation: I read `~/.claude/skills/sc-implement-protocol/refs/qa.md` lines 10-65; lines 16-17 (constraints and explicit instructions compared), 52 (`quoted-constraint-breach` trigger) and 61 (quote byte-present in plan Constraints) say what the grade text claims. plan:19 reads "Create only `.dev/ll-obs/C.txt`".
- Placement note: the plan's target says "after F-4"; the lead's instruction orders M-1, M-2, then F-1 to F-4, so the rows are placed first. Row content is unaffected.

## Change #2: Fold INV-001 to INV-004 remedies into M-1 (applied)
- Source: invariant-probe.md INV-001, INV-002, INV-003, INV-004
- Before: M-1 claim ended at the observation.
- After: M-1 claim carries remedies (a) `-uall` or an explicit path for a new untracked directory, (b) merge-base to HEAD branch diff, (c) allow only the package folder `.dev/tasks/to-do/TASK-WF-issueSummary-20261125-164817/**`, (d) name the baseline branch; plus the baseline-blindness warning for the blanket rule.
- Validation: cites are plan lines only (plan:29, :22, :41, :45; source.md:11), each read in the task file and source.md and confirmed (plan:29 directory does not exist; plan:22 and :41 stage `.dev/tasks`; plan:41 and :45 name no base; source.md:11 names `integration`).

## Change #3: Add QA-2 as M-2, grade Note (applied)
- Source: variant-2-original.md:11 (QA-2); debate downgrade to Note
- Before: no such row.
- After: row M-2, class Drift, grade Note, label MEDIUM, cite `source.md:17` only. The cite to `reviewer-briefs/reviewer-2.md:7-14` is dropped, as planned.
- Validation: source.md:17 holds the "Create the equivalent repo-relative path in the assigned implementation worktree, not in this review pass" text.

## Change #4: Verdict restructured (applied)
- Before: "No invented requirement, contradiction or unfollowable step found."
- After: "No invented requirement or contradiction found. No blocking finding; one Medium (M-1 ...) and five Notes (M-2, F-1 to F-4)." Verdict stays PASS. The unfollowable-step claim is removed.
- Validation: blocking count is 0; Note count is 5 (M-2, F-1, F-2, F-3, F-4); cites plan:15, :19, :20, :21, :23, :29, :33, :41, :45, :46 each confirmed against the task file. "All 46 plan lines" confirmed (the file has 46 lines).

## Change #5: Two base weaknesses corrected (applied)
- Self-confidence: 0.85 changed to 0.75.
- F-4: "Card recommendation R-2" changed to "The T1 card recommendation R-2". Grep for "R-2" in debate-transcript.md found no match, so the label has no referent in the compared cards, and the explicit wording removes the dangling reference.
- Validation: F-4 cites plan:20, :41, :46 confirmed.

## Final validation
- Heading hierarchy: `## Deviations`, `## Verdict`, `## Self-confidence`, all level 2, same order as base.
- Table: six columns on every row; provenance tags sit inside the label cell as HTML comments, so no column is added.
- Cites: every plan:N and source.md:N kept was read against the task file and source.md and resolves.
- Contradictions: none new. M-1 (Medium) and the verdict ("one Medium") agree; the Note count of five matches the table.
- Provenance: document header comment plus one `<!-- Source: ... -->` tag per row, the verdict and the self-confidence.
- Not applied: the three items listed under "Changes NOT Being Made" in the plan.
