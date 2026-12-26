Issue 1673, part 02 of 8 (the claim pre-check experiment): write and test the collector. Deliver exactly two files: .dev/eval-workspaces/exp-claim-preflight/collect.py with the commands trial-unmerged, round1, derive, check-counts, check-labels, draw, round2 (design section 5.1), and .dev/eval-workspaces/exp-claim-preflight/test_collect.py. The collector is tested on made-up GitHub replies only; this part makes NO call to GitHub and calls no model (the first real collection is part 03). The part text with its seven acceptance checks and its failing-first tests (each test written and seen failing before the code) is .dev/issues/1673/sub-issues/02-collector.md. Full rules: .dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md (sections 2.2, 2.4 to 2.7, and D2 in section 7) and .dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md (sections 4 and 5.1). The record layouts, the seed 1673 and every fixed value come from the frozen analysis plan .dev/eval-workspaces/exp-claim-preflight/plan.md (section 8 and section 4); that plan is frozen and must not be edited in this part: a fault found in it is reported, not repaired. Constraints: the collector makes only read calls and every call names IronbellyOrg/IronClaude, any other target raises an error before a call is made; it changes no installed command, skill, agent or hook and nothing under src/superclaude; everything stays in .dev/eval-workspaces/exp-claim-preflight/ and .dev/tasks/; UV only (uv run pytest .dev/eval-workspaces/exp-claim-preflight/ -q must pass); no secret is printed or saved; no GitHub issue is created; no commit, push or pull request inside the plan's tasks (the worker does those afterwards).

## Regeneration after the first review

The first plan for this request (package `TASK-WF-issue1673Part02O-20261225-225351`) was reviewed on 2026-12-25 with the verdict FAIL (review report `.dev/reflect/pre-issue1673Part02O-20261225225807/REPORT.md`, 10 blocking and 10 medium findings). This plan replaces it. Short names: FROZEN is `.dev/eval-workspaces/exp-claim-preflight/plan.md`; T is the moment an issue was claimed; `raw/` is the folder of saved GitHub replies.

Blocking findings the new plan must fix:

- M1: the rebuild that ends `round2` must not erase the draw marks `scored` and `draw_order`. A plain `derive` and the rebuild of `round2` keep them, `round1` drops them, every `draw` run clears them first.
- M2: a failed or cut-off read must leave a saved record that `derive` can see; a rerun replaces the whole saved list; `derive` is tested on files the read function wrote.
- M3: when the list of claim comments is not shown complete, `round1` and `derive` both stop with an error and write no `cases.jsonl`.
- M4: every pull request open at T, and every pull request matched only by branch name, is found and gets a line in `prs.jsonl`; a pull request that cannot be read is flagged, never dropped.
- M5: a text that was never edited is told apart from an edit time that could not be read, without any edit of FROZEN.
- M6: the blockers open at T are computed from each blocking issue's own history; a failed history read sets the `blockers` flag.
- M7: with 30 or fewer wasted cases the draw takes all of them; `draw_order` is the position in the seeded order.
- M8: a presumed-good claim labelled wasted stops the draw while any candidate is unlabelled, whether or not that claim was drawn. No command is added that picks the 30 presumed-good claims to read; that gap is reported.
- M9: a rebuild never changes the collector's recorded fingerprint in `raw.sha256`; only the collection rounds record it.
- M10: the guard accepts only the collector's own fixed query texts and rejects `..` in a path.

Medium findings the new plan must not repeat:

- M11: test that a pull request merged after the cutoff is hidden from readers.
- M12: the collection date is saved under `raw/` for `derive`.
- M13: the local git read has an exact branch reference, whole-number matching, a failure rule and a test.
- M14: test that `round2` leaves the reader case files byte for byte unchanged.
- M15: the count groups of `check-counts` have a stated order of precedence.
- M16: one shared date filter (start date to cutoff) for claim comments.
- M17: the claim marker counts only as a whole line.
- M18: `read_seconds` holds only reads a live check would make.
- M19: the Block 7 text test asserts known first and last sentences.
- M20: the rerun rule of FROZEN (a rerun keeps the collection date and the claim list, and names the claims whose collected history changed) has a task.

Open items of the review, taken in where they cost little: a title change counts as an edit (M26); a reference from another repository is never read as this repository's (M27); a commit list is compared with the pull request's own commit count (M28).

## Revision 1

- Replaces package: TASK-WF-issue1673Part02O-20261225-233753 (archived under .dev/tasks/archive/TASK-WF-issue1673Part02O-20261225-233753/)
- Review report: .dev/reflect/pre-issue1673Part02O-20261225234403/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issue1673Part02O-20261226-002540 (archived under .dev/tasks/archive/TASK-WF-issue1673Part02O-20261226-002540/)
- Review report: .dev/reflect/re3-issue1673Part02O-20261226003146/review-3.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-issue1673Part02O-20261226-003219 (archived under .dev/tasks/archive/TASK-WF-issue1673Part02O-20261226-003219/)
- Review report: .dev/reflect/re4-issue1673Part02O-20261226003500/review-4.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
