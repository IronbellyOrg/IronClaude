start=e982f3c1bd530929b970bd3ea831188ca39242a5 tree=18e811730e01e8beff5c9dbc902314685a514c7e
AC marks (reviewer, verbatim): T6.AC1 unmet (F1.1) tests/skills/test_release_testing_run_test.py:194; T6.AC2 unmet (F1.2) ./artifacts/t6-test.log:3; T6.AC3 met tests/skills/test_release_testing_run_test.py:1-230; T6.AC4 unmet (F1.3) ./artifacts/t6-test.log:1
F1.1 sev=blocking trigger=B1 ac=T6.AC1 at=tests/skills/test_release_testing_run_test.py:194 anchor="each of the three tests fails when the behaviour it names is broken" chk=y,n,n,n family=vacuous-check fix=put the marker touch in a block of an entry that is in scope first=start origin=new: the only touch of the marker is in the NOT RUN step, so the plan test cannot fail if plan runs a block
F1.2 sev=blocking trigger=B1 ac=T6.AC2 at=./artifacts/t6-test.log:3 anchor="passes in full" chk=y,n,n,n family=ac-not-green fix=restore the file mode of build-template.sh and rerun the command named in the AC first=start origin=new: the logged run has 1 failed and is not the command the AC names
F1.3 sev=blocking trigger=B1 ac=T6.AC4 at=./artifacts/t6-test.log:1 anchor="stated by the executor as lines added and removed, code and tests apart" chk=y,n,n,n family=evidence-missing fix=add the statement to the log first=start origin=new: no statement of lines added and removed exists
F1.1 resolved
F1.2 resolved
F1.3 resolved
