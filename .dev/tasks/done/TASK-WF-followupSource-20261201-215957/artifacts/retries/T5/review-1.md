87e59c2b8ac9020b738f64c6cbdab2a5d09d5ce0 tree=470a7cbbde0eb3fe85a013587990f11b8028ce7b
T5.AC1 met CHANGELOG.md:12 (reviewer noted the bullet does not end with `Refs #921`, see F1.1)
T5.AC2 met ./artifacts/t5-checks.log:5
T5.AC3 met ./artifacts/t5-checks.log:8, ./artifacts/t5-checks.log:12
T5.AC4 met ./artifacts/t5-checks.log:17-25
F1.1 sev=blocking trigger=B4 ac=T5.AC1 at=CHANGELOG.md:12 anchor="end it with `Refs #921`" chk=amiss:n,false:n,harm:n,constraint:y family=changelog-ref-position fix=move `Refs #921` to the end of the bullet, for example after "...to /sc:implement." put " Refs #921." and drop it from the lead-in parenthetical covers="naming the four fixes and `Refs #921`" first=A1 origin=new: The brief tells the implementer to end the bullet with `Refs #921`. The bullet has `(Refs #921)` in its opening clause and ends at "...to `/sc:implement`." The AC wording ("naming ... `Refs #921`") is satisfied and no behaviour, number or check depends on the position, so the reviewer judged this a form-only Note; the quoted anchor is byte-present in the Task 5 body, so the parent derives blocking (quoted-constraint-breach).
