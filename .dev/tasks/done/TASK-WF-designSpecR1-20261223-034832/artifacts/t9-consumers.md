# Task 9: readers of pytest result lines and of the old default `-v`

`-v` was removed from `addopts` in `pyproject.toml`; `--strict-markers` and `--tb=short` stay.
Line numbers below are as of 2026-12-23 (the plan's numbers for `scripts/ci_selection.py` and the doc are older).

## Searched

Folders: `scripts/`, `tests/`, `Makefile`, `docs/`, `.github/`, `src/`, `plugins/`, untracked files included.
Patterns: `--collect-only`, `-qq`, `-q` next to pytest, `--quiet`, `PASSED|FAILED|XFAIL|XPASS|SKIPPED`,
`node::id PASSED` lines, `test session starts`, `[ NN%]`, subprocess calls of pytest
(`"pytest"`, `-m pytest`, `pytester`), `--trace-config`, `--fixtures`, `addopts`,
and reads of pytest's verbosity option (`option.verbose`, `get_verbosity`: none).

## Changed

| Hit | Why |
|---|---|
| `scripts/ci_selection.py:1395-1396` (`_collect` and its docstring) | `-qq` to `-q`: it keeps the lines holding `::`, which `-qq` alone no longer prints |
| `tests/ci_support/test_serial_guard.py:32` | `-qq` to `-q`, same reason |
| `Makefile:25` | example comment to `--collect-only -q` |
| `docs/developer-guide/test-suite-and-ci.md:95` | same example |
| `tests/ci_support/test_quiet_run.py` (new) | quiet runs (no flag, and `-q`) list every failed id in the short summary |

## Needs nothing

| Hit | Why |
|---|---|
| `tests/ci_support/test_selection_check.py:1179` (`-qq`) | reads `record.json`, not printed lines |
| `tests/ci_support/test_record.py`, `test_record_xdist.py`, `test_selection_partition.py` | read exit codes, records, or runs in their own temporary trees |
| `tests/ci_support/test_selection_inventory.py:23` | `addopts = ["-v"]` belongs to its own tiny fixture project |
| `tests/hooks/test_launch_job_identity.py:594` (`-q`) | checks the exit code only |
| `.github/workflows/test.yml`, `ci-trial.yml`, `scripts/run_swarm_real_e2e.sh` test runs | pass `-v` themselves |
| `.github/workflows/test.yml:251,255` (`--trace-config`, `--fixtures` greps), `Makefile:35,54` | ran locally without `-v`: the plugin line and the five fixture names are still printed |
| `Makefile:16` (`make test`), `.github/workflows/README.md` | nothing reads the output; README commands are for people |
| `src/superclaude/cli/evidence/summarize.py` (pytest summarizer) | fed a real failing run without `-v` and with `-q`: both give result `fail` |
| `vcs_evidence.py:67` in `sc-git-protocol/scripts` (and plugin mirror) | content guess for saved output files; still matches `-v` output and `FAILED id` summary lines. A quiet run's dot lines do not count towards it |
| `src/superclaude/pr_submit/ci.py:20` | reads `path.py:NN:` traceback lines, same at any verbosity |
| `src/superclaude/skills/sc-task-protocol/SKILL.md:167`, `tests/asks/test_decision_matching.py:327` (`--collect-only -q`) | now print test ids instead of the tree; still a list of the tests |
| `tests/swarm/test_imm_suite.py`, `test_inv_suite.py`, `tests/paid/test_terminal_asks_real.py`, `docs/memory/reflect/*` | prose mentioning `--collect-only` |
| Other `PASSED`/`FAILED` hits in `src/`, `scripts/`, `tests/` | the program's own status words, not pytest result lines |

The full suite was not run here: it runs in CI (coordinator ruling, 2026-12-23).
