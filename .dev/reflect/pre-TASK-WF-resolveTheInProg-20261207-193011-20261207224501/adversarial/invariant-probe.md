# Invariant Probe Results

## Round 2.5 - Fault-Finder Analysis

Fault-finder: reflect-reviewer agent (opus class), read-only; the agent wrote no file. The orchestrator persisted its returned text (four chunks) in the table below. STATUS and SEVERITY are as returned; the evidence column is shortened to the decisive citations (full text in the agent's four messages is reproduced under "Full evidence notes"). `<repo>` = /home/coder/workspaces/worktrees/IronClaude/issue-1223.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | Once Task 1 stages the three resolved files, the index keeps matching the worktree until the top-level job commits | UNADDRESSED | HIGH | PLAN:31; retry.md:224 ("Never git checkout, never the index"); SKILL.md:128-129 and retry.md:239-246 (private index); PLAN:23 |
| INV-002 | guard_conditions | Existing tests reject a hunk-1 result that keeps both WC-17 lines | UNADDRESSED | MEDIUM | test_worker_contract.py:4659 (`next(...)` first match), :1787-1797; test_confirmation_channels.py:95 whole-file search |
| INV-003 | interaction_effects | Production's :481 parenthetical can simply be added to integration's Never bullet | UNADDRESSED | MEDIUM | test_worker_contract.py:5888-5902 (Never bullet must END with `_NEVER_SETTLEMENT + "."`); WORKER-CONTRACT.md:476, :481 |
| INV-004 | guard_conditions | (B2) leftover conflict markers can pass the plan's checks | ADDRESSED (B2), strengthened | HIGH | test_implement_severity_static.py:434-448; test_implement_saved_prompt_rule.py:91-93; `_bullet` single-match checks |
| INV-005 | count_divergence | "3 unmerged paths / 4 hunks" is complete | ADDRESSED (confirmed) | LOW | repo-wide marker grep excluding .dev/: WORKER-CONTRACT.md :67/69/71 and :438/477/482; qa.md :254/256/258 in src and plugin; no WORKER-CONTRACT.md plugin copy |
| INV-006 | collection_boundaries | No check compares src and plugin copies byte for byte | ADDRESSED with correction | LOW | test_implement_saved_prompt_rule.py:91-93 (qa.md, ledger.md); test_worker_contract.py:4683 (HOW-WE-WORK); covered only by make test |
| INV-007 | interaction_effects | Keeping all integration text and adding production's WC-3 definition yields a consistent contract | UNADDRESSED (consumer-unknown) | MEDIUM | WORKER-CONTRACT.md:60-62 (current-conversation chat only; generic go-ahead never counts), :318-332 (standing orders O3, O5, O9; ":332 No order changes WC-3"), :464 (owner ruling of 2026-12-01 treated as plan approval), :353 |
| INV-008 | interaction_effects | Integration's QA cross-reference "(the Ruling itself still authorizes no commit, `refs/ledger.md`, Ruling section)" points to a rule that exists | UNADDRESSED | LOW | qa.md:255 (integration side); ledger.md:62-72 silent on commits; commit-step.md:120 holds the rule; defect already in integration |
| INV-009 | collection_boundaries | The auto-merged architecture reference is still accurate | UNADDRESSED | LOW | SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:720 and :725 cite WORKER-CONTRACT.md:57-62/:57-63; merged definition is at :59-65 (2 lines off) |
| INV-010 | guard_conditions | The combined QA paragraph may take any shape | ADDRESSED by existing tests; plan silent | LOW | test_implement_severity_static.py:359 allow-list entry ("refs/qa.md", "A Ruling counts only") with the hit-count check at :434-448 that requires every Ruling/halt site line to match exactly one entry and every entry exactly one line (ORCHESTRATOR CORRECTION: the fault-finder cited :446-448 for "exactly one line"; those lines are the stale-entry assertions of that hit-count check, whose effect is the single-line constraint); test_task_workspace_lifecycle.py:347; test_confirmation_channels.py:119-120; the result must be one line: production's paragraph plus integration's `run`-line cost clause |

## Summary

- **Total findings**: 10
- **ADDRESSED**: 4 (INV-004, INV-005, INV-006, INV-010)
- **UNADDRESSED**: 6
  - HIGH: 1 (INV-001)
  - MEDIUM: 3 (INV-002, INV-003, INV-007)
  - LOW: 2 (INV-008, INV-009)

## Checks the fault-finder ran that found nothing (auditable zero-findings)

- Production's changes outside the conflict hunks all survived: WORKER-CONTRACT.md:59-65 and :353; qa.md :217, :248, :260 in src and plugin; ledger.md :68 and :199-202.
- Hunk 2 resolves mechanically: integration's Plan-approval bullet (:458) equals base (integration-intent.diff:312 context line); production's Completion bullet equals base (production-intent.diff:39 context line); result = integration :439-476 plus production's two :478 sentences in :458 plus the :481 parenthetical in :476; integration's Completion wins.
- Hunk 1 is a clean union: integration :68 adds only the final O1 sentence; production :70 adds only "The approval the coordinator carries..."; both keep steps (1) to (6).
- test_confirmation_channels.py:131-137, test_worker_contract.py:4422-4423 and :4654-4664 pass on a union resolution; no existing test fails on a correct resolution; the only shape constraints are INV-003 and INV-010.
- The executor runs no git command that clears MERGE_HEAD; no merge-in-progress guard exists in sc-implement-protocol (Grep for MERGE_HEAD, "unmerged", "merge in progress" found none), so /sc:implement neither refuses nor protects a run in a mid-merge checkout.
- Production's claim "approval_record accepts only the label, comment and reply channels today" is still true: approval_record.py:43 CHANNELS = ("label","comment","reply"); integration's PUBLISH_CHANNELS=("chat",) at :398 belongs to the separate publish-ok record.

Not verified by the fault-finder (read-only, no git): the full list of files both sides changed (relied on artifacts/codegraph-grounding.md:19); whether `git add .dev/tasks` would also stage unrelated locally modified files under .dev/tasks.

## Category 6 (sufficiency challenge), as returned

Fixing B1 and B2 alone does NOT make the plan safe to execute. (1) Task 1 resolves and stages (PLAN:31). (2) The A1 review, the Q5 fix pass or a ladder revert edits only the worktree (retry.md:224 "never the index"). (3) B2's marker check passes because the worktree is clean; T1.AC3 passes because nothing is unmerged; B1's clause assertions pass because tests read the worktree. (4) Task 2 stages only .dev/tasks (PLAN:51). (5) The top-level commit (PLAN:23) records the stale first-attempt blobs. INV-002 is a second, narrower falsifier: a duplicated WC-17 line passes every existing assertion and any `next()`-based Task 2 assertion whose first line is the combined one.

## Orchestrator adjudication note (NOT part of the fault-finder's output)

Gate per the protocol: one HIGH UNADDRESSED item (INV-001) blocks convergence. The advocates never saw INV-001. Standard depth has no Round 3. The orchestrator-judge therefore AMENDS the consensus, with the reason recorded here, and does not claim advocate agreement on it:

- INV-001 is added to the scope of B2 (completion check): before Task 1 or the whole run is declared complete, `git diff --quiet -- <the three resolved files>` must exit 0 (index equals worktree) and no conflict-marker lines may remain in the three files (marker grep). Re-staging as the last step of Task 2 is an acceptable alternative the repair may choose.
- INV-002 and INV-003 are added to B1's repair scope as non-new-blocker detail: Task 2 adds one uniqueness assertion for the WC-17 bullet, and B1 names the position of the :481 parenthetical (inside integration's Never bullet at :476 after "post an issue write without that issue's grant row", before "; start closeout or cleanup").
- INV-007 is recorded as a MEDIUM consumer-unknown follow-up candidate and an owner question (merged contract: production's WC-3 current-conversation rule versus integration's standing orders O3, O5, O9, ":332 No order changes WC-3" and the :464 hand-back ruling). It is not a plan repair; merge-decisions.md should record how the two read together or the owner decides. It is NOT resolved by this review.
- INV-008 and INV-009 are Notes for merge-decisions.md; the plan already forbids speculative cleanup (PLAN:20), so they are recorded and left unfixed.
- After the amendment: `unaddressed_invariants` for the repair brief = [] for HIGH items; the status of the original table rows is unchanged above.
