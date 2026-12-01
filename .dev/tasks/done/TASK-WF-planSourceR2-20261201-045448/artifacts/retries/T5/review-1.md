3fdd6ac88fa401420e930c2989d59ce14f26373e tree=02f901d541f1b5f97cdc1f9eeadb217973b54fe8
T5.AC1 met T5.AC1@docs/reference/complexity-framework.md:39-170
T5.AC2 met T5.AC2@docs/reference/complexity-framework.md:213-220
T5.AC3 met T5.AC3@docs/reference/complexity-framework.md:228-233
F1.1 sev=blocking trigger=B2 ac=T5.AC1 at=docs/reference/complexity-framework.md:112 anchor="A mistake loses data, opens a security hole, spends real money or cannot be undone" chk=n,y,n,n family=anchor-score-mismatch first=A1 origin=new: the Decision worked line says "cannot be undone" but scores Consequence 2; the anchor for 3 says cannot be undone.
F1.2 sev=blocking trigger=B2 ac=T5.AC1 at=docs/reference/complexity-framework.md:113 anchor="opens a security hole" chk=n,y,n,n family=anchor-score-mismatch first=A1 origin=new: the Question worked line says a wrong yes leaves an unsafe command unblocked (a security hole) but scores Consequence 2.
F1.3 sev=minor ac=T5.AC1 at=docs/reference/complexity-framework.md:110 chk=n,n,n,n family=anchor-score-mismatch: the Feature line says the layout "is hard to change" but scores 1; anchor 2 says hard to undo.
F2.1 sev=blocking trigger=B2 ac=T5.AC2 at=docs/reference/complexity-framework.md:217 anchor="issue 899 body line 62: The depth propagation fix stays in #898" chk=n,y,n,n family=consumer-misdescribed first=A1 origin=new: the 899 row says it reads the depth a plan asks for and maps the band to depth like 898; 899 excludes depth propagation (898 owns it) and reads the claim rubric (complex through more than one subsystem).
F3.1 sev=note ac=scope at=docs/reference/complexity-framework.md:197 chk=n,n,n,n family=test-claim-gap: "a test for each row above" while the top-level skills file clause has no test.
