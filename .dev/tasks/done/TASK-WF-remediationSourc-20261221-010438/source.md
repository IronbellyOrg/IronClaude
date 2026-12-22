# Remediation: Troubleshoot Report for issue 1051 (related-issue merge collapses identical comment recommendation lines)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1051/.dev/troubleshoot/bug-related-issue-merge-collapses-identical-20261220233429/REPORT.md

## Summary

Two judge replies that both recommend `comment on #2 instead` merge into one bare line in `related-issues.md`, and the validator accepts a reply whose recommendation names an issue that reply does not rule. The validator never reads the `## Recommendation` section (it tracks only the rulings and dependencies sections), and the merge flattens every reply's recommendation lines into one list, checks each target against the Overlap set of all replies combined, and keeps each phrase once, so how many replies named a target is never recorded. The owner ruled on 2026-12-20 that two comment recommendations that name the same existing issue count once, lead to one comment on that issue, and that the second agreement is recorded; the merge keeps its existing refusal of two identical complete replies. The fix binds each comment line to an Overlap ruling of its own reply in the validator, and makes the merge count the distinct replies that named each comment target and annotate a repeated comment line as `comment on #<M> instead (recommended by <N> replies)`. A count of 1 stays the bare phrase, and `post with the overlap stated` stays bare and deduplicated. Issue 1080 (quote retention) is out of scope. Repository: IronbellyOrg/IronClaude, base branch integration.

## Files

