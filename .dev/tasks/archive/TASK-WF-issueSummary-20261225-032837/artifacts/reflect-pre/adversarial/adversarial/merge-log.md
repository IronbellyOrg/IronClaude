# Merge Log

## Metadata

- Base: Variant 1 (sonnet:analyzer)
- Executor: the orchestrating agent itself (no merge-executor agent; fallback_mode: true)
- Changes applied: 5 of 5
- Status: partial (fallback path)
- Timestamp: 2026-12-27

## Changes Applied

| # | Status | Before | After | Provenance | Validation |
|---|---|---|---|---|---|
| 1 | applied | F1 CRITICAL | M1 MAJOR, blocking, with test lines | Base (modified) | test lines read |
| 2 | applied | F2 plan citations only | M2 adds reference line 34 and plan line 129 | Base (modified) | line 34 read |
| 3 | applied | F3 blocking | M3 not blocking | Base (modified) | guide lines searched and matched |
| 4 | applied | F4, F5 plan citations only | M4, M5 add repository lines | Base (modified) | lines matched |
| 5 | applied | absent | M7 | Variant 2 F1 | matrix lines read |

## Post-Merge Validation

- Structure: pass (one H1, H2 then H3, no gaps).
- References: M1 to M7 all defined; merged-verdict.yaml exists beside the output.
- New contradictions: 0.

## Summary

Planned 5, applied 5, failed 0, skipped 0.
