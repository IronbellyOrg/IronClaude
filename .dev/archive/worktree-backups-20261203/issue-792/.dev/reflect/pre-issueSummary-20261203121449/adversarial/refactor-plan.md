# Refactoring Plan

## Overview
- Base: variant 2 (reviewer 2 card, qa). Incorporated: variant 1 findings F1 and F2. Changes planned: 3. Risk: Low (additive findings; one soften).
- Review status: auto-approved (non-interactive).

## Planned Changes
### Change #1: add variant 1 F1 as a Blocking (Decision) finding
- Source: variant 1, F1. Target: new finding F4 in the merged card (after the base F1).
- Integration: append. Claim kept: the plan's Task 2 accepts every `succeeded` contract with Orca `failed`, but WC-5 (src/superclaude/core/WORKER-CONTRACT.md:62) allows it only when an authorized commit failed or was refused. Add the debate result: the signal exists (`OrcaObservation.body_text`, models.py:151; first line read at classify.py:298-301), so Task 2 should accept the pair only when the body's first line starts `worker_status: succeeded; commit not made`, and treat missing `body_text` as "outcome evidence unavailable" (no flag). Rationale: debate points C-001 and A-001, both advocates agree. Risk: Low.
### Change #2: add variant 1 F2 as a Medium finding
- Source: variant 1, F2. Target: new finding F5. Integration: append. Claim: Task 2's acceptance bullet says `contract_problems` returns `()` for `keys_present=None`, but its text skips only the missing-key check; correct the bullet to "an otherwise valid contract". Grade lowered from Blocking to Medium (both advocates: wording defect; the debate scored C-002 as real but minor). Risk: Low.
### Change #3: soften base F1 wording
- Source: advocate 2 critique. Target: base F1 claim. Replace "the two obvious choices each break one of its acceptance checks" implication of impossibility with: a subsection placed before the early return in `_could_not_determine`, or in `_retained_problems`, keeps 13 section functions and prints every class; the plan must name that host. Risk: Low.

## Changes NOT Being Made
- Variant 1 N1 and N2 are not carried over (N1 duplicates base F2; N2 cites `artifacts/coverage-matrix.md` at a path that does not exist from the plan folder).
- Variant 1's HIGH label on F1 is not kept: both advocates found the plan already carries the exception, so the defect is that it is unconditional (Medium with a Decision effect).

## Review Status
Auto-approved.