- `src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py` (read the Recommendation section; refuse a comment line whose target has no completed Overlap ruling in the same reply)
- `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py` (keep each reply's recommendation lines separate; count distinct replies per comment phrase; annotate a repeated comment line; update the module docstring)
- `src/superclaude/skills/sc-issue-protocol/refs/create.md` (edit only line 34, the Wave 1b paragraph, and line 109, the Contradiction prompt rule paragraph)
- `tests/skills/test_issue_build_shortlist.py` (add the two-reply regression and the merge cases)
- `tests/skills/test_issue_post_guards.py` (add the binding cases; give `_reply` an optional `recommendation` parameter)

## Acceptance

- REQ-1051001: the merge keeps the information needed to count each comment recommendation (distinct replies per target, recorded on the merged line) and the validator binds each comment target to an Overlap ruling in the same reply; when more than one distinct Overlap recommends a comment in an unattended run, the rule of `refs/create.md` still posts the new issue with every overlap stated.
- REQ-1051002: a two-reply regression test in `tests/skills/test_issue_build_shortlist.py` shows that identical comment recommendations do not lead to an incorrect single-comment decision: reply 1 rules #2 Overlap, reply 2 rules #3 Related, both recommend `comment on #2 instead`, and the merge returns no problem and exactly one line `comment on #2 instead (recommended by 2 replies)`; two Overlaps that each recommend their own comment still give two bare lines.
- REQ-1051003: a comment recommendation whose target has no completed Overlap ruling in its own reply is refused by the validator with the reason `the comment recommendation has no completed Overlap ruling for that issue`, for a target ruled Related, Blocks, Blocked by, Duplicate or None in that reply, for a target the reply does not rule, with and without the group members; a target ruled Overlap in that reply is accepted.
- The merge keeps its refusal of two identical complete replies (`merge: issue #2 has two rulings`, empty text) and never rejects a comment target that another reply ruled.
- The validator reads a recommendation line with the same normalisation as the merge (remove a leading `- `, strip backticks, asterisks and spaces; skip empty, `None` and `<!--` lines) and matches `comment on #(\d+) instead` at the start of the line, first target only, so a line ignored by the merge is ignored by the validator; lines such as `post with the overlap stated`, `None`, a capitalised line, the `<M>` placeholder and a mid-sentence mention are accepted; `comment on #7020 instead` binds to #7020, not #702.
- A parity test shows that, for the line shapes bare, bullet, backtick, bold and trailing reason, the validator refuses a line exactly when the merge would keep it for an Overlap that the reply does not rule.
- The merged file re-validates with `check.problems_of(text) == []` for merged output that holds an annotated comment line.
- `refs/create.md` states that the unit that counts is the distinct existing issue, that a trailing `(recommended by <N> replies)` only records that several replies named that issue and is never a count of Overlaps, that recommendations for two different issues are two, and that the validator refuses a comment line whose target the same reply does not rule Overlap.
- Edit only lines 34 and 109 of `refs/create.md`. Leave byte-identical every paragraph that contains the text `gh api` (lines 9, 20, 22, 115, 121 and 122), because `tests/skills/test_worker_contract.py` pins such paragraphs by exact text and is not on the allowed list. Keep the substrings pinned at `tests/skills/test_issue_create_kinds.py` lines 333 to 338 and the command strings pinned at `tests/skills/test_issue_protocol.py` lines 2093 to 2118.
- Existing tests keep passing: `tests/skills/test_issue_build_shortlist.py` lines 235, 260, 284 to 299 and 356, `tests/skills/test_issue_post_guards.py` lines 214 to 223, `tests/skills/test_issue_create_kinds.py` lines 333 to 338 and 728 to 732, and the whole of `tests/skills/test_issue_create_question_scenarios.py`, `tests/skills/test_issue_protocol.py`, `tests/skills/test_issue_judge_agents.py` and `tests/skills/test_worker_contract.py`.
- The change is limited to the files listed under Files; no change to `templates/related-issues.md`, `agents/issue-judge-t2.md` or any quote-retention behaviour.
- The regression gate named by the repository passes: `make test`, `make lint` and `make verify-sync` (run `make sync-dev` first; never stage anything under `.claude/`).
- Pipeline hardening proof, carried from the report: replay the two real command lines (`validate_related_issues.py --file --group --description` and `merge_related_issues.py --shortlist --out`) with `.dev/troubleshoot/bug-related-issue-merge-collapses-identical-20261220233429/cli_replay.py` after the fix and record that reply 2 now exits 1 with the new reason; write the near-miss and full-artifact fixtures listed in the report (positive, sibling negative, mixed whole reply, severity per consumer); run an independent review of the change by a session that did not write it before closing.
- No new lint or type errors introduced.

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1051/.dev/troubleshoot/bug-related-issue-merge-collapses-identical-20261220233429/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1051/.dev/troubleshoot/bug-related-issue-merge-collapses-identical-20261220233429/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1051/.dev/troubleshoot/bug-related-issue-merge-collapses-identical-20261220233429/tier2-quality-engineer-hypothesis.md
- Tier 1 card: /home/coder/workspaces/worktrees/IronClaude/issue-1051/.dev/troubleshoot/bug-related-issue-merge-collapses-identical-20261220233429/tier1-hypothesis.md
- Candidate fixes: /home/coder/workspaces/worktrees/IronClaude/issue-1051/.dev/troubleshoot/bug-related-issue-merge-collapses-identical-20261220233429/candidate-fixes.md
- Impact report (graph stale, floor only): /home/coder/workspaces/worktrees/IronClaude/issue-1051/.dev/troubleshoot/bug-related-issue-merge-collapses-identical-20261220233429/impact/impact.md
- Issue summary and acceptance criteria: /home/coder/workspaces/worktrees/IronClaude/issue-1051/.dev/issues/1051/issue-summary.md
- Owner counting ruling: /home/coder/workspaces/worktrees/IronClaude/issue-1051/.dev/issues/1051/claim-comment.md line 8

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: none
(Downstream stages must not re-green a blocked or advisory closure; spec section 5.4.)
Closure blockers: NOT PROVEN - failed hardening wave HC1 (positive witness on the command lines needs the fix), HC3 (fixtures not yet written), HC5 (independent review required, not yet performed). The plan above carries each as an acceptance item.

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261221-002154 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261221-002154/)
- Review report: .dev/reflect/pre-issue1051-20261221002429/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-remediationSourc-20261221-005924 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261221-005924/)
- Review report: .dev/reflect/pre-issue1051-20261221002429/re-review-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
