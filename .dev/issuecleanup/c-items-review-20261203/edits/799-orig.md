## What was tried
This is item C18 of the coordinator issue #716 (next release: the features of issue 655 that the current plan does not cover), split out so it can be built and tracked on its own. Issue 655 was split into its 14 sections and one analyst per section classified every design feature against the unification spec and its decision record; this item is one of the features that were found missing. Nothing in this item is built yet. #716 stays the umbrella issue: its closing review holds the build order, the phases and the open owner decisions.

## Relevant files and links
- Parent issue: #716 (this item is a sub-issue of it). Sister issues of the split: watcher #717, TUI dashboard #718. Source design: #655.
- Current plan (local files, not pushed): `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` (stages S0 to S17, Appendix B after PR 700), `.dev/brainstorms/20261120-pr686-unify/DECISIONS.md` (43 recorded decisions), `.dev/brainstorms/20261120-pr686-unify/debates/*/VERDICT.md`, `.dev/brainstorms/20261120-pr686-unify/spec/FOLLOW-UPS.md`.
- Per-section analysis with every row, status and evidence (local files, not pushed): `.dev/implement/reference-our-research-a-3463b8ef/sections/section-01.md` to `section-14.md`.
- Pull request 697 (closed unmerged revert of PR 682, replaced after PR 700 by PR 701) and the follow-up issues 698 and 699 come from the same review work.

## Done when
The item below is built, tested and checked against its own lines, or the owner records in chat that it is dropped. The text is copied unchanged from #716.

### C18. Hand-back rounds: fresh branch in the reused worktree and named stops (655 section 2, 7; rows S02-F53, S07-F33, S07-F35)
  - What to build: For hand-back round n the coordinator starts the new worker on a fresh branch named `issue-<N>-r<n>` in the same worktree, only after the old worker is final and its terminal released.
  - Also in this item:
    - S07-F33: Start each hand-back round on a new branch `issue-<N>-r<n>` in the issue's existing worktree, with the start-time worktree check looking at tracked changes only.
    - S07-F35: Make `handback` return a named stop for a failed re-plan (`replan_failed`) and for an unusable worktree (`worktree_unusable`), as well as the three existing stops. The named stop is written as one line in the coordinator's run note and sent to the person in chat, no worker started. The exact lines are `HANDBACK STOPPED issue=<N> pr=<PR> round=<n> why=replan_failed: /sc:workflow --plan --remaining failed; no worker started` and `HANDBACK STOPPED issue=<N> pr=<PR> round=<n> why=worktree_unusable: the issue's worktree is missing or not clean; no worker started`.
  - Done when: a fixture second round shows a new branch with that name, the old branch untouched, and no second live worker in the worktree.
    - also: a test drives a round 2 and finds the branch name `issue-<N>-r2`, the same worktree path, and a start that passes with only untracked files present and is refused with tracked changes.
    - also: tests force a failing `--plan --remaining` call and a missing worktree, and each ends with the stop line in the run note and a message to the person, no worker started.
  - Related items (read together; the order is in the review at the end): C19
  - Research and debate results from our documents:
    - S02-F53: .dev/brainstorms/20261120-pr686-unify/debates/D07/VERDICT.md:77 `The worktree-sharing defect (INV-004) affects the claim procedure of Q26 ("no other unpushed commit")`.
    - S07-F33: DEC:331 "claim agents launch into the same `Coordinator` worktree as the standing coordinator, against 'one live agent per worktree'"; SPEC:235 FR-33 "first build enforces 1 until claim agents have their own worktree".
    - S07-F35: DEC:959 "Using `escalated` is not stated in Clay's design (line 616 says nothing is escalated for a hand-back), so this is a recommendation with checks."
  - Watch out:
    - S02-F53: UNVERIFIED that the guard looks only at tracked changes (655 claim; not found in the plan files read); FR-32 requires a branch and base check before a commit.
    - S07-F33: "The guard looks at tracked changes only" is UNVERIFIED (which guard check is meant is not stated; not found in our documents). Reuse of a worktree after `release-worker` interacts with the one-agent-per-worktree rule.
  - Note: owner ruling on 2026-12-03: the work report entry no longer exists (issues 720 and 795 closed not planned on 2026-12-02), so a failed hand-back round is recorded as a named stop line in the coordinator's run note and a chat message to the person, with no entry line and no GitHub write. The stop names `replan_failed` and `worktree_unusable` go into `WORKER-CONTRACT.md` when this item is built.


## Pick-up note
- Read the review at the end of #716 first: it holds the build order, the three phases and the owner decisions that gate this item. The related-item ids above (C numbers) refer to the sibling sub-issues of #716.
- The plan files named above are local files, not pushed; read them from a checkout that has them, or ask the owner.


