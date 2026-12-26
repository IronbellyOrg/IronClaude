# Codegraph grounding: TASK-WF-plan07SmallGuard-20261226-042844

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-26T04:27:10Z)
- access: mcp
- checked_at: 2026-12-26T04:28:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
- head: 753b36196 (integration after pull request 1917)
- graph tokens: none. The index was used for the readiness check only; every place below was located with Grep and read with Read or `sed -n` at this head.

## Resolved symbols

Line numbers read at head 753b36196. The source's numbers are from commit 62c0bbaaf.

| Source says | Found at head 753b36196 |
|---|---|
| `init_lite.py:267-282` scaffold write | `src/superclaude/cli/init_lite.py:267-282` (`_write_scaffold`); its only call at `:358-359`, after `_write_report` at `:354` |
| `_is_protected_context_path` (`:200`) | `src/superclaude/cli/init_lite.py:200-218` |
| `_write_report` wording (`:247-251`) | `src/superclaude/cli/init_lite.py:243-264`; the refusal at `:247-251` |
| scaffold folder | `SCAFFOLD_DIR_RELPATH = Path(".dev/superclaude/project-guidance")` (`src/superclaude/cli/init_lite.py:29`) |
| `install_codegraph.py:295-306` | `src/superclaude/cli/install_codegraph.py:271-365` (`acquire`); `listed` at `:295`; the branch for a folder that exists and is not listed at `:296-306`; the delete of a listed folder at `:348-349`; receipt marked complete at `:352` |
| `_flip_links` (`:248`) | `src/superclaude/cli/install_codegraph.py:248-264` |
| pinned-version check | `reports_pinned_version` (`src/superclaude/cli/install_codegraph.py:89-94`) |
| discovery | `inspect_binary` (`:97-122`) looks at `PATH` and `~/.local/bin/codegraph` only; `discover` (`:125-128`) |
| `install_agents.py:54-56` | `src/superclaude/cli/install_agents.py:17-108` (`install_agents`); kept files collected at `:54-56`; the "Skipped" block at `:83-88` |
| `install_templates.py:74-76` | `src/superclaude/cli/install_templates.py:32-123` (`install_templates`); kept files collected at `:74-76`; the "Skipped" block at `:101-106` |
| `install_core.py:111-123` | `src/superclaude/cli/install_core.py:111-123` (the note); `same_content` imported at `:12` |
| `same_content` | `src/superclaude/cli/install_keep.py:21-30` |
| `test_install_keep.py:397`, `:287`, `:300` | `tests/cli/test_install_keep.py:425-434` (`test_plain_install_keeps_the_edit_and_makes_no_backup`); `kept_note=False` for agents at `:315` and for templates at `:328` |
| `tests/cli/test_init_lite.py` | `_make_project` (`:38`), scaffold tests at `:216-262`, `:302`, `:335-352` |
| `tests/cli/test_install_codegraph.py` | fixture `box` (`:64-79`), `serve` (`:82-93`), `vdir` (`:96-97`), `stub` (`:38`), `tarball` (`:45`), `test_u22_non_owned_link_is_left_alone` (`:348-360`) |

## Dependents

| Symbol | Dependents (confirmed by Grep and a read of each place) |
|---|---|
| `_write_scaffold` | one call, `src/superclaude/cli/init_lite.py:359`; tests `tests/cli/test_init_lite.py:216`, `:238`, `:302`, `:318`, `:335` reach it through the command |
| `_is_protected_context_path` | `_write_report` (`src/superclaude/cli/init_lite.py:247`); not changed |
| `acquire` | one call, `src/superclaude/cli/install_mcp.py:949` (reads the three-part result); `tests/cli/test_install_codegraph.py` (direct calls and through `install_mcp.install_codegraph_mcp`) |
| `_flip_links` | one call today, `src/superclaude/cli/install_codegraph.py:351`; not changed |
| `install_agents` | `src/superclaude/cli/main.py:209`, `:409` (print the message); `tests/cli/test_install_keep.py:310`; `tests/unit/test_cli_install.py` (not edited); `tests/cli/test_install_failures.py`, `tests/cli/test_update_command.py` (replace it with stubs) |
| `install_templates` | `src/superclaude/cli/main.py:240`, `:430` (print the message); `tests/cli/test_install_keep.py:319-321` |
| the words "differ from this version" | asserted only in `tests/cli/test_install_keep.py` (`:84`, `:88`, `:143`, `:154`, `:181`, `:232`, `:250`, `:263`, `:432`, `:434`); the rows for agents and templates are read only at `:432-434` |

Existing notes of the same kind, for the wording: `src/superclaude/cli/install_core.py:117-121` ("kept file(s)"), `src/superclaude/cli/install_commands.py:99-106` ("kept command(s)"), `src/superclaude/cli/install_user_setup.py:136-149` (`_keep_notes`, one line with a label).

Neighbouring work, read on 2026-12-26: issue 1785 ("Audit follow-up 23: Templates and examples") is open and has no open pull request; no open pull request lists `src/superclaude/cli/init_lite.py`, `src/superclaude/cli/install_codegraph.py`, `src/superclaude/cli/install_agents.py`, `src/superclaude/cli/install_templates.py`, `tests/cli/test_init_lite.py`, `tests/cli/test_install_codegraph.py` or `tests/cli/test_install_keep.py` among its files.

## Pre-check

Checked on 2026-12-26 at head 753b36196, with Grep and reads of each place (no new readiness check).

- Files named by tasks: the eight delivery files exist; `tests/unit/test_cli_install.py`, `tests/cli/test_install_failures.py` and `tests/cli/test_update_command.py` (run, not edited) exist.
- Symbols named by tasks resolve: `_write_scaffold`, `_is_protected_context_path`, `_write_report`, `SCAFFOLD_DIR_RELPATH`, `init_lite_command` (`src/superclaude/cli/init_lite.py:324`), `acquire`, `_flip_links`, `reports_pinned_version`, `_write_receipt`, `write_pointer`, `_path_warning`, `prune_old_versions`, `install_agents`, `install_templates`, `same_content`, `backup_if_differs`, `install_codegraph_mcp` (`src/superclaude/cli/install_mcp.py:922`), `install` (`src/superclaude/cli/main.py:55`), and in the tests `_make_project`, `box`, `serve`, `vdir`, `stub`, `tarball`, `run`, `row` (`tests/cli/test_install_keep.py:334-336`), `_installed_target`.
- Existing tests named by tasks exist under the names the plan uses.
- Dependents no task names: none found.
- Tasks: 5; files missing: 0; symbols unresolved: 0; unnamed dependents: 0.

