eddca6e5354766407b5e3b584e4a0261cdb49a78
family: ac3-whole-file-run-unverified
defect form: an evidence file named in a review brief holds no result line (`exit:`), because the run it records had not finished when the brief was written.
command: grep -n -F -e 'exit:' -e 'finished:' -- .dev/issues/925/regression-ccsession-tests.txt
before-output (run while the whole-file run was still going): no hit; the file held only the `command:` line and the `started:` time.
coupled sites: none; the other three AC3 results (`make sync-dev`, `make verify-sync`, `make lint`) are printed by `/tmp/rf925-t8pre.sh` and are recorded in the codegraph note of the prompt, with `git diff --cached --name-only` empty.
after: the run finished; the probe command now hits `exit: 0` (line 22) and `finished: 2026-12-22T04:35:12Z` (line 23), below `557 passed in 259.58s` (line 21). The results of the other three checks are in `.dev/issues/925/regression-checks.txt`.
