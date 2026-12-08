<!-- Provenance: produced by /sc:adversarial; Base: Variant 2; Merge date: 2026-12-03T23:05:54Z -->
verdict: FAIL
counts: blocking 6, label_high 0, medium 5, note 6
confidence: 0.80
merge: adversarial (convergence 0.85, blocked by invariants INV-006 and INV-011, carried in as F-01 and F-06)

# Merged reviewer card

PLAN = .dev/tasks/to-do/TASK-WF-issueSummary-20261203-221804/TASK-WF-issueSummary-20261203-221804.md

## Findings

<!-- Source: Base (original, modified) -- findings table kept from Variant 2; class and location fields added per Change #C-1 -->

| id | grade | class | claim | citations | tag |
|----|-------|-------|-------|-----------|-----|
| F-01 | Blocking (Decision) | Drift | Tasks 3 and 4 acceptance greps cannot pass in the stated order: the three removed agents name each other (rf-task-executor names rf-task-builder 4 times and rf-team-lead 8; rf-task-builder names rf-task-executor 2 and rf-team-lead 7; rf-team-lead names rf-task-executor 6 and rf-task-builder 7), so every PR order leaves a failing `git grep -w`; Task 4's `template 02` grep also still matches rf-team-lead.md lines 351, 418, 462 until Task 5. Fix direction: scope each task's grep to exclude the files still pending removal, or remove all three in one PR | PLAN:62-67, 73-78, 82-86; src/superclaude/agents/rf-team-lead.md:44-78, 351, 418, 462; src/superclaude/agents/rf-task-builder.md:3, 40 | Grounded |
| F-02 | Blocking (Missing) | Drift | `tests/skills/fixtures/review_severity_cap_edits.yaml` rows C-012 to C-017 name the deleted builder and executor files; the test reads each row's file, so Tasks 3 and 4 `tests/skills` runs fail; the row count is pinned at 58 and a byte-for-byte copy lives at `.dev/review-severity-rule/cap-edits.yaml`; Task 5 only says "check" | tests/skills/fixtures/review_severity_cap_edits.yaml:110-158; tests/skills/test_review_severity_rule.py:59-61, 255-305; PLAN:64, 75, 86 | Grounded |
| F-03 | Blocking (Missing) | Drift | Task 4 deletes rf-task-builder.md but `tests/audit/test_hidden_input_guard.py` asserts it exists and reads it (two tests), five audit fixture files name it (tests/audit/fixtures/execution_context/fully_populated.md and hidden_input_leak.md; tests/audit/fixtures/hidden_input_guard/header_empty_done.md, header_populated_done.md and populated_done_inventory.md), and `header_empty_done.md` and `header_populated_done.md` must keep an identical Execution Context hash; the plan never says what replaces the NFR-CONV.3 rule check | tests/audit/test_hidden_input_guard.py:62-64, 129-160, 195, 207-214; PLAN:75-79 | Grounded |
| F-04 | Blocking (Missing) | Drift | Retire data (Task 7) lands after all three removals, but the equality test regenerates the data from the working tree and the test file says each removal PR adds its names; Tasks 3 to 5 do not run `tests/cli` (PLAN:68, 79, 90); the failure needs tag v5.0.0 present, because the test is skipped without it | tests/cli/test_install_retired_files.py:127-136, 170-181; scripts/gen_retired_install_data.py:110-129; PLAN:21, 68, 79, 90, 105-109 | Grounded (CI effect INFERRED) |
| F-05 | Blocking (Missing) | Drift | Task 1 requires `none found` for every remove row from a search that includes `tests`, but every agent marked remove is named in tests/unit/test_cli_install.py (its list at :55-66 holds 44 of the 54 agents) and the plan itself says tests still name three of them | PLAN:30, 38, 42; tests/unit/test_cli_install.py:57, 60, 63-64 | Grounded |
| F-06 | Blocking (Decision) | Drift | Once retire data travels with each removal PR (F-04), the regenerated `install_retired_data.py` and the expected list in `test_install_retired_files.py` carry the removed names as keys, so each task's `git grep -w <agent> -- src tests plugins` matches them; the greps need exclusions for those two files | src/superclaude/cli/install_retired_data.py:31; tests/cli/test_install_retired_files.py:170; PLAN:67, 78 | Grounded |
| F-07 | Medium | Necessary | `make sync-dev` only copies, so a stale `.claude/agents/<name>.md` from an earlier sync makes `make verify-sync` fail; only in a reused checkout (this worktree has none) | Makefile:126-130, 218-226; PLAN:22, 64, 75, 86 | Grounded |
| F-08 | Medium | Necessary | No step creates a worktree or opens a PR per removal or waits for the previous merge; Tasks 1 and 2 belong to no PR | source.md:11; PLAN:21, 64, 75, 86 | Grounded |
| F-09 | Medium | Necessary | Task 1's rule gives a kept agent with a known defect `refactor`, but the expected rows mark implement-retry-adviser (issue 393) and pm-agent (issue 536) `keep`; plan:32 "confirm each" resolves it in favour of the rule | PLAN:30, 32, 34; source.md:23 | Grounded |
| F-10 | Medium | Necessary | The retire step removes only copies whose bytes match a release-tag hash; the three agent files changed after v6.1.0 (commits 345cd3880 and 125e03473, confirmed by the orchestrator with `git log v6.1.0..HEAD` on the three files), so a copy installed from `integration` or `master` is kept; Task 7 does not say so | scripts/gen_retired_install_data.py:8-9, 119-129; PLAN:15, 109-112 | Grounded |
| F-11 | Medium | Necessary | Task 5 paraphrases the rf-team-lead Fix Cycles rule, but the test pins its exact bytes by sha256 in the three wrapper agent files (rf-analyst, rf-qa, rf-qa-qualitative), a line starting `- **Fix Cycles**: ` and two phrases; the plan should require the fixture line verbatim | tests/audit/test_dnsp_all_agents_fail_bypass.py:61, 74, 233-248, 329-337, 396-410; tests/audit/fixtures/rf-team-lead-fix-cycles-rule.txt; PLAN:86 | Grounded |
| N-01 | Note | Note | Constraints say deleting a removed agent's own pin needs no owner yes; the test file attaches the gate to the whole table | PLAN:23; tests/agents/test_agent_frontmatter_policy.py:1-5, 310-316 | Grounded |
| N-02 | Note | Note | Task 7 check wording is right (v6.1.0 hash included) but the constant `_REMOVED_IN_6_1_0_AGENTS` and the comment at :135-136 would name post-6.1.0 removals | PLAN:109-112; tests/cli/test_install_retired_files.py:135-136, 170 | Grounded |
| N-03 | Note | Note | Spec route says brainstorm then design; plan has no design step and cites no agreement for its scope | source.md:7; PLAN:19 | INFERRED |
| N-04 | Note | Note | The coverage matrix of the reflect run maps INF-005 (retire step) to Task 6 although Task 7 is the retire task; INF-005 and INF-006 are ids of that matrix, not plan text | .dev/reflect/pre-TASK-WF-issueSummary-20261203223150/reflection-card.yaml:18-19, 40; source.md:11, 18 | Grounded |
| N-05 | Note | Note | Task 6 writes a changelog entry, not release notes; matches repo practice | PLAN:99-103; CHANGELOG.md:5 | Grounded |
| N-06 | Note | Note | Task 2 depends on Task 1 but uses nothing from it; rf-task-researcher line references may shift across Tasks 3 to 5 if lines are deleted rather than reworded | PLAN:49-51, 64, 75, 86 | Grounded |

