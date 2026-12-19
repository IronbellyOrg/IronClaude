## What was tried
This is item C3 of the coordinator issue #716 (next release: the features of issue 655 that the current plan does not cover), split out so it can be built and tracked on its own. Issue 655 was split into its 14 sections and one analyst per section classified every design feature against the unification spec and its decision record; this item is one of the features that were found missing. Nothing in this item is built yet. #716 stays the umbrella issue: its closing review holds the build order, the phases and the open owner decisions.

## Relevant files and links
- Parent issue: #716 (this item is a sub-issue of it). Sister issues of the split: watcher #717, TUI dashboard #718. Source design: #655.
- Current plan (local files, not pushed): `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` (stages S0 to S17, Appendix B after PR 700), `.dev/brainstorms/20261120-pr686-unify/DECISIONS.md` (43 recorded decisions), `.dev/brainstorms/20261120-pr686-unify/debates/*/VERDICT.md`, `.dev/brainstorms/20261120-pr686-unify/spec/FOLLOW-UPS.md`.
- Per-section analysis with every row, status and evidence (local files, not pushed): `.dev/implement/reference-our-research-a-3463b8ef/sections/section-01.md` to `section-14.md`.
- Pull request 697 (closed unmerged revert of PR 682, replaced after PR 700 by PR 701) and the follow-up issues 698 and 699 come from the same review work.

## Done when
The item below is built, tested and checked against its own lines, or the owner records in chat that it is dropped. The text is copied unchanged from #716.

### C3. Return contract printed last (655 section 2, 4; rows S04-F11, S02-F55)
  - What to build: At the end of a run, the coordinator prints one machine-readable return contract that says what was done, what is left and what waits on a person.
  - Also in this item:
    - S02-F55: The coordinator skill prints a fixed return contract (issue, PR, outcome, round, escalations, Run id) when an issue's workflow ends.
  - Done when: A run on a throwaway issue ends with a contract whose fields a test parses; a run that stops early still prints one.
    - also: a fixture run ends with a return contract that a test parses with every required field present.
  - Related items (read together; the order is in the review at the end): C1, C19
  - Research and debate results from our documents:
    - S02-F55: .dev/brainstorms/20261120-pr686-unify/techref/ISSUE-TO-WORK-PIPELINE-TECHNICAL-REFERENCE.md:1016 (the claim skill `SKILL.md` carries a return contract at `:105-150`, the pattern 655 follows).
  - Watch out:
    - S04-F11: SPEC:228 (FR-26) already sets "one JSON contract" for the verbs; a builder should decide whether the return contract is the same schema (UNVERIFIED; the plan does not say).


## Pick-up note
- Read the review at the end of #716 first: it holds the build order, the three phases and the owner decisions that gate this item. The related-item ids above (C numbers) refer to the sibling sub-issues of #716.
- The plan files named above are local files, not pushed; read them from a checkout that has them, or ask the owner.
