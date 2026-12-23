5d9ec2f8bd4eaa1634a08393b21dd82c4cd272d0

family unrunnable-recorded-command (review r2-1): an evidence line records a paraphrased command.
search: grep -n -e '(patch applied)' artifacts/trials/*-check.txt
before:
S-03-check.txt:1: $ (patch applied) pytest -k 'large commands and slow control': 8 passed in 64.97s (before the change 8 passed in 329.33s)
coupled: the check files of the other trials record their own exact commands

family patch-comment-overclaim (review r2-1): a comment states less than the test asserts.
search: grep -n 'asserts' artifacts/trials/S-03.patch
before:
S-03.patch:12: +# 10 runs per case: T-SPD-5 asserts on the slowest run only, and a 64 KB run takes
coupled: S-03.md, the line 'What still fails'
after:
S-03-check.txt:1: $ (patch applied) uv run pytest tests/hooks/test_launch_level_guard.py -k "test_speed_large_commands or test_speed_large_limit_catches" -q --durations=0 -p no:cacheprovider: 8 passed in 64.97s (the same command before the change: 8 passed in 329.33s)
S-03.patch:12: +# 10 runs per case: T-SPD-5 checks its time limit on the slowest run only (the 1MB-big case
S-03.patch:13: +# also checks the exit codes). A 64 KB run takes 0.5 to 0.9 s, so 100 runs per case added
