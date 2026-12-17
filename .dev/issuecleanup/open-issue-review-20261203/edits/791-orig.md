## What was tried
This is item C10 of the coordinator issue #716 (next release: the features of issue 655 that the current plan does not cover), split out so it can be built and tracked on its own. Issue 655 was split into its 14 sections and one analyst per section classified every design feature against the unification spec and its decision record; this item is one of the features that were found missing. Nothing in this item is built yet. #716 stays the umbrella issue: its closing review holds the build order, the phases and the open owner decisions.

## Relevant files and links
- Parent issue: #716 (this item is a sub-issue of it). Sister issues of the split: watcher #717, TUI dashboard #718. Source design: #655.
- Current plan (local files, not pushed): `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` (stages S0 to S17, Appendix B after PR 700), `.dev/brainstorms/20261120-pr686-unify/DECISIONS.md` (43 recorded decisions), `.dev/brainstorms/20261120-pr686-unify/debates/*/VERDICT.md`, `.dev/brainstorms/20261120-pr686-unify/spec/FOLLOW-UPS.md`.
- Per-section analysis with every row, status and evidence (local files, not pushed): `.dev/implement/reference-our-research-a-3463b8ef/sections/section-01.md` to `section-14.md`.
- Pull request 697 (closed unmerged revert of PR 682, replaced after PR 700 by PR 701) and the follow-up issues 698 and 699 come from the same review work.

## Done when
The item below is built, tested and checked against its own lines, or the owner records in chat that it is dropped. The text is copied unchanged from #716.

### C10. Worker check-in template and the hourly status pass (655 section 2, 3, 4, 8, 10; rows S03-F21, S04-F37, S02-F32, S08-F7, S10-F25)
  - What to build: The coordinator skill carries one check-in template used at each `--hourly` pass, id-only for GitHub data and written under the four typing rules.
  - Also in this item:
    - S04-F37: The coordinator sends each running worker an hourly status request from one template and reads the worker's answer from fixed fields.
    - S02-F32: `/sc:coordinator --hourly` runs a status check per running worker (Orca state, optional check-in, issue re-read) at a configurable interval, default hourly, Monday to Friday, and stops for a worker once its `worker_done` arrives.
    - S08-F7: Define the `/sc:coordinator --hourly` pass as a once-an-hour check of each running worker, Monday to Friday, with a configurable interval, that ends for a worker when its `worker_done` arrives.
    - S10-F25: For each running worker the coordinator runs one status check an hour (interval configurable), reading Orca state and the issue, Monday to Friday around the clock, and stops the check for a worker when that worker sends `worker_done`.
  - Done when: a test fills the template and the filled text contains no GitHub-sourced free text and is refused by `refuse(argv)` if the target terminal has unsent typing or output under 60 seconds old.
    - also: A test of the template shows the request carries only ids and fixed text (no GitHub text), and a worker answer missing a field is treated as no answer.
    - also: a fake clock test shows one check per running worker per interval on weekdays, none on Saturday or Sunday, and no check after `worker_done`.
  - Related items (read together; the order is in the review at the end): C8, C11, C12, C14, C25
  - Research and debate results from our documents:
    - S03-F21: `.dev/brainstorms/20261120-pr686-unify/debates/D15/VERDICT.md:96` "D12 | One supervised `worker-start` route: mailbox, one message handled once per id, check-ins, restart ... | Adopt with change" (the check-in itself is adopted; the template is not specified).
    - S04-F37: D15:98 "Reject approving permission prompts (WC:122, WC:137)"; SPEC:242 FR-40 "never interrupt a worker".
    - S02-F32: .dev/brainstorms/20261120-pr686-unify/spec/SPEC.md:229-242 (FR-27 to FR-40 name no worker check cadence); WC-16 allows one coordinator sweep per 5 minutes (D11 VERDICT.md:43).
  - Watch out:
    - S03-F21: the plan's rule against approving permission prompts (S03-F8) removes part of what 655's check-in does.
    - S04-F37: the status message is typed or sent into a worker's session, so it falls under FR-40's four typing rules and SEC-16 (no GitHub text in a typed line). 655 acceptance line 222 says the check-in includes "approvals"; that part is REJECTED (D15 D14). The "Monday to Friday, 24 hours" schedule in line 222 has no source in the plan ...


## Pick-up note
- Read the review at the end of #716 first: it holds the build order, the three phases and the owner decisions that gate this item. The related-item ids above (C numbers) refer to the sibling sub-issues of #716.
- The plan files named above are local files, not pushed; read them from a checkout that has them, or ask the owner.

