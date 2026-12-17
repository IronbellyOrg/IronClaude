persona: qa
model_class: opus
model: opus (alias ANTHROPIC_DEFAULT_OPUS_MODEL = claude-gw-tier1a[1m])
verdict: FAIL
confidence_self_reported: 0.82

# Reviewer 2 card (qa, UC-1 pre)

PLAN = .dev/tasks/to-do/TASK-WF-issueSummary-20261203-221804/TASK-WF-issueSummary-20261203-221804.md

## Findings (id | grade | claim | citations | tag)

R2-01 | Blocking (Missing) | Tasks 3, 4, 5 delete an agent from `src/` then run `make sync-dev` and `make verify-sync`; sync-dev only copies, so the stale `.claude/agents/<name>.md` stays and verify-sync reports MISSING in src and fails; the plan forbids touching `.claude/` and has no step that removes the stale copy. | Makefile:126-130, 218-226; PLAN:22, 64, 75, 86 | Grounded

R2-02 | Blocking (Missing) | Task 4 deletes `rf-task-builder.md`, but `tests/audit/test_hidden_input_guard.py` reads it directly and five audit fixture files name it; Task 4's own `tests/audit` check and its grep check fail; no replacement for the NFR-CONV.3 rule check. | tests/audit/test_hidden_input_guard.py:9-15, 62-64, 129-160; PLAN:75-79 | Grounded

R2-03 | Blocking (Missing) | `review_severity_cap_edits.yaml` has rows C-012 to C-016 for rf-task-builder and C-017 for rf-task-executor; the test reads each row's file and asserts exactly 58 rows; a byte-for-byte copy exists at `.dev/review-severity-rule/cap-edits.yaml`. Tasks 3 and 4 never mention the yaml; Task 5 only says "check". | tests/skills/fixtures/review_severity_cap_edits.yaml:110-156, 495-514; tests/skills/test_review_severity_rule.py:59-61, 274-305; PLAN:64, 75, 86 | Grounded

R2-04 | Blocking (Decision) | Task order breaks the plan's own greps: Task 3 requires zero hits for rf-task-executor, but rf-task-builder.md and rf-team-lead.md still name it until Tasks 4 and 5; Task 4's greps fail the same way because rf-team-lead.md is still present. | PLAN:62-67, 73-78; src/superclaude/agents/rf-task-builder.md, rf-team-lead.md, rf-task-executor.md | Grounded

R2-05 | Blocking (Decision) | The spec says each removal is also removed from existing installs by the retire step, and the test file says each removal PR adds its names; the plan puts all retire data in Task 7 after the three removal PRs. Once Task 3 merges, `test_committed_data_equals_the_generator_output` fails on a checkout with the v6.0.0 tag; Tasks 3-5 do not run `tests/cli`. | source.md:11; tests/cli/test_install_retired_files.py:128-136, 170-181; scripts/gen_retired_install_data.py:110-129; CHANGELOG.md:76; src/superclaude/cli/install_retired_data.py:3,11,31; PLAN:21, 105-109 | Grounded (CI effect INFERRED)

R2-06 | Blocking (Missing) | The spec requires a separate PR and worktree off `integration` per removal; the plan states it only as a constraint; no step creates a worktree, opens a PR or waits for a merge before rebasing; Tasks 1, 2, 6, 7 are never assigned to a PR. | source.md:11; PLAN:21, 64, 75, 86 | Grounded

R2-07 | Blocking (Decision) | Task 1 searches `tests` too but its acceptance says every `remove` row shows `none found` from that same search; every agent is named in `tests/unit/test_cli_install.py` and `_BODY_SHA256`, so the check fails for all remove rows as written. | PLAN:30, 38, 42; tests/unit/test_cli_install.py:63-64; tests/agents/test_agent_frontmatter_policy.py:255-302 | Grounded

R2-08 | Blocking (Decision) | Task 1's rule gives a kept agent with a known defect `refactor`, yet expected rows mark implement-retry-adviser `keep` while noting issue 393 tracks its defect (pm-agent / issue 536 the same). Contradictory instructions for a recorded disposition. | PLAN:30, 34; source.md:23 | Grounded

R2-09 | Medium | Constraints say deleting a removed agent's own pin needs no issue 769 yes; the test file attaches that gate to the "pins without a file" failure. Small effect: every removal task edits other bodies and asks anyway. | PLAN:23; tests/agents/test_agent_frontmatter_policy.py:1-5, 310-316 | Grounded

R2-10 | Medium | Task 7 says each entry holds "the sha256 of the file at tag v6.1.0"; the generator collects hashes from every tag passed, so entries usually hold several; `_REMOVED_IN_6_1_0_AGENTS` would name removals made after 6.1.0. | PLAN:109-112; scripts/gen_retired_install_data.py:119-137; tests/cli/test_install_retired_files.py:170 | Grounded

R2-11 | Medium | Spec route says brainstorm then `/sc:design`; plan has no design step and cites no agreement for its narrowed scope; `analysis/analyze-agents.md` is not in the package. | source.md:7, 25-27; PLAN:19, 24 | INFERRED

R2-12 | Note | INF-005 mapped to Task 6 but Task 7 is the retire task; INF-006 mapped to Task 4 but only Constraint PLAN:22 covers it; spec lines 20-23 have no rows. | source.md:17-23; PLAN:22, 105 | Grounded

R2-13 | Note | Task 6 writes a CHANGELOG `[Unreleased]` entry, not release notes; matches repo practice; allowed expansion. | source.md:11; PLAN:99-103; CHANGELOG.md:5, 59-63 | Grounded

R2-14 | Note | Task 2 depends on Task 1 but uses nothing from it. | PLAN:49-51 | Grounded

## Confirmed holds
54 agent files; Task 1's 54 names match the folder; `_MEMORY_PROJECT` at line 47; `_BODY_SHA256` entries at 291-294; rf-qa lines 83, 308, 419; template lists match grep; `RETIRED_AGENTS = {}` today; generator usage and `--check` exist.

## Not checked
Whether the v6.1.0 tag exists locally.

confidence: 0.82
reviewer_model_self_report: claude-gw-tier1a
