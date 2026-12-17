# Result: eval scratch-root race (PR 1326 flake)

Status: fix done and verified locally; pull request link at the bottom.

## Cause
Two rejection tests compared a before/after listing of `/tmp/eval-runs`. Under pytest-xdist,
the `allowlisted_output_dir` fixture of another worker (used by `test_eval_run.py`, for
example `no-pty-all`) writes into `/tmp/eval-runs/pytest-<12-hex>/` at the same time, so the
listing differed even though the rejection path wrote nothing. The scratch root is a hardcoded
default (`config.py`, `_default_allowed_scratch_roots`) with no setting to move it, and the
rejection code paths never receive a scratch root, so a private root would not test anything.

## Fix (tests only, no source change)
- `tests/cli/eval/conftest.py`: one shared `scratch_snapshot` fixture. It walks the root with
  `os.walk`, skips top-level folders named exactly `pytest-<12 hex>` (the name the fixture
  mints) and does not descend into them, so a worker deleting one mid-walk cannot break it.
  A missing root gives an empty set.
- `test_schema_id_rejection.py` and `test_schema_validate.py`: dropped their two copies of the
  old `rglob` helper and use the fixture (4 tests: schema rejected, unsafe id rejected, CLI
  describe rejects, validate_manifest rejection). The invariant is unchanged: any other new
  entry under `/tmp/eval-runs` still fails them.

## Tests added (`tests/cli/eval/test_scratch_snapshot_race.py`, 9 cases)
- Concurrent fixture writer ignored: a temp root, the real `/tmp/eval-runs` with the real
  fixture, and a rejection wrapped around a concurrent write.
- Real writes still caught: a stray top-level entry, `pytest-short`, `pytest-<hex>.bak`,
  a fixture-style name below the top level, and a new file inside a pre-existing non-fixture
  folder.
- Missing root gives an empty snapshot.
- Failing first: before the fixture existed all 9 errored; the old `rglob` logic reports the
  concurrent `pytest-eb4f25e5f0ac/...` entries as a delta (checked by hand).

## Verification (this worktree)
- `tests/cli/eval` with xdist: 1345 passed, 4 skipped, repeated 4 times with `-n 4/8 --dist loadfile`.
- `ruff check` and `ruff format --check` on `tests/cli/eval`: clean.
- `make verify-sync`: passes after `make sync-dev` (the fresh worktree had no `.claude/` copies).
- `make lint-architecture`: pass, 0 errors, 5 existing warnings.

## Separate flake seen, not fixed (out of scope)
With `-n 4` (default load distribution, CI uses `-n auto`) `test_ban_import_rule.py::
test_clean_tree_passes_ruff_check` failed twice: it lints `src/superclaude/cli/eval/` while a
sibling test in the same file writes a probe `import anthropic` file there on another worker.
It passes alone and under `--dist loadfile`. Needs its own issue.

## Pull request
{{PR_LINK}}
