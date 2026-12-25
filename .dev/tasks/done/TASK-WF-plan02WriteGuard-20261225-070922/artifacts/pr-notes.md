# Pull request notes: write guard (sub-issue 1829 of issue 1763)

## What changed, by audit finding

- C-1047: `tests/cli/eval/test_hard_guard_real_home.py` no longer reads or writes the developer's own `~/.claude`. Its fixture builds a stand-in home folder inside pytest's temporary folder and points `HOME` at it, so the tests run on every machine with no skip and no cleanup, and they now require that a refused setup adds no entry at all.
- C-0423: `_resolve_prefix` in `src/superclaude/cli/eval/config.py` resolves the parent of an allowed folder but not the folder's own name, so an allowed folder that is itself a symbolic link no longer allows the link's target. Three new tests cover it (two in `tests/cli/eval/test_scratch_root_allowlist.py`, one in `tests/cli/eval/test_symlink_attacks.py`).
- C-0511: the path-safety pattern in `src/superclaude/cli/eval/artifact_layout.py` refuses the names `.` and `..`, which named the folder shared by all evaluations and the run folder itself. `.hidden` and `a..b` stay accepted (new test in `tests/cli/eval/test_artifact_layout.py`).

Refs IronbellyOrg/IronClaude#1829
Refs IronbellyOrg/IronClaude#1763

## Behaviour change to know about

- A developer who made `/tmp/eval-runs` or `.dev/eval-runs` a link to another disk is refused after this change and must use a real folder or a mount.

## Not done

- Two things are not done: a link deeper inside a folder given with `--output-dir` is still followed, and a folder replaced by a link after the check is not detected.

## Other notes

- `docs/eval/scratch-roots.md` line 19 still says the repository root "anchors against process CWD via `Path.resolve()`"; after this change that wording is imprecise (the parent is resolved, the last name is not). The plan allowed one sentence of that document to change, so the line is left as it is.
- The sub-issue text says this change merges after part 1 (sub-issue 1828). The coordinator lifted that order: it is built on the current integration branch.
- Every other audit finding: out of scope for this run, stays recorded in issue 1703.
