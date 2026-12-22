# Scope note: plan against issue 1479 and the model skills (before /sc:implement, 20 Dec)

Checked the plan's module and test lists against issue 1479 (body plus the three correction comments), the worker brief's "Build small" rules and the shape of the model skills (sc-closeout, sc-workflow, sc-implement, sc-release protocols: a script per job, one last status line, prose that says what the session does).

## Modules, each tied to what needs it

- `scripts/common.sh` `expand_rows`, `scripts/file-tests.sh` and `scripts/run-test.sh` headers and refusal, `templates/catalogue.md` comment: acceptance "file-tests.sh rows files 31 test issues" (one row per group).
- New `scripts/live-session.sh` (six verbs): acceptance "every live entry gets a posted result with no person typing", "every session starts with orca agent launch" (plus the two coordinator-approved shell exceptions), "installed commit equals the staging head", "W2b moves the test workspace with no person step"; corrections 08b and 08c.
- `SKILL.md`, `refs/run.md`, `refs/helpers.md`, `refs/result.md`, `refs/promote.md`: the same acceptance items in the skill's own words, plus "no [PERSON] step can hold the verdict"; `refs/promote.md:71` is the person-activation text correction 08c removes.
- Step files `README.md`, `G01`, `G06`, `G15` (Step 23 only), `G17`, `XC-cross-cutting.md` (A5), `rehearsal.md` line 79: the live entries the issue names, A5 Parts 2 and 3 (correction 08b: `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0`), and the rows that no longer exist.
- `CHANGELOG.md` `[Unreleased]`: the brief's heading rule.

## Tests

- New `tests/skills/test_release_testing_live_session.py`: one small test per script behaviour (10), each a behaviour the design or a review requires; no prose pin.
- Updated, not added: `test_release_testing_file_tests.py`, `test_release_testing_record.py`, `test_release_testing_coverage.py`, `test_release_testing_step_files.py`, `test_release_testing_e2e_install.py` (script list); pins of removed text in `test_release_testing_protocol.py` are deleted, never rewritten.

## Cut or kept out

- Nothing in the plan goes beyond the issue and its reviews; no module or test was cut.
- Kept out on purpose: `human_rows` and the `human` Runner, `docs/designs/sc-release-testing.md`, `scripts/record.sh` (design section 6).
- Six Medium findings of the second plan review stay follow-up candidates (package contract `unresolved`); they are not added as scope. Where one of them shows up as a real failure in Task 12's live proof, Task 12's own rule applies (fix the script with its test, or the step file, and rerun from `ready`).
