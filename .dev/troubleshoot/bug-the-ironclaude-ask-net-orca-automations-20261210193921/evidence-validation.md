# Evidence Validation Report

**Report under validation**: REPORT.md.draft (same directory)
**Timestamp**: 2026-12-10T20:17:18Z
**Provenance**: evidence-validator agent; persisted by the parent on receipt
**Total citations**: 25 · **Verified**: 25 · **Dropped**: 0 · **Passed through**: 0 (all 9 command items matched captured spans)
**Suggested report status**: success

## Verified citations

relay.py:214, :208; report.py:916; probes.py:947, :114; classify.py:1075, :1090, :1057; store.py:143; net.py:23; WORKER-CONTRACT.md:145, :150, :157; docs/designs/orchestrator-mode.md:1016; models.py:242; tests/sweep/test_probes_allowlist.py:1983; command items Evidence 5-9, 11-14 against N1, N2, N4-N6, N9-N12, N14 and prior O16.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| A1 | no | — | — | max calibrated 0.80; headline arms in N6 |
| A2 | skipped | — | — | input absent: diff_path |
| A3 | no | — | — | Date valid within artifact range |
| A4 | skipped | — | — | no verdict value ("HC0 not run") |
| A5 | no | — | — | candidate-fixes competing; adversarial ran |
| A6 | skipped | — | — | input absent: tasklist_path |
| A7 | no | — | — | RUN-SITE resolved |
| A8 | no | — | — | same-shell, not CI |
| A9 | skipped | — | — | single arm, no reference value |
| A10 | no | — | — | no capability block |

## Notes (consequences applied by the parent, step 3.25)

1. Exit 1 under the fix was not demonstrated end to end (N10/N14 leave one fresh live row) → Grounding Gap added; Summary/Proposed Fix state it.
2. N10 (75: 74 stale + 1 fresh) vs N14 (76: 75 + 1) differ by matcher and time; and this session (N13) should be another fresh row → Grounding Gap added; conclusion unchanged.
3. "Closes on the first complete scan" for the 5aea13b8 ask is deduced (store.py:135-145 + N11), not observed → Diagnosis wording changed to "would close".
4. "Only person-like record" is inferred → wording softened.
5. Exact-match sample covers 256 KiB-2 MB relay transcripts; ≥2 MB not person-taken-over ones not sampled → Grounding Gap added.
