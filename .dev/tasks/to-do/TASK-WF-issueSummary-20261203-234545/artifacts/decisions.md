# Owner decisions for issue 823 (Task 1 record)

Recorded 2026-12-04. Each answer below was relayed by the coordinator into this session (channel: coordinator relay, in chat). Nothing here was invented. Task 1 of the plan read this file and completed it on 2026-12-04.

## Decision 1: which file is "the issue 442 runbook"

Owner's answer (relayed 2026-12-04, coordinator relay): the runbook is `docs/designs/issue-watcher-setup.md` only. Confirmed: issue 442 is a closed test-gap issue about launch-level guard observations, and no other runbook file exists in `docs/designs` on `integration`.

Result: names the file this plan already edits, so the first stop rule does not fire.

## Decision 2: how the section 14.1 versus 17 contradiction is settled

Owner's answer (relayed 2026-12-04, coordinator relay): option A, keep automatic switch-on; the live-test record stays an owner check.

decision-2-option: a

## Decision 3: whether the plan keeps the name "PR E"

Not the owner's own words: the coordinator decided it, under the owner's standing rule that the coordinator decides small low-risk items (relayed 2026-12-04, coordinator relay, in the `/sc:implement` invocation): "drop the name 'PR E'; call this work 'the issue 823 runbook rewrite'."

Result: Task 9 uses the name "the issue 823 runbook rewrite" for the live-test record line, which fits the form "Runbook rewrite for issue 823: pull request <number>". Decision 3 never blocks.

## Issue 774 split

Read on 2026-12-04 with `gh issue view 774 --repo IronbellyOrg/IronClaude` (read only). State: OPEN, last updated 2026-12-03T13:40:50Z. Title: "[FEATURE] Docs refresh for the issue watcher and coordinator: stale statements and one contradiction in the worker contract".

Does it still claim the section 14.1 and 17 lines of `docs/designs/issue-watcher-setup.md`? No. It names the contradiction in its item A.6 but defers the rewrite to this work. Quotes from its body:
- Out of Scope: "The runbook rewrite after the live test, already planned in #717, item W15. The overlap is the contradiction between sections 14.1 and 17 of `docs/designs/issue-watcher-setup.md`. We suggest W15 owns that rewrite and this issue owns the other lines."
- Acceptance criterion: "The setup-guide contradiction is linked to #717, item W15, without taking over its runbook rewrite."
- Components Affected: "`docs/designs/issue-watcher-setup.md`: overlap reference for #717 W15, not a runbook rewrite here."

So this plan owns the section 14.1 and 17 lines. No open pull request touches `docs/designs/issue-watcher-setup.md`, `docs/designs/issue-watcher-live-test.md` or `docs/designs/issue-watcher.md` (checked 2026-12-04 across all open pull requests).

Note for Task 7 (a possible overlap, not a claim): issue 774 plans text changes to `docs/designs/issue-watcher.md` (line 3 status header, line 15 cadence), `docs/designs/issue-watcher-zero-setup-coder-handoff.md` (lines 13 and 23) and `docs/designs/issue-watcher-status-pipelines.md`. Task 7 edits citations in some of the same files. The line sets differ except line 3 of `docs/designs/issue-watcher.md`, so whichever lands second may need a merge.

## Design-amendment gate (SPEC.md line 569)

Owner's answer (relayed 2026-12-04, coordinator relay): "No longer binds". Context given to the owner before the answer: the amendment is the one to `docs/designs/orchestrator.md` (SPEC.md lines 325, 389, 569); pull request 700 (merged 2026-11-20) deleted that file, and no amendment pull request exists on `IronbellyOrg/IronClaude`. The gate is cleared by the owner's words, not by a merged amendment.

## Stop-rule check (Task 1)

- Decision 1 names `docs/designs/issue-watcher-setup.md`: no stop.
- The machine line is `a`, not unanswered: no stop.
- Issue 774 does not claim the 14.1 or 17 lines: no stop.
- The design-amendment gate is answered "No longer binds": no stop.
- Decision 3 is recorded and never blocks.
