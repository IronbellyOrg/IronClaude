argv: uv run pytest tests/unit/test_ccsession_tiers.py -p no:cacheprovider -q -k 'test_a_404_on_a_token_count_does_not_park_the_model or test_other_switches_still_move_to_the_next_model'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=18 truncated=no
raw: .dev/evidence/TASK-WF-plan05GatewayHel-20261226-051104/t4-failing-run-20261226T053740Z-3beba6a8.log sha256=3beba6a844df36fd53a07c6fabe0f3f764e1b0728e3c37b45f32615fe73b3274 bytes=1369 lines=18 redactions=0
@@ raw 2-9 sha256=10a7880d95a31262255e58c4fbb7df3676aab4ac828295448202e702d99a6c55
=================================== FAILURES ===================================
_____________ test_a_404_on_a_token_count_does_not_park_the_model ______________
tests/unit/test_ccsession_tiers.py:5307: in test_a_404_on_a_token_count_does_not_park_the_model
    assert _post_to(base, TOKEN_COUNT, "claude-gw-tier2") == NOT_FOUND
E   assert (200, b'event...e_stop"}\n\n') == (404, b'{"err...und_error"}}')
E     
E     At index 0 diff: 200 != 404
E     Use -v to get more diff
@@ raw 16-18 sha256=855cbb0e252102a657c0b93f024e27574f0de17a01608f32692ce13c49836555
=========================== short test summary info ============================
FAILED tests/unit/test_ccsession_tiers.py::test_a_404_on_a_token_count_does_not_park_the_model
1 failed, 2 passed, 348 deselected, 1 warning in 2.64s
