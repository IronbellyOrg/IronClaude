b4b1c98da9ed8d2c6b931a8e97b6b2c9cae73fc9
A1 r1-1 N1.1 minor tests/skills/iteration_plan/test_replay_fixture.py:665 ac=T19.AC1 n,n,n,n a dead line (`body = the_final_block(rp) if False else None`) in the read-only repository case
A1 r1-1 N1.2 minor tests/skills/iteration_plan/test_replay_fixture.py:664 ac=T19.AC1 n,n,n,n the check that restricted-writes.md lists the dependent rows is loose: `"approved" in text` matches any text with the word
A1 r1-1 N1.3 minor tests/skills/iteration_plan/test_replay_fixture.py:240 ac=T19.AC2 n,n,n,n after the first live read the replay runs select, assign, build map and check map again (waves 5 to 7 are stale because live/plan-facts.tsv is a wave 5 input, as at the I-1 base); name it in the result file
