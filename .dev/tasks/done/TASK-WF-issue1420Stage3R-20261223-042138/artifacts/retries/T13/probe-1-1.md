e0b4595fd04511606a45fcd558c502bdb93a1dca

families of review r1-1: note-false-claim
search: grep -n -e '**Risk:**' .dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-042138/artifacts/trials/S-09.md
before:
7: - **Risk:** a failure of the resolve command now shows as a failure of the tests that use it, not as an error when the file is imported.
after:
7: - **Risk:** low. The resolve command runs through Click's test runner, which catches errors, so a failing command showed up only in the tests that read its output before this patch, and still does.
search: grep -n -e 'tests slept' .dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-042138/artifacts/trials/S-10.md
before:
3: - **Change (`S-10.patch`, file `tests/unit/test_ccsession_tiers.py`):** two tests slept 1 s to let a paused reply start. The stand-in gateway now sets a signal once it has sent the reply's headers and first event, and the two tests wait for that signal for at most 30 s. The shim start loop already polls for readiness and is unchanged. Every cooldown wait and every scripted pause is unchanged. No test is removed.
after:
(no hit)
search: grep -n -e 'Expected saving' .dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-042138/artifacts/trials/S-10.md
before:
6: - **Expected saving (prediction, unverified):** about 2 s of worker time, one for each of the two tests; too small to show in a whole run.
after:
6: - **Expected saving (prediction, unverified):** about 3 s of worker time, one for each of the three tests; too small to show in a whole run.
