5d9ec2f8bd4eaa1634a08393b21dd82c4cd272d0

family note-figure-mismatch and vacuous-apply-check (review r1-1): a note figure that its saved output does not give; a recorded check command that checks nothing when run as written.
search: grep -n -e '30.6' -e 'git apply --check' over artifacts/trials/*.md and *-check.txt
before:
S-03.md:13: | the four control cases together | 30.9 | 30.6 |
S-01-check.txt:2: $ (patch removed) git apply --check artifacts/trials/S-01.patch
S-03-check.txt:2: $ (patch removed) git apply --check artifacts/trials/S-03.patch
coupled: S-01-check.txt records its check the same way
after:
S-01-check.txt:2: $ (patch removed) git apply --check artifacts/trials/S-01.patch
S-03-check.txt:2: $ (patch removed) git apply --check artifacts/trials/S-03.patch
after (re-recorded with the full path from the checkout root):
S-01-check.txt:2: $ (patch removed, from the checkout root) git apply --check --verbose .dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-042138/artifacts/trials/S-01.patch
S-01-check.txt:3: Checking patch .github/workflows/ci-trial.yml...
S-03-check.txt:2: $ (patch removed, from the checkout root) git apply --check --verbose .dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-042138/artifacts/trials/S-03.patch
S-03-check.txt:3: Checking patch tests/hooks/test_launch_level_guard.py...