### Provenance by finding

<!-- Source: Base (original, modified) -- F-01 is R2-04 with R1 (Variant 1) and INV-006, INV-012 folded in per Change #C-7; grade kept Blocking (Decision) -->
<!-- Source: Variant 1, Section Finding R1 (citations) -- merged per Change #C-3 (citation src/superclaude/agents/rf-team-lead.md:44-78 added to F-01) -->
<!-- Source: Round 2.5 invariant probe -- merged per Change #C-6 (INV-006 and INV-012 folded into F-01 as the task-order finding) -->
<!-- Source: Base (original, modified) -- F-02 is R2-03 merged with R2 (Variant 1) per Change #C-7; rows C-012 to C-017 -->
<!-- Source: Variant 1, Section Finding R2 (citations) -- merged per Change #C-3 (the Variant 1 test line range is covered by the plan's wider range in the F-02 row) -->
<!-- Source: Base (original, modified) -- F-03 is R2-02 merged with R3 (Variant 1) and INV-005 per Change #C-7 -->
<!-- Source: Base (original, modified) -- F-04 is R2-05, grade label Blocking (Missing) per the plan's final list -->
<!-- Source: Base (original, modified) -- F-05 is R2-07, re-graded to Blocking (Missing) per Change #C-2 -->
<!-- Source: Round 2.5 invariant probe -- merged per Change #C-6 (F-06 is INV-011, Blocking (Decision)) -->
<!-- Source: Base (original, modified) -- F-07 is R2-01, re-graded to Medium per Change #C-2 -->
<!-- Source: Base (original, modified) -- F-08 is R2-06, re-graded to Medium per Change #C-2 -->
<!-- Source: Base (original, modified) -- F-09 is R2-08, re-graded to Medium per Change #C-2 -->
<!-- Source: Base (original, modified) -- F-10 is NEW-1, added as Medium per Change #C-5 (commits 345cd3880 and 125e03473 confirmed by the orchestrator with git log v6.1.0..HEAD) -->
<!-- Source: Base (original, modified) -- F-11 is NEW-2, added as Medium per Change #C-5 -->
<!-- Source: Base (original, modified) -- N-01 is R2-09, N-02 is R2-10 (downgrade of the third-tag point, X-003), N-03 is R2-11, N-04 is R2-12; all re-graded to Note per Change #C-2 -->
<!-- Source: Base (original) -- N-05 is R2-13 and N-06 is R2-14, unchanged -->
<!-- Orchestrator correction: row N-07 of the refactoring plan was removed after the merge. Neither reviewer card nor the debate raised it, and it only restated text already in the plan's Constraints, so it is not a finding. -->

