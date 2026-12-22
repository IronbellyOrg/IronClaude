# Gate run 3: full `make test` with a clean environment

Ordered by the coordinator's ruling of 2026-12-21: the eight `test_ccsession_tag.py` failures come from the agent session's inherited CCSESSION_* and ANTHROPIC_BASE_URL variables. Test of that claim: the whole `make test` was run in this worktree with an environment holding only HOME, PATH, LANG, TERM, USER and PYTHONDONTWRITEBYTECODE (script `/tmp/clean_gate_1051.sh`; no CCSESSION_*, ANTHROPIC_*, CLAUDE*, ORCA_* or tier variable reached the tests).

Result (`.dev/issues/1051/gate3-clean-env-make-test.log`): `9 failed, 43234 passed, 89 skipped, 8 xfailed in 3263s`.

- The same eight tests of `tests/unit/test_ccsession_tag.py` fail again. So the inherited variables are NOT the cause; something else in how this agent session starts processes is (not a terminal of my own, the session's descendants, or the machine's proxy process; not determined).
- One new failure, `tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message`, which passed in run 2 with the session variables: it needs some session variable, so the clean environment is not a clean answer either.
- Run 2 (session environment) had 9 failures too (the eight plus a sweep test that passed on rerun).

What is shown: with the session's environment the eight fail, with a stripped environment the eight still fail, in the coordinator's own terminal they pass (508 passed, `.dev/issues/1051/coordinator-ccsession-run.log`), and in a clean copy under /tmp run from this session they pass (508 passed, `gate2-clean-copy-ccsession.log`). The last point shows that a run from this session can pass them, so the worktree is the differing part, not only the process context; the clean copy lacks the worktree's `.git` pointer, the 1.3 GB `.dev` folder, `.codegraph` and `.superclaude`. Cause still undetermined.

The final review (fresh subagent) returned `issues` for T5.AC6 twice: a Ruling line that only quotes the coordinator is not a person's confirmation, and no saved log shows `make test` ending green.

Not done: no commit, no push, no pull request. The plan package stays in to-do.
