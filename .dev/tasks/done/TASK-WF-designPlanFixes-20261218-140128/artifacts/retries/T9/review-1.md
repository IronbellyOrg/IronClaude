7fd822e7e1730503c2a23f358b579025510cde49 tree=1a66e4a8c62f015d8e5f64d8de173d7e823e302d
AC marks: T9.AC1 met, T9.AC2 met, T9.AC3 met, T9.AC4 met (reviewer reply); finding F1.1 is attached to scope
F1.1 sev=blocking trigger=B2 ac=scope at=build-template.sh:174 anchor=build-template.sh:174 (TEMPLATE_BUILD resumed printed in the look-first scan, before any dispatch) chk=n,y,n,n family=promote-md-build-line-order fix=reword the sentence so it does not say that dispatched always comes before the ending line first=A1 origin=new: promote.md says the script prints the progress line dispatched and then one ending line, but resumed, not_started and an early uncertain are printed with no dispatched line
F1.2 sev=note trigger=none ac=scope at=tests/skills/test_release_testing_protocol.py:1305 anchor=without_fences chk=n,n,n,n family=ban-test-fence-gap first=A1 origin=new: the ban test strips fenced blocks before it searches for the two commands
F1.1 resolved
