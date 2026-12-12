# Pre-flight (Task 1), read-only commands, run 2026-12-12T01:29:12Z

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
0b8a5801d feat(pr-submit): hold the PR as a draft while review fixes run (#375) (#428)
ec1babd9b feat(pr-submit): re-sync a conflict that appears during the CI wait (#361) (#424)
2e6112b95 feat(pr-submit): merge conflict resolution (#305) (#378)
d4ac8a3d9 feat(pr-submit): handle Codex review threads like Augment (#337)
75d0d1e2c feat(codegraph): adopt codegraph in primitives; add /sc:impact and /sc:graph (#323) (#336)
2f10a0e1e feat: replace codebase-memory and Serena with codegraph (#323) (#329)
3d171809f fix(pr-submit): a push carries only the cycle's one fix commit
87518f8f8 fix(pr-submit): bind the checkout and push target to the PR head
2916e0627 fix(pr-submit): origin-first target, add --pr, drop dead hook refs and --yes
070399ebc feat(pr-submit): default to --monitor 3 and route every PR instruction through it
74ead4503 feat(pr-submit): support Cosmos review lifecycle
3ae238b17 chore: drop unused commands and sequential/magic/chrome-devtools MCPs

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
- origin/integration is 104 commits ahead of HEAD. `SKILL.md` changed there (bce0ba6ff `--frozen-head`, 79801d3ba, 90b52bab2); `scripts/set-draft-state.sh` and `merge_guard.py` did not. Any merge of origin/integration happens at the commit step, never in the middle of this plan; expect a text conflict in `SKILL.md` (Tasks 9) when it is merged.

## PR body notes (for the later /sc:pr-submit step)
- Issue 1153 has not landed; the shared PR-state read it plans is not in this change. This change keeps `GuardRead` as the one parsed read type, so the author of 1153 must make any new read type wrap or equal `GuardRead`.
- Release gates G4 and G5 (reviewer and CI behaviour on a draft and on a ready transition) stay unverified: the owner's disposable-pull-request probe was not run, and every probe cell of the three reviewer rows ships as `unknown` (the CI row's cells are `not applicable`).
- origin/integration moved ahead by 104 commits (including `SKILL.md` changes) while this work ran; the merge of integration into this branch happens at the commit step.
