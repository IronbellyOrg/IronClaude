review: 2 of 4

# Reflect report: second review of the part 01 plan (TASK-WF-proofBase-20261227-043609)

Verdict: FAIL. finding_counts: {blocking: 4, label_high: 4, medium: 5, note: 4}

- R1 Blocking (Missing): line 104 tests the changed-byte stop only on `run`; line 103 the missing-module stop only on `run`; line 107 does not say which commands. Fix: run the changed-byte, no-freeze-file and missing-module tests on `run`, `read`, `score` and `report`, and the "step code does not exist yet" test on every such command, `prepare` and `pilot` included, asserting the named missing thing.
- R2 Blocking (Missing): line 33 passes with a plain sort. Fix: assert that `scored + pilot + reserve` equals `seeded("1672-<check>", ids)`.
- R3 Blocking (Missing): lines 88-91 never require `helper_changed` false when only tests change. Fix: assert it is false in the edited and added cases, including a method inside a `Test` class.
- R4 Blocking (Missing): line 69 replaces the whole version lookup, so `absent` and `timeout` are untested. Fix: fake one level lower (the process call or `PATH`) and test found, not found and timed out with a short limit.
- R5 Medium: line 72 "any listed file". Fix: change a byte in each shared file, the rule file, a `frozen_extra` file and a nested check-folder file.
- R6 Medium: line 30 lets the caller supply required names. Fix: keep the required names of `rules/shared.json` in `common.py` and test through that path.
- R7 Medium: line 99 may run the package `__init__`. Fix: require a plain file-exists test and assert the package was not imported.
- R8 Medium: the duty to list `runner_env.py` in `frozen_extra` is only in the plan. Fix: state it in a comment in `common.py`.
- R9 Medium: line 112 `git status --short` shows nothing after a commit. Fix: compare against base commit a4953a948d and list untracked files.
- R10 Note: requirement 2 has no criterion. R11 Note: Task 6 does not depend on Task 5. R12 Note: the `repo` default is untested. R13 Note: the 500-line limit looks tight (estimate).
