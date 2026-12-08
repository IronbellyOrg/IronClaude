61f7f5a380fabf0b42957d0c9f40447b4dfd935a tree=f3ef4260ddf557d66f2aa2c2960e1d466cc3f893
AC marks (reviewer): T1.AC1 met (artifacts/pilot gold.json:2-3, cardA.md); T1.AC2 met on reading (score.py selftest); T1.AC3 met (gold.json:2-3, 8 differing questions).
F1.1 sev=blocking trigger=B4 ac=scope at=artifacts/pilot/score.py (attribute, 3 s cap) anchor="a `RESPONSE backend served model=<native id>` line after it" chk=n,n,n,y family=attribution-window fix=accept the served line from the request time to the window end, then a TIER line after it first=start origin=new: served line accepted only within 3 s of the request; the proxy writes it after the whole stream, so a slow call would be scored INVALID.
F1.2 sev=blocking trigger=B4 ac=scope at=artifacts/pilot/score.py (main) anchor="any other shape is `FORMAT-INVALID`, score 0" chk=n,n,n,y family=format-invalid fix=score 0 for FORMAT-INVALID, keep an INVALID attribution outcome visible, count the 0 in the total first=start origin=new: FORMAT-INVALID left score None and replaced an INVALID attribution outcome.
F1.3 sev=blocking trigger=B4 ac=scope at=artifacts/pilot/score.py (results.md header) anchor="The table columns are requested id, expected native id, observed served id, evidence source, outcome, score of 9, effort and context" chk=n,n,n,y family=table-columns fix=add observed served id, evidence source, effort and context columns, and observed in results.json first=start origin=new: columns missing.
F1.4 sev=blocking trigger=B4 ac=scope at=artifacts/pilot/score.py (attribute, baseline) anchor="The baseline row is VALID with attribution `weak` when the window holds a `served model=claude-sonnet-5-5` line" chk=n,n,n,y family=baseline-rule fix=drop the REQUEST-line INVALID branch for the baseline first=start origin=new: another session's named request would turn a good baseline row INVALID.
F1.5 sev=blocking trigger=B4 ac=scope at=artifacts/pilot/score.py (selftest) anchor="asserts each outcome" chk=n,n,n,y family=format-invalid fix=move the outcome and score decision into a function the selftest calls, assert FORMAT-INVALID with score 0 first=start origin=new: FORMAT-INVALID outcome was untested.
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 resolved
