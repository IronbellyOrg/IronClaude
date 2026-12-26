ccba5a81e2fc932fa40c9007f8ddf827f978a0a9 tree=none
T2.AC1 met T2.AC1@./artifacts/t2-tests.log:246
T2.AC2 met T2.AC2@tests/hooks/test_launch_job_identity.py:1743
T2.AC3 met T2.AC3@src/superclaude/hooks/scripts/launch-job-identity.sh:86
T2.AC4 met T2.AC4@src/superclaude/hooks/scripts/launch-job-identity.sh:57
T2.AC5 met T2.AC5@src/superclaude/hooks/hooks.json:160
F2.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/hooks/scripts/launch-job-identity.sh:66 anchor="No change may make a guard refuse less." chk=n,n,n,y family=read-timeout fix=add an empty local TMOUT on line 63 (`local LC_ALL=C TMOUT= piece left=1048577`) covers="No change may make a guard refuse less" first=A1 origin=unknown: bash's `read` obeys an inherited `TMOUT` variable (a read time limit in seconds). If it runs out, the loop keeps the partial piece, stops at lines 75-76 and passes cut-off input to Python with no message. Python returns 0 for input it cannot parse (lines 475-478), so a call that should be wrapped is let through unwrapped. The old script read to the end of the input.
