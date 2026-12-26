# Codegraph grounding for TASK-WF-issueSummary-20261226-003123

## Run state

- index_state: fresh (MCP status: "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-26T00:31:23Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1418
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1418
- access: mcp
- tokens: none for the readiness check. Markdown is not indexed by codegraph (guide section 1), so every instruction file below was resolved with Grep and Read (the floor, normal evidence).

## Resolved symbols

Python (codegraph plus Read):

- `tests/core/test_how_we_work_worktree_policy.py`: `branch_errors` (line 31), `max_words_length` (58), `_KEY_PHRASES` (149), `_section` (186), `_missing_phrases` (200), `test_section_is_within_the_word_cap` (212, cap 500), `test_section_states_each_rule` (223, each phrase exactly once), `test_mirror_is_byte_identical` (243).
- `tests/core/test_claude_md_worktree_rule.py`: `test_names_follow_the_guide_pattern` (51) pins eight phrases of the CLAUDE.md Names bullet.
- `tests/commands/test_routing_plugin_parity.py`: guide copy equality (38) and the five mirrored commands, `git` among them (41-47).
- `tests/skills/test_coordinator_protocol.py`: `MAX_REF_LINES = 25` (26), `REF_FORBIDDEN` (37), `WRITE_VERB_RE` (33); `refs/start-worker.md` is a scaffold ref under those limits.
- `tests/skills/test_launch_prompt_handoff.py`: `_render` (139) renders the prompt through `render_prompt` of `orca_worktree.py`; line 70 pins the push step sentence.
- `tests/skills/test_worker_contract.py`: line 624 pins the child worktree placement sentence of the worker contract; lines 4933 and 5163 pin the `promote-<sha7>` and `release-prep-...` command lines.
- `tests/docs/test_release_procedure.py`: line 69 pins `git switch -c post-release-vX.Y.Z origin/<development>`.

Instruction files (Grep and Read, lines as of commit 999325cec):

- `src/superclaude/core/HOW-WE-WORK.md`: section "Worktrees and branches" lines 410-418; Names bullet line 417.
- `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`: byte copy of the guide.
- `CLAUDE.md`: old prefixes lines 128 and 132; repeated rule line 155.
- `docs/developer-guide/contributing-code.md`: `feature/` examples lines 182, 188, 208, 214.
- `docs/developer-guide/documentation-index.md`: old prefixes line 55.
- `docs/developer-guide/git-standards-protocols.md`: a document of another project (frontmatter id `GFXAI-GIT-STANDARDS-PROTOCOLS`, line 2); naming table lines 229-256; more uses at lines 96 and 272.
- `docs/developer-guide/release-procedure.md`: `post-release-vX.Y.Z` line 255.
- `src/superclaude/core/RULES.md` and `plugins/superclaude/core/RULES.md`: `feature/auth` line 184 in both.
- `src/superclaude/commands/git.md` and `plugins/superclaude/commands/git.md`: `feature/login` lines 83-84 in both.
- `src/superclaude/commands/pr-submit.md`: `feature/x` lines 35-38 (no plugin copy).
- `src/superclaude/skills/sc-git-protocol/refs/branch.md` and its plugin copy `plugins/superclaude/skills/sc-git-protocol/refs/branch.md`: Name check line 9, create steps lines 13-19.
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`: Wave 0 (all ordinals) bullet line 346; head binding (L1+ only) line 350; `--worktree` head read line 285.
- `src/superclaude/skills/sc-issue-protocol/refs/claim.md`: Wave 7 worktree step lines 164-170; reuse of `issue-<N>` line 160.
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`: push step line 55 (pinned by two tests).
- `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`: current-branch read line 67; "makes no worktree or checkout" line 114.
- `src/superclaude/skills/sc-post-release-protocol/SKILL.md`: Branch discipline guardrail line 454.
- `src/superclaude/skills/sc-release-testing-protocol/refs/promote.md`: bookmark `promote-<sha7>` line 58; `refs/fix.md`: fix worktree `issue-<n>-<words>` line 7.
- `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md`: `release-prep-YYYYMMDD-HHMMSS` lines 25 and 49 (read only; not changed).
- `src/superclaude/core/WORKER-CONTRACT.md`: placement line 129; "Feature worktree and child worktrees" lines 311-316.
- `src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md`: 8-line placeholder.

## Dependents

- `branch_errors` callers (codegraph, 5 shown of 5, all in the same test file): `test_checker_accepts` (81), `test_checker_rejects` (106), `test_bare_form_over_the_limit_is_kept` (110), `test_budget_formula` (127), `test_every_backticked_branch_example_in_the_section_passes` (229). resolution: def-line; each call confirmed by Read of the file.
- Tests that pin text the plan changes (Grep): `tests/core/test_how_we_work_worktree_policy.py`, `tests/core/test_claude_md_worktree_rule.py`, `tests/commands/test_routing_plugin_parity.py`, `tests/skills/test_git_protocol.py` (plugin copy of the git skill, line 315), `tests/skills/test_launch_prompt_handoff.py`, `tests/skills/test_worker_contract.py`, `tests/skills/test_coordinator_protocol.py`, `tests/docs/test_release_procedure.py`, `tests/skills/test_release_prep_protocol.py`, `tests/skills/test_release_testing_protocol.py`, `tests/pr_submit/test_static_grep.py`, `tests/skills/test_issue_orca_worktree.py`.
- No test under `tests/` pins `feature/login`, `feature/auth` or `feature/your-feature` as text of the files this plan edits (Grep over `tests/**/*.py`; the `feature/x` hits are fixtures of unrelated tests).

## Pre-check

- Tasks checked: 9. Every file a task names exists on disk (Glob and Read): the 22 instruction and documentation files, the 4 plugin copies and the 16 test files.
- Symbols: `branch_errors`, `_KEY_PHRASES`, `_section` and `_render` resolve at the lines listed above.
- Dependents no task names: none found. The five callers of `branch_errors` are in the file Task 1 edits; the tests that pin changed text are named in the acceptance criteria of Tasks 2, 3, 5, 6, 7, 8 and 9.
- Not checked: the exact word count of the guide section after the Task 2 draft (the test of Task 2 measures it), and whether `WORKER-CONTRACT.md` or the pr-submit `SKILL.md` has a size cap in a test (the named test files of Tasks 6 and 9 would show it).
