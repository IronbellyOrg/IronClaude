argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=30 of=31 truncated=no
raw: .dev/evidence/TASK-WF-part10C3Pilot-20261227-221332/t1-red-unreadable-20261227T223419Z-2a6e78ac.log sha256=2a6e78acdf95dbc9bd069968db8c9e383189c02b9b65e4b03d7814ff995250ae bytes=1957 lines=31 redactions=0
@@ raw 2-31 sha256=434c170a57467f071bde4981a12f628f52270179217ec290155d5dbfdcc24c09
=================================== FAILURES ===================================
________ test_an_unreadable_reply_without_an_identifier_stops_the_pilot ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:223: in test_an_unreadable_reply_without_an_identifier_stops_the_pilot
    assert command(tree, brain) == 1
E   assert 0 == 1
E    +  where 0 = command(<test_freeze.Tree object at 0x74a01a77b950>, <test_pilot.Pilot object at 0x74a01a77b410>)
----------------------------- Captured stdout call -----------------------------
planned calls: 8, at most 11; worst case: 66
----------------------------- Captured stderr call -----------------------------
2026-01-01T00:00:00Z start A-p1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start A-p2-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p2-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start fixed-fixed-r1-fixed-1-a1 slot=1
2026-01-01T00:00:00Z end fixed-fixed-r1-fixed-1-a1 valid
2026-01-01T00:00:00Z start A-p1-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r2-review-1-a1 valid
2026-01-01T00:00:00Z start A-p1-r2-review-2-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r2-review-2-a1 valid
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_an_unreadable_reply_without_an_identifier_stops_the_pilot
1 failed, 30 passed in 4.26s
