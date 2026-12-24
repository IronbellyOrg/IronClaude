857eb591cbf6fd3b0a528c4bf4fa7fdc3cbb7e6c f078e5e6c7ebc9ea847b2cd9dbc7aee2f032351c

- T1.AC1: unmet, F1.1, `scripts/ci_selection.py:539`
- T1.AC2: met, `scripts/ci_selection.py:508`, `scripts/ci_selection.py:525`, `tests/ci_support/test_selection_partition.py:362`
- T1.AC3: met, `scripts/ci_selection.py:516`, `tests/ci_support/test_selection_partition.py:336`
- T1.AC4: unmet, F1.2 and F1.3, `scripts/ci_selection.py:522`, `scripts/ci_selection.py:527`
- T1.AC5: met, `tests/ci_support/test_selection_partition.py:92`
- T1.AC6: met, `scripts/ci_selection.py:502`

F1.1 sev=blocking trigger=B1 ac=T1.AC1 at=scripts/ci_selection.py:539 anchor="writes the same `files` and `slow_items` as before this change" chk=y,n,n,n family=float-total fix=add the three values with plain `+` (`phases[0] + phases[1] + phases[2]`), both here and in the larger-total comparison at line 524 first=A1 origin=new: On Python 3.12 and later, `sum()` adds decimals more precisely than the old `a + b + c`. For setup 0.7, call 0.2 and teardown 0.1 the old code gets 0.9999999999999999, so the test is not listed as slow, and `sum()` gives 1.0.
F1.2 sev=blocking trigger=B1 ac=T1.AC4 at=scripts/ci_selection.py:522 anchor="A malformed timing file or entry exits 2 with a message that names the file" chk=y,n,n,n family=entry-validation fix=reject any value that is not an int or float, including true/false, before converting it, and add test cases first=A1 origin=new: `float()` accepts text and true/false, so `"call": "5"` is read as 5.0 seconds and `"call": true` as 1.0, with no error.
F1.3 sev=blocking trigger=B1 ac=T1.AC4 at=scripts/ci_selection.py:527 anchor="not a traceback" chk=y,n,n,n family=entry-validation fix=add `OverflowError` to the caught errors first=A1 origin=new: A very large whole number makes `float()` raise `OverflowError`, which is not caught.
