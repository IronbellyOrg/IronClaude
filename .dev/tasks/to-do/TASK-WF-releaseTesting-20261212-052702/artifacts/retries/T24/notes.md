T24 notes (review-1 PASS, no blocking or Medium finding)
- Note 1: the module docstring and the smoke test docstring of tests/cli/test_cli_registration.py still say "pre-existing" commands; the roster is now the full set. Cosmetic.
- Note 2: the added and removed command tests exercise the helper on a dict, not the real-roster test itself; mutations by the reviewer showed the real test fails.
