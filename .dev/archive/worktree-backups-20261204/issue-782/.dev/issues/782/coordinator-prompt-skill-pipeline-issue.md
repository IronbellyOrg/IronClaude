Coordinator: please file one new GitHub issue on IronbellyOrg/IronClaude by running this command through the Skill tool (only the coordinator writes to issues):

/sc:issue --create "Modular Skill Creation and Testing Pipeline" --mode feature

Material to use for the issue body (read both files first; copy them out of the issue 782 worktree if that worktree is removed before you start):

1. The owner's three phase text, verbatim, is in /home/coder/workspaces/worktrees/IronClaude/issue-782/.dev/issues/782/skill-pipeline-issue-brief.md. Use it as the body structure: Phase 1, Phase 2, Phase 3, and the closing two lines about default use and porting skills to IronbellyOrg/IronFlow. Do not reword the owner's rules; fix only obvious typos.
2. The context from the agent that built issue 782 (coordinator skill skeleton, pull request 1124, merged) is in /home/coder/workspaces/worktrees/IronClaude/issue-782/.dev/issues/782/skill-pipeline-context.md. Use it to write the Phase 1 brief: what the skeleton is, how it was made, the design decisions to keep, the review findings and the merge collision lessons, and the reuse leads for Phase 2 (all marked unverified). Link the evidence paths it lists that are tracked on integration (task package, reflect report, pull request 1124 summary).

Notes for filing:
- Phase 1 is a brief inside the issue, not a build task. Phase 2 and Phase 3 describe later sub-issues; do not create them now.
- The context file lists three open questions for the owner (where the wave list was decided, which KPIs matter most, where the process should live and what the complexity threshold is). Put them in the issue as open questions, not as decisions.
- No token or time baseline exists from issue 782. Say so in the issue; the Phase 2 scoring framework must define what to capture before any eval runs.
- Pick the tier and template for the issue as /sc:issue and the issue tier guide require; this is a multi-phase feature, so expect a higher tier than a simple one.
- Do not pass Orca link flags (--issue, --pr). Do not start a worker on the new issue; claiming it is a separate decision for the owner.
