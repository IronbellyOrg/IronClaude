64b1f59736c0ff8611716c04fad910ce0e68307d
reviewed=6c3c24d1531ca7e1575dab90a0ab3e1bee6e7ac4 ref=r3-1
F3.1 sev=blocking trigger=B2 ac=scope at=.dev/issues/1104/research/run.py:1814 anchor=.dev/issues/1104/research/score.py:274 chk=n,y,n,n family=pooled-pair-count fix=call the pooled figures pair runs over s0, holdout and s1k and say s1k repeats the s0 pairs, in the per-arm lines and the winner sentence; update the expected strings in the tests first=A3 origin=new: the recommendation reports the pooled count as answered pairs, but s1k uses the same pairs as s0, so the figure overstates how many pairs were tested.
applied tree=5ea6b77b85e6fc69a18a21330159c13d273bef24
