persona: qa
model_class: opus
model: claude-gw-tier1a

# Reviewer 2 card

## Verdict
PASS (no Blocking finding; three Medium, two Note)

## Findings

F1 | Medium | Task 14 | Task 14 tells the executor to delete the whole command-matrix rows at lines 846, 849 and 850. In each of those rows learning-guide is only one agent among several, or the only primary agent of a command that still exists. Line 846 is /sc:document, line 849 is /sc:explain and line 850 is /sc:research. This widens C2 from one row to three. The plan's own rule in Constraints, line 21, says to drop only the entry, and socratic-mentor is a kept teaching agent that could stand in for learning-guide on the 835 "Learning" row and the 849 row. | If the executor follows Task 14 as written, the page loses its correct agent mapping for three existing commands, and the Task 14 grep still passes, so nothing catches the loss. | docs/user-guide/agents.md:846, :849, :850, :835 and plan lines :156, :21 | Line 846 reads "/sc:document | technical-writer | Domain specialists, learning-guide" and line 850 reads "/sc:research | deep-research-agent | Technical specialists, learning-guide". The command file src/superclaude/commands/explain.md exists. socratic-mentor.md is present in src/superclaude/agents.

F2 | Medium | Tasks 17 and 11 (consumer-unknown) | Task 17's Depends on line names only Task 16, whose chain runs back through Task 2 to Task 1. Tasks 3 to 15 are not listed upstream, although Task 17's grep and pytest checks only pass once all of them are done. Task 11 has no Depends on line at all, yet its acceptance runs tests/audit, which fails once Task 1 has run and before Task 6 has. That is the same problem as C1, at a different task. | If the executor schedules by Depends on lines instead of task number, the final gate or Task 11's check can run early and fail, or report a false result. With strict numeric order it works. | plan lines :183, :126-132 | Line 183 reads "Depends on: Task 16". The Task 11 block has no Depends on line. Line 132 reads "uv run pytest tests/skills tests/audit -q passes".

F3 | Medium | Task 17 | make sync-dev only copies files into the dev copy folder and never deletes. make verify-sync fails when the dev agents folder holds an agent file that src/ no longer has. The plan has no step to remove stale dev copies of the six agents, and Constraints line 25 tells the executor never to touch the dev copies. Today the dev agents folder does not exist in this worktree, so the check passes now. If anyone runs sync-dev before Task 1, Task 17's verify-sync check fails, and the plan's own rule forbids the fix. | This is a latent failure of the Task 17 acceptance check, with no sanctioned way to fix it. | Makefile:126-130, :218-225 and plan line :25 | Line 129 is a cp with no delete. Line 223 prints "MISSING in src/superclaude/agents/" and sets drift=1.

F4 | Note | Task 13 | Task 13 says the "A remove row is only a proposal..." sentence is at line 11. It is at line 9; line 11 is "Notes on the searches:". The quoted text identifies the right sentence. | Form only. | docs/developer-guide/agent-dispositions.md:9, :11 | Read in this session.

F5 | Note | Task 4 | Task 4 updates only the "The 20 agents" comment at line 22. Three other places still say 20: the docstring at line 142 and the failure messages at lines 150 and 155. The test name test_three_rf_agents_have_no_skill_tool at line 210 will cover two agents after the change. | The failure text becomes misleading. No assertion is affected. | tests/agents/test_agent_frontmatter_policy.py:22, :142, :150, :155, :210 | Line 155 reads "expected exactly the 20 named agents".

## Checked with no defect
- Task 1 file counts: src/superclaude/agents holds 52 .md files including README.md, so 46 remain after deletion (45 agents). The plugin copies are exactly the three persona files.
- Task 2 generator: it compares the names at each tag with the working tree (scripts/gen_retired_install_data.py:19, :110-114), so deleting the files without a commit is enough. `--tag` and `--check` exist. `_REMOVED_IN_6_1_0_AGENTS` is at line 170 of tests/cli/test_install_retired_files.py, and line 181 compares it with RETIRED_AGENTS.
- Task 4 line references: `_ARTIFACT_BLOCKED` entries at lines 25, 28 and 29, `_MEMORY_PROJECT` at 47, `_RF_WITHOUT_SKILL` at 52, the memory test at 172 and the rf-qa pin at 290. The memory test runs over every agent file, so an empty frozenset still checks every agent.
- Task 7 line references: in the cap-edits fixture, line 449 is the site text and lines 452 to 454 are the rf-analyst.md:74 row.
- Task 13 counts: keep 42 plus refactor 3 makes 45, which matches the file count left after Task 1. The nine rows (26, 37, 46, 57, 58, 61, 62, 63, 64) are at the cited lines.
- Task 15: review-severity-rule.md line 68 is the only mention in that file. The architecture reference mentions the names only at lines 2065, 2075, 2077 and 2241.
- Task 3: rf-qa.md names rf-analyst only at line 146. Line 144 ("the analyst's completeness verification report") is covered by Task 3's instruction to fix "the analyst" wording.
- Task 17's history allow-list matches what Tasks 1 to 15 leave behind in src, plugins, tests and docs.

## Coverage audit
No spec requirement lacks a task. Checked: INF-009 by Task 2; INF-011 by Tasks 6 and 7; INF-014 by Tasks 8 to 12; INF-015 by Tasks 2 and 16; INF-006 by Task 2's registry step and the expanded mention lists. A grep over src, plugins, tests and docs finds 40 files, each mapped to Tasks 1 to 15 or allowed history. CHANGELOG.md is history (Task 16 adds the entry). agents/sc-*.md and commands/sc-pm.md are out of scope per Constraints line 24.

## Brief items
- C1, confirmed: tests/audit/test_dnsp_all_agents_fail_bypass.py:60-63 includes RF_ANALYST_SRC in WRAPPER_SOURCES; the fixture at line 260 reads every source and test_all_wrapper_sources_exist is at line 282, so Task 3's pytest check fails after Task 1 and before Task 6.
- C2, confirmed and wider: docs/user-guide/agents.md:849 is the /sc:explain row and the command file exists. Task 14 also deletes the /sc:document (846) and /sc:research (850) rows (see F1).

## Self-confidence
0.8

reviewer_model_self_report: claude-gw-tier1a (Claude, 1M-context gateway tier)
