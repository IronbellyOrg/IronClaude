# Measurement of the real library on the fake-secret fixture

Library: kingfisher-secret-scanner 1.7.5 (module kingfisher_sdk), 2026-12-27.
Method: `measure()` in `tests/commands/test_auggie_review_secret_scan.py`, run directly against `kingfisher_sdk.Scanner()` with default rules, before any review integration.
Measurement run, with counts and elapsed time (1.17 seconds, rule loading included): `./t2-measure-1.md`.

| Case label | Expected | Hits | Missed | Mistaken |
|---|---|---|---|---|
| two-on-one-line | 2 | 2 | 0 | 0 |
| multiline-key | 1 | 1 | 0 | 0 |
| after-non-ascii | 1 | 1 | 0 | 0 |
| crlf | 1 | 1 | 0 | 0 |
| harmless | 0 | 0 | 0 | 0 |

A hit means the finding's byte start, byte end and first line all equal those of the planted value.

Finding fields: `to_dict()["rule_id"]` gives the rule; `to_dict()["location"]` gives `line`, `end_line`, `start_offset` and `end_offset`, with byte offsets into the scanned buffer.

Misses seen while building the fixture, by hand and not asserted by a test: a private-key block whose body is random base64, and a well formed key with a 1024-bit modulus, were not reported.

Traced run: `strace -f -e trace=%network,execve` around a scan of all five fixture cases, in which the five planted values were found, showed no internet connection and no program start other than the Python interpreter (test `test_real_library_scan_opens_no_connection_and_starts_no_program`).

Test run, not skipped: `./t2-test-3.md`.
