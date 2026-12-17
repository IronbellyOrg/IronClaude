# Summary: #799 Coordinator C18: hand-back rounds, fresh branch and named stops

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/799
- Type: feature
- Complexity: simple (rubric: `refs/claim.md`; one contract area, up to 4 hours)
- Effort estimate: 4 hours
- spec-route: design — The reduced issue gives exact stop lines, branch naming and one contract-test acceptance criterion.
- Plan sources: No dedicated implementation plan found by the scout. Use the updated issue and `.dev/issuecleanup/c-items-review-20261203/799.md` for kept scope. Historical tracked references: `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md`, `DECISIONS.md` in the same brainstorm, and `.dev/implement/reference-our-research-a-3463b8ef/sections/section-02.md` and `section-07.md`. The #790 plan explicitly defers #799.

## What the issue asks for

Extend the existing Not-done duty, keeping the same idle agent in the same worktree and starting no new worker or Task. Tell that agent to start round n on a fresh `issue-<N>-r<n>` branch from the current base, leaving the merged branch untouched; reject tracked changes while allowing untracked files alone. Name failed worktree checks `worktree_unusable` and the agent's failed or blocked re-plan `replan_failed`, record each exact issue-specified `HANDBACK STOPPED` line in the run note and tell the person in chat, without an entry or GitHub write. One contract test pins both stop lines and the branch clause; a live second-round fixture is explicitly dropped.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md` | Not-done duty owns the instruction, checks and run-note behavior. |
| `tests/skills/test_worker_contract.py` | Existing phrase/mutation tests protect no-new-worker and hand-back limits; add the one requested contract check. |
| `src/superclaude/skills/sc-closeout-protocol/refs/result.md` | Defines remaining-work data passed into the duty. |
| `src/superclaude/skills/sc-closeout-protocol/templates/result.md` | Existing `issue.handback`, remaining criteria and hand-back text. |
| `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` | Round context already exists; do not replace the same-agent path with a new worker. |
| #771 / PR #1125; #800 | A5 is now merged, so do not wait for its switch; coordinate with terminal settlement so the same agent stays available. |

## Analysis

None: the accuracy check found the kept issue scope current, so no analysis ran. Correct historical “not pushed” wording and the review's pre-A5 timing when reusing them; neither changes this build. Static verification only; no tests or live hand-back run.
