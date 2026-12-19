> **Updated 2026-12-03 after a relevance review.** The plan files this issue named are in the repository after all (on the integration branch), so the "local files, not pushed" notes were removed. The issue now states its dependency on #782 and ties the "Run id" and "escalations" fields to the current rules, and the open schema question is listed as a decision for the owner. The original text is in the issue history.

## What was tried
This is item C3 of the coordinator issue #716 (next release: the features of issue 655 that the current plan does not cover), split out so it can be built and tracked on its own. Issue 655 was split into its 14 sections and one analyst per section classified every design feature against the unification spec and its decision record; this item is one of the features that were found missing. Nothing in this item is built yet. #716 stays the umbrella issue: its closing review holds the build order, the phases and the open owner decisions.

## Relevant files and links
- Parent issue: #716 (this item is a sub-issue of it). Sister issues of the split: watcher #717, TUI dashboard #718. Source design: #655.
- Plan (pushed, on the integration branch): `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` (stages S0 to S17, Appendix B after PR 700), `.dev/brainstorms/20261120-pr686-unify/DECISIONS.md` (43 recorded decisions), `.dev/brainstorms/20261120-pr686-unify/debates/*/VERDICT.md`, `.dev/brainstorms/20261120-pr686-unify/spec/FOLLOW-UPS.md`.
- Per-section analysis with every row, status and evidence (pushed): `.dev/implement/reference-our-research-a-3463b8ef/sections/section-01.md` to `section-14.md`. This item reads sections 2 and 4 (`section-02.md`, `section-04.md`).
- Round 2 findings for this issue: `.dev/issuecleanup/b/1/784/findings.md` (PR 860; permalink in the first comment of this issue).
- Pull request 697 (closed unmerged revert of PR 682, replaced after PR 700 by PR 701) and the follow-up issues 698 and 699 come from the same review work.

## Depends on
- #782 (C1, the coordinator skill layout). The return contract is the last step of the coordinator skill, so build this item after #782. The owner has answered that #782 and #785 go ahead (PRs 1079 and 1106, issue 716 comment of slot S4).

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
    - S04-F11: SPEC:228 (FR-26) already sets "one JSON contract" for the verbs; a builder should decide whether the return contract is the same schema (see "Open decisions for the owner" below).

### Field meaning (current rules)
- **Run id:** the id of the one Orca Run the coordinator holds, as read from Orca (never from a handoff or a brief). See the Run rule in `src/superclaude/core/WORKER-CONTRACT.md` (one Run per project; exact closeout Task title, PR 988).
- **escalations:** the items that wait on a person, one sentence each, in the same way as the `escalations` list of the `/sc:closeout` result (`docs/designs/sc-closeout.md`, section 3.3). A person answers in chat or by a dashboard response, or through the coordinator relay.
- **Style:** follow the closeout result (one block printed last, also after a stop; `docs/designs/sc-closeout.md:193`) and the claim return contract (`docs/designs/sc-issue-claim-pipeline-flag.md`, section 10). A "not done" hand-back from the closeout route (issue 771) feeds the `outcome` field.

## Related issues
- #782 (C1): the skill this step belongs to; build order above.
- #800 (C19, settle each worker): listed as related; coordinate so the contract reports the settled state of each worker.
- #954 (keep each worker's return contract before its worktree is removed): that is the worker side; this item is the coordinator's own final print. Coordinate so the two do not define the same fields twice.
- #771 (closeout wiring into the coordinator finish): its "not done" hand-back is an input to the `outcome` field.

## Open decisions for the owner
1. Should the coordinator's return contract use the same schema as the verbs' one JSON contract (FR-26 in `SPEC.md`), or be a separate block in the style of the closeout and claim results? Options: (a) same JSON schema as FR-26; (b) a separate YAML block like `/sc:closeout`; (c) a separate block that the FR-26 verbs can also print. If the owner does not answer, the builder proposes one in the plan of the #782 chain and records it there.

## Pick-up note
- Read the review at the end of #716 first: it holds the build order, the three phases and the owner decisions that gate this item. The related-item ids above (C numbers) refer to the sibling sub-issues of #716.
- The plan files named above are in the repository on the integration branch; read them from there.

