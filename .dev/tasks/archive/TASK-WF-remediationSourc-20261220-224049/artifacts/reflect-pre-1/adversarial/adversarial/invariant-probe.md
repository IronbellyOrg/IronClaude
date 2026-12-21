# Invariant Probe Results

## Round 2.5 - Fault-Finder Analysis

One independent fault-finder agent probed the emerging consensus (C-001 to C-007 with their corrected texts) with the 6-category checklist. The six fields below are condensed from its output; the full text is appended verbatim at the end of this file. The orchestrator re-read a subset of the evidence (marked "orchestrator-verified" in the disposition table).

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | A mypy count taken before Task 1 is comparable with one taken in Task 5, so "after <= before" is a valid test (C-002 fix). | UNADDRESSED | HIGH | mypy is not in .venv/bin; it is unpinned in the dev extra (pyproject.toml:55, `mypy>=1.0`); uv.lock is gitignored (.gitignore:229), so a later resolve can pick another version; the consensus names no install step and no version record. |
| INV-002 | interaction_effects | Installing the dev extra for mypy leaves the Task 5 lint results unchanged. | UNADDRESSED | MEDIUM | ruff is pinned `==0.15.20` in the dev extra (pyproject.toml:49-54); the fault-finder reports a global ruff 0.17.7 is what resolves today; installing the extra changes the ruff that `uv run` uses partway through the plan. |
| INV-003 | sufficiency_challenge | The C-002 fix alone satisfies source.md:32 because the Task 5 reviewer can compare the before and after logs. | UNADDRESSED | HIGH | Per-task QA reads the diff against the task's start snapshot (qa.md:9, :327) and gives `cannot-verify` for an AC not observable from the diff with no check or log added (qa.md:121); a baseline written in Task 1 is not in Task 5's diff. |
| INV-004 | guard_conditions | The baseline step can be placed "before Task 1 edits" without disturbing the plan structure. | UNADDRESSED | MEDIUM | Every task carries `Covers:` and `Depends on:` (plan:29, :43, :60, :75, :90); the spec has no REQ for source.md:32, so a new Task 0 has nothing to cover and renumbers references; put the baseline as the first step inside Task 1. |
| INV-005 | sufficiency_challenge | Deleting the plan:68 clause alone makes Task 3 QA-compliant (C-001). | ADDRESSED | LOW | Remaining ACs (plan:67, the "passes" half of :68, :69) are observable from the diff or a test run; pre-fix behaviour of all nine None cases holds by enumeration (classify.py:189-190, :533-539), though probe_before.txt covers six. |
| INV-006 | count_divergence | Adding the C-005 near-miss only changes "eight" to "nine" at plan:67. | UNADDRESSED | LOW | plan:64 has 9 None and 8 frozen cases; after C-005 both the number and the parenthetical change (nine frozen: eight that must stay frozen plus the pinned E-RESUME-NEEDED); Task 4's counts do not change. |
| INV-007 | collection_boundaries | The near-miss case also protects the `refused` expression in Task 2 against substring matching. | ADDRESSED | LOW | `E-NO-SOURCES` is a freezing code (classify.py:109); in the blocked branch it keeps other_codes true, so a substring bug in `refused` cannot change a result; the near-miss guards `_freeze_codes`, which is enough. |
| INV-008 | interaction_effects | Task 5 test 1 proves the fix once C-004 states D2's contract path. | UNADDRESSED | MEDIUM | If `_contract_for` (classify.py:715-742) fails to join D1's exempt contract, policy is None, the worktree is not frozen, and test 1 passes without exercising the fix; assert that D1's row carries the exempt contract. |
| INV-009 | interaction_effects | C-003 is a text-only follow-up for WORKER-CONTRACT.md:362. | UNADDRESSED | MEDIUM | tests/skills/test_worker_contract.py:7525 pins the exact sentence "it still reads the exempt rows above as frozen"; the follow-up must change the file and the test together. |
| INV-010 | guard_conditions | A real blocked panel-FAIL record names only the exempt code. | UNADDRESSED | MEDIUM | `_stop_codes` scans reason and blocked_question (classify.py:184-186); free-text questions built by build_question (skills/sc-implement-protocol/scripts/unattended_report.py:708) may carry other E- tokens that keep the record frozen. UNVERIFIED: no real panel-FAIL question was read. |
| INV-011 | guard_conditions | Dropping the label for the four codes is limited to /sc:implement records. | UNADDRESSED | LOW | The failed branch (classify.py:534-535) never checks `command`; /sc:workflow also emits E-LEGACY and E-NO-SOURCE; WORKER-CONTRACT.md:348 scopes the exemption to /sc:implement; plan:64 uses failed cases with no command. |
| INV-012 | collection_boundaries | C-007 (blocked, exempt code, no command) is only a Note. | UNADDRESSED | MEDIUM | Before the fix this record was frozen via other_codes; after Task 1 alone it is None; every blocked case in plan:64 carries `/sc:implement x`, so no planned case isolates it. |
| INV-013 | interaction_effects | The C-002 artifacts and install respect plan:19-23 and plan:98. | ADDRESSED | LOW | Logs under ./artifacts/ are allowed (plan:22, :98); .mypy_cache/, .ruff_cache/ and uv.lock are gitignored (.gitignore:183, :184, :229). Pre-existing dirty files (.dev/troubleshoot/diagnosability-rounds.json) predate the plan. |
| INV-014 | sufficiency_challenge | Comparing the final "Found N errors" count is enough for source.md:32. | UNADDRESSED | LOW | [tool.mypy] sets no `files` (pyproject.toml:210-218) and mypy follows imports, so the count includes untouched modules and `after <= before` can hide one new error offset by one removed; compare normalized messages and record the exit status. |

