8214c316596d86c73cf22d971e3263dfb854ae81
tree=28d61fb9747f17100b7b0cdc35aa7031b4efb90f
T6.AC1 met, T6.AC2 met, T6.AC3 met, T6.AC4 met (reviewer marks, citations as in the review)
F1.1 sev=blocking trigger=B4 ac=scope at=tests/skills/test_release_protocol.py:3180 anchor="with names starting `test_state_`, `test_merge_`, `test_tag_` or `test_before_`" chk=n,n,n,y family=test-name-prefix fix=rename the test to start with one of the four named prefixes covers="names starting `test_state_`, `test_merge_`, `test_tag_` or `test_before_`" first=A1 origin=new: the --limit 20 test is named test_open_...
F1.2 sev=note trigger=none ac=T6.AC1 at=.dev/issues/1385/artifacts/t6-mutation.log:12 anchor=src/superclaude/skills/sc-release-protocol/scripts/release.sh:836 chk=n,n,n,n family=evidence-citation fix=none first=A1 origin=new: the log names line 776 for the mutated walk, now another line
F1.3 sev=minor trigger=none ac=T6.AC1 at=.dev/issues/1385/findings-ledger.md:17 anchor="each quoted in the ledger" chk=n,n,n,n family=evidence-form fix=none first=A1 origin=new: the M5 line does not quote the failing assertion text of each mutation
