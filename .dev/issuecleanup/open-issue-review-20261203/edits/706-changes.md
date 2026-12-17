- Added the update block at the top | review of 2026-12-03
- Added #718 closed NOT_PLANNED 2026-12-02, owner-facing view work stays in #409 and #706, and no work-report entry needed (#795, #720 closed not planned) | issue 718 closing comment 2026-12-02; issues 795, 718 state CLOSED NOT_PLANNED
- Reworded the read-only Pick-up note and Done-when line: read-only holds for this issue unless replaced, but the dashboard is ruled two-way and writing waits for #727 | issue 726 comment 2026-11-22T19:14Z; issue 727 open
- Added the 2026-11-22 two-way ruling to "Owner rulings found" and marked item 7's direction as answered, with the scope still open | issue 726 comment 2026-11-22T19:14Z
- Items 1 and 2: added the sweep changes since the issue (907, 937, 945, 948, 1036) and that the JSON is still schema v1, and asked for a recheck of the missing dimensions | src/superclaude/cli/sweep/models.py:18 (JSON_SCHEMA_VERSION = 1); PRs 907, 937, 945, 948, 1036 as listed in the review
- Item 6 and "What was tried": replaced "only the 80-worker and 54-row fixtures exist" with what exists (base fixture 80 rows over 8 Runs, make_rows for 50/80/100 rows over 5/8/10 Runs, and the named edge-case fixtures) and asked for a mapping to the required grid | tests/observe/test_fixtures.py:89, tests/observe/test_fixtures.py:288-296; src/superclaude/cli/observe/fixtures/ (uneven, shared-unmapped, historical, duplicate-out-of-order, missing-fields, source-loss)
- Dropped the "(not yet merged when this was written)" note on the guides | PR 708 merged 2026-11-20
- Added a "Guide fixes left by #708" section naming the three still-open fixes with current lines, and added them to Done when | docs/user-guide/orchestrator-mode.md (child-worktree bullet, line 24 area); src/superclaude/core/WORKER-CONTRACT.md:49 (WC-11 parallel experiment); docs/user-guide/observer.md:47, :103, :123; src/superclaude/cli/observe/export.py:247-262 (record_path, write_atomic)
- Added a Related issues line (727, 726, 781) with what to coordinate, no merge or close decided | issues 727, 726 open; 781 named in the review, not opened by me
- Added "Open decisions for the owner" (items 1, 5, 7 and the read-only scope) | review recommended_changes and classify blockers
- Kept the whole original text of items 1 to 7, Test plan, Fix approach, Priority and the owner's wording otherwise; the original body has no template marker comments, so none were added or removed | /tmp/fu/edits/706-orig.md

not applied:
- "Split the three guide fixes into a separate small docs item": I did not create or propose a new issue; I marked them as a bounded first step inside this issue, as the review allowed ("or tick them as a bounded first PR"). The owner decides whether to split.
- "State which of the 5/8/10-orchestrator and 50/80/100-session cases are already covered": only partly applied. I verified that the generator and base fixture exist (tests/observe/test_fixtures.py:89, 288-296) but did not confirm which render tests use them, so the issue says the mapping is still to be done.
- Whether the sweep changes since 907 closed any of item 1's missing dimensions: not applied as a claim, because it is unverified; the issue asks for a recheck.
- Item 5 / Orca deep links: no change, still unverified.
- The 2026-11-24 backlog comment's statement that the no-write boundary stays "unless the owner explicitly replaces that contract": consistent with my wording; the later 2026-11-22 ruling is on 726 and was written before that review, so I treated it as the owner's current direction but kept the read-only boundary for this issue's own work until #727.

open decisions:
- Data source for the observer: sweep JSON with new dimensions in schema v1, sweep JSON v2, parse the sweep report, or keep the observer's own collection and document differences (item 1).
- Open a session from the view: use a supported Orca mechanism once verified, or disclose that it cannot (item 5).
- Item 7: navigation only or read-only recommendation text, and whether to show watcher state.
- Whether this issue's work stays read-only until #727's evaluation, or may prepare for two-way use.

title: keep
