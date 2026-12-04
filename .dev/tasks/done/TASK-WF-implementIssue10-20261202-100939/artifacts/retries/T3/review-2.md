start=1724104ae9b668358d028078f5adb00429884f54 tree=32008c3d703e6d3838919c89b6c2b79d7b592782
T3.AC1 met tests/review/test_review_cross_caller.py:184-193,196-219,222-247
T3.AC2 unmet tests/review/test_review_cross_caller.py:253-258 findings F2.1
T3.AC3 met tests/review/test_review_cross_caller.py:364-378
T3.AC4 met tests/review/test_review_cross_caller.py:378 (7 passed, 6 skipped, 0 failures)
F1.1 resolved
F1.2 resolved
F2.1 sev=blocking trigger=B1 ac=T3.AC2 at=tests/review/test_review_cross_caller.py:301-358 anchor="No leg D assertion repeats a rule the test author wrote; each reads or quotes the outcome from RP-5's shipped interface" chk=amiss:y,false:n,harm:n,constraint:n family=leg-d-stubs fix=Make each leg D case take its expected outcome from `GRADING_STATEMENT` (read it when it is structured data, or quote its sentence for the rule in the docstring when it is prose). Drop the author-written outcomes in `_check_*`, or assert them only after the statement's own text is shown to state them covers="each reads or quotes the outcome from RP-5's shipped interface" first=A2 origin=fix-induced: Lines 301-323 hard-code the author's own expected outcomes (for example, prior lines are refused, and MAJOR with `reflect_category` must be blocking). The only read of RP-5 is a keyword-in-text check at lines 352-357 (`"anchor"`, `"prior"`, `"coverage"`, `"reflect_category"`). The docstrings quote no statement sentence, and no case reads an outcome from the statement.
