# Merge Log

## Metadata

- Base: reviewer-1-card (persona analyzer), `variant-1-original.md`
- Executor: merge-executor
- Changes applied: 11 of 11
- Status: success
- Date: 2026-12-27

## Changes Applied

| Change | Result | Finding id | Provenance comment used |
|---|---|---|---|
| 1 | applied | M1 | `# Source: reviewer-1-card F1 (base), per Change 1` |
| 2 | applied | M2 | `# Source: the debate (round2-variant-2), recounted by the fault-finder (INV-007) and the judge, per Change 2` |
| 3 | applied | M3 | `# Source: the fault-finder (INV-009) and the debate (N-2), per Change 3` |
| 4 | applied | N1 | `# Source: reviewer-1-card F2 (base), per Change 4` |
| 5 | applied | N2 | `# Source: reviewer-2-card F1, per Change 5` |
| 6 | applied | N3 | `# Source: the blind calibration of reviewer-2-card and the debate (N-3), per Change 6` |
| 7 | applied | N4 | `# Source: the fault-finder (INV-014), per Change 7` |
| 8 | applied | N5 | `# Source: the debate (N-1) and the fault-finder (INV-011), per Change 8` |
| 9 | applied | N6 | `# Source: the fault-finder (INV-012), per Change 9` |
| 10 | applied | N7 | `# Source: the fault-finder (INV-015), per Change 10` |
| 11 | applied | N8 | `# Source: the fault-finder (INV-002, INV-005), per Change 11` |

## Post-Merge Validation

Checked by reading `merged-verdict.yaml` back. No YAML parser was run.

| Check | Result |
|---|---|
| The YAML has 11 findings with unique ids (M1 to M3, N1 to N8) | pass |
| Every citation path is one of the six files named in the plan's Overview | pass |
| Every finding has a disposition | pass |
| No contradiction between verdict PASS and `blocking: false` on every finding | pass |

## Summary

- Planned: 11
- Applied: 11
- Failed: 0
- Skipped: 0
