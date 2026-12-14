7bf370f76e98290f405139900ff2a7a2ceeaf465
reviewed-tree=8750648714baf89b98647cf6da0a96be3038e591 ref=r1-1
attempt=A1

AC marks: T5.AC1 met @tests/release_prep/test_script_rules.py:1; T5.AC2 met @tests/release_prep/test_check.py:103-114; T5.AC3 unmet @tests/release_prep/test_script_rules.py:135-164 (F1.3)
F1.1 sev=minor trigger=none ac=T5.AC1 at=tests/release_prep/test_script_rules.py:1 anchor=none chk=n,n,n,n family=count fix=none first=start origin=new: 68 cases from 41 functions against the estimate of about 25.
F1.2 sev=minor trigger=none ac=T5.AC2 at=tests/release_prep/test_check.py:50-79 anchor=none chk=n,n,n,n family=partial-rule-coverage fix=one bad input per sub-rule first=start origin=new: removing one sub-rule of a leg is not always caught.
F1.3 sev=blocking trigger=B1 ac=T5.AC3 at=tests/release_prep/test_script_rules.py:135-164 anchor="The no-branch-name test and the read-only test fail if a literal `master` or `git push` is added to `scripts/release_prep.py`" chk=y,n,n,n family=read-only-text-scan fix=add a text scan for write verbs first=start origin=new: the read-only check inspects lists only, so a git push written as a comment or string does not fail it.

(A2 review, tree 3743e7c55e6e22d848d77fafcdb28c75ab5c79fb ref=r2-1)
F1.3 resolved
F5.1 sev=blocking trigger=B4 ac=scope at=tests/release_prep/test_script_rules.py:154-156 anchor="no `gh` verb outside `pr list` and `pr view`, and every `gh` call carries `--repo`" chk=n,n,n,y family=read-only-text-scan fix=assert the literal verb of a gh list first=A1 origin=late: a literal gh list with a write verb passed the read-only test.
F5.1 resolved (r2-2)
