# Refactoring Plan

## Overview
- Base variant: V3 (haiku:backend, `variant-3-haiku-backend.md`), selected by combined score 0.983 and the tiebreak (`base-selection.md`)
- Incorporated variants: V1 (opus:architect), V2 (opus:analyzer)
- Planned changes: 14; changes not made: 8
- Overall risk: Medium (the design changes how issue summaries are written and how plans cite requirements, but no reflect parser, rubric or contract changes)
- Convergence: 24 of 24 debate points; the invariant probe (`invariant-probe.md`) left 4 HIGH items UNADDRESSED, each resolved by a change below (orchestrator ruling, not re-debated; the fixes are small and sit inside the agreed design)

## What the final document is
A decision specification: which side changes, the design to build now, what waits for issue 923, with the six questions of issue 899 plus the central-system fit answered. The base keeps V3's `REQ-<issue><3 digits>` IDs and its discipline on idempotence and verification; everything else comes from the debate outcome.

## Planned Changes

| # | Title | Source | Target in base | Approach | Rationale (debate evidence) | Risk |
|---|---|---|---|---|---|---|
| 1 | Root-cause section with the counterfactual table | V2 section 2, advocate 2 Round 2 table | New section before the answers | insert | X-001 and C-014: labels alone move neither measured run to Tier 1; the tier stays 2 in every case | Low |
| 2 | Fresh baseline numbers and method | `enrichment/measurements.md` | Evidence section | replace the base's "not reproduced" text | C-014, C-015: 193 distinct pre runs, 157 sparse, 181 Tier 2; recorded rule 4 in 80 of 139 | Low |
| 3 | Replace the whole-body JSON block with a small marker and plain bullets | V1 4.1 and V2 5.1 (marker, `items`, hash) | Section 4 data contract | replace | S-003, C-002: all three advocates rejected whole-body JSON; plain bullets are required by the plan gate (`quality-gates.md:29`) | Medium |
| 4 | Heading and section rules | V1 4.4; probe INV-014, INV-023, INV-024 | Section 4 extraction steps | restructure | Covers bare "Acceptance" and bold lines; a criteria section ends at an out-of-scope, non-goals, follow-up or optional sub-heading and `<details>` blocks are skipped; other sub-headings are skipped (not items); unindented continuation lines join the item | Medium |
| 5 | Neutralise incidental ID tokens inside item text | probe INV-008, INV-009; advocates 1 and 3 | Section 4 extraction steps | insert | Replace the hyphen of any token that matches `ID_REGEX` inside an item's text with U+2011 (non-breaking hyphen, shown the same); the rendered text is hashed; a test proves no incidental token parses | Low |
| 6 | One captured body per run and an expected-hash check at append | V3 4 (re-claim, revision), probe INV-002, INV-003, INV-004 | Re-claim and revision section | replace the revision STOP | C-012: the script fetches the body once, writes `criteria.md` and the block from it, records `body_sha256` in the marker; `append` refuses a `criteria.md` whose hash differs from its own marker; a re-claim replaces the block in place; plans keep their snapshot (`input-parse.md:43`) | Low |
| 7 | Script lives in the issue skill; reflect unchanged | V3 5, advocate 1 and 2 Round 2 | Design section | keep | C-001, C-005, C-007: no parser, rubric, contract or version change; the receipt field and its bump are dropped | Low |
| 8 | Plan-template citation rule and a schema-min grep | V1 4.5; probe INV-031, INV-035 | New design item | insert | A-004: an uncited plan raises density (0.7407 and 0.5918) and gives `coverage_pct` 0.0; the rule lets an ID appear only on a task's `Covers:` line, one full ID per token, no ranges; the gate checks it | Medium |
| 9 | Carry after design for every route `/sc:recommend` can choose | V1 4.5, V2 5.1; probe INV-029, INV-007, INV-030, INV-032 | Design section, carry | restructure | C-008: every `/sc:design` step of the final `next-steps.md` chain gets `--output` and one append step, whichever route was chosen; the append is idempotent (replaces any block); the script path uses the installed copy first, then the project copy | Medium |
| 10 | Bugs | V1 and V2 Q4; V3 advocate Round 2 item 4 | Bug section | keep with a note | C-010: extract `Expected Behavior` into the summary block; simple bugs bypass reflect; carry into `remediation-source.md` (verified source, `remediation-handoff.md:67-101`) becomes a linked follow-up | Medium |
| 11 | Central-system fit | V1 5, V2 6, advocate 1 and 2 | Central fit section | merge | C-013: reflect consumes `--depth` only and keeps its review-risk rubric; the size-like signals, row 4, the watcher `--depth standard` and the plan-depth caveat (issue 915) go to one linked follow-up blocked by 923; no "issue-derived means Tier 1" rule | Low |
| 12 | Tests and evals | V1 7, V2 8, V3 8, probe | Build slicing | merge | C-009, A-004: ID pin, extractor fixtures from real shapes, generated IDs parse with the real regex, uncited and ID-only deceptive plans, no-block invariance, plugin mirror equality | Low |
| 13 | Success measurement | V2 7; probe INV-019 | Measurement section | insert | C-015: keyed by spec hash; the issue-derived key also reads the marker in the spec snapshot, so design-doc sources are counted | Low |
| 14 | Follow-up issues | advocate 2 Round 2 item 8, advocate 3 Round 2 | Follow-ups | insert | One blocked by 923 (tier alignment); one for reflect matcher reproducibility plus unmapped-criterion severity and criterion text in the match record (INV-036, INV-038); one for the bug-plan carry (INV-037) | Low |

## Changes NOT Being Made

| Diff point | Non-base approach | Why the base or the merge is better |
|---|---|---|
| C-003 | V1 and V2 `AC-<k>` IDs with a new reader | `ID_REGEX` does not parse them (run by the orchestrator); `REQ-` IDs need no parser change |
| C-004 | V1 Pass 1b and fuzzy spec-side deduplication | Redefines "parsed" and can delete genuine rows |
| C-005 | V1 two fields, V2 four fields, V3 receipt, bump to 1.10.0 | No consumer reads them; audit-only keys exist in `tier_decision.yaml` if wanted later |
| C-006 | V2 pinned matcher in this change | Shifts every past number (issue 926 density 0.5745 to 0.4681); separate linked issue |
| C-008 | V1 and V3 edits to brainstorm, design, workflow Wave 0 and 2 | No gain once the append is deterministic; Wave 0 and 2 sit in the file issue 898 changes |
| C-011 | V1 free-form quote fallback; V3 quote-only block and "other issue text" | About 6 non-bug issues; Pass 2 already reads the summary |
| C-012 | V3 `E-CRITERIA-REVISION-CHANGED` stop and per-hash artifact folders | `claim.md:43` allows re-claim; plans keep byte-exact snapshots |
| S-003 | V3 whole-body JSON | More Pass 2 rows, more retained issue text |

## Risk Summary
- Citation rule is followed by a model: mitigated by the schema-min grep (change 8) and an eval; an uncited plan fails the gate instead of silently scoring worse.
- `/sc:recommend` rewrites the chain: mitigated by building the append into the final `next-steps.md` after the chain is chosen (change 9).
- Install does not refresh an existing skill without force: the helper is called by installed path with the project copy as fallback and a loud warning when missing; the claim never stops on it.
- An exact ID match proves the ID appears, not that the criterion is delivered: the criteria view stays advisory, reviewers judge the text (follow-up for reflect), and `Covers:` is the only allowed place for an ID.

## Review Status
- Approval: auto-approved (non-interactive, `--unattended`)
- Timestamp: 2026-12-01
