## What was tried
This is item W15 of the watcher issue #717 (the features of issue 655 that the current plan does not cover), split out so it can be built and tracked on its own. Issue 655 was split into its 14 sections and one analyst per section classified every design feature against the unification spec and its decision record; this item is one of the features that were found missing. Nothing in this item is built yet. #717 stays the umbrella issue: its closing review holds the build order, the phases and the open owner decisions.

## Relevant files and links
- Parent issue: #717 (this item is a sub-issue of it). Sister issues of the split: coordinator #716, TUI dashboard #718. Source design: #655.
- Current plan (local files, not pushed): `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` (stages S0 to S17, Appendix B after PR 700), `.dev/brainstorms/20261120-pr686-unify/DECISIONS.md` (43 recorded decisions), `.dev/brainstorms/20261120-pr686-unify/debates/*/VERDICT.md`, `.dev/brainstorms/20261120-pr686-unify/spec/FOLLOW-UPS.md`.
- Per-section analysis with every row, status and evidence (local files, not pushed): `.dev/implement/reference-our-research-a-3463b8ef/sections/section-01.md` to `section-14.md`.
- Pull request 697 (closed unmerged revert of PR 682, replaced after PR 700 by PR 701) and the follow-up issues 698 and 699 come from the same review work.

## Done when
The item below is built, tested and checked against its own lines, or the owner records in chat that it is dropped. The text is copied unchanged from #717.

### W15. Update the owner runbook to the unified design after the live test (655 section 13; rows S13-F22)
  - What to build: After the S17 live tests, update the owner runbook (`docs/designs/issue-watcher-setup.md` and the issue 442 runbook) to the unified design as run, with the real captured steps.
  - Done when: A merged PR changes the runbook text and the S17 record names the PR; a person can follow it to switch a repo on and off.
  - Research and debate results from our documents:
    - S13-F22: SPEC.md:69 "PR B (coordinator skill) and PR E (runbook rewrite) are unbuilt."
  - Watch out:
    - S13-F22: SPEC.md:569 gates PR E on the design amendment; it is not stated whether the plan keeps the name "PR E".


## Pick-up note
- Read the review at the end of #717 first: it holds the build order and the owner decisions that gate this item. The related-item ids above (W numbers) refer to the sibling sub-issues of #717.
- The plan files named above are local files, not pushed; read them from a checkout that has them, or ask the owner.

