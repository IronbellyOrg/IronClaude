71565a9fdefd79721bf004b521dfb692adc2ef4e
family: wrong-count-in-record
defect form: a count in the Task 2 record that the saved run does not give
command: grep -n -E -e '[0-9]+ (tests|passed|failed)' .dev/tasks/to-do/TASK-WF-plan03GuardTextG-20261226-120816/artifacts/t2-red.md
before:
5:- Result: 28 failed, 163 passed. Summary with every test id: `./artifacts/t2-red-run.md` (result line 286).
9:| `test_cd_into_git_folder_is_tamper` | the seven rows of `CD_GIT_TAMPER` | all 28 failed: the guard allows each row today (status 0) |
10:| `test_cd_elsewhere_stays_allowed` | the five rows of `CD_GIT_ALLOWED` | all 20 passed |
11:| `test_clone_keeps_its_unknown_refusal` | `git clone /tmp/r.git` | all 4 passed (refused today with the unknown-command message) |
14:- The 143 tests that the file held before all passed.
coupled sites: none (no other line of the record or of another file states the earlier test count)
after:
5:- Result: 28 failed, 163 passed. Summary with every test id: `./artifacts/t2-red-run.md` (result line 286).
9:| `test_cd_into_git_folder_is_tamper` | the seven rows of `CD_GIT_TAMPER` | all 28 failed: the guard allows each row today (status 0) |
10:| `test_cd_elsewhere_stays_allowed` | the five rows of `CD_GIT_ALLOWED` | all 20 passed |
11:| `test_clone_keeps_its_unknown_refusal` | `git clone /tmp/r.git` | all 4 passed (refused today with the unknown-command message) |
14:- The 139 tests that the file held before all passed.
