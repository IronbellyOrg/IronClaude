61f7f5a380fabf0b42957d0c9f40447b4dfd935a tree=adaa49493ce919255bdb03358961ff856cc54f8c
AC marks (reviewer): T1.AC1 met (artifacts/pilot gold.json:2-3, cardA.md:1-28, cardB.md:1-11); T1.AC2 met by reading (score.py selftest, 13 cases); T1.AC3 met (gold.json:2-3, 8 differing questions).
F2.1 sev=blocking trigger=B1 ac=scope at=artifacts/pilot/score.py:98 anchor="an INVALID call has no score" chk=y,n,n,n family=format-invalid fix=set score 0 only when the attribution outcome starts with VALID; leave an INVALID row's score as None first=A2 origin=fix-induced: grade() sets score = 0 for an unparseable answer before it checks the attribution outcome, so an attribution-INVALID row with a bad answer shows score 0.
F2.2 sev=blocking trigger=B1 ac=scope at=artifacts/pilot/score.py:120 anchor="any other shape is `FORMAT-INVALID`, score 0" chk=y,n,n,n family=format-invalid fix=count a row as scored when its outcome is VALID, VALID-WEAK or FORMAT-INVALID, so the 0 is added to totals_of_18 first=A2 origin=fix-induced: outcome.startswith("VALID") is false for FORMAT-INVALID, so a model with one FORMAT-INVALID row gets a total of None instead of a total that includes the 0.
F1.1 resolved
F1.2 open
F1.3 resolved
F1.4 resolved
F1.5 resolved
F2.1 resolved
F2.2 resolved
