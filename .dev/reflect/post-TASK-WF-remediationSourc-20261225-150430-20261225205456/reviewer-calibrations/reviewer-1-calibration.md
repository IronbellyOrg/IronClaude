**Blind calibration of review card 1.** I read only the card, so none of its file, line or log citations were checked. The scores judge what the card says, not whether it is true.

| Dimension | Score | Reason |
|---|---|---|
| (1) Citation grounding | 0.88 | Task verdicts and findings point to lines or logs. The task 7 entry and the note about the installed copies cite no line. |
| (2) Coverage completeness | 0.90 | Tasks 4 to 6 (its share, going by the card's result line) are all resolved. It also marks tasks outside its share "success" on a diff reading alone. |
| (3) Deviation-classification clarity | 0.78 | All three departures have a class, signals and evidence. All are "necessary" with no reason why, including a changed file that belongs to no task. |
| (4) Risk surface coverage | 0.78 | It covers newly allowed commands, hook run time and the untested installed copies. It does not discuss legitimate commands that might now be refused. |
| (5) Recommendation actionability | 0.65 | Only the second finding gives both a change and a way to check it. The others say "comment text only", "nothing" or give no concrete edit. |

- `calibrated_confidence`: **0.80** (plain average)
- `self_confidence` (the card's own): **0.90**

```yaml
calibration:
  per_finding:
    F1: 0.85
    F2: 0.70
    F3: 0.77
    F4: 0.75
```

| Status | Result |
|---|---|
| DONE | Scored the card and its four findings. |
| NEXT | None. |
