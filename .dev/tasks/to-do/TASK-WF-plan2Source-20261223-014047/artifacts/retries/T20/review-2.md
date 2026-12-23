e537d98106c9a86cb115eddba01d9986de90a7ac tree=da2163ee20ac5640bad19771bd18c5be4f16c4a7
T20.AC1 met: `tests/skills/test_decide_pipeline_suite.py:744`
T20.AC2 met: `tests/skills/test_decide_protocol.py:53`
T20.AC3 unmet: F2.1, F2.2
F1.2 resolved
F1.3 resolved
F1.4 resolved
F2.1 sev=blocking trigger=B1 ac=T20.AC3 at=tests/skills/test_decide_pipeline_suite.py:583 anchor="fails when a new tool uses 20, 21 or 22 for a different meaning" chk=y,n,n,n family=exit-scan-gaps fix=follow names used in exit calls back to their values first=A2 origin=late: F1.1 stays open; codes held in variables, constants or tables are missed.
F2.2 sev=blocking trigger=B2 ac=T20.AC3 at=tests/skills/test_decide_pipeline_suite.py:573 anchor=tests/skills/test_decide_pipeline_suite.py:583 chk=n,y,n,n family=exit-scan-gaps fix=match a bare rc name first=A2 origin=fix-induced: the description says exit or rc; a bare rc is skipped.
F2.3 sev=blocking trigger=B4 ac=scope at=tests/skills/test_decide_pipeline_suite.py:736 anchor="the stage-timeout and call-cap stop are tested with a fake clock" chk=n,n,n,y family=timeout-stop-untested fix=add the stop, or record that a timeout only reports first=A2 origin=late: a late stage is only named; nothing stops further calls.

operator review r2-2 tree=a45753d7be90b83af786fb44efe11b2758b6f324
F2.1 resolved
F2.2 resolved
F2.3 resolved
F3.1 sev=blocking trigger=B1 ac=T20.AC3 at=tests/skills/test_decide_pipeline_suite.py:687 anchor="fails when a new tool uses 20, 21 or 22 for a different meaning" chk=y,n,n,n family=exit-scan-gaps fix=strip only real comments and read :-21 first=A2 origin=late: the shell scan missed two forms.
F3.2 sev=blocking trigger=B1 ac=T20.AC3 at=tests/skills/test_decide_pipeline_suite.py:680 anchor="fails when a new tool uses 20, 21 or 22 for a different meaning" chk=y,n,n,n family=exit-scan-gaps fix=scan scripts with no extension, js and ts first=A2 origin=late: such scripts were never read.
F3.3 sev=blocking trigger=B2 ac=scope at=.dev/issues/917/spec/contract.md:33 anchor=src/superclaude/cli/review/decide/pipeline/quick.py:478 chk=n,y,n,n family=stage-limit-quick-path fix=say the limit is for the full pipeline only first=A2 origin=late: quick and direct runs have no stages and no stage_limit.

operator review r2-3 tree=d4cf3df46ce68729a52703816394103c2e22f752
F3.2 resolved
F3.3 resolved
F3.1 open: a `#` or `//` inside quoted text still ends the line.
F4.1 sev=blocking trigger=B1 ac=T20.AC3 at=tests/skills/test_decide_pipeline_suite.py:570 anchor="fails when a new tool uses 20, 21 or 22 for a different meaning" chk=y,n,n,n family=exit-scan-gaps fix=strip whole-line comments only, read ${x-21} first=A2 origin=fix-induced: quoted text after a space and # hides the rest of the line.
F4.2 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md:366 anchor=tests/skills/test_decide_pipeline_suite.py:570 chk=n,y,n,n family=exit-scan-gaps fix=correct the sentence first=A2 origin=fix-induced: it says only real comments are stripped.
F4.3 sev=blocking trigger=B1 ac=T20.AC3 at=tests/skills/test_decide_pipeline_suite.py:694 anchor="fails when a new tool uses 20, 21 or 22 for a different meaning" chk=y,n,n,n family=exit-scan-gaps fix=read exitCode first=A2 origin=late: process.exitCode = 21 has no whole word exit.

text review r2-4 tree=49650061bb1b67c024c53910d01f98bd26900623
F4.2 resolved
F5.1 sev=blocking trigger=B2 ac=scope at=tests/skills/test_decide_pipeline_suite.py:570 anchor=tests/skills/test_decide_pipeline_suite.py:676 chk=n,y,n,n family=exit-scan-wording fix=say assigned to a variable or class field, and add the two misses first=A2 origin=new: the text claimed more than the check reads.
F5.2 sev=note chk=n,n,n,n: "a line that holds the word exit" reads wrongly; fixed with F5.1.

text review r2-5 tree=f303b1e062de26b41454e2be20009dae0321fe83
F5.1 resolved
F6.1 sev=blocking trigger=B2 ac=scope at=tests/skills/test_decide_pipeline_suite.py:571 anchor=tests/skills/test_decide_pipeline_suite.py:581 chk=n,y,n,n family=exit-scan-wording fix=say contains exit, or is rc or ends in _rc first=A2 origin=new: a name such as RC_BUSY says rc and is not read.

text review r2-6 tree=fae01d5c4f895c70bbe04a463399424e48a80635
F6.1 resolved
F7.1 sev=blocking trigger=B2 ac=scope at=tests/skills/test_decide_pipeline_suite.py:571 anchor=tests/skills/test_decide_pipeline_suite.py:581 chk=n,y,n,n family=exit-scan-wording fix=add `rc, x = 21, 0` and `:=` to the misses, or stop listing them as complete first=A2 origin=late: a variable named rc in a group assignment or set with := is not read.