## Summary

- **Total findings**: 14
- **ADDRESSED**: 3 (INV-005, INV-007, INV-013)
- **UNADDRESSED**: 11
  - HIGH: 2 (INV-001, INV-003)
  - MEDIUM: 6 (INV-002, INV-004, INV-008, INV-009, INV-010, INV-012)
  - LOW: 3 (INV-006, INV-011, INV-014)

CONVERGENCE BLOCKED: 2 HIGH-severity UNADDRESSED invariant(s) detected. Blocking items: INV-001, INV-003. Depth standard has no Round 3, so they were not re-debated. They are folded into the corrected C-002 text (refactor-plan.md Change 3, merged-verdict.md F-2) and stay listed in the return contract. MEDIUM items are warnings and do not block.

## Orchestrator disposition

| ID | Disposition | Orchestrator-verified |
|----|-------------|-----------------------|
| INV-001 | Folded into F-2 fix: install the dev extra once before Task 1, record the mypy version in both logs, use the same arguments in both runs. | pyproject.toml:55 `mypy>=1.0`; .gitignore:229; .venv/bin/mypy absent (ls). |
| INV-002 | Folded into F-2 fix: install once before Task 1 so ruff does not change partway; Task 5's lint results then run on one ruff. | pyproject.toml:49-54 pin read; global ruff version not verified by the orchestrator. |
| INV-003 | Folded into F-2 fix: Task 5's after-log must itself carry the baseline count, command, mypy version and exit status. | qa.md:9 (diff against start snapshot, untracked files included), qa.md:121 read. |
| INV-004 | Folded into F-2 fix: the baseline is the first step inside Task 1, no Task 0. | plan:29, :43, :60, :75, :90 read. |
| INV-005 | Supports F-1's fix; no change. | classify.py:189-190, :533-539 read. |
| INV-006 | Folded into F-5 fix: update plan:64 and plan:67 counts. | plan:64, :67 read. |
| INV-007 | Supports F-5; no change. | classify.py:109 read. |
| INV-008 | Folded into F-4 fix: assert that D1's row carries the exempt contract. The attribute name is not given because it was not read. | classify.py:715-742 read. |
| INV-009 | Folded into F-3 fix: the follow-up names both WORKER-CONTRACT.md:362 and tests/skills/test_worker_contract.py:7525. Strengthens Medium over Note. | test_worker_contract.py:7525 read (grep). |
| INV-010 | Accepted risk, outside the plan: UNVERIFIED, not a finding. Recorded here for the owner of the sweep. | not verified. |
| INV-011 | Accepted: the existing E-RESUME-NEEDED handling is also code-based, not command-based; the plan's own failed cases carry no command. Not a finding. | WORKER-CONTRACT.md:348 read. |
| INV-012 | Not adopted as a Medium: nothing named rests on the case, the spec does not ask for it, the behaviour is correct by reading (classify.py:533-539). Kept as Note F-6, with the dissent recorded. | classify.py:533-540 read. |
| INV-013 | No change. | .gitignore:183, :184, :229 (grep). |
| INV-014 | Folded into F-2 fix: identical file arguments in both runs, normalized messages compared, exit status recorded. | pyproject.toml:210-218 [tool.mypy] block read. |

