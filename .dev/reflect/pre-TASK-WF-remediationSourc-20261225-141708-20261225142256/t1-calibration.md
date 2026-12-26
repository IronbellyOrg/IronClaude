# Tier 1 card calibration (confidence-calibrator, served by claude-opus-5-6)

**Calibration of the Tier 1 card: C = 0.76 (0.764 before rounding). Recommendation: ESCALATE, because it is below 0.85.**

| Dimension | Score | Reason |
|---|---|---|
| 1. Citation grounding | 0.90 | Nearly every coverage row, finding and risk has a plan, spec or file line. The `bash -n` and `diff` runs have no captured output, and the strengths in the best-practice grade have no line references. |
| 2. Coverage completeness | 0.82 | All 10 unmatched rows are read one by one, and the figures add up (48 of 58 = 0.8276). The 38 matched inferred rows rest on word overlap alone, the 10 parsed ids rest on `Covers:` lines alone, and Task 6 is never mentioned. |
| 3. Deviation-classification clarity | 0.85 | Each of the 5 findings has one grade and a stated reason. T1-F1 (the acceptance line that cannot be met) is hedged as "candidate Blocking", and the Note grades of T1-F3 to T1-F5 are only partly justified. |
| 4. Risk surface coverage | 0.75 | T1-F1 is a real, load-bearing finding, and T1-F2 (test lists left for the executor to find) is substantive. "Risks checked" is mostly reassurance: it does not discuss the guard newly refusing harmless commands, or whether the planned matching change is itself correct. |
| 5. Recommendation actionability | 0.50 | Only T1-F1 states a repair with a target. T1-F2 implies one (name the lists), and T1-F3 to T1-F5 name none. |

**Arithmetic:** (0.90 + 0.82 + 0.85 + 0.75 + 0.50) / 5 = 3.82 / 5 = 0.764.

**Separate from the score:** the card says its coverage is degraded, "so no Tier 1 stop is allowed" (card line 13). That also points to ESCALATE.

**Limits:** I read only the card, as instructed, so I did not check its citations against the cited files. The first score measures whether claims have a reference, not whether the references are correct. I did not use the card's self-reported confidence.

**Delivery:** I tried to send this to team-lead with SendMessage, but the launch-level guard hook blocked it. I did not work around the block, so this reply is the only copy.

| Status | Result |
|---|---|
| DONE | Scored `/home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/reflect/pre-TASK-WF-remediationSourc-20261225-141708-20261225142256/t1-card.md`: C = 0.76, ESCALATE. |
| NEXT | The team lead records the score and continues to the Tier 2 review. |
