# Base Selection

The variants are reviewer cards, not plans. The rubric criteria are read in that sense: "requirements" means the spec topics a card covers, and "risks" means the plan defects a card raises with a consequence and a fix. Every verdict below takes the debate outcome as the ground truth for correctness.

## Quantitative Scoring (50% weight)

Requirement coverage (RC) counts eight spec topics from source.md, and a topic counts as covered when the card raises a finding on it or records it as checked:
1. finding 1, the substring marker comparison;
2. finding 2, the sleep match;
3. finding 3, the busy check at relay time;
4. finding 4, the automation window;
5. the `[ASK-RELAY]` line;
6. C1 to C6 each reaching PASS or FAIL;
7. the budget lift;
8. the decision taken before the paid rerun.

The other four metrics are:
- **IC:** 1 minus the number of contradictions inside the card, divided by its claims.
- **SR:** findings with file:line evidence and no hedged consequence, divided by all findings.
- **DC:** internal references ("per F2", "except the F5 gate") that resolve.
- **SC:** H2 sections divided by the most H2 sections in any card. Each card has three.

| Metric | Weight | V1 | V2 | V3 |
|---|---|---|---|---|
| RC | 0.30 | 8/8 = 1.00 | 7/8 = 0.875 (topic 8 absent) | 8/8 = 1.00 |
| IC | 0.25 | 1.00 | 1.00 | 1.00 |
| SR | 0.15 | 8/9 = 0.89 (F4 hedged "may") | 3/3 = 1.00 | 9/10 = 0.90 (F2 "unconfirmed claim") |
| DC | 0.15 | 1.00 | 1.00 | 1.00 (no internal references) |
| SC | 0.15 | 1.00 | 1.00 | 1.00 |
| **quant** | | **0.984** | **0.963** | **0.985** |

## Qualitative Scoring (50% weight) — Additive Binary Rubric (CEV)

### Completeness

| # | Criterion | V1 | V2 | V3 |
|---|---|---|---|---|
| 1 | Covers all explicit requirements | MET (8/8 topics) | NOT MET (missed C-007 and U-002; Advocate 2 conceded) | MET |
| 2 | Edge cases and failure scenarios | MET (F2 multi-line marker; F4 suffix) | MET (F1 "a relay queued during the sleep but read afterward") | MET (F2, F3, F6) |
| 3 | Dependencies and prerequisites | MET (F5 Task 8 `Depends on` list) | NOT MET (no dependency check; searched Findings and Checked) | MET ("Task order has no cycle. Task 7 is needed") |
| 4 | Success or completion criteria | MET (each finding has a consequence) | MET | MET |
| 5 | Out of scope stated | NOT MET (searched the whole card) | MET ("Static review only; live coordinator compliance unverified") | MET ("no task exceeds scope") |
| | **Subtotal** | 4 | 3 | 5 |

### Correctness

| # | Criterion | V1 | V2 | V3 |
|---|---|---|---|---|
| 1 | No factual errors | MET (claims hold; the `:133` line citation is off, the real line is :142, minor) | NOT MET ("Task 1 has the short-versus-long counterexample" stated as sound; refuted by asks.py:136) | NOT MET (F1 calls `delivered_at` "the actual send time"; refuted by commands.py:52) |
| 2 | Recommended fixes feasible and correct | NOT MET (F1 compares the worker ask time; refuted in Round 2) | NOT MET (F1 fix names no event) | MET (F2 sizing, F5 search, F4 overridable ceilings) |
| 3 | Terminology consistent | MET | MET | MET |
| 4 | No internal contradictions | MET | MET | MET |
| 5 | Claims supported by evidence | MET | MET | MET |
| | **Subtotal** | 4 | 3 | 4 |

### Structure

All three cards are MET on all five criteria:
1. Blocking findings come first.
2. The hierarchy is flat and consistent.
3. Findings, sound checks and confidence are kept separate.
4. ids and plan:line references are present.
5. Each card follows the per-finding card shape.

Subtotal: 5 for each card.

### Clarity

| # | Criterion | V1 | V2 | V3 |
|---|---|---|---|---|
| 1 | Unambiguous language | MET | MET | MET (the hedge is an honest uncertainty label) |
| 2 | Concrete | MET | MET | MET |
| 3 | Clear purpose per section | MET | MET | MET |
| 4 | Terms defined on first use | NOT MET (C5, PR 1117 and `rec:` are undefined) | NOT MET | NOT MET |
| 5 | Actionable next steps | MET | NOT MET (F1) | MET |
| | **Subtotal** | 4 | 3 | 4 |

