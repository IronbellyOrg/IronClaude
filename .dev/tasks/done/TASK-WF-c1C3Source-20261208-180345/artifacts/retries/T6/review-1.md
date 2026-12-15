c6aece4f8b23ee479dca60f4cdf2b90298b7299c 89aac58b32ab18935b4f5f63f269655739807d8e
T6.AC1 met go.md:3-9; T6.AC2 met on substance; T6.AC3 met; T6.AC4 met
F1.1 sev=blocking trigger=B2 ac=T6.AC2 at=rerun-report.md:9 anchor=tests/paid/test_terminal_asks_real.py:60-63 chk=n,y,n,n family=c3-cause first=A1 origin=new: the report said the worker followed CONTRACT_QUOTE which asks for that line; the prompt says "inside a code fence and nothing else".
F1.2 sev=minor trigger=none ac=T6.AC2 at=rerun-report.md:45 chk=n,n,n,n family=spend-comparison first=A1 origin=new: earlier-run spend figures cited no evidence row.
F1.3 sev=minor trigger=none ac=T6.AC2 at=rerun-report.md:34 chk=n,n,n,n family=c1-ledger first=A1 origin=new: "one ledger row, delivered with a receipt" is a test assertion, not a field of C1.json.
F2.1 sev=minor trigger=none ac=scope at=rerun-report-c4-c6.md:9 chk=n,n,n,n family=c5-leads first=A1 origin=new: C5 leads incomplete and "one rejected tool use" should be two.
F2.2 sev=note trigger=none ac=scope at=rerun-report-c4-c6.md:41 chk=n,n,n,n family=c4-push-type first=A1 origin=new: the push type was in the coordinator transcript.
