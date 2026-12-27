3584d954dd tree=none
T2.AC1 unmet F1.1,F1.2,F1.3 t2-references.md:17
T2.AC2 met tests/docs/test_root_audit_contracts.py:22
T2.AC3 met tests/review/test_review_card_convert.py:338
F1.1 sev=blocking trigger=B2 ac=T2.AC1 at=artifacts/t2-references.md:17 anchor=scripts/reflect_shadow_exit.py:224 chk=n,y,n,n family=refsearch fix=add scripts and CHANGELOG first=start origin=unknown: folder list is wrong
F1.2 sev=blocking trigger=B1 ac=T2.AC1 at=artifacts/t2-references.md:17 anchor="holds the reference search for each name, classed as the Constraints say" chk=y,n,n,n family=refsearch fix=class them first=start origin=unknown: hits not classed
F1.3 sev=blocking trigger=B4 ac=T2.AC1 at=artifacts/t2-references.md:3 anchor="save the hits in the task's evidence file" chk=n,n,n,y family=refsearch fix=save hit lines first=start origin=unknown: hits not saved
