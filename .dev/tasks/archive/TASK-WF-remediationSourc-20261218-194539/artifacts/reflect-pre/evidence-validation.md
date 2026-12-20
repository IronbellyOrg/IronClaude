# Evidence validation (Wave 5, agent evidence-validator, sonnet class)

Input: artifacts/validator-input.md (30 citations of REPORT.md: every Blocking-section citation plus a deterministic third of the rest, and all 15 inferred-requirement rows).
Result: 45 of 45 VERIFIED, 0 DROPPED, none unreadable. Population: 48 distinct file:line ranges in REPORT.md; revalidated 30; sampled mode.
Zero-drop flag: true (audit flag, not a clean signal). The validator's own weak spots: C04 (tests/sweep/test_asks.py:1397 shows the helper, "open asks only" follows from `detect_asks`), C30 (the absence of an expiry check at src/superclaude/cli/asks/decision_ingest.py:1026 cannot be shown by one line; lines 1018-1033 only show the offset-0 reset). Neither dropped.
The combined card's own citations (adversarial/merged-reviewer-card.md) were re-read by the combining agent (its log, check d), with four installed-skill citations marked unverified in M4.
