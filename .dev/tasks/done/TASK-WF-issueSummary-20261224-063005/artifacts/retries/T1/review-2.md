857eb591cbf6fd3b0a528c4bf4fa7fdc3cbb7e6c 138ced30dbb9ec44e35bbb40c44645c2210861e7

- T1.AC1: met, `scripts/ci_selection.py:514`, `:554-562`
- T1.AC2: met, `scripts/ci_selection.py:514`, `:534-535`, `tests/ci_support/test_selection_partition.py:362`
- T1.AC3: met, `scripts/ci_selection.py:523-526`, `tests/ci_support/test_selection_partition.py:348-355`
- T1.AC4: unmet (F2.1), `scripts/ci_selection.py:536-544`
- T1.AC5: met, `tests/ci_support/test_selection_partition.py:362`, `:376`, `:403`
- T1.AC6: met, `scripts/ci_selection.py:548`

F1.1 resolved
F1.2 resolved
F1.3 resolved

F2.1 sev=blocking trigger=B1 ac=T1.AC4 at=scripts/ci_selection.py:536 anchor="A malformed timing file or entry exits 2 with a message that names the file, not a traceback" chk=y,n,n,n family=entry-validation fix=add `RecursionError` to the caught errors and add `"[" * 100000` to the malformed-file test cases first=A2 origin=fix-induced: A timing file with very deeply nested brackets makes `json.loads` raise `RecursionError`, which is not caught. `timings --from` on 100,000 opening brackets gave a traceback instead of exit 2.
