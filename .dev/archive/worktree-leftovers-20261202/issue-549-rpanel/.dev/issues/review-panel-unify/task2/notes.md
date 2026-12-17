# Task 2 working notes (task_e0874da52008)

## Inputs read
- Six Task 1 reports in `.dev/issues/review-panel-unify/` (all present, read 2026-12-01).
- Issues 549, 520, 487, 550, 921 with comments: copies in `task2/src/`.

## Owner answers received through the coordinator
- 2026-12-01: template choice A. Parent uses issue 921 Full (body + decision-cards first comment); each sub-issue uses 921 Standard; rule 10 mechanics (copy to temp file, fill, `gh issue create --repo IronbellyOrg/IronClaude --body-file`).

- 2026-12-01: issue 550 answer A. Move 550 under the new parent (remove from 549's sub-issue list, add to the parent's). Do not edit 550's body or comment on 550. Record the move in result.md.

## Brainstorm
Output dir: `.dev/brainstorms/20261201-review-panel-unify-issues/` (seed-brief.md; adversarial/merged-output.md; adversarial/adversarial/ holds variants and process artifacts).
Result: convergence 0.96, base Variant A, brainstorm PASS, adversarial partial (five HIGH invariants resolved in the refactor plan r3). Carried out as recorded in `task2/result.md`.

## Execution plan

### GitHub API facts checked 2026-12-01 (read-only + docs)
- #550 id `6392138041`, parent today #549 (`gh api repos/IronbellyOrg/IronClaude/issues/550 --jq .parent_issue_url`); 549 has 1 sub-issue.
- Sub-issues (docs.github.com/en/rest/issues/sub-issues): add `POST /repos/{o}/{r}/issues/{parent}/sub_issues` body `sub_issue_id` (the child's numeric id, not its number), optional `replace_parent`; remove `DELETE /repos/{o}/{r}/issues/{parent}/sub_issue` body `sub_issue_id`; reorder `PATCH .../sub_issues/priority` with `after_id`/`before_id`.
- Blocked-by (docs.github.com/en/rest/issues/issue-dependencies): add `POST /repos/{o}/{r}/issues/{n}/dependencies/blocked_by` body `issue_id` (integer); remove `DELETE .../blocked_by/{issue_id}`. Endpoint answers for #550 (0 edges). `/sc:issue --claim` stops with E-BLOCKED on open blocked-by links (per diff-analysis A-005, `~/.claude/commands/sc/issue.md` line 16).
### Steps executed (2026-12-01)
Write order from merged-requirements.md "Write order", executed: parent #992; cards comment; RP-1 to RP-14 (#997, #998, #1000 to #1011) with sub-issue links and blocked-by chain (`filed/create-child.sh`); #550 moved; bodies and cards edited to real numbers (`filed/subst.sed`); pointer comments on #549, #520, #487 read back; #520 closed as not planned. Full record: `task2/result.md`.
