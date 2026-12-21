# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Fault-finder: general-purpose agent on sonnet, independent of both advocates; it read the four round transcripts, diff-analysis.md, the plan, the spec and the repository files it cites. It ran no tests.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | Moving Task 4's step 10(d) pins into tests/pr_submit/test_pr_open_check.py leaves Task 4's acceptance passable when Task 4 ends; that file does not exist until Task 7 creates it, and Task 7 depends on Task 4 | UNADDRESSED | HIGH | Plan line 66 (Task 4 depends on Tasks 1 and 2) and line 104 (Task 7 "Create tests/pr_submit/test_pr_open_check.py"); test_static_grep.py has no mention of conflict-mechanical; test_conflict_sync_protocol.py:158-170 pins only the 10(a) to DECIDES order; no test file contains "three deltas" or "four deltas" |
| INV-002 | guard_conditions | Task 2's acceptance text still names the old home of the membership test; the repair only moves the test and adds "Depends on: Task 1" | UNADDRESSED | MEDIUM | Plan lines 41 and 46 name test_conflicts_core.py; test_pre_pr_checks.py:18 imports only merge_parent_ok from conflicts and lines 19-27 hold the fsm import Task 1 edits; HALT_REASONS at conflicts.py:151 is read only at test_conflicts_core.py:1305 |
| INV-003 | interaction_effects | Whole-line classification keys cover every new line that matches the write-verb regex; the tasks that add such lines each run test_worker_contract.py | UNADDRESSED | MEDIUM | test_worker_contract.py:3234-3245 scans src skills, commands and agents; 3299-3306 require an exact stripped-line key per hit; stale keys are rejected from line 5229. Task 5 edits refs/merge-guard.md under that root but its acceptance (plan lines 82-85) does not run test_worker_contract.py |
| INV-004 | interaction_effects | The new SKILL.md bullet sits inside the slice that three existing tests cut from the Wave 6 line to the Wave 6b line and those tests are not disturbed | ADDRESSED | LOW | test_static_grep.py:670-671 and 879-880, test_conflict_sync_protocol.py:777-778 use first-occurrence index and presence checks; test_merge_guard_protocol.py:851-857 selects the exact prefix "- **Wave 6 (L3 only):**"; _skill_line (test_merge_guard_protocol.py:792-795) asserts one line per prefix, so the new title must not reuse a prefix |
| INV-005 | collection_boundaries | The two-line fenced block of step 10(d), repaired to `git ls-remote ...`, passes every test that scans fences in conflict-mechanical.md | ADDRESSED | LOW | test_conflict_sync_protocol.py:720-746 first word in {git, gh, uv, make, jq}; 754-767 the only `git push` fenced line is PUSH_LINE; the 10(d) fence needs exactly two plain command lines, no comments, placed after line 176 and before line 185 (order pin 158-170) |
| INV-006 | count_divergence | The helper's bad-name set and the plan's "names empty, null, HEAD and None never give True" describe the same set; "three deltas to four" is one token change | UNADDRESSED | MEDIUM | fsm.py:635 `_BAD_BRANCH_NAMES = ("", "null", "HEAD")`, fsm.py:656 rejects non-str; Python None is rejected but the string "None" is accepted; plan line 35; conflict-mechanical.md:156 lists three delta names |
| INV-007 | sufficiency_challenge | The consensus repair alone makes the plan consistent with source.md:32 and keeps every task's acceptance passable when its task ends | UNADDRESSED | HIGH | Falsified by INV-001; gate walk: Task 4 pins not satisfiable as written; Task 2 moved test names the wrong file (INV-002); 10(a) to DECIDES order pin passes for an insertion between lines 176 and 185; allowed-programs test passes only with the git prefix and no comment lines; test_worker_contract.py not run by Task 5 (INV-003); Wave 6 slice tests pass; every file the plan edits is listed in source.md:10-22; make_repos exists at test_conflict_scripts.py:161 |
| INV-008 | sufficiency_challenge | A Branch B bullet in SKILL.md plus step 10(d) together cover every remediation push path named at source.md:26 | UNADDRESSED | MEDIUM | conflict-mechanical.md:270-272 says a Branch B re-drive of kind merge, sync or ci runs under the full guard; SKILL.md:327 says the re-driven push first runs the Wave 6 pre-push head guard; neither says a sync or merge re-drive passes step 10(d) |

## Summary

- **Total findings**: 8
- **ADDRESSED**: 2
- **UNADDRESSED**: 6
  - HIGH: 2 (INV-001, INV-007)
  - MEDIUM: 4 (INV-002, INV-003, INV-006, INV-008)
  - LOW: 0
