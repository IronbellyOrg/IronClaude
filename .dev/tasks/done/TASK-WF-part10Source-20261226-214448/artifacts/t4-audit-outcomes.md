# Issue 1766, part 10: outcomes for the six audit statements

Ready to copy into the pull request text, together with the saved reference searches below.

| Audit statement | Outcome | File that shows it |
|---|---|---|
| C-0529 | Removed: the unused session id check `validate_session_id` and its pattern are deleted from the hook installer. | `src/superclaude/cli/install_hooks.py` (diff); `./artifacts/t1-outcome.md` |
| C-1243 | Removed with the check: its only test is deleted, and the fault the audit named (an id ending in a line break was accepted) goes with it. | `tests/cli/test_install_hooks.py` (diff); `./artifacts/t1-outcome.md` |
| C-1404 | Corrected: the comment above the hook script list now says what the list holds and that its name is historical; the name `_FRESHNESS_SCRIPTS` is kept because the `Makefile`, an evaluation suite, tests and documents use it. | `src/superclaude/cli/install_hooks.py` (diff); `./artifacts/t3-outcome.md` |
| C-1217 | Removed: the unused module `src/superclaude/cli/prompt_policy.py` is deleted. | `src/superclaude/cli/prompt_policy.py` (deleted); `./artifacts/t2-outcome.md` |
| C-0585 | Removed with the module: nothing reads the policy file at import any more. | `./artifacts/t2-outcome.md` |
| C-0230 | Settled by the same removal: the test reads `src/superclaude/core/BASH_INSPECTION_POLICY.md` directly; the one assertion that compared the loader with its own constant is removed. | `tests/cli/test_bash_inspection_policy.py` (diff); `./artifacts/t2-outcome.md` |

## Saved reference searches (made before each change)

- `git grep -n -F 'validate_session_id' -- . ':!.dev' ':!.claude-audit'`: `./artifacts/t1-refs-before-validate.md` (9 lines: the function, its test, and the released line `CHANGELOG.md:1214`).
- `git grep -n -F '_SESSION_ID_PATTERN' -- . ':!.dev' ':!.claude-audit'`: `./artifacts/t1-refs-before-pattern.md` (2 lines, both in the hook installer).
- `git grep -n -F 'prompt_policy' -- . ':!.dev' ':!.claude-audit'`: `./artifacts/t2-refs-before-module.md` (2 lines: the test's import and `PROJECT_INDEX.json:93`).
- `git grep -n -F 'load_bash_inspection_policy' -- . ':!.dev' ':!.claude-audit'`: `./artifacts/t2-refs-before-loader.md` (4 lines: the module and its test).
- `git grep -n -w -F 'BASH_INSPECTION_POLICY' -- '*.py'`: `./artifacts/t2-refs-before-constant.md` (23 lines; only the module and its test use the constant, the others name the policy file as text or are under `.dev`).
- `git grep -n -F '_FRESHNESS_SCRIPTS' -- . ':!.dev' ':!.claude-audit'`: `./artifacts/t3-refs-before.md` (65 lines in 14 files; the name is kept, so none is updated).

## After the changes

- `./artifacts/t1-refs-after.md`: only `CHANGELOG.md:1214` still names the check; it is a line of an earlier release and stays as written.
- `./artifacts/t2-refs-after.md`: no line names the module or its loader.
- `./artifacts/t3-refs-after.md`: the same 14 files and 65 lines.
- The changelog entry of this part (added by Task 4) names the check, the module and the list, so a search run now also lists the new lines of `CHANGELOG.md` under `## [Unreleased]`; that is expected.

## Closing checks

- `make lint`: `./artifacts/t4-lint.md` (exit code 0).
- `make sync-dev`, then `make verify-sync`: `./artifacts/t4-verify-sync.md` (both exit code 0).
- Three affected test files with a temporary HOME: `./artifacts/t4-tests.md` (42 passed).
- `grep -rnI "prompt_policy\|validate_session_id" src tests`: `./artifacts/t4-grep.md` (prints nothing, exit code 1).
- `git diff --stat origin/integration -- src`: `./artifacts/t4-diffstat.md` (6 lines added, 35 deleted).
- The hook installer test file, run by the coordinator after Task 1: `./artifacts/t1-install-hooks-tests.md` (56 passed). The coordinator runs it once more before the commit.

## Sentence for the pull request text (from Task 1)

The released changelog line `CHANGELOG.md:1214` calls the removed check a hardening helper that the hook scripts never called; today the hook scripts that put the session id into a file name check it themselves (the list of scripts and lines is in `./artifacts/t1-outcome.md`).
