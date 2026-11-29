d23eb66d87a124f5a21b91f86b521366b1e288d5 tree=3d7e64441ceb5bc127d4deca850ea16cee69793c
## Reviewer AC marks (summary of the returned text)
T9.AC1 unmet (F1.1, F1.2): twelve fields present (.dev/research/spec-panel-variants-877/findings.md:125-160), field 8 names one outcome, retire; it does not cite field 7 and its reason is unsupported.
T9.AC2 met: Stoprule citation at .dev/research/spec-panel-variants-877/findings.md:123 and :146; #520 statement at :148.
T9.AC3 met: 8 hunk rows against 8 hunks of diff-ledger.diff.
T9.AC4 met: no #890-affected figure used.
## Findings
F1.1 sev=blocking trigger=B1 ac=T9.AC1 at=.dev/research/spec-panel-variants-877/findings.md:152 anchor="a reason of at most three sentences citing field 7" chk=y,n,n,n family=ledger-field8-reason fix=add a citation of field 7 to the reason in field 8, keep it to three sentences first=A1 origin=new: Field 8 has one outcome (retire) and three sentences but never cites field 7, which the template (merged-requirements.md:227) and T9.AC1 require.
F1.2 sev=blocking trigger=B2 ac=T9.AC1 at=.dev/research/spec-panel-variants-877/findings.md:152 anchor=.dev/research/spec-panel-variants-877/findings.md:53 chk=n,y,n,n family=ledger-field8-reason fix=name the contracts retire drops (held-count disclosure, fix map per hunk, computed re-review surface) and where each lives afterwards or say it is dropped; do not rely on "compared in the table" first=A1 origin=new: Sentence 3 of field 8 says the rest of the ledger's contracts are already in the shared skeleton or compared in the table; nothing read supports it, and Stoprule field 5 (findings.md:53) says stoprule does not carry held-count disclosure or the fix map per hunk.
F1.3 sev=blocking trigger=B4 ac=scope at=.dev/research/spec-panel-variants-877/findings.md:131 anchor="the comparison with today's spec-panel by contract (prose, executable enforcement or both)" chk=n,n,n,y family=ledger-field4-contracts fix=put a short per-contract list in field 4, each with its [today] line and whether prose, executable or both first=A1 origin=new: The task text asks for this comparison inside the record; field 4 only points to the cross-variant table, which is empty in this diff.
F1.4 sev=minor trigger=none ac=scope at=.dev/research/spec-panel-variants-877/findings.md:136 anchor=work/diff-ledger.diff:20-21 chk=n,n,n,n family=ledger-hunk2-note fix=say hunk 2 also drops --re-review and --baseline from today's first usage line and add --report-dir and that pair to the restore list first=A1 origin=new: hunk 2 leaves out the dropped --re-review and --baseline and --report-dir; the recommendation applies only if the variant is kept.
F1.1 resolved
F1.2 resolved
F1.3 resolved
