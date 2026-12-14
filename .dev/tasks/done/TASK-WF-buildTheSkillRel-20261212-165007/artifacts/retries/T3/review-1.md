start sha: c0f86deeca409739a282525341e8cf5b65dba103
review 1-1 (prompt-1-1.md): T3.AC1, AC3, AC4 met; T3.AC2 unmet.
F1.1 ac=T3.AC2 family=state-test-coverage (blocking): the first-command assertion covered only the first run of the step test, not TAGGED or DONE.
F1.2 ac=scope family=state-word-definition (blocking, constraint): a tag on an ordinary commit printed TAGGED, so PREP could never see a leftover tag.
F1.3 (advisory): the MERGED line prints before shape runs; left as is (the plan requires both lines and exit 1).
Fix pass 1: run_state clears the call logs per run and each word asserts its own first command; TAGGED requires a two-parent tag commit, else NO_PR with stray_tag; new test for the leftover tag. 71 passed, 1 skipped.
