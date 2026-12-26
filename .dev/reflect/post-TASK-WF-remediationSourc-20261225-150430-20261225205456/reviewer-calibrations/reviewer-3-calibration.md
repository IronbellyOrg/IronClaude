**Calibration of reviewer card 3.** I read only the card, as instructed, so none of its file, line or log citations is checked.

| Dimension | Score | Reason |
|---|---|---|
| Citation grounding | 0.92 | Nearly every claim names a file and line or a log line, but some lines listed under F3 (297, 348, 709, 2030) are never explained. |
| Coverage completeness | 0.88 | All seven tasks have a verdict and evidence, but acceptance criteria are not checked one by one and the reviewer ran nothing. |
| Deviation-classification clarity | 0.85 | The one departure has a class, signals and a re-read of the file, but the card says little on why it counts as "necessary". |
| Risk surface coverage | 0.82 | It covers the omitted test failure, unseen command spellings, contradictory documents and speed, but does not examine whether newly refused commands include legitimate ones. |
| Recommendation actionability | 0.68 | Findings give a location and the effect of fixing it, but often no exact edit and no way to check the fix. |

- **`calibrated_confidence`:** 0.83 (plain average)
- **`self_confidence` (the card's own):** 0.87

```yaml
calibration:
  per_finding:
    F1: 0.85  # pull request notes leave out a tenth test failure; specific and log-cited
    F2: 0.72  # the eval and xargs part is only inferred by the card itself
    F3: 0.83  # stale "not fixed" text in the reference document; well located
    F4: 0.77  # version 7 in the column for release 6.4.0; plan-ordered, grade plausible
    F5: 0.65  # rests on an "none of the four documents says it" claim; could be only a Note
    F6: 0.88  # evidence paths still point at the old task folder
    F7: 0.65  # a rollout check that could mislead may deserve Medium rather than Note
    F8: 0.75  # duplicated test pattern; Note grade fits
    F9: 0.72  # duplicate test rows; the card itself calls keeping it defensible
```

| Status | Result |
|---|---|
| DONE | Scored card 3 on the five dimensions and its nine findings. |
| NEXT | None. |

Not checked: the cited files and logs, so the per-finding numbers judge how well each claim is argued, not whether it is true on disk.
