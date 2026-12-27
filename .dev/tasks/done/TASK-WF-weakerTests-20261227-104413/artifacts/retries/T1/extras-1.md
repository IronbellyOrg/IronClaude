argv: uv run pytest .dev/eval-workspaces/exp-proof-checks -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=13 truncated=no
raw: .dev/evidence/TASK-WF-weakerTests-20261227-104413/extras-1-20261227T105722Z-4a771c93.log sha256=4a771c934f3a9ec7ca3d9fe962efa975628cd3085c3e4e5dfd964d28e986d2d2 bytes=881 lines=13 redactions=0
@@ raw 3-13 sha256=b442715d95f81d475c92c49c7cb5f432e37241d6bc3bb53926e7dc7e4e4566ff
=================================== FAILURES ===================================
___________________ test_every_plant_and_look_alike_answers ____________________
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:25: in test_every_plant_and_look_alike_answers
    assert [r["state"] for r in rows] == ["ok"] * 16
E   AssertionError: assert ['ok', 'ok', ...k', 'ok', ...] == ['ok', 'ok', ...k', 'ok', ...]
E     
E     At index 12 diff: 'broken' != 'ok'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_every_plant_and_look_alike_answers
1 failed, 121 passed in 2.18s
