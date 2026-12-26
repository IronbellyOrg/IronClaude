14f75fc66b7688feaac05ca89ad11f6812aa842e tree=745331bb27a2f8ca3e5134e4f744fefdb813d6b7
F17.1 resolved
T17.AC1 met tests/review/test_review_handoff_round.py:296 (also :314 :333 :405 :427 :446 :459; handoff_cmd.py:1605)
T17.AC2 met tests/review/test_review_handoff_round.py:368
T17.AC3 met tests/review/test_review_handoff_round.py:470 (handoff/engine.py:154)
T17.AC4 met src/superclaude/cli/review/handoff_cmd.py:1541 (test_review_handoff_round.py:249)
T17.AC5 met tests/review/test_review_handoff_round.py:39 (also :50)
T17.AC6 met src/superclaude/cli/review/__init__.py:19
F17.5 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/handoff_cmd.py:1624 anchor="The design in `./source.md` is the authority" chk=n,n,n,y family=run-limits fix=no verb hands out or offers a new model call once the deadline or token ceiling is reached covers="deadline (`deadline_at`) or token ceiling reached | every verb | no new call is opened" first=A1 origin=late: round 1 closing with blocking findings after the limit moves the run to revising, and assemble (lines 1422-1457) and the failed-assembler retry (lines 1065-1075) then hand out agents with no limit check.
F17.6 sev=note trigger=none ac=scope at=src/superclaude/cli/review/handoff_cmd.py:1567 anchor=merged-requirements.md:159 chk=n,n,n,n family=reviewer-evidence fix=decide in the reviewer brief whether facts.json and the summaries are evidence first=A1 origin=late: round open names only the frozen log and the draft.
reviewer disclosure: one of its searches also matched lines in the retry folder; it opened no file there and cites nothing from it.
F17.1 resolved
F17.5 resolved
