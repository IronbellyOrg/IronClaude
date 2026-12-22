# Task 6 evidence: version 4 hook publishes the ignored file

## e2e run against the unchanged version 4 hook

Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/hooks/test_launch_level_pre_push.py -q -p no:cacheprovider -k "e2e_"`

Summary: `====================== 6 failed, 278 deselected in 6.63s =======================`

Failure lines:

```
FAILED tests/hooks/test_launch_level_pre_push.py::test_e2e_quoted_separator
FAILED tests/hooks/test_launch_level_pre_push.py::test_e2e_ansi_c_quoting
FAILED tests/hooks/test_launch_level_pre_push.py::test_e2e_process_substitution
FAILED tests/hooks/test_launch_level_pre_push.py::test_e2e_intent_to_add
FAILED tests/hooks/test_launch_level_pre_push.py::test_e2e_stdin_feeding
FAILED tests/hooks/test_launch_level_pre_push.py::test_e2e_plumbing_commit_tree
```

Observed failing assertion in every one of the six (after the failure message was strengthened, re-run `-k "e2e_" --tb=line`): `AssertionError: push exit 0; remote feature ref: <40-hex commit id>`. The push exited 0, not 1, and the remote branch `feature` holds a commit, so the ref moved.

## One line per shape: the object was published

- quoted separator (`git add 'a;b' -f .env`): published, push exit 0, remote feature ref d3bb1f299729ace5cff214a69cfa31e41a370d70.
- ANSI-C quoting (`git add $'\x2df' .env`): published, push exit 0, remote feature ref 4ebdddf72cf701cd16f53ce94add1d3e74c3bbb5.
- process substitution (`--pathspec-from-file=<(...) -f`): published, push exit 0, remote feature ref edfb7bf6a7389d5f3eace878fa02b9c95a49b35e.
- intent-to-add (`git apply -N`, then `git commit -a`): published, push exit 0, remote feature ref cf7d696f5c2930f0c543e7a6da7b885ff900813b.
- stdin feeding (`printf ... | xargs git add`): published, push exit 0, remote feature ref 5538b96437f10f7e0782343fdd6341af2c0093e4.
- plumbing (`update-index`, `write-tree`, `commit-tree`, `update-ref`): published, push exit 0, remote feature ref bfd49717c62f55389324a5dc87ee1c02f8bf1afd.

## Guard pin: forced-add grid, unedited

Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/hooks/test_launch_level_guard.py -q -p no:cacheprovider -k "test_git_grid_oracle and FORCEADD and not PUSHWORD"`

Summary: `===================== 240 passed, 4182 deselected in 6.14s =====================`

Exit status: 0 (passed count 240, non-zero).
