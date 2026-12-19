model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified spawn path for a GPT T1 model on this install
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | The dash test (attempt-2.diff:214-216) only checks for exit code 2 and empty stdout. The start-state code exits the same way for an unknown flag, so it passed before the edit (review-2.md:4). The test also passes `--commit` as the value. For `--coder-repo` that value fails because it has no slash, not because of the dash. The new `coder-repo` check (attempt-2.diff:70) matches `^[A-Za-z0-9_.-]+/...`, which allows a leading dash, so `-acme/tools` is accepted today. The brief's line 10 requires refusing a dash-first value for each new flag. Two more tests use none of the new flags, so they also pass at the start state: attempt-2.diff:270-276 uses only `--development` and `--commit`, which are already in the start list (attempt-2.diff:41), and attempt-2.diff:279-284 reads text that the start file also satisfies. | Feed each flag a value that is valid except for its leading dash: `-acme/tools`, `-build.yml`, `-stage`. Assert each flag's own message through `refused(...)`. Add a no-leading-dash rule to the `coder-repo` check. Make the two always-green tests depend on the new flags. Re-save `t1-red.log` from the start-state `common.sh`. |
| T1.AC2 | It was met in attempt 2 (review-2.md:3). | Keep it. Rerun the four existing test files after the `coder-repo` change. |
| T1.AC3 | It was met in attempt 2 (review-2.md:3, attempt-2.diff:12-14). Adding a line to `common.sh` would move 266, 270 and 276. | Put the dash rule on the existing `coder-repo` line (attempt-2.diff:70) so no line moves. If a line is added anyway, rerun `test_release_testing_baselines.py` and fix `a6-baseline.md` lines 27-29. |
| T1.AC4 | It was met in attempt 2 (review-2.md:3). | No new `jq` check and no `refuse` call. The dash refusal uses `usage_error` like the rest. |
| T1.AC5 | It was met in attempt 2 (review-2.md:3, attempt-2.diff:35-38). | Keep it. |

differs-by: the dash-value tests use values that are valid except for the leading dash and assert each flag's own refusal message. That exposes and fixes the leading-dash gap in `--coder-repo`, which attempt 2's `--commit` value hid.

steps:
1. In `common.sh`, change the `coder-repo)` regex line (attempt-2.diff:70) to `[[ "$value" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]] && [[ "$value" != -* ]] || usage_error "--coder-repo needs owner/repo"`. Keep it on one line so no line number moves.
2. In the test file, replace the dash test with three parametrized cases, each checked with `refused(...)`: ("--coder-repo", "-acme/tools", "--coder-repo needs owner/repo"), ("--coder-workflow", "-build.yml", "--coder-workflow needs a workflow file name"), ("--coder-ref", "-stage", "the value of --coder-ref is not a branch name").
3. Rewrite the last-value-wins test to use one new flag: `parse_flags 'development coder-ref' --development a --coder-ref x --development b`, expecting `b x`.
4. In the jq/refuse text test, first assert `"coder-repo)" in new_block`, then keep the existing checks.
5. Make the red run against the start state (copy the edited common.sh away, write the start-state version from git over it with git show, no stash, run the new test file, save to t1-red.log, copy the edit back); every test should fail, summary 0 passed.
6. Run the new test file and save to t1-green.log; run the four existing release-testing test files; update a6-baseline.md lines 27-29 only if the baselines test names new numbers.
7. Run `make sync-dev`. Stage `.dev/tasks` only. Never stage `.claude/`.

(parent note: this answer cites `common.sh:144`, a file the failed attempt changed, so it fails the parent citation check; adviser A's answer passed and won.)