## Raw fault-finder output (verbatim)

ID: INV-001
CATEGORY: state_variables
ASSUMPTION: A mypy count taken before Task 1 is comparable with one taken in Task 5, so "after <= before" is a valid test (C-002).
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: `.venv/bin` holds only `pytest` among the checked tools, and `which mypy` finds nothing. mypy sits in the `dev` extra as `mypy>=1.0`, unpinned (pyproject.toml:55). `uv.lock` is gitignored (.gitignore:229), so a later resolve can pick a different mypy. The consensus does not say how mypy gets installed, that it is installed once before Task 1, or that the version is recorded. `uv run mypy` alone cannot spawn. A version change between the two logs breaks the comparison, which can give a false pass or a false fail on the Blocking fix.

ID: INV-002
CATEGORY: interaction_effects
ASSUMPTION: Installing the `dev` extra for mypy leaves the Task 5 lint results unchanged.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `ruff` currently resolves to the global /usr/local/bin/ruff, version 0.17.7. pyproject.toml:49-54 pins `ruff==0.15.20` because format output depends on the version. I ran `ruff check . --no-cache` and `ruff format --check --no-cache` on the two files with 0.17.7, and both were clean. Installing the extra puts 0.15.20 in `.venv`, and `uv run ruff` then uses it. Task 5's `make lint` and format check would run on a different ruff than my check, which I did not test under 0.15.20. If the install happens only in Task 5, the ruff version changes partway through the plan.

ID: INV-003
CATEGORY: sufficiency_challenge
ASSUMPTION: The C-002 fix alone satisfies source.md:32, because the Task 5 reviewer can compare the before and after logs.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: qa.md:306 and the template at qa.md:318-326 give the reviewer "the diff against the start snapshot". qa.md:121 says an AC not observable from the diff, with no check, log or test added, is `cannot-verify`. If the snapshot is per task, a baseline written in Task 1 is not in Task 5's diff. I could not verify whether the snapshot is per task or per plan. The fix needs Task 5's after-log to carry the baseline count, the command and the mypy version, so one file proves the comparison.

ID: INV-004
CATEGORY: guard_conditions
ASSUMPTION: The baseline step can be placed "before Task 1 edits" without disturbing the plan structure.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Every task carries `Covers:` and `Depends on:` (plan:29, :43, :60, :75, :90). The spec has no REQ for source.md:32, so a new Task 0 has nothing to cover and would renumber every cross-reference. The baseline, and any optional pre-edit probe log, should be written as the first step inside Task 1.

ID: INV-005
CATEGORY: sufficiency_challenge
ASSUMPTION: Deleting the plan:68 clause alone makes Task 3 QA-compliant (C-001).
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The remaining ACs (plan:67, the "passes" half of :68, and :69) are all observable from the diff or a test run. I found no falsifying condition. The regression value can be shown by enumeration: before the fix, `policy_of` returns frozen for each of the nine None cases. The four failed cases hold because `_freeze_codes` (classify.py:189-190) returns the exempt code, so `other_codes` is true (:533-535). The five blocked cases hold because each carries `/sc:implement x`, so `implement` is true (:537-539). probe_before covers only six of the nine (it has no blocked `E-SOURCE-MISSING`, no blocked `E-LEGACY` and no question-only case), but the enumeration covers all nine.

ID: INV-006
CATEGORY: count_divergence
ASSUMPTION: Adding the C-005 near-miss only changes "eight" to "nine" at plan:67.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: I recounted plan:64. There are 9 None cases (4 failed, 4 blocked, 1 question-only). There are 8 frozen cases: 3 failed, 2 blocked, 2 compound, 1 pinned `E-RESUME-NEEDED`. After C-005 the sentence must read "nine ... None and nine ... frozen (eight that must stay frozen plus the pinned ...)". Both the number and the parenthetical change. Task 4's counts (four and three, plan:77, :80) do not change.

