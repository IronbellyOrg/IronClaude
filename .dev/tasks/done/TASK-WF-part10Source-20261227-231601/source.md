# Issue 1775, part 10: move session-init.sh into the hooks scripts folder

Refs IronbellyOrg/IronClaude#1775 (part 10). Finding C-1150. Base: origin/integration 3f15de4b5.

## Problem

`session-init.sh` is the only hook script outside `src/superclaude/hooks/scripts/`. The installer and the Makefile each carry a special case for it.

## Required change

- Move `src/superclaude/scripts/session-init.sh` to `src/superclaude/hooks/scripts/session-init.sh` with `git mv`, content and mode unchanged.
- `src/superclaude/cli/install_hooks.py`: add the name to `_FRESHNESS_SCRIPTS`; remove `_LEGACY_SCRIPTS`, its copy loop, `_get_legacy_scripts_source` and the argument that carries it; correct the comment that names the old folder.
- `Makefile`: remove the sync-dev special copy (lines 130-133) and the verify-sync exception `case "$$name" in session-init.sh) continue;; esac;` (line 268). Removing the exception only makes the check ask more: the installed copy must now have a source in the hooks folder.
- Tests that use the removed names or the old path: `tests/unit/test_cli_install.py` (the two package lists, the resolver table, the hooks installer expectation), `tests/cli/test_install_hooks.py` and `tests/cli/test_settings_write_safety.py` (their fake source folders and the replaced lookup), `tests/skills/test_release_testing_coverage.py` (imports the removed list).
- Documents and catalogue that name the old source path: row G17 of `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`, `src/superclaude/scripts/README.md`, `docs/designs/worktree-write-boundary.md:61`, `docs/developer-guide/technical-architecture.md:70`, `docs/developer-guide/session-memory.md:72`, `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:1574`.

Not edited: `hooks.json` (the registered installed path stays `~/.claude/hooks/session-init.sh`), documents that name only the installed path, `docs/designs/sc-release-testing.md` (its count is dated), history, saved test records and release guides.

## Acceptance checks

- A new test fails before the change: the installer's script list holds `session-init.sh` and the package holds it in `hooks/scripts/`.
- An install into a temporary home gives `hooks/session-init.sh` with the same bytes and mode 0755, and the same registration.
- `make verify-sync` passes on a fresh copy with both Makefile cases gone.
- The reference search is shown before and after.
- No guard or check refuses less. Tests run hook scripts only with temporary folders. No installed hook and no settings file is touched. No test is deleted or loosened.
- `tests/cli/test_install_hooks.py` cannot be run by the worker (the launch guard refuses its name); the coordinator runs it. `tests/cli/test_verify_sync_hooks.py` is run alone.

## Revision 1

- Replaces package: TASK-WF-part10Source-20261227-231227 (archived under .dev/tasks/archive/TASK-WF-part10Source-20261227-231227/)
- Review report: .dev/reflect/pre-part10Source-20261227/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
