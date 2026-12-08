# Refactoring Plan

## Overview
- Base variant: Variant 2 (`variant-2-original.md`, qa persona, opus class)
- Incorporated: Variant 1 (`variant-1-original.md`, analyzer persona), the Round 2 findings NEW-1 and NEW-2, and the Round 2.5 invariant findings INV-006, INV-011, INV-012 (folded into F-01)
- Planned changes: 8 (C-1 to C-8)
- Overall risk: Low (a document merge; no code is touched)
- Output: `../merged-card.md` (the merged reviewer card the reflect run uses as its Tier 2 verdict)

## Planned Changes

| # | Change | Source | Target in base | Approach | Rationale | Risk |
|---|--------|--------|----------------|----------|-----------|------|
| C-1 | Give every finding a deviation-class label (`Drift` for plan defects that make a plan check unachievable, `Necessary` where the plan's own text already resolves it, `Note` for form) and a `location` line | V1 S-002 | findings table | restructure | Debate S-001 and S-002: both advocates agree Variant 1's structure is stronger | Low |
| C-2 | Re-grade R2-01, R2-06, R2-08 to Medium; R2-07 to Blocking (Missing); R2-09 to R2-12 to Note | debate Round 2, both advocates | grade column | replace | Both advocates agree on every one of these grades | Low |
| C-3 | Add the extra citation `src/superclaude/agents/rf-team-lead.md:44-78` and the V1 test line ranges (`tests/skills/test_review_severity_rule.py:255-287`) | V1 R1, R2 | finding citations | append | Variant 1's citations were read and verified by the Variant 2 advocate | Low |
| C-4 | Replace the clean adherence statement for Tasks 1 and 7 by a corrected per-task summary: Tasks 1, 3, 4, 5, 7 carry blockers or Medium findings; Tasks 2 and 6 carry only Notes | V1 summary, X-001 | new section | insert | Variant 1 retracted its clean summary (Round 2) | Low |
| C-5 | Add findings NEW-1 and NEW-2 as Medium | Round 2, V2 advocate | findings table | insert | Fault-finder confirmed both (INV-003, INV-004); orchestrator confirmed NEW-1 with `git log v6.1.0..HEAD` | Low |
| C-6 | Add INV-006 and INV-011 as Blocking (Decision) and fold INV-012 into the task-order finding | Round 2.5 | findings table | insert | HIGH, UNADDRESSED, verified by the orchestrator (git grep and file reads) | Medium (not debated in a third round) |
| C-7 | Merge duplicate findings: R1, R2-04, INV-006, INV-012 into F-01; R2, R2-03 into F-02; R3, R2-02, INV-005 into F-03 | both variants | findings table | merge | Same defect named twice | Low |
| C-8 | Add a `Not checked` list: how installs reach users (decides NEW-1); whether CI fetches tags (INF in R2-05); no tests were run by any reviewer | both variants, probe | closing section | append | Keeps the known gaps visible | Low |

## Final merged finding list (authoritative for the merge)

| ID | Grade | Class | Finding | Citations |
|----|-------|-------|---------|-----------|
| F-01 | Blocking (Decision) | Drift | Tasks 3 and 4 acceptance greps cannot pass in the stated order: the three removed agents name each other (rf-task-executor names rf-task-builder 4 times and rf-team-lead 8; rf-task-builder names rf-task-executor 2 and rf-team-lead 7; rf-team-lead names rf-task-executor 6 and rf-task-builder 7), so every PR order leaves a failing `git grep -w`; Task 4's `template 02` grep also still matches rf-team-lead.md lines 351, 418, 462 until Task 5. Fix direction: scope each task's grep to exclude the files still pending removal, or remove all three in one PR | PLAN:62-67, 73-78, 82-86; src/superclaude/agents/rf-team-lead.md:44-78, 351, 418, 462; src/superclaude/agents/rf-task-builder.md:3, 40 |
| F-02 | Blocking (Missing) | Drift | `tests/skills/fixtures/review_severity_cap_edits.yaml` rows C-012 to C-017 name the deleted builder and executor files; the test reads each row's file, so Tasks 3 and 4 `tests/skills` runs fail; the row count is pinned at 58 and a byte-for-byte copy lives at `.dev/review-severity-rule/cap-edits.yaml`; Task 5 only says "check" | tests/skills/fixtures/review_severity_cap_edits.yaml:110-158, 495-514; tests/skills/test_review_severity_rule.py:59-61, 255-305; PLAN:64, 75, 86 |
| F-03 | Blocking (Missing) | Drift | Task 4 deletes rf-task-builder.md but `tests/audit/test_hidden_input_guard.py` asserts it exists and reads it (two tests), five audit fixture files name it, and `header_empty_done.md` and `header_populated_done.md` must keep an identical Execution Context hash; the plan never says what replaces the NFR-CONV.3 rule check | tests/audit/test_hidden_input_guard.py:62-64, 129-160, 207-214; PLAN:75-79 |
| F-04 | Blocking (Missing) | Drift | Retire data (Task 7) lands after all three removals, but the equality test regenerates the data from the working tree and the test file says each removal PR adds its names; Tasks 3 to 5 do not run `tests/cli` | tests/cli/test_install_retired_files.py:127-136, 170-181; scripts/gen_retired_install_data.py:110-129; PLAN:21, 105-109 |
| F-05 | Blocking (Missing) | Drift | Task 1 requires `none found` for every remove row from a search that includes `tests`, but every agent is named in tests/unit/test_cli_install.py and the plan itself says tests still name three of them | PLAN:30, 38, 42; tests/unit/test_cli_install.py:63-64 |
| F-06 | Blocking (Decision) | Drift | Once retire data travels with each removal PR (F-04), the regenerated `install_retired_data.py` and the expected list in `test_install_retired_files.py` carry the removed names as keys, so each task's `git grep -w <agent> -- src tests plugins` matches them; the greps need exclusions for those two files | src/superclaude/cli/install_retired_data.py:31; tests/cli/test_install_retired_files.py:170; PLAN:67, 78 |
| F-07 | Medium | Necessary | `make sync-dev` only copies, so a stale `.claude/agents/<name>.md` from an earlier sync makes `make verify-sync` fail; only in a reused checkout (this worktree has none) | Makefile:126-130, 218-226; PLAN:22, 51 |
| F-08 | Medium | Necessary | No step creates a worktree or opens a PR per removal or waits for the previous merge; Tasks 1 and 2 belong to no PR | source.md:11; PLAN:21, 64, 75, 86 |
| F-09 | Medium | Necessary | Task 1's rule gives a kept agent with a known defect `refactor`, but the expected rows mark implement-retry-adviser (issue 393) and pm-agent (issue 536) `keep`; plan:32 "confirm each" resolves it in favour of the rule | PLAN:30, 32, 34; source.md:23 |
| F-10 | Medium | Necessary | The retire step removes only copies whose bytes match a release-tag hash; the three agent files changed after v6.1.0 (commits 345cd3880 and 125e03473), so a copy installed from `integration` or `master` is kept; Task 7 does not say so | scripts/gen_retired_install_data.py:8-9, 119-129; PLAN:15, 109-112 |
| F-11 | Medium | Necessary | Task 5 paraphrases the rf-team-lead Fix Cycles rule, but the test pins its exact bytes by sha256 at three sites, a line starting `- **Fix Cycles**: ` and two phrases; the plan should require the fixture line verbatim | tests/audit/test_dnsp_all_agents_fail_bypass.py:233-248, 329-337, 396-410; tests/audit/fixtures/rf-team-lead-fix-cycles-rule.txt; PLAN:86 |
| N-01 | Note | Note | Constraints say deleting a removed agent's own pin needs no owner yes; the test file attaches the gate to the whole table | PLAN:23; tests/agents/test_agent_frontmatter_policy.py:1-5, 310-316 |
| N-02 | Note | Note | Task 7 check wording is right (v6.1.0 hash included) but the constant `_REMOVED_IN_6_1_0_AGENTS` and the comment at :135-136 would name post-6.1.0 removals | PLAN:109-112; tests/cli/test_install_retired_files.py:135-136, 170 |
| N-03 | Note | Note | Spec route says brainstorm then design; plan has no design step and cites no agreement for its scope | source.md:7; PLAN:19 |
| N-04 | Note | Note | Coverage-matrix ids INF-005 and INF-006 are not plan text | source.md:11, 18 |
| N-05 | Note | Note | Task 6 writes a changelog entry, not release notes; matches repo practice | PLAN:99-103; CHANGELOG.md:5 |
| N-06 | Note | Note | Task 2 depends on Task 1 but uses nothing from it; rf-task-researcher line references shift across Tasks 3 to 5 | PLAN:49-51 |
| N-07 | Note | Note | Task 1 note: the earlier analysis row on reflect naming rf-analyst, rf-assembler and rf-task-researcher did not hold on the live search (already in the plan's Constraints) | PLAN:24 |

Counts: blocking 6, label_high 0, medium 5, note 7.

## Changes NOT Being Made

| Diff point | Non-base approach | Why rejected |
|------------|-------------------|--------------|
| X-002 | Variant 1 pairs `Blocking` grades with `severity: MEDIUM` | Conceded by Variant 1; grade is the only severity used in the merged card |
| X-003 | Variant 1: a third tag is not a defect | Kept as the downgrade of R2-10 to a Note (N-02) |
| C-009 | Variant 1: blanket low value | Tie; kept as Notes so nothing is lost |
| S-001 | Variant 1 per-finding sections | Table kept (base); sections' fields merged in through C-1 |

## Review Status
Auto-approved (non-interactive run).
