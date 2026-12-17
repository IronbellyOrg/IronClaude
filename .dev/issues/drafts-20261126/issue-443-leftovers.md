## What was tried

Issue 443 (ccsession tests picked a gateway port inside the shim port window) was fixed by pull request 453 and is closed. Two small defects noticed during that work were not fixed, and the 30 repeat CI runs that would show how often the tests still fail were never done. Both defects were rechecked on `origin/integration` on 2026-11-26 and still exist:

1. The test helper `_real_launch` in `tests/unit/test_ccsession_tiers.py` (line 1915) starts the real `ccsession` script with `env = os.environ.copy()` and overrides only some variables. The tester's whole real environment (gateway address, tokens, tier model variables) reaches the script under test. This can make a test pass or fail on one machine only, and passes real credentials to a test process.
2. In `src/superclaude/skills/ccsession-tag/ccsession` (around lines 1201 to 1208) a return code of 1 from the helper `shim-upstream-check` is always reported as "refusing to start a shim that forwards to another shim". A helper that crashes also exits with 1, so a crash prints a refusal message with an empty reason.

The 1-in-176 flaky run noticed in the same work is the same class as open issue 352 and is tracked there, not here.

## Relevant files and links

- `tests/unit/test_ccsession_tiers.py` line 1915 (`_real_launch`).
- `src/superclaude/skills/ccsession-tag/ccsession` lines 1201 to 1208.
- Closed issue 443 and pull request 453; open issue 352 (flaky shim tests under load).

## Done when

`_real_launch` builds its environment from a short allowed list instead of a copy of the real one, and a test proves a variable such as the gateway token is not passed through. The script tells a refusal (return code 1 with a reason) from a crash (any other failure or an empty reason) and prints the right message for each, with a test for both. The 30 repeat runs are done once and the result is written in the issue.

## Pick-up note

Low priority, not blocking. Fix both in one small pull request. Run `uv run pytest tests/unit/test_ccsession_tiers.py -v` before and after. Do not touch the shim port window logic from pull request 453.
