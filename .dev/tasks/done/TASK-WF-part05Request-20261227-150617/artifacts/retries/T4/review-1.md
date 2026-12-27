9593930b07bba24d9d2ea57a7f6ecf07d78ac211 tree=e14e018b266cddb53bdca65f2cc3cdff6b2b2671
T4.AC1 met tests/test_freeze.py:466, ftd/freeze.py:391
T4.AC2 unmet (F1.1, F1.2) ./artifacts/t4-doc-checks.py:283, LEFT-OUT-RULES.md:152
T4.AC3 met ./artifacts/t4-all-tests.md:24, ./artifacts/t4-verify-sync.md:2, ./artifacts/t4-make-test.md:3
T4.AC4 met ./artifacts/t4-counts.md:13
T4.AC5 met ./artifacts/t4-red.md:2
T4.AC6 met T4.AC6@.dev/tasks/to-do/TASK-WF-part05Request-20261227-150617/TASK-WF-part05Request-20261227-150617.md:104
F1.1 sev=blocking trigger=B1 ac=T4.AC2 at=.dev/tasks/to-do/TASK-WF-part05Request-20261227-150617/artifacts/t4-doc-checks.py:283 anchor="Each statement about the code in the new `LEFT-OUT-RULES.md` section is checked by running the code on made-up folders, clause by clause" chk=y,n,n,n family=doc-claim-unchecked fix=add run-based checks for each listed clause and save the run again first=A1 origin=new: the scorer limit, verify's marker root hash, recorded-file path order, a link in a frozen path, a full disk on restore and the model-list cache are not checked by running the code
F1.2 sev=blocking trigger=B2 ac=T4.AC2 at=.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md:152 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/freeze.py:244 chk=n,y,n,n family=doc-claim-false fix=narrow the sentence for a linked freeze file or plan folder and check that case first=A1 origin=new: "A link is a failure that names the link" is false when the plan folder is a link; the freeze file is named
F1.3 sev=minor trigger=none ac=T4.AC1 at=.dev/eval-workspaces/exp-find-then-disprove/ftd/freeze.py:344 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/freeze.py:345 chk=n,n,n,n family=exit-code first=A1 origin=new: a marker that is not JSON makes verify and check-start exit 1 while markers exits 2
