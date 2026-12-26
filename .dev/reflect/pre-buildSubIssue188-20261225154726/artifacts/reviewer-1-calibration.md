# Blind calibration of reviewer 1's card

Calibrator: agent type confidence-calibrator, launch alias opus. Input: `panel/raw-reviewer-1.txt` only (the card without its header lines).

Overall calibrated confidence: 0.75. Recommendation: do not escalate; one cheap test settles F1 (pack everything except one file object, load it with the plan's command, then read the tree and write it back).

| Dimension | Score | Reason |
|---|---|---|
| Evidence specificity | 0.75 | All five findings cite a path and line, but only F1 quotes text, and F1's key point about git comes from the reviewer's memory. |
| Coverage of the stated source | 0.70 | Five INF requirements and all seven first-pass points are answered. The card says it read FR-3 and FR-4 but never reports on them. |
| Internal consistency | 0.75 | Prose and findings block agree on F1 and F2. F3 to F5 appear only in the block. |
| Falsifiability of each finding | 0.80 | F1 gives an exact test that could disprove it; the others can be settled by reading the plan. F3's "can pass" is looser. |
| Alternative explanations considered | 0.65 | Five first-pass points are rejected with reasons. F1 does not consider whether the loading command itself rejects an archive with missing files. |
| Calibration of its own claims | 0.80 | It says it ran nothing and that the git claim is from memory. It still marks F1 blocking before the test is run. |

```yaml
calibration:
  per_finding:
    F1: 0.85
    F2: 0.68
    F3: 0.66
    F4: 0.75
    F5: 0.55
```

Orchestrator note: the F1 test was attempted in a throwaway folder under /tmp and refused by the session's launch guard (a git command it does not recognise). The claim stays unverified by a run; the plan repair adds an explicit object-presence check and a failing-first test with a missing object, which settles it in the pytest run.
