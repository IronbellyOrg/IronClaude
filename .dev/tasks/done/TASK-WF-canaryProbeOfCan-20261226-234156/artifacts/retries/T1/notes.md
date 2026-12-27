9d3fdd797a1c79b47089e083b2c558b1bf48c103
A1 r1-1 F1.1 minor .dev/eval-workspaces/exp-autonomy-suite/probe_grader.py:198 ac=scope chk=n,n,n,n The cost check before the 16 further calls counts a smoke call with no reported cost as 0 USD, so a full run can start on an unknown cost.
A1 r1-1 F1.2 minor .dev/eval-workspaces/exp-autonomy-suite/probe_grader.py:74 ac=scope chk=n,n,n,n build_batch splits the claims by answer by hand; load_canaries runs only inside render_batch. The places are the same for the 8 claims on disk.
A1 r1-1 F1.3 minor .dev/eval-workspaces/exp-autonomy-suite/tests/test_probe_grader.py:48 ac=T1.AC2 chk=n,n,n,n The test comment says the rendered claim is the one the file index names, but the assertion compares only the answer value.
A1 r1-1 F1.4 note .dev/eval-workspaces/exp-autonomy-suite/probe_grader.py:253 ac=scope chk=n,n,n,n A vertical bar in a reject reason would break the table row of the report subcommand. Form only.
