reviewer: 2
persona: qa
model_class: opus
reviewer_model_self_report: claude-gw-tier1a (1M context gateway tier)
verdict: FAIL

## Findings
- R2-F1; Blocking (Decision); Task 6's last acceptance criterion requires the PR 1611 tests to stay "unchanged". That cannot hold for `test_a_protected_only_store_over_the_limit_warns_and_exits_as_before__w13`, which seeds tombstone 600 at the limit plus 1 byte and runs with a complete, empty discovery read. Compaction turns 600 into a row straight away, so the test's `saved > LIMIT` and `entries == before` checks both fail, and no task names this test for an update. I verified this on my own; it is the same defect as card F-01. Citations: plan:123 "with the pull request 1611 tests unchanged"; tests/issue_watch/test_cycle.py:10659 "exhausted=(600,), over=1"; :10667; :10669.
- R2-F2; Medium; Coverage gap: the REQ-821001 quote "Only `reset_entry` removes `abandoned`/`unknown`" (decision D-14) is missing from the coverage matrix and from the card's hand reading. The span rule dropped it. The plan removes tombstones from `entries` through `compact_store` and drops rows through eviction, but never says D-14 is replaced. Task 11 also forbids editing the design-doc lines that still state D-14. Citations: source.md:49; plan:68, :85, :189 "No other line of either document changes"; docs/designs/issue-watcher.md:486, :125.
- R2-F3; Note; Task 1's last acceptance criterion says its pytest list covers `dispatch.py`, but `tests/issue_watch/test_dispatch.py` is not in the list. `make test` in Task 11 would still catch a break. Citations: plan:41; tests/issue_watch/test_dispatch.py:15.

## Checked and sound
- I read the cited ranges and they match the plan: record.py:906, :916-920, :923-945, :948-974, :977-991; cycle.py:2150-2179; the test helpers `_seed` :3124, `_claimed_run` :6336 and `_w13_*` :10559/:10597/:10715/:10744.
- The other PR 1611 cycle tests (:10601, :10616, :10634, :10751, :10843, :10864) stay green. In each, the trim brings the store under the limit before compaction runs, or the tombstone's issue is still discovered.
- test_discover.py:61 and test_slo_helper.py:119 build `StoreDoc` with keyword arguments, so a new last field with a default does not break them. test_first_run, test_cli and test_audit pin no store schema, and test_audit.py:1009 loops over the two old keys only.
- The final gates are named (plan:25, :194), and `make test` covers both test folders. The `Depends on:` chains are correct.
- The brainstorm and design handoff files exist, so the spec route in source.md:15 was followed.

## Disagreements with the Tier 1 card
- F-02, confirm Medium: I verified the unnamed pins at test_record.py:46-55, :185, :205, :427, :459, :467, :483, :516, :566, :2464, :2469, :2475, :2499. Task 1's own pytest criterion catches them.
- F-06, confirm Medium: `_claimed_run` makes the claim at `_PENDING_AT` plus 1 minute (test_cycle.py:6338-6339), so the 30-day rule compacts nothing in the claimed pair. The tombstone pair still catches a `_candidates` hook in the wrong place.
- F-07, confirm Medium: no task writes gate logs to `./artifacts/`, and Task 12's criteria (plan:207-210) never check the test-results text.
- F-09, confirm Note.
- F-12, confirm Note. Task 11 does depend on Task 3, though only through Task 4 (plan:185, :81).
- F-13, confirm Note.
- F-15, regrade to Medium: where the completion record lives is a decision the spec gives to the owner (source.md:20). The plan makes it without saying so, and no handoff file records the owner's choice.


Not checked by this reviewer: whether `validate` accepts a claimed entry whose `consumed_at` is later than its `updated_at`, which Task 3 day-cap test needs.

## Calibration (blind, class sonnet, appended by the orchestrator)

calibrator_class: sonnet
citation_grounding: 0.88
coverage_completeness: 0.62
deviation_classification_clarity: 0.82
risk_surface_coverage: 0.80
recommendation_actionability: 0.68
C: 0.76
spot_checks: 12 checked, 10 held, 1 partly held (R2-F2: source.md:49 holds the quoted sentence, docs/designs/issue-watcher.md:486 and :125 hold the reset text but not the label "D-14"; Task 11 extends the T-13 row), 1 unverified.
notes: rules on 8 of the 15 Tier 1 findings only (F-03, F-04, F-05, F-08, F-10, F-11, F-14 are for the other reviewer); R2-F1 mixes severity and category in its grade; no finding names a concrete success check.
