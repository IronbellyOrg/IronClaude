# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since index)
- checked_at: 2026-12-25T06:29:24Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1763
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1763
- access mode: MCP (`codegraph_status`, `codegraph_callers`); every row below was confirmed with Read or Grep before the plan named it
- graph tokens: none

## Resolved symbols

| Symbol or place | File and lines (read) | Note |
|---|---|---|
| `_resolve_prefix` | `src/superclaude/cli/eval/config.py:153-162` | returns `Path(prefix).expanduser().resolve(strict=False)`; resolves the last name too |
| `resolve_scratch_root` | `src/superclaude/cli/eval/config.py:165-248` | candidate is fully resolved (line 239); strict sub-path rule (line 245) |
| `containment_guard` | `src/superclaude/cli/eval/isolation.py:211-325` | check 2 builds prefixes with `_resolve_prefix` (line 308) |
| `HomeIsolation.setup` | `src/superclaude/cli/eval/isolation.py:443-576` | pre-check before `mkdir` builds prefixes with `_resolve_prefix` (line 549) |
| `_EVAL_ID_PATH_SAFETY_PATTERN` | `src/superclaude/cli/eval/artifact_layout.py:101` | `^[A-Za-z0-9_.-]{1,64}$`; accepts `.` and `..` |
| `compose_per_eval_dir` | `src/superclaude/cli/eval/artifact_layout.py:229-243` | the only user of the pattern in `src/` (line 240) |
| `real_claude_dir` fixture | `tests/cli/eval/test_hard_guard_real_home.py:112-134` | returns `Path.home() / ".claude"`, skips when absent |
| `cleanup_leaked_eval_homes` fixture | `tests/cli/eval/test_hard_guard_real_home.py:205-238` | deletes folders inside the real `~/.claude` |
| leaked-folder assertions | `tests/cli/eval/test_hard_guard_real_home.py:303-312` and `559-576` | accept new entries with the test prefix |
| `test_resolve_prefix_helper_handles_relative_and_absolute` | `tests/cli/eval/test_scratch_root_allowlist.py:210-220` | compares with `Path(...).resolve()` |
| `test_rejects_non_allowlisted_paths` | `tests/cli/eval/test_scratch_root_allowlist.py:124-136` | line 136 expects `Path("/tmp/eval-runs").resolve()` in the allowed list |
| doc sentence | `docs/eval/scratch-roots.md:37-39` | says the roots are "resolved symlink-free via `Path.resolve()`" |

## Dependents

| Changed symbol | Dependents (confirmed) |
|---|---|
| `_resolve_prefix` | `resolve_scratch_root` (`config.py:233`, `236`); `containment_guard` (`isolation.py:308`); `HomeIsolation.setup` (`isolation.py:549`); test `test_resolve_prefix_helper_handles_relative_and_absolute` |
| `resolve_scratch_root` (indirect) | `src/superclaude/cli/eval/commands.py:856`, `1737`, `1753`; the violation is mapped to exit code 2 at `commands.py:1755-1757` |
| `_EVAL_ID_PATH_SAFETY_PATTERN` | `compose_per_eval_dir` (`artifact_layout.py:240`), which `allocate_per_eval_paths` calls (`artifact_layout.py:265`); `tests/cli/eval/test_eval_id_regex.py:251-268` (pins `my_eval-1.0` valid, `../etc/passwd` invalid) |
| `compose_per_eval_dir` | `tests/cli/eval/test_artifact_layout.py:158-176`; `tests/cli/eval/test_artifact_reproducibility.py:248`, `426`, `453` (all pass the id `E1` or a schema-valid id) |

Searched with Grep for `symlink_to(` in `tests/cli/eval`: no existing test puts a linked folder in the allowed list and expects it to be accepted (files seen: `test_symlink_attacks.py`, `test_hard_guard_real_home.py`, `test_defense_in_depth.py`, `test_path_containment.py`, `test_disk_budget.py`).

On this machine `/tmp/eval-runs` is a real folder and `.dev/eval-runs` does not exist (checked with `ls -ld`).

## Pre-check

Checked 4 tasks against the code read above (no new readiness check).

| Task | Files it names exist | Symbols resolve | Dependents named |
|---|---|---|---|
| Task 1 | yes (`tests/cli/eval/test_hard_guard_real_home.py`) | `real_claude_dir`, `cleanup_leaked_eval_homes`, the two tests with leaked-folder assertions, `test_hard_guard_contract_pin`: all found | not applicable (test file only) |
| Task 2 | yes (`config.py`, `test_scratch_root_allowlist.py`, `test_symlink_attacks.py`) | `_resolve_prefix`, `resolve_scratch_root`, `HomeIsolation.setup`, `containment_guard`, the two existing tests whose expected value changes: all found | all three callers and the exit-code mapping in `commands.py` are named |
| Task 3 | yes (`artifact_layout.py`, `test_artifact_layout.py`) | `_EVAL_ID_PATH_SAFETY_PATTERN`, `compose_per_eval_dir`, `allocate_per_eval_paths`: all found | `test_eval_id_regex.py` and `test_artifact_reproducibility.py` are named |
| Task 4 | yes (`docs/eval/scratch-roots.md`) | the sentence is at lines 37-39 | `tests/cli/eval/test_scratch_root_policy.py` reads the document (lines 338, 347) and is named |

Dependents of touched symbols that no task names: none found.
Result: 4 tasks checked, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.

