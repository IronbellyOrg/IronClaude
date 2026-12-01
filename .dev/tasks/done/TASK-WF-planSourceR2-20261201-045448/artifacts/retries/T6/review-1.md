26afcc986704aed15608783b960a740d6908f92c tree=2b19c3a0a7c835db2af4ffece2cea53c8bde782a
T6.AC1 met T6.AC1@.dev/tasks/to-do/TASK-WF-planSourceR2-20261201-045448/artifacts/ledger.txt:1-4
T6.AC2 unmet T6.AC2@docs/reference/complexity-framework.md:277-315
T6.AC3 met T6.AC3@scripts/complexity_facts.py:93-116
F1.1 sev=blocking trigger=B2 ac=T6.AC2 at=docs/reference/complexity-framework.md:280 anchor="items with and without a closing pull request" chk=y,y,n,n family=agreement-group-definition first=A1 origin=new: the with and without rows are 14 and 22 (pr block) while 15 and 21 items list a closing pull request; item 545 has only a release pull request and is not explained.
F1.2 sev=blocking trigger=B4 ac=scope at=docs/reference/complexity-framework.md:331 anchor="referenced issues feed both the bands of items without a pull request and the scores" chk=n,n,n,y family=m02-referenced-issues-disclosure first=A1 origin=new: the document says no band criterion counts the referenced issues; the required disclosure says they feed both the bands and the scores, and reference-bands.md line 3 lists them as evidence.
F1.3 sev=minor ac=T6.AC3 at=tests/complexity_facts/test_complexity_facts.py:1 chk=n,n,n,n family=band-untested: no test pins band; Task 7 adds it.
