# Base Selection Report

## Metadata
- Written: 2026-12-03T15:17:32Z
- Orchestrator: debate-orchestrator, inline (no agent spawned)
- Variants: V1 = variant-1-original.md (fix-1, "FAIL means stop", a stated rule, no new script); V2 = variant-2-original.md (fix-2, shared read-only publish gate)
- Debate input: debate-transcript.md (depth quick, 1 round, 11 of 21 points agreed = 52%, NOT_CONVERGED; force-select by score per the no_convergence rule; 10 points unresolved and flagged below)
- Source requirements used for RC (issue 1147, as stated in tier1-observation.md and the issue text):
  - R1: any open blocker (FAIL verdict or non-empty `open_blockers`) stops a push
  - R2: more than six blockers always force a full regenerate (even forced, even already regenerated)
  - R3: the owner's explicit exception (chat)
  - R4: preserve the `/sc:implement` refusal (`managed-workspace.md:10`)
  - R5: a test that passing replacements proceed with archived failed predecessors
- Counting method: RC is grep/keyword matched against each variant file. IC, SR and DC are counts I made by reading each variant once; they are approximations of the skill's "deterministic" metrics because the variants are 39 and 41 lines of prose with no formal claim ids. The counts are listed so they can be redone.

## Quantitative Scoring (50% weight)

| Metric | Weight | V1 (fix-1) | V2 (fix-2) |
|--------|--------|-----------|-----------|
| requirement_coverage | 0.30 | 0.80 (4/5: R1 rule para; R2 "more than six blockers always regenerate"; R3 "an order that says in its own words"; R4 `managed-workspace.md:10` keep; R5 absent, no test names a passing replacement with archived FAIL predecessors) | 1.00 (5/5: R1 gate refusals; R2 clamp "ahead of a forced route and ahead of already regenerated"; R3 "Owner exception"; R4 `managed-workspace.md:10` keep; R5 test plan "passing replacement with archived FAIL predecessors") |
| internal_consistency | 0.25 | 0.85 (3 contradictions / 20 scorable claims: X-001 "no new script" vs "a new rule plus a gate"; X-002 keeps `remediation.md:84` and `:31` while the clamp breaks them; X-003 free-text exception vs `WORKER-CONTRACT.md:301`) | 0.92 (2 / 24: X-002 same clamp vs `:84`/`:31`; X-003 exception path vs a gate that refuses unconditionally) |
| specificity_ratio | 0.15 | 0.86 (24 concrete / 4 vague: vague = "the matching line", "a small change", "an order that says in its own words", "a text rule can be skipped") | 0.93 (38 / 3: vague = "if `fsm.py` is only described in prose", "an odd contract shape", "the cap value is an owner decision" counted as vague-by-design) |
| dependency_completeness | 0.15 | 0.90 (9/10; unresolved: "the matching line to the coordinator's order wording" names no file or wording) | 0.88 (14/16; unresolved: "carried forward by `mark` and `place`" is not defined in the variant; "re-claim cost" is explained only in the architect card) |
| section_coverage | 0.15 | 1.00 (6 H2 sections / max 6) | 1.00 (6 / 6) |
| **quant_score** | | **0.866** (0.240+0.2125+0.129+0.135+0.150) | **0.950** (0.300+0.230+0.139+0.131+0.150) |

## Qualitative Scoring (50% weight): Additive Binary Rubric (30 criteria)

Verdicts below are the FINAL verdicts after the position-bias re-evaluation. The seven criteria where the two passes disagreed are marked (D1 to D7) and listed in the Position-Bias section.

### Completeness (5)

