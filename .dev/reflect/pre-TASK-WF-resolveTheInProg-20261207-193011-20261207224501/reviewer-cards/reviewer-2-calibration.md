# Calibration report (sc:reflect rubric, five dimensions) - reviewer-2 card

Persisted by the orchestrator main session from the calibrate-r2 agent's returned text (two messages; the agent wrote no file). Card: reviewer-2-card.md. Calibrator class: sonnet (disjoint from reviewer classes opus and haiku; same class as the orchestrator/executor, so the three-way partition is degraded). Read-only tool: Read only.

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Citation grounding | 0.92 | Every plan, source, contract and test citation checked verifies. Deductions: template-search claim cannot be checked with Read; "four test files and Makefile checks exist" uncited (one test file confirmed); finding 2 misquotes plan:46 |
| Coverage completeness | 0.90 | All 15 inferred rows have a verdict and plan line; INF-004 correctly partial; QA-paragraph resolution and the three-conflict structure not separately audited |
| Deviation-classification clarity | 0.80 | One grade per finding with rationale, no hedging; Blocking (Missing) on finding 1 is strict but defensible |
| Risk surface coverage | 0.75 | Names the main risk (keeping HEAD's second block loses production clauses while paragraph-local checks pass); does not reason about source/plugin parity of QA mirrors or a pre-existing make test failure |
| Recommendation actionability | 0.85 | Finding 1 names a concrete target; finding 2 advisory; finding 3 note-only |

**C = mean(0.92, 0.90, 0.80, 0.75, 0.85) = 0.84.** Self-reported 0.94. Delta -0.10. Below 0.85 (rubric ESCALATE line, borderline by 0.01).

## Evidence that did not verify or could not be verified

1. Finding 2: plan:31 says "the existing task report template" but plan:46 says "the task report template"; wording slip only.
2. Template-filename search claim cannot be checked with Read.
3. "Named Makefile checks and four test files exist" unchecked except tests/skills/test_confirmation_channels.py.
4. Card line numbers refer to the live conflicted file and shift after resolution.
5. ORCHESTRATOR VERIFICATION (Grep of src/superclaude/core/WORKER-CONTRACT.md, this session): the calibrator's note that "production's WC-17 text also contains both strings" asserted by test_confirmation_channels.py:89-96 is FALSE for "never the coordinator's own word": that exact string occurs only at :478 (production side of hunk 2). "the person's dashboard response as WC-3 defines it" occurs only at :70 (production side of hunk 1). So the existing whole-file test would FAIL if hunk 2's Plan-approval sentence were dropped; it would not catch loss of the Never-bullet grant-row parenthetical (:481).

## Per-finding table

| # | Grade as written | Cited evidence verifies | Notes |
|---|---|---|---|
| 1 | Blocking (Missing) | Yes (calibrator note 5 above corrects one supporting remark) | Live contract has a second conflict block at :438-482 (HEAD side to :476, `=======` at :477, production :478-481); :478 adds the approval-source sentence and code-follow-up warning; :481 adds the grant-row parenthetical; plan line 29 names only the worker plan-approval paragraph and the QA paragraph; T1.AC1 (plan:34) and Task 2 (plan:44) check only the worker paragraph; source.md:1 lists only "(plan approval paragraph)" for the contract, which explains the plan's miss |
| 2 | Medium | Partial | Plan:31 and :46 name no template path; template search claim not verifiable; Medium appropriate because report contents are specified |
| 3 | Note | Yes | reviewer-2.md brief matrix has 15 rows, none for "Ground broader edits with Augment (already called)"; source says the call was already made; Note appropriate |

Coverage-section citations: every plan line cited for INF-001..INF-015 matches the plan text (one wording slip at plan:46).
