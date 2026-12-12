# Pre-flight (Task 1), read-only commands, run 2026-12-12T01:42:27Z

## git fetch origin
exit=0

## git log origin/integration --oneline -- <script> <SKILL.md> <merge_guard.py>
79801d3ba docs(pr-submit): correct the frozen-head CI-wait and fallback-offer claims (issue 1276)
bce0ba6ff feat(pr-submit): add --frozen-head for pull requests whose head must not change
90b52bab2 fix(workflow): address PR 1214 review findings (#1147)
26e1ad822 Merge remote-tracking branch 'origin/integration' into ironbelly/issue-1147
3621637cc fix(workflow): gate plan packages before publish (#1147)
2852873e4 feat(pr-submit): raise the default Review Repair rounds to 4 and the hard cap to 6
4ab620d1f fix(pr-submit): name an Augment review whose status marker is unreadable instead of polling silently (#382, #456) (#499)
ed6074c47 fix(mcp): accept the LiteLLM proxy tool names alongside the direct names (#454) (#458)

## per file, newest 3 commits on origin/integration
- src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh
0b8a5801d feat(pr-submit): hold the PR as a draft while review fixes run (#375) (#428)
- src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
79801d3ba docs(pr-submit): correct the frozen-head CI-wait and fallback-offer claims (issue 1276)
bce0ba6ff feat(pr-submit): add --frozen-head for pull requests whose head must not change
90b52bab2 fix(workflow): address PR 1214 review findings (#1147)
- src/superclaude/pr_submit/merge_guard.py
0b8a5801d feat(pr-submit): hold the PR as a draft while review fixes run (#375) (#428)

## commits on origin/integration not in HEAD (count)
104

## gh issue view (read-only)
- issue 1153
{"state":"OPEN","title":"[BUG] /sc:pr-submit must check the pull request is still open before every remediation push"}
- issue 956
{"state":"OPEN","title":"[BUG] Automated PR descriptions bypass the repository template and omit its checklist"}
- issue 618
{"state":"OPEN","title":"Make IronClaude's ruff version follow the Coder image pin instead of its own"}

## Findings (written by the executor from the output above)
- Issue 1153 (shared pull-request state read): OPEN, not landed. `src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh` and `src/superclaude/pr_submit/merge_guard.py` each last changed on origin/integration in 0b8a5801d (issue 375, the original guard), so `--read` and the parsed read type (`GuardRead`) did NOT change on origin/integration. The plan builds on the existing `--read` and `GuardRead`.
- Issue 956: OPEN, not landed. Issue 618: OPEN, not landed.
- `SKILL.md` changed on origin/integration after the branch point (the newest commits above: `--frozen-head`, issue 1276, the 1147 workflow gate); the script and `merge_guard.py` did not. Any merge of origin/integration happens at the commit step, never in the middle of this plan; expect a text conflict in `SKILL.md` (Task 9). The coordinator handles it at commit time.

## PR body notes
- Issue 1153 has not landed; the shared PR-state read it plans is not in this change. This change keeps `GuardRead` as the one parsed read type, so the author of 1153 must make any new read type wrap or equal `GuardRead`.
- Release gates G4 and G5 (reviewer and CI behaviour on a draft and on a ready transition) stay unverified: the owner's disposable-pull-request probe was not run, and every probe cell of the three reviewer rows ships as `unknown` (the CI row's two cells are `not applicable`).
- origin/integration is ahead of this branch (see the count above) and changed `SKILL.md`; the merge of integration into this branch happens at the commit step.
