6b115c14cb19c985861709b43717ace7c00890da 548a81c22bd91631a0b292ba57fcd9404dd9146e
T5.AC1 met: .dev/eval-workspaces/exp-find-then-disprove/tests/test_score_purity.py:39
T5.AC2 unmet (F1.1): T5.AC2@./artifacts/t5-doc-checks.md:65
T5.AC3 met: ./artifacts/t5-verify-sync.md:2, ./artifacts/t5-make-test.md:5
T5.AC4 met: ./artifacts/t5-counts.md:17
T5.AC5 met: ./artifacts/t5-red.md:2

F1.1 sev=blocking trigger=B1 ac=T5.AC2 at=./artifacts/doc_checks.py:172 anchor="checked by running the module on made-up records, clause by clause" chk=y,n,n,n family=doc-check-coverage fix=add made-up cases for the unchecked clauses and save the run again covers="Each statement about a module in the new `LEFT-OUT-RULES.md` section is checked by running the module on made-up records, clause by clause" first=A1 origin=new: some clauses of the new section are never checked (changed-rule warning, stand-ins in totals, protected finding against the escape list, false as a rule number, non-text root_hash).
F1.2 sev=note trigger=none ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md:128 anchor="a section with P1 to P14 and the limits" chk=n,n,n,n family=rules-section-condensed fix=add the dropped sentences or name the plan first=A1 origin=new: several entries are shorter than the plan's decisions.