| Criterion | V1 | V1 Evidence | V2 | V2 Evidence |
|---|---|---|---|---|
| Covers all explicit requirements | NOT MET | CLAIM: R5 not covered. EVIDENCE: Test plan names only launch-prompt tests and route cases (7,0,0), (10,0,0); no passing-replacement case. | MET | EVIDENCE: Test plan lists "passing replacement with archived FAIL predecessors"; all of R1 to R5 appear. |
| Addresses edge cases/failures | NOT MET | EVIDENCE: "carries `review_verdict: FAIL` or a non-empty `open_blockers`" with no parser rule; no shape handling. | MET | EVIDENCE: gate rules 1 to 3 (top level only, never `artifacts/`, duplicate key, scalar blockers, symlink, deleted path). |
| Includes dependencies/prerequisites | MET | EVIDENCE: names the three text files, "Run `make sync-dev` and `make verify-sync`". | MET (D1) | EVIDENCE: names `remediate.py gate`, `fsm.py` `plan_gate_ok`, the call sites (a) to (d); no sync step (not a dependency of the design). |
| Defines success/completion criteria | NOT MET | EVIDENCE: none; "A behaviour test ... needs a live run" is a limitation, not a criterion. | MET | EVIDENCE: exit 1 with `E-PLAN-REVIEW-FAIL` or `E-PLAN-CONTRACT`; the 22-case matrix with named expectations. |
| Specifies out-of-scope items | NOT MET | EVIDENCE: none searched (Problem, Proposed change, Evidence, Risks, Test plan, Constraints). | MET | EVIDENCE: "The pre-push hook stays out of the first release". |
| **Subtotal** | **1/5** | | **5/5** | |

### Correctness (5)

| Criterion | V1 | V1 Evidence | V2 | V2 Evidence |
|---|---|---|---|---|
| No factual errors/hallucinations | MET | EVIDENCE: transcript lines (881 L1454, L1824; 706 L5316, L5444, L6695, L7116) match tier1-observation.md. | MET | EVIDENCE: "Both workers ran `git push` before `/sc:pr-submit`" matches 881 L1543 vs L1570 and 706 L5361 vs L5444; "two of three pushes driven by relayed orders" matches. |
| Approaches feasible with stated constraints | NOT MET | EVIDENCE: lists `remediation.md:84` and `:31` as constraints to honor, then makes more than six blockers regenerate "even when forced or already regenerated"; both lines say otherwise (verified this turn: `:84` "a second `regenerate` result is `escalate`"; `:31` forced regenerate with `--regenerated-already` "still gives `escalate`"). | NOT MET (D7) | EVIDENCE: same clamp-vs-`:84`/`:31` conflict (constraint list keeps them); also Wave 0 runs after an earlier push and its call is prose-executed (`sc-pr-submit-protocol/SKILL.md:298`, shell prose; `fsm.py` holds helpers such as `pr_head_ok` at line 620). |
| Terminology consistent | MET | EVIDENCE: `partial`, `escalate`, `regenerate` used consistently. | MET | EVIDENCE: `E-PLAN-*` codes, "blocked" used consistently; note `blocked` vs V1's `partial` is a cross-variant difference (C-006), not an internal one. |
| No internal contradictions (IC cross-check) | NOT MET | EVIDENCE: X-001, X-002, X-003 (IC 0.85). | NOT MET | EVIDENCE: X-002, X-003 (IC 0.92). |
| Claims supported by evidence/rationale | MET | EVIDENCE: Evidence section cites transcript lines and file lines. | MET | EVIDENCE: Evidence section cites cards, `launch-level-pre-push.sh:17, 188-199`, `remediate.py:62-83, 557-607, 683`. |
| **Subtotal** | **3/5** | | **3/5** | |

### Structure (5)

| Criterion | V1 | V1 Evidence | V2 | V2 Evidence |
|---|---|---|---|---|
| Logical ordering (prerequisites first) | NOT MET | EVIDENCE: "Documented constraints to honor" is the last section, after the change that must honor them. | NOT MET | EVIDENCE: same order. |
| Consistent hierarchy depth | MET | EVIDENCE: six flat H2 sections, bullets below. | MET | EVIDENCE: same. |
| Separation of concerns | NOT MET | EVIDENCE: the route rule is one sentence appended to the stop-rule paragraph. | MET | EVIDENCE: gate spec (1 to 4), call sites (a) to (d), route rule and owner exception are separate paragraphs. |
| Navigation aids | MET (D6) | EVIDENCE: file:line pointers in Proposed change repeated in Evidence and Constraints. | MET | EVIDENCE: lettered call sites (a) to (d) are referenced by the Test plan ("gate step before `git commit`"). |
| Follows artifact-type conventions | MET | EVIDENCE: Problem / Change / Evidence / Risks / Test plan / Constraints, as the Wave 3 fix files require. | MET | EVIDENCE: same. |
| **Subtotal** | **3/5** | | **4/5** | |

