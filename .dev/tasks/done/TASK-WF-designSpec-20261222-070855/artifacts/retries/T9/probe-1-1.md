571205c47ba30b652cf22ee4dbc8a8e59a72126f

# Family probe, Task 9, fix round 1

## t24-not-extended
- Defect form: `test_t24_no_bypass_hint_in_any_refusal` checks only the old refusals; a separate `test_no_bypass_hint_in_new_refusals` covers the three new codes and its comment says t24 "stays as it is".
- Search: `grep -n "stays as it is" tests/hooks/test_launch_level_pre_push.py`
- before: `2620:    # stays as it is. Every hook line (the ones with a code) carries the prefix P, and no`
- Coupled sites: the helper that builds the three new refusals (new), `test_t24_no_bypass_hint_in_any_refusal` (line ~1117), `test_no_bypass_hint_in_new_refusals` (line ~2618), Task 9 section of `t7-v4-failures.md`.

## f12-test-missing
- Defect form: no test proves the runner passes `--literal-pathspecs` only on the P6 allowance `ls-tree`; the fake git records only the subcommand.
- Search: `grep -n "literal-pathspecs" tests/hooks/test_launch_level_pre_push.py`
- before: lines 2143 and 2152 (comments), 2405 (`commit_exact` add); no assertion about the runner flags.
- Coupled sites: `STUB_HEAD` / `git_stub` / `calls_made` (stub helper), `test_allowed_delete_then_readd` (the allowance scenario), Task 10 runner (`l2_git`), `t7-v4-failures.md`.

## colon-nondiscriminating
- Defect form: `test_path_leading_colon` uses `:x.log` under the rule `*.log`, which also matches the stripped name `x.log`, so a hook that dropped the `./` prefix would still refuse.
- Search: `grep -n ":x.log" tests/hooks/test_launch_level_pre_push.py`
- before: `2457` (comment), `2459` (`byte_leak(repo, ":x.log")`), `2461` (`ignored(r, ":x.log")`).
- Coupled sites: `byte_leak` / `ignores` helpers (the `./` check is there), probe supplement test `test_probe_15_supplement_colon_names_with_dot_slash_prefix` (rule `:*.key`), `t7-v4-failures.md`.

## after
- t24-not-extended after: `grep -n "new_refusal_errors" tests/hooks/test_launch_level_pre_push.py` shows the helper and its use in test_t24_no_bypass_hint_in_any_refusal; "stays as it is" no longer occurs (0 hits); the separate test was folded into t24.
- f12-test-missing after: `grep -n "literal-pathspecs" tests/hooks/test_launch_level_pre_push.py` now also shows test_runner_flags_literal_pathspecs_only_on_the_allowance; the stub records full argument lines (sibling .args file, full_calls/split_call).
- colon-nondiscriminating after: `grep -n ":x.log" tests/hooks/test_launch_level_pre_push.py` has 0 hits; the test uses :x.key with rule :*.key and asserts the bare name is not ignored (rc 1).
