# Codegraph grounding: TASK-WF-issueSummary-20261211-151827

## Run state

- index_state: fresh (status answer: 0 added, 0 modified, 0 removed; 5431 files indexed)
- checked_at: 2026-12-11T15:21:07Z (taken right after the status call and the lookups that followed it; the status call itself ran at about 15:19)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1273
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1273
- access: mcp (lookup tools were listed)
- switch SUPERCLAUDE_CODEGRAPH_PRIMITIVES: unset
- degraded tokens: none. Not indexed (read with Read and Grep instead): Markdown files (`pragmatic.md`, the D09 doc), `Makefile`, `hooks.json`.

## Resolved symbols

| Source names | Resolved to | How |
|---|---|---|
| `install_output_styles` | `src/superclaude/cli/install_user_setup.py:205`, copies the whole `output-styles/` tree through `_copy_tree` (`:87`) | codegraph_search, codegraph_node |
| `_package_dir` | `src/superclaude/cli/install_user_setup.py:77` (editable `src/superclaude/<name>` or wheel `_src/superclaude/<name>`) | codegraph_node |
| `install_user_setup` | `src/superclaude/cli/install_user_setup.py:639`, called from `src/superclaude/cli/main.py:238` (install) and `:422` (update, `force=True`) | codegraph_node, Grep |
| `pragmatic-subagent.js` | `src/superclaude/hooks/scripts/pragmatic-subagent.js`; symbols `stylePath` (:7), `source` (:10), `instructions` (:11), `output` (:12); read in full | codegraph_node, Read |
| `_FRESHNESS_SCRIPTS` entry | `src/superclaude/cli/install_hooks.py:68` names `pragmatic-subagent.js`; comment at `:66-67` names `~/.claude/output-styles/pragmatic.md` | Grep |
| `pragmatic.md` | `src/superclaude/output-styles/pragmatic.md`, 34,310 bytes; Work discipline starts at `:119`, Subagent and delegation discipline `:194`, Artifact-based execution and handoffs `:201` | Grep, Read |
| `sync-dev`, `verify-sync` | `Makefile:109` and `:166`; no output-styles step in either | Read |

## Dependents

| Symbol or file | Dependents found | Confirmed how |
|---|---|---|
| `install_output_styles` | `install_user_setup` (`install_user_setup.py:639`), `tests/cli/test_install_user_setup.py:69`, `tests/cli/test_install_keep.py` (lines 111-163, all use only `pragmatic.md` through `_style()`), `tests/unit/test_cli_install.py` (`_install_output_styles` :985, `_MISSING_SOURCE` :1020, manifest `_PACKAGE_RESOURCES["output-styles"]` near :141) | codegraph_callers (9 rows, definition lines), then Read of the test files |
| `pragmatic.md` (text) | `tests/commands/test_pragmatic_plain_english.py`, `tests/commands/test_sweep_command.py:27`, `tests/skills/test_review_prompt_overrides.py:24`, `tests/skills/test_review_severity_mapping.py:23`, `tests/skills/test_review_severity_rule.py:26` | Grep |
| `pragmatic-subagent.js` | no indexed file imports it; named as a string in `install_hooks.py:68`, `hooks.json` (SubagentStart entry), `tests/cli/test_install_hooks.py:100` (stub script), and `docs/testing/v5.0.0/user/D09-hooks-freshness-pragmatic.md` (Step 3 line 69-77, Step 14 line 275-283 name the file the hook reads) | codegraph_node ("no other indexed file depends on it"), Grep |
| wheel packaging | `pyproject.toml:85-86` force-includes all of `src` as `superclaude/_src`, so a new checked-in file under `output-styles/` ships with no packaging change | Read |
| `.claude/output-styles/` | does not exist; `.gitignore:127` (`.claude/*`) ignores it, so it is never staged | Bash `git check-ignore` |

## Pre-check

Read-only check of the plan against the tree (Grep, Read, shell `test`/`sed`; no edit to the plan, no new readiness check).

- Files the plan says exist: 20 of 20 exist. Files the plan says to create (`src/superclaude/cli/pragmatic_helper.py`, `src/superclaude/output-styles/pragmatic-helper.md`, `tests/cli/test_pragmatic_helper.py`, `tests/hooks/test_pragmatic_subagent.py`): all absent, as expected.
- Cited lines hold what the tasks say: `pragmatic.md` lines 121, 138, 194, 201, 203, 205, 230 are the named headings or intro; `main.py:238` and `:422` call `install_user_setup`; `install_hooks.py:66-68` is the comment and the `pragmatic-subagent.js` entry; `hooks.json` 159-178 holds the `pragmatic-subagent` registration; `Makefile` 108-109, 159-163, 166 and the `=== Agents ===`, `=== Commands ===`, `=== Hooks ===` section markers (202, 228, 254) are as cited; `tests/unit/test_cli_install.py:141-144` is the `output-styles` `_names("""pragmatic.md""")` block; `tests/cli/test_install_user_setup.py:15` defines `PKG`; `tests/cli/test_install_keep.py:34-41` defines `STYLE`, `_style`, `_baks`; `pyproject.toml:85-86` and `.gitignore:127` as cited.
- `pragmatic.md` is 34,310 bytes and 34,310 characters (pure ASCII), so the byte count the plan quotes for the marked sections equals the character count.
- Dependents of the touched symbols that no task changes, and why they need no change: `src/superclaude/cli/install_keep.py` (only a docstring naming output-styles; its keep and backup logic is generic), `src/superclaude/skills/sc-sweep-protocol/SKILL.md:33` (prose naming the installed `pragmatic.md`, which still exists). Backup files are named `<name>.bak.<UTC stamp>` and the installer's own docstring says Claude Code does not load them, which implies Claude Code loads other `.md` files in `~/.claude/output-styles/`: UNVERIFIED, so the new `pragmatic-helper.md` may appear in the output style picker; Task 10 records what is observed.
- Codegraph note: the index does not cover Markdown, `Makefile` or `hooks.json`, so those rows come from Read and Grep (no `graph:*` token applies; this is the normal floor).
