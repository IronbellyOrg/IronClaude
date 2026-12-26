# Codegraph grounding for TASK-WF-issueSummary-20261226-012023

This package is the regenerated plan of the same `/sc:workflow` run that wrote `TASK-WF-issueSummary-20261226-003123`. The run made one readiness check; its record is repeated here and no second check was made.

## Run state

- index_state: fresh (MCP status at the check: "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-26T00:31:23Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1418
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1418
- access: mcp
- tokens: none for the readiness check. Markdown is not indexed by codegraph (guide section 1), so every instruction file below was resolved with Grep and Read (the floor, normal evidence). The facts added for this package were read with Read and measured with a script; no new graph lookup was made.

## Resolved symbols

Python (codegraph plus Read):

- `tests/core/test_how_we_work_worktree_policy.py`: `branch_errors` (line 31), `max_words_length` (58), `_KEY_PHRASES` (149), `_section` (186), `_missing_phrases` (200), `test_section_is_within_the_word_cap` (212, cap 500), `test_section_states_each_rule` (223, each phrase exactly once), `test_mirror_is_byte_identical` (243).
- `tests/core/test_claude_md_worktree_rule.py`: `test_names_follow_the_guide_pattern` (51) pins eight phrases of the CLAUDE.md Names bullet; its comment at line 59 calls two of them "the two exceptions of the guide".
- `tests/core/test_project_claude_md_absolute_rules.py`: `_SECTION_SHA256` (34) pins six CLAUDE.md sections by checksum, the worktree section `### Parallel Development with Git Worktrees` among them (31, 43); `_MAX_CLAUDE_MD_BYTES = 18846` (93); `test_claude_md_does_not_grow` (100). A changed pin needs the yes of the owner of issue 769 (20).
- `tests/skills/test_issue_protocol.py`: `STAGE_TEXT_PINS`, entry `templates/launch-prompt.md`, kind `file` (2816-2841), digest at line 2840; comments at 2821-2839 record seven earlier refreshes, each naming the previous digest; `test_stage_text_is_unchanged` (2887).
- `tests/commands/test_routing_plugin_parity.py`: guide copy equality (38) and the five mirrored commands, `git` among them (41-47).
- `tests/skills/test_coordinator_protocol.py`: `MAX_REF_LINES = 25` (26), `WRITE_VERB_RE` (33), `REF_FORBIDDEN` (37); `refs/start-worker.md` is a scaffold ref under those limits.
- `tests/skills/test_launch_prompt_handoff.py`: `_render` (139) renders the prompt through `render_prompt` of `orca_worktree.py`; line 70 pins the push step sentence.
- `tests/skills/test_worker_contract.py`: line 624 pins the child worktree placement sentence of the worker contract; lines 4933 and 5163 pin the `promote-<sha7>` and `release-prep-...` command lines.
- `tests/docs/test_release_procedure.py`: line 69 pins `git switch -c post-release-vX.Y.Z origin/<development>`.

Instruction files (Grep and Read, lines as of commit 999325cec):

- `src/superclaude/core/HOW-WE-WORK.md`: section "Worktrees and branches" lines 410-418; intro line 412, reuse bullet 415, claim bullet 416, Names bullet 417. The section does not hold the word "exception" today.
- `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`: byte copy of the guide.
- `CLAUDE.md`: 18785 bytes; old prefixes lines 128 and 132 (the only lines with `feature/`); pinned worktree section starts at line 139; repeated rule and the pointer to the guide section at line 155.
- `docs/developer-guide/contributing-code.md`: `feature/` examples lines 182, 188, 208, 214.
- `docs/developer-guide/documentation-index.md`: old prefixes line 55.
- `docs/developer-guide/git-standards-protocols.md`: a document of another project (frontmatter id `GFXAI-GIT-STANDARDS-PROTOCOLS`, line 2); naming table lines 229-256; more uses at lines 96 and 272.
- `docs/developer-guide/release-procedure.md`: `post-release-vX.Y.Z` line 255.
- `src/superclaude/core/RULES.md` and `plugins/superclaude/core/RULES.md`: `feature/auth` line 184 in both.
- `src/superclaude/commands/git.md` and `plugins/superclaude/commands/git.md`: `feature/login` lines 83-84 in both.
- `src/superclaude/commands/pr-submit.md`: `feature/x` lines 35-38 (no plugin copy); line 39 is a fifth example with `--head <branch>`.
- `src/superclaude/skills/sc-git-protocol/refs/branch.md` and its plugin copy `plugins/superclaude/skills/sc-git-protocol/refs/branch.md`: Name check line 9, create steps lines 13-19.
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`: Wave 0 (all ordinals) bullet line 346; head binding (L1+ only) line 350; `--worktree` head read line 285.
- `src/superclaude/skills/sc-issue-protocol/refs/claim.md`: Wave 7 worktree step lines 164-170; reuse of `issue-<N>` line 160.
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`: `block:common` lines 13-32, `Secrets:` paragraph line 30, stage-start paragraph (the `stage.md` clause) line 32, push step line 55, `block:planfull` paragraph with `stage.md` line 70.
- `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`: current-branch read line 67; "makes no worktree or checkout" line 114.
- `src/superclaude/skills/sc-post-release-protocol/SKILL.md`: Branch discipline guardrail line 454.
- `src/superclaude/skills/sc-release-testing-protocol/refs/promote.md`: bookmark `promote-<sha7>` line 58; `refs/fix.md`: fix worktree `issue-<n>-<words>` line 7.
- `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md`: `release-prep-YYYYMMDD-HHMMSS` lines 25 and 49 (read only; not changed).
- `src/superclaude/core/WORKER-CONTRACT.md`: placement line 129; "Feature worktree and child worktrees" lines 311-316.
- `src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md`: 8-line placeholder.
- `.github/workflows/test.yml` lines 235-241: CI runs `scripts/ruff.sh check src/ tests/` and `scripts/ruff.sh format --check src/ tests/`.

Measured for this package (script `.dev/issues/1418/regen/measure.py`, which loads the policy test's own `_section`, `_KEY_PHRASES` and `branch_errors`):

- Guide section: 499 words today; 498 words after the six edits of Task 2; pure ASCII; each of the 33 existing and 7 new key phrases exactly once; "several worktrees", "a worktree missing from `orca worktree list`", "PR closed unmerged", "no PR" and "anything unknown" each once; the word "exception" 0 times; the one backticked branch example passes `branch_errors`. The resulting text is `./guide-section-draft.md` in this folder.
- `CLAUDE.md`: new line 128 is 15 bytes longer than today's, new line 132 is 4 bytes longer; 18785 + 19 = 18804, under 18846.

## Dependents

- `branch_errors` callers (codegraph, 5 shown of 5, all in the same test file): `test_checker_accepts` (81), `test_checker_rejects` (106), `test_bare_form_over_the_limit_is_kept` (110), `test_budget_formula` (127), `test_every_backticked_branch_example_in_the_section_passes` (229). resolution: def-line; each call confirmed by Read of the file.
- Tests that pin text the plan changes (Grep and Read): `tests/core/test_how_we_work_worktree_policy.py`, `tests/core/test_claude_md_worktree_rule.py`, `tests/core/test_project_claude_md_absolute_rules.py` (CLAUDE.md size and pinned sections), `tests/skills/test_issue_protocol.py` (whole-file checksum of the launch-prompt template), `tests/commands/test_routing_plugin_parity.py`, `tests/skills/test_git_protocol.py` (plugin copy of the git skill, line 315), `tests/skills/test_launch_prompt_handoff.py`, `tests/skills/test_worker_contract.py`, `tests/skills/test_coordinator_protocol.py`, `tests/docs/test_release_procedure.py`, `tests/skills/test_release_prep_protocol.py`, `tests/skills/test_release_testing_protocol.py`, `tests/pr_submit/test_static_grep.py`, `tests/skills/test_issue_orca_worktree.py`.
- No test under `tests/` pins `feature/login`, `feature/auth` or `feature/your-feature` as text of the files this plan edits (Grep over `tests/**/*.py`; the `feature/x` hits are fixtures of unrelated tests).

## Pre-check

- Tasks checked: 9. Every file a task names exists on disk: the 22 instruction and documentation files, the 4 plugin copies and the 17 test files (the 16 of the first plan plus `tests/skills/test_issue_protocol.py` as an edited file and `tests/core/test_project_claude_md_absolute_rules.py` as a run-only file).
- Symbols: `branch_errors`, `_KEY_PHRASES`, `_section`, `_render`, `STAGE_TEXT_PINS` and `_MAX_CLAUDE_MD_BYTES` resolve at the lines listed above.
- Dependents no task names: none found. The five callers of `branch_errors` are in the file Task 1 edits; the tests that pin changed text are named in the acceptance criteria of Tasks 2, 3, 5, 6, 7, 8 and 9.
- The five blocking findings of the first review, checked against this plan: the launch-prompt checksum is refreshed in Task 7 as a written exception; no line of the pinned CLAUDE.md section is edited; the CLAUDE.md size after Task 3 is measured; the range in Task 2's check is "Tasks 3 to 9"; both stop cases stay in the guide section.
- Not checked: whether `WORKER-CONTRACT.md` or the pr-submit `SKILL.md` has a size cap in a test (the named test files of Tasks 6 and 9 would show it); the exact wording of the sentences that Tasks 3 to 9 add outside the guide and `CLAUDE.md` (the tasks fix their content, the builder their words).