### Clarity (5)

| Criterion | V1 | V1 Evidence | V2 | V2 Evidence |
|---|---|---|---|---|
| Unambiguous language | NOT MET (D2) | EVIDENCE: "The exception is an order that says in its own words to publish a failed plan"; X-003 shows an order saying "open a PR" can be read as opt-in. | MET | EVIDENCE: "no flag an agent can type"; "the cap value is an owner decision". |
| Concrete, not abstract | MET | EVIDENCE: names three files, line ranges, `result.md` outcome `partial`, `DECISION NEEDED:`. | MET | EVIDENCE: exit codes, subcommand and flags, test file names. |
| Each section has a clear purpose | MET | EVIDENCE: headings state the purpose. | MET | EVIDENCE: same. |
| Terms defined on first use | MET | EVIDENCE: few internal terms; `mark` and `route()` appear with their file. | NOT MET (D5) | EVIDENCE: "a regeneration counter that `mark` and `place` carry forward" does not say what `place` writes (`remediate.py:683` only in the card). |
| Actionable next steps/decision points | MET | EVIDENCE: ordered edits plus `make sync-dev`, `make verify-sync`. | MET | EVIDENCE: call sites, and "the cap value is an owner decision". |
| **Subtotal** | **4/5** | | **4/5** | |

### Risk Coverage (5)

| Criterion | V1 | V1 Evidence | V2 | V2 Evidence |
|---|---|---|---|---|
| At least 3 risks with probability and impact | NOT MET | EVIDENCE: Risks names two (text skipped; relayed order unprotected), no probability. | NOT MET (D4) | EVIDENCE: four risks, impact stated, no probability anywhere. |
| Mitigation for each risk | NOT MET | EVIDENCE: "nothing mechanical catches it", no mitigation given. | NOT MET | EVIDENCE: mitigations for two of four ("the refusal names the package and key"; "the submit-block step and the grant text cover the bare push"); none for "trusts a contract the worker writes" or the prose-only Wave 0. |
| Failure modes and recovery | MET | EVIDENCE: stop procedure (`result.md` outcome `partial`, blocker ids, `DECISION NEEDED:`). | MET | EVIDENCE: exit 1 with codes; at the cap "the run ends `blocked` and nothing is published". |
| External dependencies and their failure | NOT MET | EVIDENCE: nothing on the coordinator's order template or on worker obedience beyond the risk line. | MET | EVIDENCE: pre-push hook deferral reason (cannot read plan files under its own rules; template change forces a re-claim); `fsm.py` prose risk. |
| Monitoring/validation mechanism | NOT MET | EVIDENCE: "needs a live run", no mechanism. | MET | EVIDENCE: the gate itself, the 22-case matrix, `plan_gate_ok` fail-closed test. |
| **Subtotal** | **1/5** | | **3/5** | |

### Invariant & Edge Case Coverage (5)

| Criterion | V1 | V1 Evidence | V2 | V2 Evidence |
|---|---|---|---|---|
| Boundary conditions for collections | NOT MET | EVIDENCE: only "non-empty `open_blockers`"; no empty, single or inline/block distinction. | MET | EVIDENCE: "FAIL with an empty list and blockers without FAIL are both refused"; `[]`, `null`, `~`; inline and block lists. |
| State variable interactions across boundaries | NOT MET (D3) | EVIDENCE: clamp "even when ... already regenerated" with no bound; the once-per-run flag resets across runs (881 L2707, L3138); V1 conceded it (debate). | MET | EVIDENCE: "regeneration counter that `mark` and `place` carry forward in the contract" (place writes a fresh contract, `remediate.py:683`). |
| Guard condition gaps | NOT MET | EVIDENCE: no duplicate-key, symlink, missing-contract or unknown-value rule. | MET | EVIDENCE: "Refuse on a duplicated key, a missing contract on a touched live package, a scalar `open_blockers` ... or a symlinked contract." |
| Count divergence / off-by-one | NOT MET | EVIDENCE: route cases (7,0,0), (10,0,0); no (6,0,0) boundary; stale `finding_counts` not addressed. | MET | EVIDENCE: "Never read `finding_counts`" (121217 stores blocking 4 beside six open ids); route cases "above six". |
| Interaction effects when features combine | MET | EVIDENCE: "route cases ... with forced and prior-regeneration flags". | MET | EVIDENCE: clamp x forced x already-regenerated x counter x `place`; passing replacement with archived predecessors. |
| **Subtotal** | **1/5** | | **5/5** | |

