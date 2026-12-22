909ca05970b636f02839d4fab44d19103e03710a
A1 r1-1 F1.1 minor tests/ci_support/record.py:138-144 ac=T4.AC3 chk=n,n,n,n After the failed record.json write, pytest_sessionfinish still runs _write_timing, so a second run into the same folder overwrites timing-main.json of the first run (no ledger consequence: the second run exits non-zero; the AC names only record.json).
