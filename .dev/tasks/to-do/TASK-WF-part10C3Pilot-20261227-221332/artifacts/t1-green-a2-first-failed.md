argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=28 of=47 truncated=no
raw: .dev/evidence/TASK-WF-part10C3Pilot-20261227-221332/t1-green-20261227T222654Z-e79913ec.log sha256=e79913ec8100c0d007a93bce31aa4fb683630937b5dddc44619d8211344502ed bytes=3301 lines=47 redactions=0
@@ raw 20-47 sha256=c3f9eda5ee65eec66cec32ef8fce3f02e939e1be73ca98196238e319113a3913
=================================== FAILURES ===================================
_____ test_the_identical_prompt_needs_two_different_reply_identifiers[m1] ______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:149: in test_the_identical_prompt_needs_two_different_reply_identifiers
    assert command(tree, brain) == 1
E   assert 0 == 1
E    +  where 0 = command(<test_freeze.Tree object at 0x794b3ce7ca90>, <test_pilot.Pilot object at 0x794b3cebc490>)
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
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_the_identical_prompt_needs_two_different_reply_identifiers[m1]
1 failed, 1350 passed in 54.60s
