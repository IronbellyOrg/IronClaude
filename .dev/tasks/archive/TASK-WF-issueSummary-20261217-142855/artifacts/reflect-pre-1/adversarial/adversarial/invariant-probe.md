# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Fault-finder: one independent sonnet agent, not an advocate. Raw output kept verbatim in `invariant-probe-raw.md` (same folder). All 13 entries carry the six required fields; IDs are sequential INV-001 to INV-013; every Status is ADDRESSED or UNADDRESSED and every Severity is HIGH, MEDIUM or LOW. No branch-trace.md exists, so category 6 uses inline plan/source enumeration (INV-001, INV-006, INV-009).

Orchestrator check of the deciding plan facts: plan line 67 reads "Covers: REQ-1252004, REQ-1252005"; plan line 75 allows "`not checked` with the reason (for example the source was unreachable) when it could not read that file"; plan lines 73-77 hold no stop clause and no per-requirement evidence label. Confirmed against the plan text.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | Clause (iii) of the agreed blocking rule ("... with no one-clause fix inside the plan") can fail for some finding; in fact it makes any finding with a stated fix non-blocking by construction, and it was applied to the plan with the fix already added | UNADDRESSED | HIGH | round2-variant-2 Answer 1 and line 76; round2-variant-1 lines 13, 59; plan 67, 74-77 hold no fix; counter-example: deleting Task 3 would still PASS under the rule |
| INV-002 | interaction_effects | A defect both advocates call "required before execution" can carry blocking=false; in a pre-execution review that is what blocking means, and a PASS gives the required edits no path to be applied | UNADDRESSED | HIGH | round2-variant-1 "Updated recommended verdict" ("Required edits before execution"); round2-variant-2 lines 152-157 next to its all-false table (lines 89-98); edit 5 targets the reviewer brief, not the plan |
| INV-003 | collection_boundaries | The proposed stop clause ("all three sections `not checked`") closes the zero-evidence path; it is task-wide while the gap is per requirement, so REQ-1252005 alone (the `/ponytail lite` section) can end with zero evidence and still be listed under Covers | UNADDRESSED | HIGH | plan 67, 74, 75; source 60-61; both rebuttals word the clause as "all three sections" |
| INV-004 | count_divergence | The consensus edit list is one list; Variant 1 lists four edits, Variant 2 six, and the manifest-listing clause (Variant 2 edit 2) is the only one aimed at the stated residue; section and finding counts change after the edits | UNADDRESSED | MEDIUM | round2-variant-1 line 108; round2-variant-2 lines 83, 152-158; plan 74, 89-94, 101 |
| INV-005 | guard_conditions | The `not checked` guard ("could not read that file") is a real gate; it is an unchecked self-report and names three files while the deciding logic also lives in config and runtime files | UNADDRESSED | MEDIUM | plan 71, 75; cached ponytail-config.js 85-88, 103-104; ponytail-runtime.js 75-81 |
| INV-006 | sufficiency_challenge | The all-`not checked` path is rare; evidence shows it is reachable (one session's launch guard refused a GitHub API call from Bash) with rate unknown | UNADDRESSED | MEDIUM | round2-variant-1 line 64 (plain GET returned 200); round2-variant-2 line 121 (API call refused, WebFetch used) |
| INV-007 | guard_conditions | "Nothing false ships" because docs are bound to the Task 4 artifact; that binds docs to the artifact, not to its truth, and a summarizer-level read can yield reconstructed quotes | UNADDRESSED | MEDIUM | plan 75, 87, 100, 117; round2-variant-2 lines 20, 55, 121 ("a WebFetch summary, not a verbatim read") |
| INV-008 | interaction_effects | Adding the stop clause is free; it conflicts with the plan's designed hedge path (plan 87, 100, 117) and would halt Tasks 5-6 on an unreadable pin | UNADDRESSED | MEDIUM | plan 87, 100, 117; sc-implement-protocol SKILL.md Q8 ("Else STOP") |
| INV-009 | sufficiency_challenge | V1.F1 is non-blocking because plan line 100 is a backstop; both advocates call that backstop incidental, and an unedited paragraph is not in the reviewed diff | ADDRESSED | MEDIUM | guide 517-524; activate 33-36 before the statusline step; plan 89-94, 100, 101; both rebuttals rate it non-blocking with a required fix |
| INV-010 | state_variables | Source reading proves REQ-1252004's subagent half; the subagent hook reads a per-project flag shared by every session in that directory | UNADDRESSED | LOW | cached ponytail-subagent.js 17-22; ponytail-runtime.js 46-50, 60-72; plan 74, 90 |
| INV-011 | state_variables | Which hooks Claude Code loads at the pin is known; neither advocate read the pinned manifest verbatim, and Task 4 acceptance does not require the artifact to list it | UNADDRESSED | MEDIUM | round2-variant-2 line 55; cached `.claude-plugin/plugin.json` hooks list; plan 71 versus 73-77 |
| INV-012 | count_divergence | Pinned-file line numbers quoted by the advocates can be reused as citations; the two reads disagree (activate 33-35 versus 33-36) and one is non-verbatim | UNADDRESSED | LOW | round2-variant-1 lines 20, 49, 76; round2-variant-2 line 20 |
| INV-013 | interaction_effects | The agreed blocking rule fits a pre-execution coverage review; clauses (i) and (ii) judge a delivered state the reviewer cannot see and (iii) cannot fail, so MAJOR no longer implies any consequence | UNADDRESSED | MEDIUM | diff-analysis A-003; round1-variant-1 line 46; round1-variant-2 line 45; brief rule "a MINOR finding is never blocking" |

## Summary

- **Total findings**: 13
- **ADDRESSED**: 1
- **UNADDRESSED**: 12
  - HIGH: 3 (INV-001, INV-002, INV-003)
  - MEDIUM: 7 (INV-004, INV-005, INV-006, INV-007, INV-008, INV-011, INV-013)
  - LOW: 2 (INV-010, INV-012)

## Invariant probe gate

CONVERGENCE BLOCKED: 3 HIGH-severity UNADDRESSED invariant(s) detected
Blocking items: INV-001, INV-002, INV-003
These invariant violations must be resolved before convergence can be declared.
Action: depth is standard, so no Round 3 runs. The judge resolves the affected points (X-001, X-003) on the evidence in the scoring matrix and records the three items as unaddressed invariants in the return contract.

WARNING: 7 MEDIUM-severity UNADDRESSED invariant(s) detected
Items: INV-004, INV-005, INV-006, INV-007, INV-008, INV-011, INV-013
These items do not block convergence but should be reviewed. They are carried into refactor-plan.md as notes for whoever revises the plan.

Fault-finder conclusion (quoted from the raw file): "V1.F2 merged with V2.F2 ... blocking=true"; "V1.F1 ... keep false, with a condition"; "V1.F3, V1.F4 (and V2.F1 merged into it) and V2.F3: false."