## Per-task summary

<!-- Source: Variant 1, Section Adherence summary (as corrected in Round 2) -- merged per Change #C-4 -->

The clean adherence statement for Tasks 1 and 7 is retracted. Tasks 1, 3, 4, 5 and 7 carry blocking or Medium findings; Task 2 carries F-08 (Medium) and a Note; Task 6 carries only a Note.

- Task 1: F-05 (blocking), F-08, F-09 (Medium).
- Task 2: F-08 (Medium); N-06 (Note).
- Task 3: F-01, F-02, F-06 (blocking); F-07, F-08 (Medium, shared with Tasks 4 and 5).
- Task 4: F-01, F-02, F-03, F-06 (blocking); F-07, F-08 (Medium).
- Task 5: F-01, F-02, F-06 (blocking, through the rf-team-lead removal and its fixture check); F-07, F-08, F-11 (Medium).
- Task 6: N-05 only (Note).
- Task 7: F-04 (blocking); F-10 (Medium); N-02 (Note).
- No task attribution: N-01, N-03, N-04. N-01 concerns the Constraints, N-03 the spec route, N-04 the coverage matrix.

## Confirmed holds

<!-- Source: Base (original) -->

54 agent files; Task 1's 54 names match the folder; `_MEMORY_PROJECT` at line 47; `_BODY_SHA256` entries at 291-294; rf-qa lines 83, 308, 419; template lists match grep; `RETIRED_AGENTS = {}` today; generator usage and `--check` exist.

## Not checked

<!-- Source: Base (original, modified) -- base entry kept; additions per Change #C-8 -->

- Whether Task 7's regenerated hashes are what the plan expects: the generator was not run (the v5.0.0, v6.0.0 and v6.1.0 tags do exist locally; the orchestrator checked with `git tag -l` and `git show`).
- How installs reach users (a release tag, `integration` or `master`); this decides whether F-10 affects real installs.
- Whether CI fetches tags; the CI effect in F-04 is INFERRED from the local test, not observed.
- No reviewer ran any test or command; every finding comes from reading files.
