# Invariant Probe Results

## Round 2.5: Fault-Finder Analysis

Fault-finder: independent `general-purpose` agent, class opus, read-only. Probed the emerging consensus (repairs for C-001, C-004, C-003; Medium items left unrepaired). Condensed by the orchestrator; nothing added.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | The three repairs alone make Task 8 correct. They do not: the plan-stage launch has `--submit`, so a pull request from this branch already exists (carrying only the plan) when Task 8 runs `gh pr list --head <branch> --state all`; plan:120 accepts any number found for the branch, so the record can permanently name a pull request that never changed the runbook, which breaks the goal at plan:15. | UNADDRESSED | HIGH | .dev/issues/823/launch-prompt.md:13-20; plan:117; plan:120; plan:15 |
| INV-002 | interaction_effects | Narrowing Task 2's check to sections 0 and 17 leaves another check that catches every manual-gate sentence. Runbook line 797 ("`enabled` changes to `true` only in section 8.6") and line 825 are not in Task 5's edit list (lines 760, 838, 384, 390); plan:83 lists 14.1 but not 14.1.1; the pin test does not test them. | UNADDRESSED | HIGH | docs/designs/issue-watcher-setup.md:797, :825; plan:79; plan:83; plan:130 |
| INV-003 | guard_conditions | Task 2 can check its text against shipped code. Under option (b) Task 2 runs before Task 4 (which depends only on Task 1) and must write the option (b) rule while checking against the current `first_run.py`. | UNADDRESSED | MEDIUM | plan:41, :43, :47, :66 |
| INV-004 | state_variables | After the live test each of U5, U9, U11 has one result line to copy. The NOT RUN lines at live-test.md:112-114 are likely to stay (Task 7 forbids touching U-step lines) and a new result is added; Task 6's check (plan:95) has no rule for which of two lines wins. | UNADDRESSED | MEDIUM | live-test.md:105, :112-114, :132, :134; plan:95; plan:110 |
| INV-005 | guard_conditions | The executor can see the owner's chat go that opens the reworded live-test gate. Task 1 records decisions 1 to 3 and issue 774 in `decisions.md` but not this go; a later implement session cannot read another session's chat. | UNADDRESSED | MEDIUM | plan:20, :30, :92 |
| INV-006 | sufficiency_challenge | Naming lines 1077, 1743, 1991 in Task 7 keeps those citations correct. They cite runbook line numbers (`:5`, `:202`, `:282`, `:384`); plan:109 checks only section numbers and anchors; moving section 17 shifts every line; `:202` and `:282` already point at the wrong place. | UNADDRESSED | MEDIUM | SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1077; plan:109 |
| INV-007 | interaction_effects | Letting Tasks 2 to 5 run early is safe because a blocked run does not commit. The launch prompt says "After the last step" without saying whether a run that ends blocked at Task 6 counts as reaching it; a half rewrite could be pushed. | UNADDRESSED | MEDIUM | launch-prompt.md:13, :22; round-2-v3.md:5 |
| INV-008 | count_divergence | The record uses PASS, FAIL, NOT OBSERVED, NOT RUN and also ADMITTED-AS-NEW (U4); a gate listing only three words would stay shut on others (safe direction). Task 7's title says "five documents" but its check says "seven files", and after C-003 six files need an update. | UNADDRESSED | LOW | live-test.md:107; plan:92, :102, :109 |

## Checked and fine
- Task 9's pin-test headings exist exactly as written (runbook lines 382, 758, 829).
- "W15" appears only at runbook line 760; Task 8's added line does not start with a U-step id, so it does not trip the retry-gate test; an unanswered decision 3 is covered by plan:19.

## Summary
- Total findings: 8
- ADDRESSED: 0
- UNADDRESSED: 8
  - HIGH: 2 (INV-001, INV-002)
  - MEDIUM: 5 (INV-003 to INV-007)
  - LOW: 1 (INV-008)
- Not checked by the fault-finder: runbook lines 100-337 for other manual-gate sentences; the implement-stage launch prompt does not exist yet, so INV-001's commit stop and INV-007 assume it reuses the current `--submit` block.
- Gate result: CONVERGENCE BLOCKED_BY_INVARIANTS: 2 HIGH-severity UNADDRESSED invariants (INV-001, INV-002). Depth standard has no Round 3, so they are carried as `unaddressed_invariants` and the status is partial.