ID: INV-007
CATEGORY: collection_boundaries
ASSUMPTION: The near-miss case also protects the `refused` expression in Task 2 against substring matching.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: A near-miss such as `E-NO-SOURCES` is a freezing code, because `_STOP_CODE` (classify.py:109) matches the whole token. In the blocked branch it keeps `other_codes` true, so the row is frozen whatever `refused` says. A substring bug in `refused` therefore cannot change any result. The near-miss only guards `_freeze_codes`, and that is enough.

ID: INV-008
CATEGORY: interaction_effects
ASSUMPTION: Task 5 test 1 proves the fix once C-004 states D2's contract path.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: If `_contract_for` (classify.py:715-742) fails to join the exempt contract to D1, D1's contract is None. Then `policy` is None, the worktree is not frozen, and test 1 passes without exercising the fix. Before the fix the test would fail only if the contract joined. C-004 covers D2's path only. Both tests should also assert that `by_id(result)["orca:D1"].row.contract` is the exempt record (reason `E-NO-SOURCE`). The `removable_reason != "frozen plan"` check is a negative assertion and is weak.

ID: INV-009
CATEGORY: interaction_effects
ASSUMPTION: C-003 is a text-only follow-up for WORKER-CONTRACT.md:362.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: tests/skills/test_worker_contract.py:7522-7525 pins that exact sentence ("it still reads the exempt rows above as frozen"). Neither the plan nor `pytest tests/sweep` touches it, so it passes today. The follow-up must change WORKER-CONTRACT.md:362 and that test together. The final report should name both.

ID: INV-010
CATEGORY: guard_conditions
ASSUMPTION: A real blocked panel-FAIL record names only the exempt code.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The real writer sets `reason` to the stop code (unattended_report.py:1084). The `blocked_question` is built from a question file as free text (:1063-1070, `build_question` :708-712). `_stop_codes` scans both fields (classify.py:184-186). Any other `E-` token in that text keeps `other_codes` true, and the fix does nothing for that record. Task 3's question-only case is synthetic. I did not read a real panel-FAIL question, so this is UNVERIFIED.

ID: INV-011
CATEGORY: guard_conditions
ASSUMPTION: Dropping the label for the four codes is limited to `/sc:implement` records.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The failed branch (classify.py:534-535) never checks `command`. `/sc:workflow` also emits `E-LEGACY` and `E-NO-SOURCE` (tests/commands/test_workflow_command.py:124-126, :165-166). WORKER-CONTRACT.md:348 scopes the exemption to `/sc:implement`. Plan:64 uses failed cases with no command, so a command guard would contradict the plan. Record the wider scope as accepted.

ID: INV-012
CATEGORY: collection_boundaries
ASSUMPTION: C-007 (blocked, exempt code, no command) is only a Note.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Before the fix this record was frozen, because `other_codes` was true (classify.py:538). After Task 1 alone it is None. It is the only behaviour change in the blocked branch that no planned case isolates, since every blocked case in plan:64 carries `/sc:implement x`. Source.md:9 and plan:15 say "failed or blocked". It also bears on the "exempt-only, no freezing code" path, so add the case rather than leaving it optional.

ID: INV-013
CATEGORY: interaction_effects
ASSUMPTION: The C-002 artifacts and the install respect plan:19-23 and plan:98.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Logs under `./artifacts/` are allowed by plan:22 and :98. `.mypy_cache/`, `.ruff_cache/` and `uv.lock` are gitignored (.gitignore:183, :184, :229), so the install does not dirty the diff. Remaining wrinkle: git status already shows `.dev/troubleshoot/diagnosability-rounds.json` modified and `.dev/issues/1363/` untracked. A literal reading of "the diff touches only..." would count those, and `progress.md`, which /sc:implement writes. This predates the consensus.

ID: INV-014
CATEGORY: sufficiency_challenge
ASSUMPTION: Comparing the final "Found N errors" count is enough for source.md:32.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: [tool.mypy] sets no `files` (pyproject.toml:210-218), and mypy follows imports. The count therefore includes errors in modules the plan does not touch, so the file arguments must be identical in both runs. `after <= before` can hide one new error offset by one removed error. Comparing normalized messages (line numbers stripped) as a subset is stricter. The logs should be captured with the exit status recorded, not as "mypy passes", because the baseline may be non-zero.

Probed categories: 6. Findings: 14. HIGH+UNADDRESSED: 2.
