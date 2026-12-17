# Codegraph grounding: TASK-WF-buildIncrementC0-20261212-043028

## Run state

- index_state: fresh
- checked_at: 2026-12-12T04:31:19Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c0
- projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c0
- access: mcp (`codegraph_status` answered "Changes since index: 0 added, 0 modified, 0 removed"; lookup tools listed)
- note: a `codegraph init|index` build was running at the start of the check (pgrep printed a pid); it ended after about 22 seconds, inside the 60 second wait of the guide, so `status` was called once after it ended
- degraded tokens: none

## Resolved symbols

The files this plan creates do not exist yet, so there is nothing to resolve for them. The existing code the plan reads or must keep working, each Read in full or in range from disk:

| Symbol or file | Where | Used by the plan for |
|---|---|---|
| `request` (HTTP helper), `ClickUpError`, `_retry_after`, `API`, `TIMEOUT_SECONDS` | `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py` lines 73 to 133 | the model the new `Client.request` follows; the parity test drives it |
| `call`, `wait_for_reset`, `finished`, `sweep`, `comments_since`, `member_names` | installed copy `~/.claude/skills/agent-work-report-protocol/scripts/clickup.py` lines 57 to 151 (source lives in the IronFlow repository) | the verified read facts, the rate-limit wait, the closed-task rule, the paging rules; the parity test loads it |
| `FakeClickUp` | `tests/skills/test_clickup_claim.py` lines 101 to 157 | the model for the new fake transport |
| `_is_valid_skill_dir`, `list_available_skills`, `install_skill_command`, `_get_skill_source` | `src/superclaude/cli/install_skill.py` lines 12 to 150 | step 1 of the plan: does a folder with no `SKILL.md` get installed |
| `install_all_skills`, `_has_corresponding_command` | `src/superclaude/cli/install_skills.py` lines 40 to 150 | the same |
| Makefile targets `sync-dev`, `verify-sync`, `lint-architecture` (checks 2 and 8) | `Makefile` lines 110 to 230 and 399 to 490 | how a skill folder with no `SKILL.md` behaves in CI |
| `.gitignore` line 13 `lib/` | `.gitignore` | `scripts/lib/` would be untracked without a negation line |

## Dependents

| Changed or kept symbol | Dependents found (codegraph `codegraph_callers`, then confirmed by Read or Grep) | What must keep working |
|---|---|---|
| `list_available_skills` (read only, not changed) | `install` (`src/superclaude/cli/main.py:46`), `install_all_skills`, `_shipped_names` (`src/superclaude/cli/install_retired_files.py:162`), `tests/unit/test_cli_install.py` (3 tests) | the new folder must not appear in `list_available_skills()`; the three install tests keep passing |
| `_is_valid_skill_dir` (read only) | `_get_skill_source`, `list_available_skills` | the rule that decides it: no `SKILL.md`, `skill.md` or `implementation.md`, and no top-level `.ts`, `.js`, `.py` or `.json` file in the folder |
| `clickup_claim.request` (read only, not changed) | `claim`; `tests/skills/test_clickup_claim.py` (patches `urllib.request.urlopen` on the module) | unchanged; `test_request_parity.py` calls it, never edits it |
| new `scripts/lib/clickup_api.py` and `scripts/iterclick.py` | none yet (new files); C-1 and later increments will import them | the public names of section 14 stay exactly as the design lists them |

Rows are leads; each file above was Read before the plan names it.

## Pre-check

Run at 2026-12-12 with Bash `test -e`, `grep -c "def <name>"` and `ls` (read-only; the index was fresh but file existence needs no graph).

- Files named by the plan that exist: 12 of 12 (`install_skill.py`, `install_skills.py`, `Makefile`, `.github/workflows/test.yml`, `.gitignore`, `clickup_claim.py`, `tests/skills/test_clickup_claim.py`, `tests/unit/test_cli_install.py`, the design, `review-r1-4.md`, the result stub, and the installed work report `clickup.py`).
- Symbols named by the plan that resolve: `_is_valid_skill_dir`, `list_available_skills`, `install_skill_command`, `_get_skill_source`, `install_all_skills`, `_has_corresponding_command`, `list_installed_skills` (one definition each); `request`, `ClickUpError`, `_retry_after` (3 of 3 in `clickup_claim.py`); `FakeClickUp` (1); the work report script's `call`, `wait_for_reset`, `finished`, `sweep`, `comments_since`, `member_names` (6 of 6).
- Makefile `lint-architecture` Check 2 and Check 8 exist (lines 427 and 466, as the plan says).
- Files the plan creates that do not exist yet, as expected: `src/superclaude/skills/sc-iteration-clickup-protocol/` and `tests/skills/iteration_clickup/`.
- Dependents of touched symbols that no task names: none. The plan changes no existing symbol; the only existing file it edits is `.gitignore` (Task 1).
- graph tokens: none.
