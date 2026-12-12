# Codegraph grounding: TASK-WF-issueSummary-20261211-162715

Carried from the superseded package TASK-WF-issueSummary-20261211-151827 (archived under `.dev/tasks/archive/`) and updated for revision 1 of the plan (see `./artifacts/revision-log.md`). The readiness check ran once, in the first run; later waves reused it.

## Run state

- index_state: fresh (status answer: 0 added, 0 modified, 0 removed; 5431 files indexed)
- checked_at: 2026-12-11T15:21:07Z (reflect re-checked at 2026-12-11T15:25:20Z: still fresh)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1273
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1273
- access: mcp (lookup tools were listed)
- switch SUPERCLAUDE_CODEGRAPH_PRIMITIVES: unset
- degraded tokens: none. Not indexed (read with Read and Grep instead): Markdown files (`pragmatic.md`, the test guides), `Makefile`, `hooks.json`, the CI workflow.

## Resolved symbols

| Source names | Resolved to | How |
|---|---|---|
| `install_output_styles` | `src/superclaude/cli/install_user_setup.py:205`, copies the whole `output-styles/` tree through `_copy_tree` (`:87`) | codegraph_search, codegraph_node |
| `_package_dir` | `src/superclaude/cli/install_user_setup.py:77` | codegraph_node |
| `install_user_setup` | `src/superclaude/cli/install_user_setup.py:639`, called from `src/superclaude/cli/main.py:238` (install) and `:422` (update, `force=True`) | codegraph_node, Grep |
| `pragmatic-subagent.js` | `src/superclaude/hooks/scripts/pragmatic-subagent.js`; `stylePath` (:7), missing-file catch (:19-22) | codegraph_node, Read |
| `_FRESHNESS_SCRIPTS` entry | `src/superclaude/cli/install_hooks.py:68`; comment at `:66-67` | Grep |
| `pragmatic.md` | `src/superclaude/output-styles/pragmatic.md`, 34,310 characters (ASCII); review-severity rule at `:241-245`, heading `### Completion, testing, and quality gates` at `:230` | Grep, Read |
| `sync-dev`, `verify-sync` | `Makefile:109` and `:166`; no output-styles step in either; drift branch ends with `exit 1` at `:352` | Read |

## Dependents

| Symbol or file | Dependents found | Confirmed how |
|---|---|---|
| `install_output_styles` | `install_user_setup` (`install_user_setup.py:639`), `tests/cli/test_install_user_setup.py:69`, `tests/cli/test_install_keep.py` (111-163), `tests/unit/test_cli_install.py` (`_install_output_styles` :985, `_MISSING_SOURCE` :1020, manifest near :141) | codegraph_callers, then Read |
| `pragmatic.md` (text) | `tests/commands/test_pragmatic_plain_english.py`, `tests/commands/test_sweep_command.py:27`, `tests/skills/test_review_prompt_overrides.py:24`, `tests/skills/test_review_severity_mapping.py:23`, `tests/skills/test_review_severity_rule.py:26`; documents citing its line numbers: `docs/developer-guide/review-severity-rule.md:20,24-28,67` | Grep |
| `pragmatic-subagent.js` | `install_hooks.py:68`, `hooks.json` (SubagentStart entry, 159-178), `tests/cli/test_install_hooks.py:100` (stub); current hooks guide `docs/testing/master-51f0c9a1/user/D08-hooks-freshness-pragmatic.md` (Step 2 lines 73-83, Step 4 lines 130-165, Step 10 lines 316-328; its line 5 says it supersedes the v5.0.0 D09 guide, which Task 9 no longer edits); `docs/testing/master-51f0c9a1/user/D05-plan-implement-troubleshoot.md:48,64` (expects the old text; not named by any task); `docs/developer-guide/review-severity-rule.md:57-58` and `docs/developer-guide/technical-architecture.md:63,87` (say the hook injects `pragmatic.md`; not named by any task, review finding F-4) | Grep, Read |
| `make sync-dev` | callers that a failing `sync-dev` stops: `.github/workflows/test.yml:38,76,127`, `update.sh:9`, `tests/paid/overlay.py:50`; CI runs `sync-dev` before pytest (`test.yml:46-47`) and before `make verify-sync` (`:131`) | Read |
| wheel packaging | `pyproject.toml:85-86` force-includes `src`; a new checked-in file under `output-styles/` ships with no packaging change | Read |
| `.claude/output-styles/` | does not exist today; `.gitignore:127` (`.claude/*`) ignores it | Bash `git check-ignore` |

## Pre-check

First plan: 20 of 20 cited files existed, the 4 files to create were absent, and the cited lines held what the tasks said (details in the archived package's copy of this note).

After the repair (revision 1): the D08 lines Task 9 now cites were re-read: Step 2 starts at 73 with the claim at 81; Step 4 starts at 130 with the stand-in file at 137 and again at 161; Step 10 starts at 316 with the stderr path at 321-326. Task 5's new text follows the `Makefile` recipe lines it names (`sync-dev` 109, `verify-sync` 166, drift branch 348-353).

Known open items from the review, left to the owner because they are not blocking: F-4 (the review-severity rule is not in the helper, docs say it is), F-5 (the helper may show in the output style picker), and Notes F-6 to F-10; see `.dev/reflect/pre-issue1273-20261211152509/REPORT.md`.
