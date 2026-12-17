92010b4099c721e8ca1a36985115236d81addc34
tree=5398e71d77ff99a08a3fbfbca808fd0740a5a06b
T5.AC1 unmet (F1.1): comparison test at tests/skills/test_release_protocol.py:1796 not selected by -k parity
T5.AC2 unmet (F2.1): .dev/issues/1385/findings-ledger.md:15 holds no mutation output
T5.AC3 unmet (F3.1): .dev/issues/1385/findings-ledger.md:15 lists none of the disagreements
T5.AC4 met: tests/skills/test_release_protocol.py:1816
F1.1 sev=blocking trigger=B1 ac=T5.AC1 at=tests/skills/test_release_protocol.py:1796 anchor="compares the two sides on at least 36 corpus rows" chk=y,n,n,n family=parity-selector fix=rename the comparison test so its name contains parity first=A1 origin=new: the -k parity command does not select the comparison test
F2.1 sev=blocking trigger=B1 ac=T5.AC2 at=.dev/issues/1385/findings-ledger.md:15 anchor="the failing output quoted in the ledger line of review M3" chk=y,n,n,n family=ledger-m3 fix=quote the mutation run in the M3 ledger line first=A1 origin=new: no mutation output in the ledger line
F3.1 sev=blocking trigger=B1 ac=T5.AC3 at=.dev/issues/1385/findings-ledger.md:15 anchor="Any disagreement found is listed in the ledger line of review M3 with the script change that fixed it" chk=y,n,n,n family=ledger-m3 fix=list the disagreements and script changes in the M3 ledger line first=A1 origin=new: the ledger line lists none