### Risk Coverage

| # | Criterion | V1 | V2 | V3 |
|---|---|---|---|---|
| 1 | At least 3 risks with impact | MET | MET | MET |
| 2 | Mitigation for each | MET | NOT MET (F1 has no mitigation event) | MET |
| 3 | Failure modes and recovery | MET (F9 halted suite) | NOT MET (searched) | MET (F6, F8) |
| 4 | External dependency failures | MET (F7 global Orca list) | MET (F3 leftover automation) | MET (F2 `*/5` trigger, F5) |
| 5 | Monitoring or validation mechanism | MET (`notes["automation_removed"]`) | MET ("check the recorded automation id") | MET |
| | **Subtotal** | 5 | 3 | 5 |

### Invariant & Edge Case Coverage

| # | Criterion | V1 | V2 | V3 |
|---|---|---|---|---|
| 1 | Collection boundaries | MET (multi-line versus one-line body) | NOT MET | MET |
| 2 | State interactions across boundaries | MET (read time versus send) | MET | MET |
| 3 | Guard condition gaps | MET (admission guard) | MET (admission guard) | MET |
| 4 | Count divergence | NOT MET | NOT MET | MET (240 s against 300 s; the 2-failure limit) |
| 5 | Interaction effects | MET (teardown plus global list) | NOT MET | MET (trigger with sleep; caps with the failed-case limit) |
| | **Subtotal** | 4 | 2 | 5 |

### Qualitative Summary

| Dimension | V1 | V2 | V3 |
|---|---|---|---|
| Completeness | 4 | 3 | 5 |
| Correctness | 4 | 3 | 4 |
| Structure | 5 | 5 | 5 |
| Clarity | 4 | 3 | 4 |
| Risk | 5 | 3 | 5 |
| Invariant & Edge | 4 | 2 | 5 |
| **Total /30** | **26 (0.867)** | **19 (0.633)** | **28 (0.933)** |

### Edge Case Floor Check

V1 scores 4/5, V2 2/5 and V3 5/5. All three are eligible.

## Position-Bias Mitigation

- Pass 1 ran in input order (V1, V2, V3). Pass 2 ran in reverse order (V3, V2, V1). In Pass 2 every NOT MET verdict was checked again against the card text, and every MET verdict was checked again against its quoted evidence.
- Disagreements found: 0. Verdicts changed: 0.
- Limitation: the orchestrator ran both passes. They are not independent evaluators.

## Combined Scoring

| Variant | Quant × 0.5 | Qual × 0.5 | Score |
|---|---|---|---|
| V1 (analyzer, sonnet class) | 0.492 | 0.433 | **0.925** |
| V2 (qa, haiku class) | 0.481 | 0.317 | **0.798** |
| V3 (refactorer, opus class) | 0.493 | 0.467 | **0.959** |

- Margin between V3 and V1 is 0.034, which is under 0.05, so the tiebreaker applies.
- Tiebreaker level 1 counts debate points won in the scoring matrix, shared wins included. V3 won 12 (S-002, C-001, C-002, C-003, C-005, C-006, C-007, X-001, X-002, X-004, X-005, X-006). V1 won 4 (C-004, C-007, X-003, X-005).
- That gap is not within 5%, so V3 wins at level 1.
- The blind calibration order agrees: V3 0.80, V1 0.78, V2 0.75.

## Selected Base: Variant 3 (opus:refactorer)

**Selection rationale.** V3 is the only card that found both downstream defects. The first is the sleep window that cannot meet the `*/5` tick; the fault-finder confirmed it as Blocking. The second is the OPEN BLOCKER and failed-case halt. V3 graded the admission ceiling and the cleanup check correctly, and named the closest event for C5.

**Strengths to preserve:** F1 through F6 as Blocking. F7 and F8 as Medium. F9 as a Note. The "Checked and found sound" list.

**Strengths to incorporate:**
- From V1:
  - F2's evidence (the `MARKER_PROMPT` with option lines);
  - F4's Medium grade for the brittle match (overrides V3 F10's Note);
  - F5's gate framing;
  - F6 (invalid-value wording);
  - F7's location evidence;
  - F8 (relative artifacts path);
  - F9's halted-suite detail.
- From V2:
  - F1's queued-but-read-later framing;
  - F2's "Missing" reason and its quoted constants;
  - F3's quoted `NET_NAME` and name construction.
- From the debate: the two-condition C5 fix with the pass-start caveat, the U-001 computation, and the INV-003 first-line rule.
