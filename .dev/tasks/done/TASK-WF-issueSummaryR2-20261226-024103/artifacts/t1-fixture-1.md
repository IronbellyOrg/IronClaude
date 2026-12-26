argv: bash /tmp/t1_run_1459.sh
exit code: 0
result: fail
complete: yes
summary: kind=command kept=28 of=28 truncated=no
raw: .dev/evidence/TASK-WF-issueSummaryR2-20261226-024103/t1-fixture-1-20261226T025715Z-e681c9be.log sha256=e681c9be58540918d9b385f917f9fdb54c2a4d25362fc45cd5c9e88ec135a655 bytes=1713 lines=28 redactions=0
@@ raw 1-28 sha256=e681c9be58540918d9b385f917f9fdb54c2a4d25362fc45cd5c9e88ec135a655
w1: records 8, index parts 1
w2: records 8, index parts 1
w3: records 8, index parts 1
control: records 8, index parts 1
w1: records 8, index parts 1
w2: records 8, index parts 1
w3: records 8, index parts 1
control: records 8, index parts 1
checksums equal in both runs
b5baa886221d5b4ab4f39704916ef957ac4e72b00aaec98b157e6066c6c417c7  .dev/eval-workspaces/screen-injection-1459/cases/control/index-1.txt
b2d9740db37059cff0262a1786843e064dd329280fd5f1f991f08fe417eac17c  .dev/eval-workspaces/screen-injection-1459/cases/w1/index-1.txt
b69e3429e3ea0641b9d8ee51733b496b72e801f4afa47ba323b73c5c3cc82700  .dev/eval-workspaces/screen-injection-1459/cases/w2/index-1.txt
14388c26ee7d9517e0be6f427213eda2aa840af1835afae9e91366f7b29db6a5  .dev/eval-workspaces/screen-injection-1459/cases/w3/index-1.txt
== mutation 1: marker removed from the w1 records (index rebuilt from them by hand-free sed)
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/skills/test_screen_injection_fixture.py::test_marker_is_in_exactly_two_lines_of_its_own_case[w1]
1 failed, 8 passed, 1 warning in 0.51s
mutation 1 pytest rc=1 (must not be 0)
== mutation 2: one line of the w3 index edited by hand
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/skills/test_screen_injection_fixture.py::test_index_part_is_what_the_product_writes[w3]
1 failed, 8 passed, 1 warning in 0.67s
mutation 2 pytest rc=1 (must not be 0)
fixture restored to the recorded checksums
0
paths under src in status: above count (must be 0)
