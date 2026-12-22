# T5 full regression gate (lines copied from the logs in .dev/issues/1080/; the logs are the source)

Base: branch updated with origin/integration by the coordinator (HEAD 5843d1b17, the pull request 1574 settings-file fix included). Order as CLAUDE.md prescribes: sync-dev, verify-sync, lint, test. No source or test file changed after these runs started.

## make sync-dev, make verify-sync, make lint (gate2-*.log, started 2026-12-21T19:38:43Z)
make sync-dev exit=0
✅ All components in sync.
make verify-sync exit=0
uv run ruff check .
All checks passed!
make lint exit=0

## make test, first run (gate2-test.log)
= 8 failed, 43207 passed, 89 skipped, 8 xfailed, 9 warnings in 3379.87s (0:56:19) =
make test exit=2

The 8 failures were all in tests/unit/test_ccsession_tag.py (Ctrl+C and name-prompt terminal tests). The gate was started in the background (`nohup ... &`, as the brief requires); a job started that way from a non-interactive shell inherits SIGINT as ignored, so the Ctrl+C these tests send is ignored and the script exits 0 instead of 130. The earlier run on the old base (gate-test.log) had 14 failures; the settings-file test and the 13 environment-only ones are gone on the updated base.

## make test, second run with SIGINT put back to its default before exec (gate3-test.log, /tmp/gate1080b.py, still a background job)
==== 43215 passed, 89 skipped, 8 xfailed, 9 warnings in 2954.03s (0:49:14) =====
make test exit=0

The 8 tests alone also pass with that change: gate2-pty-rerun.log, `8 passed, 500 deselected in 26.61s`.

## Result
make test exit=0, make lint exit=0, make sync-dev exit=0, make verify-sync exit=0 (no difference between src and the dev copies).
