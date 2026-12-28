# Task

Share the machine-prefix and nudge lists from the sweep detector

In `src/superclaude/cli/sweep/asks.py` expose the tuple at line 35 (`_INJECTED_PREFIXES`) as the public name `MACHINE_PREFIXES` and the frozenset at line 44 (`_NUDGES`) as the public name `NUDGES`, keeping the private names as aliases so behavior does not change. The only uses are `_is_human_reply` at lines 83 and 85 (Grep over `src` and `tests`: no other use). `detect_asks` reaches 36 symbols (mostly tests), so run the sweep tests after the change. Extend `tests/sweep/test_asks.py` with a test that the public names equal the private ones and that `_is_human_reply` still rejects every prefix and nudge.

Constraints:
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).

Acceptance criteria:
- `MACHINE_PREFIXES` and `NUDGES` are importable from `superclaude.cli.sweep.asks`, and the private names still exist.
- No new module imports `coord_watch` at top level from this file (import-cycle caution of `src/superclaude/cli/asks/module.py:101-103`).