### Qualitative Summary

| Dimension | V1 | V2 |
|---|---|---|
| Completeness | 1/5 | 5/5 |
| Correctness | 3/5 | 3/5 |
| Structure | 3/5 | 4/5 |
| Clarity | 4/5 | 4/5 |
| Risk Coverage | 1/5 | 3/5 |
| Invariant & Edge Case | 1/5 | 5/5 |
| **qual_score** | **13/30 = 0.433** | **24/30 = 0.800** |

## Position-Bias Mitigation

Pass 1 evaluated V1 then V2; pass 2 evaluated V2 then V1. Limitation: both passes were run by this one orchestrator in one run, not by independent evaluators, so the check reduces order effects but is weaker than two separate judges.

| # | Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final (re-eval) |
|---|---|---|---|---|---|---|
| D1 | Completeness: dependencies/prerequisites | V2 | MET | NOT MET (no `make sync-dev` step named) | DISAGREE | MET (the variant's dependency order is stated: one parser for every caller, call sites listed; the sync step is procedure, not a design dependency) |
| D2 | Clarity: unambiguous language | V1 | MET | NOT MET | DISAGREE | NOT MET (X-003: the free-text exception is ambiguous) |
| D3 | Invariant: state variable interactions | V1 | MET | NOT MET | DISAGREE | NOT MET (no bound, flag resets across runs) |
| D4 | Risk: 3 risks with probability and impact | V2 | MET | NOT MET | DISAGREE | NOT MET (no probability stated) |
| D5 | Clarity: terms defined on first use | V2 | MET | NOT MET | DISAGREE | NOT MET (`place` and `mark` counter semantics undefined in the variant) |
| D6 | Structure: navigation aids | V1 | NOT MET | MET | DISAGREE | MET (file:line cross references repeated across sections) |
| D7 | Correctness: feasible with stated constraints | V2 | MET | NOT MET | DISAGREE | NOT MET (clamp contradicts the listed `:84`/`:31`) |

Disagreements re-evaluated: 7 of 60 verdicts (11.7%).
Final verdicts that differ from pass 1: 6 (D2, D3, D4, D5, D6, D7). Final verdicts that differ from pass 2: 1 (D1). Direction: the reverse-order pass was the stricter one in 6 of 7 cases (D6 is the exception). Against pass 1, the final totals moved V1 from 14 to 13 (D2 and D3 down, D6 up) and V2 from 27 to 24 (D4, D5, D7 down), so pass 1 was lenient to both, more so to V2 (3 points vs 1). Using pass-1 totals the combined scores would be V1 0.667 and V2 0.925; the margin is 25.8 points either way, far above the 5% threshold, so no position effect changes the selection.

## Edge-Case Floor Check

| Variant | Invariant & Edge Case | Floor (>= 1/5) | Eligible as base |
|---|---|---|---|
| V1 | 1/5 | met (at the floor) | yes |
| V2 | 5/5 | met | yes |

Sensitivity: V1 sits exactly on the floor. Had the one MET criterion (interaction effects, "forced and prior-regeneration flags") gone the other way, V1 would be ineligible. The selection does not depend on it, since V2 leads on every other measure.

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate points won (tiebreaker data) |
|---------|---------------|--------------|-----------------|-------------------------------------|
| V1 (fix-1) | 0.433 | 0.217 | **0.650** | 3 (S-001, C-006, X-004) |
| V2 (fix-2) | 0.475 | 0.400 | **0.875** | 4 (C-002, C-003, C-007, X-001) |

**Margin**: 22.5 percentage points (0.875 - 0.650), far above the 5% threshold.
**Tiebreaker applied**: No. (For the record, the debate points were also V2 4 to V1 3, with S-003 a draw, A-001/A-002/A-005 resolved as "qualify", and 10 points unresolved; correctness criteria count was tied 3 to 3, so levels 1 and 2 would not have separated them decisively. Level 3, input order, would have picked V1. None of these is used.)

## Selected Base: Variant 2 (fix-2, shared read-only publish gate)

### Selection Rationale
V2 wins on score (0.875 vs 0.650) on the strength of coverage and edge cases: it is the only variant that covers all five source requirements (R5, the passing-replacement test, is absent from V1), it states the parser rules that the real contract shapes demand (nested `artifacts/` contracts carrying FAIL, stale `finding_counts` beside six open ids in the archived 881 package, a live FAIL package in `to-do/`), and it bounds the more-than-six clamp with a counter that survives `place`, which V1 conceded it lacks (A-005). The debate agreed on 11 of 21 points; the winners among those split V2 four to V1 three, and the V1 wins are the stop channel (C-006, X-004) and scope (S-001), which this selection brings across rather than discards. The 52% convergence means the pick rests on the score, not on a consensus.

The selection is not a win on the contested question. The V1 advocate's point that the gate is agent-run, so a worker that skips V1's text step also skips V2's gate step, was not answered by V2: only the pre-push hook is outside the agent's control, and V2 defers it. The score does not resolve that; it is carried as an open owner decision in the refactor plan.

### Unresolved points flagged for review (10)
S-002, C-001, C-004, C-005, C-008, C-009, X-002, X-003, A-003, A-004. Of these, X-003/C-004 (owner exception path), X-002 (clamp vs `remediation.md:84`/`:31`), C-001/S-002/C-005/A-004 (how much the gate adds over text) and A-003 (coordinator order template location unobserved) change what ships; C-008 and C-009 are presentation and risk-disclosure only.

### Strengths to Preserve from Base (V2)
1. The read-only `remediate.py gate` with one parser for every caller (C-001).
2. Strict parser rules: top level only, `artifacts/` never read, touched ids only, deleted paths skipped, duplicate key, scalar blockers and symlink refused, `finding_counts` never read (C-002, U-002).
3. The bounded more-than-six rule: first in `route()`, counter carried by `mark` and `place`, cap, run ends blocked and nothing is published (C-003, U-004).
4. The 22-case matrix and the four test files (C-007, U-005).
5. `/sc:pr-submit` Wave 0 `plan_gate_ok` and the reasoned deferral of the pre-push hook (U-003).
6. The owner exception expressed without an agent-typable flag (aligned with `WORKER-CONTRACT.md:301`).

### Strengths to Incorporate from Non-Base Variant (V1)
1. V1 stop definition (C-006, X-004, U-001): `result.md` outcome `partial`, the blocker ids, and a `DECISION NEEDED:` line, written into `remediation.md` as the meaning of "stop and report" for a worker with no user. Both advocates agreed to adopt it.
2. V1 pattern fit (S-001, debate point 3): write the submit-block step in the shape of steps 1 and 2 of `launch-prompt.md:46-53` ("stop and report", "do not commit or push").
3. V1 incident-to-layer mapping (V1 advocate sub-question b): 1129 needs the submit-block step plus the stop definition; 1132 and 1137 need the grant condition plus the order wording (706 stopped when the wording was present, L6695, L7116).
4. V1 owner-flow preservation (U-006): the owner's "publish a FAIL plan for review" flow (881 L1828) must keep a working path; this becomes open decision 6b, not an unconditional refusal.
5. V1 independence of the route clamp (V1 advocate): land it as its own commit and test group inside the same change so it can be reverted separately.

## Evidence base
variant-1-original.md, variant-2-original.md, diff-analysis.md, debate-transcript.md; tier1-observation.md, tier2-quality-engineer-hypothesis.md, tier2-system-architect-hypothesis.md, candidate-fixes.md, doc-context.md; read this turn in the repo: `remediation.md` lines 31, 84, 91; `SKILL.md` (sc-workflow-protocol) lines 95, 101; `managed-workspace.md:10`; `WORKER-CONTRACT.md` lines 23, 42, 301; `remediate.py:62-83`; `launch-prompt.md:44-54, 80-88`; `sc-pr-submit-protocol/SKILL.md:282-299`; `fsm.py` function names. Not read: the tier2 root-cause-analyst card (its content is carried by V1 and candidate-fixes.md), the raw transcripts, the pre-push hook source (cited through the architect card).
