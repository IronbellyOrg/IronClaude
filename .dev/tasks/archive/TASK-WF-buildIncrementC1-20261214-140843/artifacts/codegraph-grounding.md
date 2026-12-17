# Codegraph grounding

## Run state

- index_state: stale
- token: graph:stale
- checked_at: 2026-12-14T14:09:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
- projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
- access: mcp (status answered: 106 added, 38 modified, 0 removed since the index; 25200 references pending from an interrupted run). Lookups use Glob, Grep and Read (the floor).

## Resolved symbols

Read from disk on 2026-12-14 (this branch, after the merge of the I-1 branch and of `origin/integration`); every row is from Read or Grep, none from the graph:

- C-0 client `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py` (362 lines): `METHODS = {GET, POST, PUT}`, `ClickUpError`, `token_present`, `env_without_token`, `holds_token`, `load_surface`, `Client` with `allow`, `request`, `get_user`, `get_members`, `get_list`, `list_tasks`, `get_task`, `create_task`, `update_task`, `get_comments`, `post_comment`. No `delete_task` (write half not built).
- C-0 driver `scripts/iterclick.py` (563 lines): one verb `probe`; `build_parser`, `_line`, `main(argv, transport, runner)`, private `read_config`, `_gh_read`, `_Scrubber`. Not to be broken.
- C-0 data `data/api-surface.json`: 9 rows. UNVERIFIED rows: `get_list`, `get_task`, `post_comment`; UNVERIFIED facts on `update_task` and the subtask fact on `get_task`. Row `verbs` lists: `get_list` used by `intake`, `probe`; `get_task` by `read`, `apply`, `probe`, `status`.
- C-0 tests `tests/skills/iteration_clickup/` (273 passed, 1 skipped after the merges): `conftest.py` (autouse guard, scrubs the three variables, blocks sockets), `guard.py`, `loader.py` (`load_api`, `load_iterclick`; clears a foreign top-level `lib` package), `fake_clickup.py`, `idrules.py`, `test_api_facts.py` (`BUILT_VERBS = {"probe"}`, line 516; the test at line 679 asserts that `intake` fails the guard on `get_list`).
- Planning skill `src/superclaude/skills/sc-iteration-plan-protocol/`: driver `scripts/iterplan.py` verb `worker` (lines 786 to 899) takes `--id`, `--wave` (int, required), `--prompt`, `--stub`, `--input`, `--root`, `--end-check`, `--take-over`, is bound to a planning run folder (`ctx.run`) and has no step name, no caller run folder, no cleanup form. `scripts/lib/workers.py` (642 lines): `preflight`, `start_wave`, `register_worker`, `end_check`, `pointer_dir`. `scripts/lib/config.py`, `scripts/lib/gh.py`, `scripts/lib/state.py` exist (parity targets). Agent `src/superclaude/agents/iterplan-worker.md` and its guard exist. The planning run's `handoff/features/*.md` and a `schema` key in `plan/map.json` do not exist in I-1 (the read contract of design section 12.6 is not built on the planning side).
- Registration files as I-1 left them: `src/superclaude/core/HOW-WE-WORK.md` line 303 (`/sc:iteration-plan` row, rows in name order between `/sc:issue` and `/sc:pm`), byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` line 303; `src/superclaude/core/WORKER-CONTRACT.md` line 24 (never-as-worker list); `tests/skills/test_worker_contract.py` `NEVER_AS_WORKER` (line 978 on), the pinned phrase (lines 89 and 90), the write-verb classification table (about line 4332); `tests/core/test_how_we_work_routing_table.py` `_OTHER_COMMANDS` (line 27); `tests/recommend/test_routing_refresh.py` `_POST_REFRESH_ADDITIONS` (line 37); `CHANGELOG.md` line 5 `## [Unreleased]`; `docs/user-guide/commands.md` (count line 11, table row 46, section 463 for the plan command); `docs/designs/sc-iteration-plan.md` (pattern for the design page).
- `.gitignore` line 7 `build/` hides `templates/build/` (checked with `git check-ignore`); line 15 negates `scripts/lib/` for every skill (C-0); line 18 negates the planning skill's `templates/build/` only.
- Test helpers reused by the protocol test: `ORCA_START_RE`, `WRITE_VERB_RE` (matches `gh pr` and `gh api` as words), `check_templates_stub_first` in `tests/skills/test_coordinator_protocol.py`; I-1's `tests/skills/test_iteration_plan_protocol.py` and `tests/commands/test_iteration_plan_command.py` are the patterns for the C-1 static tests.

## Dependents

- A change to `data/api-surface.json` rows or to `BUILT_VERBS` in `test_api_facts.py` reaches `tests/skills/iteration_clickup/test_api_facts.py`, `test_probe_read.py` (reads the same file) and `test_clickup_api.py` (row per method).
- Adding the skill's `SKILL.md` makes `make sync-dev` copy the folder into `.claude/skills/` (ignored), which clears `make verify-sync` and `tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero`; adding the command makes `lint-architecture` Check 2 pass.
- Adding `/sc:iteration-clickup` to the never-as-worker list reaches `src/superclaude/core/WORKER-CONTRACT.md` line 24, `tests/skills/test_worker_contract.py` (`NEVER_AS_WORKER`, the pinned phrase, the classification table), and the plugin copy of HOW-WE-WORK.
- Adding the HOW-WE-WORK row reaches `tests/core/test_how_we_work_routing_table.py`, `tests/recommend/test_routing_refresh.py` and the byte copy under `plugins/superclaude/skills/sc-recommend/refs/`.
- Any new skill file that holds the words `gh api` or `gh pr`, a `src/superclaude` path or an `orca ` command start reaches `tests/skills/test_worker_contract.py` (write-verb scan), and the static tests of this plan.

## Pre-check

Run 2026-12-14 with Read, Grep and `test -e` (index stale, `graph:stale`); nothing in the plan or the package was edited by it except two line-number corrections made at once (`NEVER_AS_WORKER` is at line 981, `_POST_REFRESH_ADDITIONS` at line 38).

- Files the plan names that already exist: all 30 checked exist (the C-0 client and tests, the planning skill's `state.py`, `intake.py`, `workmap.py`, `config.py`, `gh.py`, `tsv-schemas.json`, `iteration-plan.md` and its two tests, the three repository tests, the registration docs, the plugin copy of HOW-WE-WORK, the design review file, and the IronFlow onboarding folder holding the Iteration 3 and 4 receipts and the Iteration 4 preview files).
- Symbols checked: `match_rule` at `clickup_claim.py:148`; `BUILT_VERBS` at `test_api_facts.py:516` and the guard test at line 679; `_OTHER_COMMANDS` at `test_how_we_work_routing_table.py:27`.
- Findings with no task change needed: the developer guide `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` names neither `sc-iteration-plan-protocol` nor `sc-closeout-protocol` (task 30 already says to find the nearest list and record it); the planning skill's `worker` verb takes `--wave` only (stated in the plan's Constraints as the deviation to record).
- Dependents of touched symbols that no task names: none found for the existing files; new files are the only additions to `SB`, `TD`, `tests/skills`, `tests/commands`.
