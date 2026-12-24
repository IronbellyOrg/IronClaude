# Revision 2 log

- old package: TASK-WF-designSpec-20261224-011432
- new package: TASK-WF-designSpec-20261224-012752
- old plan sha256: b80e4109c035fbf8defc54419ee301475b0bd99a62f054d6c0b42fa88917151d
- review report: .dev/reflect/pre-tier-slot3-1716/review-report.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 3, "note": 3}
- route: medium

## Fix map

```fixmap-v1
R1:M1 applied: Task 3 now requires `claude-haiku` for `anthropic/claude-haiku-5-5` and `us.anthropic.claude-haiku-5-5-v1:0`, matching the design's first test row.
R1:M2 applied: Task 3 now states which of two tied names comes first and sets the window, shown with the two Haiku spellings in two slots.
R1:M3 applied: Task 3 now requires `kimi-k2.7` to rank above `kimi-k2-0905`, and `qwen4-max` above `qwen-max-2025-01-25`.
```
