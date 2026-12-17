> **Updated 2026-12-03 after a relevance review.** The need is still open and nothing in C6 is built. The plan files named below are now in the repository, so the "not pushed" notes were removed; the issue now names its blocker (#782) and states that the `refuse(argv)` list it checks against is not built anywhere yet, which is an open decision for the owner. The original text is in the issue history.

## What was tried
This is item C6 of the coordinator issue #716 (next release: the features of issue 655 that the current plan does not cover), split out so it can be built and tracked on its own. Issue 655 was split into its 14 sections and one analyst per section classified every design feature against the unification spec and its decision record; this item is one of the features that were found missing. Nothing in this item is built yet. #716 stays the umbrella issue: its closing review holds the build order, the phases and the open owner decisions.

## Relevant files and links
- Parent issue: #716 (this item is a sub-issue of it). Sister issues of the split: watcher #717, TUI dashboard #718. Source design: #655.
- Current plan (in the repository on `integration`): `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` (stages S0 to S17, Appendix B after PR 700), `.dev/brainstorms/20261120-pr686-unify/DECISIONS.md` (43 recorded decisions), `.dev/brainstorms/20261120-pr686-unify/debates/*/VERDICT.md`, `.dev/brainstorms/20261120-pr686-unify/spec/FOLLOW-UPS.md`.
- Per-section analysis with every row, status and evidence (in the repository on `integration`): `.dev/implement/reference-our-research-a-3463b8ef/sections/section-01.md` to `section-14.md`.
- Prerequisite: #782 (C1, the coordinator skill layout) must land first; until the `/sc:coordinator` skill file exists there is nothing to scan. Neither the skill (`sc-coordinator-protocol`) nor a `refuse(argv)` function exists on `integration` yet; the only `_refuse` there is a state-transition error in `src/superclaude/cli/issue_watch/record.py`.
- Related issues: #786 (C5, Orca Run lifecycle: coordinate the verbs it adds, such as the Run create and rebind calls, so they appear in the per-step lists); #801 (C20, limits and escalation rules: coordinate so its refusals use the same `refuse(argv)` list); #785 (C4, loading Orca's own orchestration skill at run time: the loaded skill must never widen the verb set). Rules already shipped as skill or document text (the post-merge finish rule and worktrees route, PR 1012; the peer-first read-only question rule WC-18, PR 1065; the project-scope rule, PR 1100) also call Orca verbs, so the per-step lists must cover them.
- Pull request 697 (closed unmerged revert of PR 682, replaced after PR 700 by PR 701) and the follow-up issues 698 and 699 come from the same review work.

## Done when
The item below is built, tested and checked against its own lines, or the owner records in chat that it is dropped. The text is copied unchanged from #716.

### C6. Each step names the Orca verbs it may call, checked against the refusal list (655 section 6; rows S06-F16)
  - What to build: Each step of the `/sc:coordinator` skill states the exact Orca verbs it may call, and the closed `refuse(argv)` list is checked against that set.
  - Done when: A test reads the skill text, extracts the Orca verbs per step, and fails if a step calls a verb that is not listed or one that `refuse(argv)` blocks. This needs #782 (the skill file) and the `refuse(argv)` list (see "Open decisions for the owner").
  - Related items (read together; the order is in the review at the end): C5
  - Research and debate results from our documents:
    - S06-F16: SPEC.md:498 (S14) "skill-text scan" is the closest existing check. the 655 section 6 analysis (`.dev/implement/reference-our-research-a-3463b8ef/sections/section-06.md`, row S06-F16) records that the design uses about 30 Orca verb forms and that none beyond four match a sweep template, which is why a per-step list matters (the `TRO:971-980` source it cites could not be resolved in the repository).
  - Watch out:
    - S06-F16: Keep the per-step list short enough to review; the list is also the surface the `refuse(argv)` tests must cover.


## Open decisions for the owner
- Who builds the closed `refuse(argv)` list? The plan defines it in FR-26 (`.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md:228`, with new tests `tests/coordinator/test_refuse_argv.py`), but no code or issue for it exists on `integration` that was found.
  - Option A: C6 builds the list and its per-pattern tests as part of this issue (size grows).
  - Option B: a separate issue owns FR-26 and C6 waits for it.
  - Option C: C6 first checks the per-step verbs against a plain allowed-verbs list, and the `refuse(argv)` check is added when FR-26 lands.

## Pick-up note
- Read the review at the end of #716 first: it holds the build order, the three phases and the owner decisions that gate this item. The related-item ids above (C numbers) refer to the sibling sub-issues of #716.
- The plan files named above are in the repository on `integration`; read them there.


