# Codegraph grounding

## Run state

- index_state: stale (status answer reports 202485 references from an interrupted index run, so caller and impact edges are incomplete; no other pending changes: 0 added, 0 modified, 0 removed)
- token: graph:stale
- checked_at: 2026-12-01T00:11:29Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-963
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-963
- access: mcp (codegraph_status listed and answered)
- consequence: codegraph lookups are not used for this plan; Grep, Glob and Read did every lookup below. The work is mostly Markdown protocol text, which the graph does not index as symbols.

## Resolved symbols

Resolved with Read and Grep (all paths repo-relative, all read in this run):

| File | What was read |
|---|---|
| src/superclaude/skills/sc-issue-protocol/refs/create.md | Waves 0 to 5, D11 text in Wave 1, contradiction prompt rule (D14), Wave 5 steps 1 to 8 |
| src/superclaude/skills/sc-issue-protocol/SKILL.md | files table, spawn rule, GitHub call rules, create mode steps, return contract, error table, Will and Will Not (200 lines; a test caps it at 500) |
| src/superclaude/skills/sc-issue-protocol/templates/scout-report.md | create section `### Possible duplicates` (Issue, Title, State, URL) |
| src/superclaude/skills/sc-issue-protocol/templates/draft-notes.md | New material and Contradictions headings |
| src/superclaude/skills/sc-issue-protocol/refs/labels.md | output line formats and the `--input` POST precedent for the Complexity field |
| src/superclaude/agents/issue-worker-t3.md, issue-worker-t2.md, issue-worker-t1.md | jobs lists and read-only rules |
| src/superclaude/commands/issue.md | create description, Outputs table, Boundaries |
| tests/skills/test_issue_protocol.py | helpers `_text`, `headings`, `prompt_rule_section`, `_wave`, `gh_lines_missing_repo`; tests that pin 5 refs, that every skill file is named in SKILL.md, that every `gh` line carries `--repo`, and that no skill file contains `src/superclaude/` |
| tests/skills/test_issue_create_question_scenarios.py | note parsing and question-count contract tests |
| tests/commands/test_issue_command.py | command and skill agreement tests |

## Dependents

Dependents found with Grep (a caller row from codegraph was not available):

- `refs/create.md` is read by: SKILL.md (Files table, create steps), the three worker files (Priority rule and Contradiction rule pointers), tests `test_issue_protocol.py` (`prompt_rule_section`, create contracts), `test_issue_create_question_scenarios.py` (CREATE_REF), `test_issue_worker_agents.py`.
- `templates/scout-report.md` is read by: issue-worker-t3.md (create lookup), test `test_t3_lookup_scout_template_and_flags_cover_issue_types_and_the_complexity_field`.
- `src/superclaude/commands/issue.md` is read by: `tests/commands/test_issue_command.py`, `test_command_and_skill_agree_on_the_new_create_boundaries`, `test_command_and_skill_agree_on_the_create_question`.
- `docs/designs/sc-issue-command.md` row D11 states the old non-blocking duplicate rule.
- New files a test must account for: every `refs/*.md`, `templates/*.md` and `scripts/*.py` must be named in SKILL.md (`test_every_named_path_exists_and_every_file_is_named`); the refs list is pinned at exactly five (`test_all_five_refs_exist`, lines 224 to 231 and two `== 5` checks), so no new ref file is added.

## Pre-check

Method: Grep, Glob and Read (index_state stale, no new readiness check).

- Files named by tasks that exist today: refs/create.md, refs/labels.md, SKILL.md, templates/scout-report.md, the three issue-worker agent files, src/superclaude/commands/issue.md, docs/designs/sc-issue-command.md, tests/skills/test_issue_protocol.py, test_issue_create_question_scenarios.py, test_issue_worker_agents.py, tests/commands/test_issue_command.py, tests/skills/fixtures/.
- Files the plan creates (absent today, as intended): scripts/candidate_overlap.py, templates/related-issues.md, templates/related-comment.md, tests/skills/test_issue_candidate_overlap.py, tests/skills/test_issue_create_kinds.py, tests/skills/fixtures/issue_create/.
- Tests named in acceptance criteria that resolve: test_all_five_refs_exist, test_every_named_path_exists_and_every_file_is_named, test_skill_frontmatter_and_size, test_t3_lookup_scout_template_and_flags_cover_issue_types_and_the_complexity_field, test_create_md_uses_the_output_line_prefixes_and_the_type_and_field_reasons, test_skill_md_states_the_create_rules_of_the_issue_type_and_field, test_command_and_skill_agree_on_the_new_create_boundaries, test_command_and_skill_agree_on_the_create_question, test_agreement_check_fails_when_the_create_row_loses_a_file, test_body_states_github_git_and_write_rules, test_every_gh_issue_pr_label_mention_carries_repo (exists in both test_issue_protocol.py and test_issue_worker_agents.py), test_additions_only_notes_ask_no_question_and_keep_every_addition.
- Make targets named: sync-dev, verify-sync, lint (all present in Makefile).
- Dependents of the touched text that no task names: none found beyond docs/designs/sc-issue-command.md (Task 13) and the generated project copies (regenerated by make sync-dev in Task 16).
- Count: 4 phases, 16 tasks, 0 unresolved names.
