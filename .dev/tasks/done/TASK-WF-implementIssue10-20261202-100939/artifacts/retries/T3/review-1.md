start=1724104ae9b668358d028078f5adb00429884f54 tree=769e73a2aaf7fb8e9d8500dbc5cf62d2f82b0ab9
T3.AC1 met tests/review/test_review_cross_caller.py:184-193,196-218,221-246 (reviewer marks; weakness F1.2)
T3.AC2 unmet tests/review/test_review_cross_caller.py:259-280 findings F1.1
T3.AC3 met tests/review/test_review_cross_caller.py:287-300
T3.AC4 met tests/review/test_review_cross_caller.py (7 passed, 6 skipped)
F1.1 sev=blocking trigger=B1 ac=T3.AC2 at=tests/review/test_review_cross_caller.py:259-280 anchor="they pass when issue 1002 is merged and otherwise show as skipped" chk=amiss:y,false:n,harm:n,constraint:n family=leg-d-stubs fix=Write real bodies for the C-joint case and the four leg D cases behind a skip until GRADING_STATEMENT exists; remove the unconditional skip after the hasattr check first=A1 origin=new: the cases are empty stubs that never pass once issue 1002 merges
F1.2 sev=blocking trigger=B1 ac=T3.AC1 at=tests/review/test_review_cross_caller.py:215-218 anchor="assert the row shape (`id`, status `open`, anchor or citations as RP-5 allows)" chk=amiss:y,false:n,harm:n,constraint:n family=row-shape fix=Assert the ledger row id (lid) and anchor first=A1 origin=new: the spec-panel half checks status, blocking, claim and refs but not id or anchor
