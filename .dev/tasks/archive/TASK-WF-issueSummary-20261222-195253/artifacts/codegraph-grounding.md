# Codegraph grounding (workflow run TASK-WF-issueSummary-20261222-195253)

## Run state

- index_state: fresh
- checked_at: 2026-12-22T19:53:29Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1361
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1361
- access: mcp
- tokens: none. Note: `codegraph_status` reported 27757 references pending from an interrupted index run (some caller edges may be missing) and later answers carried an "auto-sync RECOVERING" banner; every row below was confirmed by reading the file, never cited from the graph alone.

## Resolved symbols

- `PUBLISH_FILES` (variable), `publish_files`, `commit_published`, `hash_published_files`, `advance_stage`, `sha256_file`: `src/superclaude/cli/review/manifest.py` (lines 54, 513, 558, 564, 277, 93).
- `advance_cmd`: `src/superclaude/cli/review/manifest_cmd.py:196` (option `--publish-from` at :190, branch at :226).
- Name check: `_HARNESS_REPORT_NAME` at `tests/skills/test_issue_worker_agents.py:352`; `written_md_names` :383; `blocked_names` :399; `worker_instruction_texts` :409; `test_worker_written_names_avoid_harness_block` :472; `test_checks_flag_pre_fix_text` :506.
- Tests of the publish path: `tests/review/test_review_manifest.py` (`test_cli_publish_from_refuses_in_shadow_mode_and_before_validated` :723, `test_cli_publish_from_a_staging_directory_uses_temporaries_and_renames` :958).
- Instruction text read: `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:505-539`; `src/superclaude/skills/sc-reflect-protocol/SKILL.md:349` (step 10, Publish), `:721-732`; `src/superclaude/commands/reflect.md:175`; `src/superclaude/commands/troubleshoot.md:106,174`; pm-agent copies and `RULES.md:218` and the template line 994 as listed in the source.

## Dependents

- `manifest.py` is used by `scripts/reflect_shadow_exit.py`, `src/superclaude/cli/review/manifest_cmd.py`, `tests/cli/reflect/test_panel_engine.py`, `tests/cli/reflect/test_shadow_exit_script.py`, `tests/review/test_review_manifest.py`, `tests/cli/reflect/test_panel_contract_lint.py` (codegraph file-level answer).
- `manifest_cmd.py`: no other indexed file depends on it (it is reached through the click command group).
- `tests/skills/test_issue_worker_agents.py` is used by `tests/skills/test_closeout_protocol.py`, `tests/skills/test_issue_judge_agents.py`, `tests/skills/test_issue_protocol.py`.
- Reflect shadow mode: `publish_files` refuses a shadow manifest (`manifest.py:533-537`); the reflect skill's step 10 therefore uses `advance --stage published` with no `--publish-from`, which only hashes files already in `--out` (`manifest_cmd.py:243-244`, `manifest.py:564-571`).
- The Pragmatic style is checked by `make sync-dev` through `src/superclaude/cli/pragmatic_helper.py --check`, so editing `src/superclaude/output-styles/pragmatic.md` needs `pragmatic-helper.md` regenerated (`--write`).

## Pre-check

Checked 2026-12-22 against the files on disk (Read, Grep, codegraph rows confirmed by reading):

- Every file a task names exists (25 repository files listed in one `test -f` pass, including all plugin and repository-root copies).
- Symbols and lines resolve: `advance_cmd` manifest_cmd.py:196, `--publish-from` :190, `publish_files` manifest.py:513, `hash_published_files` :564, `PUBLISH_FILES` :54; test helpers at test_issue_worker_agents.py:352/383/399/409/472; troubleshoot SKILL.md lines 505, 512, 530, 539, 576, 582; pragmatic.md:313 and pragmatic-helper.md:70; RULES.md:218 (both copies) and the template line 994; pm-agent lines 94/91/80/94.
- Dependents the tasks name are real: `publish_files` has one non-test caller (manifest_cmd.py:231); `hash_published_files` one (manifest_cmd.py:244); `tests/review/test_review_manifest.py` pins them at lines 585-670 and 740-989.
- Not named by any task and left alone on purpose: `scripts/reflect_consumer_inventory.py`, the 25 docs and about 120 tests and fixtures that name `REPORT.md` (option B keeps the final name); `~/.claude/skills/task-builder/` (external).
- Gap noted for the implementer: no test pins the reflect step 10 wording or the troubleshoot barrier wording (grep for `stage published`, `Publication barrier`, `REPORT.md.draft` in tests found only fixtures), so Task 10 expects `none needed` for pinned wording unless the full run says otherwise.
- Unverified: whether a Tier 1 reflect run writes `REPORT.md` somewhere other than the places Task 5 lists (the skill text never says "Write REPORT.md" outright); Task 5 tells the implementer to find every such place first.
