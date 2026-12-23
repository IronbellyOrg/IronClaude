# Full test suite runs in CI (coordinator authorization, 2026-12-23)

Coordinator message, quoted: "From now on the full suite runs in CI (about 6 minutes, 7 parallel jobs); I accept that as the full-suite part of the regression gate. Locally run only the tests your change touches, make lint, make sync-dev and make verify-sync. Then commit, push and open the pull request; fix what CI finds. The gate file may say: full suite in CI, authorized by the coordinator 2026-12-23. A red test you did not touch: name it to me, do not repair it."

Effect on the plan: where a slice end asks for `make test`, the local run covers the touched tests only and the full suite runs in CI.
