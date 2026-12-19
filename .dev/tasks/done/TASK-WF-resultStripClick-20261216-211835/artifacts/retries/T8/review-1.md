2ccb0e3cdde82c3fc85284b63a91a904542641a6 4823b495577c41c2e8616c68ef83536fc8e4ebe2
AC marks (reviewer, verbatim excerpts):
- T8.AC1 met on a read-only review, no run evidence: T8.AC1@tests/skills/test_iteration_clickup_protocol.py:8-36.
- T8.AC2 unmet: T8.AC2@tests/skills/test_iteration_clickup_protocol.py:806 (row sent to refs/texts.md, not refs/intake.md); F1.2 at line 249.
- T8.AC3 met: T8.AC3@tests/skills/test_iteration_clickup_protocol.py:28-36.
F1.1 sev=blocking trigger=B1 ac=T8.AC2 at=tests/skills/test_iteration_clickup_protocol.py:806 anchor="every kept test that edits `refs/read.md` or `refs/derive.md`, positive or negative, is retargeted to `refs/intake.md`" chk=y,n,n,n family=retarget-derive fix=change the refs/texts.md row of test_telling_the_session_to_read_an_owner_file_fails to refs/intake.md first=A1 origin=new: the former refs/derive.md row was sent to refs/texts.md, not refs/intake.md
F1.2 sev=blocking trigger=B4 ac=T8.AC2 at=tests/skills/test_iteration_clickup_protocol.py:249 anchor="keep the matrix against data both ways, no duplicate code, and no code outside the table in prose or templates ... R22 removes only the tests of a removed checker" chk=n,n,n,y family=dropped-kept-negative fix=restore test_a_code_outside_the_table_in_a_ref_fails, retargeted to refs/intake.md first=A1 origin=new: the kept scan at lines 246-250 lost its only negative test
