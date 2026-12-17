## What was tried
This is item C21 of the coordinator issue #716 (next release: the features of issue 655 that the current plan does not cover), split out so it can be built and tracked on its own. Issue 655 was split into its 14 sections and one analyst per section classified every design feature against the unification spec and its decision record; this item is one of the features that were found missing. Nothing in this item is built yet. #716 stays the umbrella issue: its closing review holds the build order, the phases and the open owner decisions.

## Relevant files and links
- Parent issue: #716 (this item is a sub-issue of it). Sister issues of the split: watcher #717, TUI dashboard #718. Source design: #655.
- Current plan (local files, not pushed): `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` (stages S0 to S17, Appendix B after PR 700), `.dev/brainstorms/20261120-pr686-unify/DECISIONS.md` (43 recorded decisions), `.dev/brainstorms/20261120-pr686-unify/debates/*/VERDICT.md`, `.dev/brainstorms/20261120-pr686-unify/spec/FOLLOW-UPS.md`.
- Per-section analysis with every row, status and evidence (local files, not pushed): `.dev/implement/reference-our-research-a-3463b8ef/sections/section-01.md` to `section-14.md`.
- Pull request 697 (closed unmerged revert of PR 682, replaced after PR 700 by PR 701) and the follow-up issues 698 and 699 come from the same review work.

## Done when
The item below is built, tested and checked against its own lines, or the owner records in chat that it is dropped. The text is copied unchanged from #716.

### C21. Text hygiene: no em or en dashes and no secrets in what the coordinator writes (655 section 10; rows S10-F18)
  - **Edited 2026-12-02:** report entries are removed from this item. The `superclaude orchestrator report-entry` command will not be built: #795 (C14) was closed as not planned on 2026-12-02, and #720 (restore the work report skill) was closed as not planned the same day. The original text named `report-entry` and `escalate`; neither command exists today.
  - What to build: Every text the coordinator writes for a person (escalations, handoff prompts, PR and issue text) is checked for em dashes, en dashes and for secret-like strings, and a failing text is fixed or masked before it is sent.
  - Done when: a test feeds each path the coordinator uses to send text to a person a text with an em dash, an en dash and a token-shaped string, and each is rejected or masked with a visible marker, while a normal sentence passes.
  - Claimant, find the real write paths first: before building, list the commands or functions through which the coordinator actually writes escalations, handoff prompts, PR text and issue text on `integration` (for example the `superclaude issue-pipeline` commands), and name them in this issue. Put the check where those paths converge, not in a new `report-entry` command. If a planned verb such as `escalate` is still not built, test the path that does exist and say so.
  - Research and debate results from our documents:
    - S10-F18: DEC:198 "A debate subagent printed the local Orca auth token into its own transcript" (a real secret leak in this very work); QG2:18 "A style failure is logged, never a block" (OD-4 fail open for naming).
  - Watch out:
    - S10-F18: a secret scan must not itself print the secret into a log; per OD-4 a fail-open mask keeps "the original match ... in the action log", which would store the secret, so secrets need fail-closed with no logging of the match (opposite to the naming rule). False positives on dash scans are low, on secret scans high (the U54 ...


## Pick-up note
- Read the review at the end of #716 first: it holds the build order, the three phases and the owner decisions that gate this item. The related-item ids above (C numbers) refer to the sibling sub-issues of #716.
- The plan files named above are local files, not pushed; read them from a checkout that has them, or ask the owner.
- Do not wait for or build `report-entry`: #795 is closed as not planned. Closeout's own entry step is being dropped in #1088.


