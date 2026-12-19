## What was tried
This is item C14 of the coordinator issue #716 (next release: the features of issue 655 that the current plan does not cover), split out so it can be built and tracked on its own. Issue 655 was split into its 14 sections and one analyst per section classified every design feature against the unification spec and its decision record; this item is one of the features that were found missing. Nothing in this item is built yet. #716 stays the umbrella issue: its closing review holds the build order, the phases and the open owner decisions.

## Relevant files and links
- Parent issue: #716 (this item is a sub-issue of it). Sister issues of the split: watcher #717, TUI dashboard #718. Source design: #655.
- Current plan (local files, not pushed): `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` (stages S0 to S17, Appendix B after PR 700), `.dev/brainstorms/20261120-pr686-unify/DECISIONS.md` (43 recorded decisions), `.dev/brainstorms/20261120-pr686-unify/debates/*/VERDICT.md`, `.dev/brainstorms/20261120-pr686-unify/spec/FOLLOW-UPS.md`.
- Per-section analysis with every row, status and evidence (local files, not pushed): `.dev/implement/reference-our-research-a-3463b8ef/sections/section-01.md` to `section-14.md`.
- Pull request 697 (closed unmerged revert of PR 682, replaced after PR 700 by PR 701) and the follow-up issues 698 and 699 come from the same review work.

## Done when
The item below is built, tested and checked against its own lines, or the owner records in chat that it is dropped. The text is copied unchanged from #716.

### C14. Report entry: content, milestones-only updates, removal at close (655 section 2, 4, 7, 8; rows S02-F19, S04-F33, S07-F8, S08-F11)
  - What to build: `report-entry` creates an entry at claim, updates it only at named milestones, and removes it when the issue closes; the entry carries assignee, coordinator and worker links (or "no live session" with the reason) and a last-update time.
  - Also in this item:
    - S04-F33: `report-entry` writes the five fields into each entry through the template, and the owner's allowlist names which of them the dashboard may show.
    - S07-F8: Call `report-entry` at claim and at a fixed list of milestones only, and never on a worker message, a CI change or an hourly timer for a waiting green PR.
    - S08-F11: Have `report-entry` write an issue entry at claim, update it only at a named list of milestones (plan done, blocked or asking, PR opened, review rounds, PR ready, merged) and remove it at close.
  - Done when: a fixture run of claim, plan done, PR opened, merged, closed leaves exactly one entry file that changes only at those milestones and is gone after close.
    - also: An entry file for a test issue holds the five fields; the observer shows exactly the allowlisted ones.
    - also: a test drives a worker through the milestones and a stream of chatter and counts entry writes: exactly one per milestone.
    - also (added 2026-12-02, the contract `/sc:closeout` reads): `superclaude orchestrator report-entry --key <key> --closed` prints `moved`, `already_closed` or `no_entry` as its first word and exits 0 (`docs/designs/sc-closeout.md` lines 375 and 631, open question U1). Until this exists, every closeout reports the entry step as `surface_absent`.
    - also (added 2026-12-02): this item creates the `superclaude orchestrator` command group that holds `report-entry`. The group does not exist on integration today: `superclaude orchestrator --help` answers "No such command 'orchestrator'". No other open issue builds it.
  - Research and debate results from our documents:
    - S02-F19: .dev/brainstorms/20261120-pr686-unify/spec/SPEC.md:778 `FR-45, FR-46, FR-48 | change the report skill | blocked until the skill is restored (they stay requirements)`; D11 VERDICT.md:89 `their format needs one owner and a fixed schema`.
    - S04-F33: SPEC:263 "Show observer entry fields only from an owner-named allowlist, never `recommend` or `suggested` (model-written ...)".
    - S08-F11: SPEC.md:778 "FR-45, FR-46, FR-48 ... blocked until the skill is restored (they stay requirements)". SPEC.md:786 "Decide whether to restore the PR 684 skill (`agent-work-report`) from the archive branch".
  - Watch out:
    - S02-F19: entry files must hold only `session_id` for session facts (FR-46), so worker "links" must be derived from `session_id` at render time, not stored.
    - S04-F33: `recommend` and `suggested` are model-written and never shown (FR-80); keep them out of the template. FR-46 stores only `session_id`, so a "session link" is built at read time, not stored.


## Pick-up note
- Read the review at the end of #716 first: it holds the build order, the three phases and the owner decisions that gate this item. The related-item ids above (C numbers) refer to the sibling sub-issues of #716.
- The plan files named above are local files, not pushed; read them from a checkout that has them, or ask the owner.


