# Task 10 red-green record: a read-only `gh` family in the engine allowlist

Runs were made from `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2` with `PYTHONDONTWRITEBYTECODE=1`
and `-p no:cacheprovider`. Raw output: `./artifacts/t10-run-red.txt`, `t10-run-green.txt`,
`t10-run-mutations.txt`, `t10-run-final.txt`.

Change:
- `src/superclaude/cli/engine/allowlist.py`: `PR_LIST_LIMIT = 300` (the only place `300` is written),
  `GH_PR_LIST` (one `Policy` template, `<repo>` placeholder pattern `[A-Za-z0-9_.][A-Za-z0-9_.-]*/[A-Za-z0-9_.-]+`),
  `check_gh(argv)`.
- `src/superclaude/cli/engine/contract.py`: `Allowlist.gh` (default `()`) and `Allowlist.check_gh` (default `None`).
- Tests: new `tests/engine/test_allowlist_gh.py` (36 cases); `tests/engine/test_callsite_inventory.py` registers the
  family in `POLICIES` (`"gh": GH_PR_LIST`) and adds `test_only_the_gh_policy_admits_the_gh_argv_and_it_admits_nothing_else`.

## Red run (before the change to `allowlist.py` and `contract.py`)

| Command | Exit | Key line |
|---|---|---|
| `uv run pytest tests/engine/test_allowlist_gh.py -q -p no:cacheprovider` | 2 | `ImportError: cannot import name 'GH_PR_LIST' from 'superclaude.cli.engine.allowlist'` / `1 error` (the whole file, so every rejection case that calls `check_gh` fails before the change) |
| `uv run pytest tests/engine/test_callsite_inventory.py -q -p no:cacheprovider` | 2 | same `ImportError` / `1 error` |

## Green run (after the change)

| Command | Exit | Result |
|---|---|---|
| `uv run pytest tests/engine/test_allowlist_gh.py -q -p no:cacheprovider` | 0 | `36 passed` |
| `uv run pytest tests/engine/test_callsite_inventory.py -q -p no:cacheprovider` | 0 | `16 passed` |

## Temporary mutations (reverted; `diff` against a backup printed `identical`)

| Mutation of `allowlist.py` | Command | Exit | Result |
|---|---|---|---|
| A: `<repo>` pattern widened to `.+` | `uv run pytest tests/engine/test_allowlist_gh.py -q -p no:cacheprovider` | 1 | `9 failed, 27 passed`: the url, host, three-part, no-owner, leading-dash, leading-slash, space, newline and flag repository cases do not raise |
| B: the limit token made a `\d+` placeholder instead of `str(PR_LIST_LIMIT)` | same | 1 | `5 failed, 31 passed`: `a different limit`, `limit 100`, the written-once test, the template-shape test and the call-site helper test fail |

## Other checks

| Command | Exit | Result |
|---|---|---|
| `uv run ruff check` on the four touched Python files | 0 | `All checks passed!` |
| `uv run ruff format --check` on the same files | 0 | `4 files already formatted` (after one reformat of a comment line in the new test) |
| `uv run pytest tests/engine/test_allowlist_gh.py test_allowlist_sweep.py test_callsite_inventory.py test_callsite_static.py test_allowlist_asks.py test_allowlist_watch.py test_allowlist_isolation.py -q -p no:cacheprovider` | 0 | `177 passed` |
| `uv run pytest tests/engine -q -p no:cacheprovider` | 0 | `632 passed in 101.99s` |
