e537d98106c9a86cb115eddba01d9986de90a7ac tree=3d3472d6092a1887688290dc4955a01e686a9842
T20.AC1 met: `tests/skills/test_decide_pipeline_suite.py:720`
T20.AC2 met: `tests/skills/test_decide_protocol.py:53`
T20.AC3 unmet: F1.1
F1.1 sev=blocking trigger=B1 ac=T20.AC3 at=tests/skills/test_decide_pipeline_suite.py:557 anchor="fails when a new tool uses 20, 21 or 22 for a different meaning" chk=y,n,n,n family=exit-scan-gaps fix=see every form of exit and assert each first=A1 origin=new: the scan missed click and typer Exit, expressions, returned codes and most shell forms.
F1.2 sev=blocking trigger=B2 ac=scope at=tests/skills/test_decide_pipeline_suite.py:311 anchor=src/superclaude/cli/review/decide/pipeline/claims.py:202 chk=n,y,n,n family=vacuous-verifier-step fix=run the canned verifier before the script check first=A1 origin=new: the verifier step covered no claims.
F1.3 sev=blocking trigger=B4 ac=scope at=tests/skills/test_decide_pipeline_suite.py:267 anchor="Remove each required field in turn, or set it to an empty string" chk=n,n,n,y family=field-deletion-top-level-only fix=walk the template first=A1 origin=new: nested fields were never removed.
F1.4 sev=blocking trigger=B4 ac=scope at=tests/skills/test_decide_pipeline_suite.py:253 anchor="Q17 and Q9 treated as owner rulings" chk=n,n,n,y family=unasserted-spec-outcome fix=assert them first=A1 origin=new: three named outcomes were not asserted.
F1.5 sev=note chk=n,n,n,n (mutation failed in setup): also fixed in the same pass.
