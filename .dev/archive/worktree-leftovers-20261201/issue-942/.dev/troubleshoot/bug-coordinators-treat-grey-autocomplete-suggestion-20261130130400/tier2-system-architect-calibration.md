# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/tier2-system-architect-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-11-30T13:13:52Z
(Persisted by the parent on receipt from the confidence-calibrator agent; justification wording condensed, all numbers and the structural table as returned.)

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 0.5 | WORKER-CONTRACT.md citations match (:124, :132, :139, :141, :173-177, :321, :323, :324); test_worker_contract.py:4007 matches; SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:842 matches. Three cites unverifiable by the calibrator because the card gave bare filenames: orca_worktree.py:1611-1620, orca_worktree.py:14, launch-level-guard.sh:500 (parent-verified full paths: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py and src/superclaude/hooks/scripts/launch-level-guard.sh). "No repo code classifies a prompt" rests on Grep absence results the calibrator could not reproduce. Link to the incident is inferred (screen text never captured). |
| Runtime check | 0.0 | `mixed` with source_static + doc_static: min(doc_contract x source_static 0.5, environment_dependent x source_static 0.0) = 0.0; no executed reproducer; D1-D6 pending. |
| Symptom coverage | 0.5 | Explains why the coordinator holds back; cannot show the reporter's session read the suggestion as a draft. |
| Reproducibility fit | 0.0 | No reproducer; `runs-in=unknown`; D1-D6 pending. |
| Fix directness | 0.5 | One definition sentence plus test pins in the right area; wording depends on unobserved D5. |
| Domain coherence | 0.5 | Contract prose and tests plus terminal-read / Claude Code UI behaviour (environment_dependent). |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|---|---|---|
| arithmetic_mean(all_six) | 0.33 | (0.5+0.0+0.5+0.0+0.5+0.5)/6 = 0.333 |
| gate_M1: evidence_grounding + 0.30 | 0.80 | |
| gate_M2: runtime_check + 0.30 | 0.30 | binding |
| gated_min | 0.30 | min(0.33, 0.80, 0.30) |
| verdict_cap | none (0.84 would apply, not binding) | card declares `mixed` |
| **calibrated** | 0.30 | C3b (Runtime <= 0.5, already 0.0) unchanged |
| spot_check_unverifiable | none (no remote URLs); local cites listed above | |
| structural_flags | locus_unknown (C3b); C7 skipped | |

## Confidence

- **Self-reported (in card)**: 0.55 (not used)
- **Calibrated (this report)**: 0.30
- **Formula applied**: min(0.33, 0.80, 0.30) = 0.30; no verdict cap; no structural cap lowers it
- **Delta**: -0.25 (the card applied a flat 0.65 cap and reported 0.55; the gated minimum is 0.30)

## Escalation recommendation

- **Verdict**: ESCALATE
- **Reason**: `low_confidence`
- **Rubric rule fired**: Rule 3 (confidence < 0.85). Also matching: not_reproducible (Reproducibility 0.0), multi_domain (Domain coherence <= 0.5), source_only_dynamic_claim. low_confidence listed first. C1 did not fire.
- **Execution restriction**: none (no_escalate false, depth standard)
- Meaning for a Tier 2 card: an executed observation (D1-D6) is needed before a fix is recommended with confidence; it does not say the card is wrong.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | headline is a prose claim, no enum token |
| C2 | no | none | none | no enum excluded |
| C3 | no | none | none | no control arm cited |
| C3b | yes | locus_unknown | Runtime check <= 0.5 (already 0.0, no change) | card `runs-in=unknown`; execution-locus.md:5 |
| C4 | no | none | none | measurement rows carry predictions and mappings; D1 and D5 unknowns justified; Task 1 links D1-D6 |
| C5 | no | none | none | card Timestamp 13:13:08Z not later than card_mtime 13:13:26Z + 5 min, not T00:00:00Z |
| C6 | no | none | none | no numeric threshold; Bracket "Not triggered" (bracket.md not read) |
| C7 | skipped | none | none | no 2x2 table supplied; a cap of 0.5 would not lower 0.30 |
| C8 | no | none | none | rows 1 and 2 exist with non-empty Status |

## Notes

- Frontmatter absent; claim_class, evidence_class and verdict_direction read from the card's header lines. input_absent: YAML frontmatter.
- assertion_skipped: C7 (2x2 table not supplied); bracket.md not read, C6 judged from the headline plus the tasklist statement.
- The card should give full paths for orca_worktree.py and launch-level-guard.sh (the parent's final report does).
- Absence claims ("Grep found no match") were not verifiable by the calibrator (no Grep or Bash).
