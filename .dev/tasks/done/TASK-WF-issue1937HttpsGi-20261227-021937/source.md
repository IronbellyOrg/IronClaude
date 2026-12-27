Issue 1937 (https://github.com/IronbellyOrg/IronClaude/issues/1937): the /sc:workflow plan review skips its Medium repair pass for the findings of a full-panel review, and its duplicate check drops distinct findings. What to change: (1) the Medium id reader in src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py reads only the last findings-v1 or findings-v2 fenced block of a report, so the Medium findings a full-panel /sc:reflect REPORT.md lists in prose are counted unreadable and never reach the Medium repair pass; make a full-panel review's Medium findings available to the repair pass without a hand step (either the full report carries the machine block, via src/superclaude/skills/sc-reflect-protocol/refs/report-template.md, or the merged card is read automatically), keeping report provenance and never counting one report twice; (2) the duplicate check there keeps one row per (anchor or plan citation key, category), so two different findings with different ids and claims that share a first plan citation and category lose one; keep distinct findings, and count repeated copies of the same finding once; (3) when findings cannot be read, the package contract (return-contract.yaml) records their count in a counted field and keeps them listed under unresolved, also when none is readable; (4) do not change the fix-cycle cap, do not repair Notes, do not change what counts as blocking. Why: recorded case 1, /home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/reflect/pre-plan01RunnerRege-20261226141749/REPORT.md lists ten Medium findings M8 to M17 in prose and /home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/tasks/done/TASK-WF-plan01RunnerRege-20261226-151411/return-contract.yaml lists them as not repaired (unreadable by medium-ids); recorded case 2, /home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/tasks/done/TASK-WF-plan01SessionRea-20261226-145800/return-contract.yaml records that the merged card was supplied by hand and that N16 was dropped as a duplicate of N12 (same first plan line and category). Which files: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py, src/superclaude/skills/sc-workflow-protocol/refs/remediation.md, possibly src/superclaude/skills/sc-reflect-protocol/refs/report-template.md and the reflect report checks, the matching plugins/superclaude copies, and tests/skills/test_workflow_remediation.py (tests first, each failing first: two Medium rows with the same plan location and category but different ids and claims are both returned; full-panel automatic input; repeated-source deduplication; missing or malformed card; unreadable count in the final contract; all-unreadable; keep the single-reviewer, stale-anchor, cycle-cap and blocking regression checks). Constraints: edit only under src/superclaude/ and tests/ (and the plugins/superclaude mirror the repository tests require), never .claude/ by hand (make sync-dev makes the copies); an installed primitive never tells an agent to read a src/superclaude/ path; no full make test without the coordinator's word; regression gate uv run pytest tests/skills/test_workflow_remediation.py, make lint, make verify-sync; the acceptance criteria of issue 1937 are the scope.

## Regeneration: findings of the first review

The first plan for this source (package TASK-WF-issue1937HttpsGi-20261227-001441) was reviewed once and is replaced whole. The review found 9 blocking findings and 1 Medium finding. That plan read the merged card of the debate step through a `merged_output_path:` line and saved a copy of the card with the placed package. The new plan drops that design: the review report itself carries the findings block (the first of the two ways point (1) above allows).

Blocking findings the new plan must fix:

- N1. The first plan's duplicate rule made the existing test `test_medium_ids_findings_v2_keys_on_the_citation_when_it_has_no_quote` fail (two rows that differ only by id, with the same claim, must still count once) while the plan said that existing tests pass unedited.
- N2. The card lookup depended on a `merged_output_path:` line and on a card directly inside `adversarial/`. Nothing made the review step write them that way, and the plan's own test supplied them itself.
- N3. The folder layout of an unattended review (`nested/adversarial-<n>/`) was left out, so such a review stayed unreadable.
- N4. When the ids of the card did not match the report and no stated count was read, the result was a silent zero. The stated count is read only from the one-line form of `finding_counts`.
- N5. The filter "the id occurs in the report" let through findings that the report had dropped or had graded lower.
- N6. On the route that changes nothing, the count was recorded but no `unresolved` line was written, and the case of an incomplete final review named no `mark` call.
- N7. The duplicate rule worked by position: it could drop a distinct older finding, and it had no definition of "the same finding".
- N8. A report passed twice added its stated count, its unreadable lines and its count gap once per occurrence.
- N9. A malformed row and a count gap were counted twice (9 stated, 8 readable and 1 malformed gave 10), and malformed lines were counted before the severity was known.

Medium finding, as text the new plan must not repeat:

- N10. `refs/remediation.md` quotes the sentence "The ten remediation fields are additive" from `refs/return-contract.md`. The first plan changed the count in `refs/return-contract.md` only and left the quote stale.

## Revision 1

- Replaces package: TASK-WF-issue1937HttpsGi-20261227-011318 (archived under .dev/tasks/archive/TASK-WF-issue1937HttpsGi-20261227-011318/)
- Review report: .dev/reflect/pre-issue1937-20261227012300/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issue1937HttpsGi-20261227-020917 (archived under .dev/tasks/archive/TASK-WF-issue1937HttpsGi-20261227-020917/)
- Review report: .dev/reflect/rereview-issue1937-20261227021520/card.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
