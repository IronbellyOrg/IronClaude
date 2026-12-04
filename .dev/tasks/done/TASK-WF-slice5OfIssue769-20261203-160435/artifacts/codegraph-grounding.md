# Codegraph grounding (slice 5 of issue 769)

## Run state
- index_state: fresh (codegraph_status: 4976 files, 0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-03T16:03Z)
- access: mcp
- checked_at: 2026-12-03T16:04Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-769-trim
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-769-trim
- tokens: none

## Resolved symbols
- The task edits prose and one test module, no code symbol. Files resolved with Read and Bash (the floor, normal evidence for documents): CLAUDE.md (22,046 bytes on origin/integration; sections and sizes below), docs/developer-guide/technical-architecture.md (last section "## Moved from CLAUDE.md" at line 341; the file ends with the four-backtick closing fence of the "Required Commands" part), tests/core/test_project_claude_md_absolute_rules.py (170 lines: `_SECTION_SHA256` pins, `_KEY_PHRASES`, `_MAX_CLAUDE_MD_BYTES = 22046` at line 90, `_REMOVED_PART_SHA256` with 7 stage 1 hashes, `_FENCED_PART`, `_archived_part_hashes`, `_missing_parts`, and the archive and heading tests).
- Sections of CLAUDE.md on origin/integration (bytes, heading to the next `## `): Project Structure 1,470; Development Workflow 1,560 (holds `### Essential Commands`); Component Sync 795; Plugin Override 1,518; Key Documentation Files 899 (the last section). Pinned and untouched: preamble 117, Python Environment Rules 171, five ABSOLUTE RULE sections 618 + 1,862 + 350 + 5,430 + 2,414, Git Workflow 699 with its Parallel Development with Git Worktrees subsection 4,139.
- sha256 of the four original parts (text from the heading to the next `## ` heading, trailing newlines stripped, from `git show origin/integration:CLAUDE.md`): Project Structure `8cc0a4c5720c4c4cc32cc4cb45402aa45601733e97cfd275c34506e646291031` (1,469 bytes); Development Workflow `84b11166a091abfa10e70b8e2fca2f0dceb1f293222874dac6ff85309010dab2` (1,559); Component Sync `5b40bae35707a10e49c921319e01b120afe4d429baa8135f18dbb11be6d9b938` (794); Plugin Override `59928393b89ce77f54ec83faa05f287b3a7c8df34e234930b7435d3b12619589` (1,517).

## Dependents
- Tests that read the root CLAUDE.md: tests/core/test_project_claude_md_absolute_rules.py (the only reader of the four sections' text); tests/core/test_claude_md_routing_block.py and test_claude_md_worktree_rule.py read `src/superclaude/core/CLAUDE.md` and the worktree section, not these four sections (grep of the section titles under tests/ and docs/ found only a Makefile echo line and `test_removed_sections_stay_removed`, which concerns the core template). Nothing else cites the four section titles.
- Hook and ignore rules the new Plugin Override text names are real: `.claude/settings.json` line 6 describes the hook that rejects writes to `.claude/skills/*-workspace/**`; `.gitignore` line 127 ignores `.claude/*`.

## Claims in the new texts checked against the repo (Wave 1, read-only)
- Directories and files exist: src/superclaude/{core,commands,agents,skills,cli,pm_agent,execution}, src/superclaude/pytest_plugin.py, tests/, docs/, scripts/, KNOWLEDGE.md, .dev/README.md.
- Makefile targets exist: install, test, lint, format, sync-dev, verify-sync, verify, doctor, build-plugin, clean.
- `make sync-dev` copies skills, agents, commands, hooks (scripts) and templates into `.claude/` (read from the Makefile recipe), matching the text.
- No claim was found false.

## Pre-check
Checked 2026-12-03 (no new readiness check, Grep and Read): the three edited files exist; the archive file has `## Moved from CLAUDE.md` at line 341 and ends with the closing fence of the Required Commands part; `_MAX_CLAUDE_MD_BYTES = 22046` is at line 90 of the test module; `_missing_parts` is called by the stage 1 tests at lines 141, 150, 155 and 159, so a defaulted second argument keeps them unchanged; origin/integration CLAUDE.md is 22,046 bytes. Dependents of the touched text that no task names: none. 4 tasks, 4 phases.
