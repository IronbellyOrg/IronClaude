# Regression gate: two fixes made after the tasks

The full test run (`make test`, 47229 passed, 2 failed, output `.dev/issues/1456/regression-test.txt`) failed two tests that Task 1 and Task 2 caused by changing `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`. Both are bookkeeping files that list the lines of that script, so each got one entry. Neither is a task of the plan; they are listed here so the final review can read them.

| File | Change |
|---|---|
| `tests/skills/test_worker_contract.py` | one new classification entry (`never-worker`, the closeout reason) for the new read `fj=$(gh pr view "$PR" --repo "$GH_REPO" --json files,baseRefName ...)` of the precedent step; fixes `test_every_write_verb_hit_is_classified` |
| `docs/testing/release/a6-baseline.md` | the line of the existing unscoped `gh api "users/$login"` read moved from `settle.sh:669` to `settle.sh:693`, because the lines above it grew; fixes `test_every_gh_line_is_repo_scoped_or_in_the_baseline` |

After both fixes the two test files pass (1673 passed, `.dev/issues/1456/regression-test-rerun.txt`); `make lint` and `make verify-sync` pass (`regression-lint.txt`, `regression-verify-sync.txt`).

`make build-plugin` cannot run in this checkout: `scripts/build_superclaude_plugin.py` reads `plugins/superclaude/manifest/metadata.json`, which is not in `HEAD` (`git cat-file -e HEAD:plugins/superclaude/manifest/metadata.json` fails), so the build fails with FileNotFoundError before and after this change (`.dev/issues/1456/regression-build-plugin.txt`). The plugin copies of the closeout files were made as byte copies of `src/` instead, and a test (`test_closeout_plugin_mirror_is_a_byte_copy_of_src`) pins that.
