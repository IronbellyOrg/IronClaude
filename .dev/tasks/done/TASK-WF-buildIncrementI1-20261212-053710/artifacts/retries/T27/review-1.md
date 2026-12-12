1b5ece8bed6b33645722de7a5388cf123368dd88 tree=6dbd0db44532ded269c15edc90ae5f626d78c4b9
AC marks (reviewer): T27.AC1 met (test_replay_fixture.py); T27.AC2 met (test_replay_fixture.py); T27.AC3 met (test_live_smoke.py).
F1.1 note tests/skills/iteration_plan/test_replay_fixture.py:198 ac=scope n,n,n,n nothing outside the temporary folders is checked directly (holds by construction)
F2.1 minor tests/skills/iteration_plan/fixtures/recorded/iteration4-shape.json:3 ac=scope n,y,n,n provenance line says no person of the real run is in it, but the people entries carry the real first names (quote is from the design, fails read-back)
F3.1 note tests/skills/iteration_plan/test_replay_fixture.py:129 ac=scope n,n,n,n replay calls only merge and verdict (revise and defer are covered in test_review_loop.py)
F4.1 note tests/skills/iteration_plan/replay_data.py:160 ac=scope n,n,n,n worker answers are Python functions, not stored files
