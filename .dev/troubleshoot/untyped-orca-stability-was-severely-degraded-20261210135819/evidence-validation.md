# Evidence Validation Report

**Report under validation**: REPORT.md.draft (same directory)
**Timestamp**: 2026-12-10T14:20:16Z
**Provenance**: evidence-validator agent; persisted by the parent on receipt
**Total citations**: 26 · **Verified**: 14 file:line · **Dropped**: 0 · **Passed through (command, no reexec)**: 12
**Suggested report status**: partial

## Verified citations

relay.py:214; report.py:916; probes.py:947; probes.py:114; net.py:18; net.py:44; WORKER-CONTRACT.md:153, :155, :157; merged-requirements.md:236; net.py:81; relay.py:208; relay.py:98 (text present; "outdated" is opinion); tests/asks/test_asks.py:241-269 (no self-generated-transcript test). Also confirmed relay.py:70-73.

## Passed-through command items

E1-E9, E14, E15, E17 match tier1-observation.md O1-O16; not re-run.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| A1 | no | — | — | max calibrated 0.67; no enum token; memory headline hedged |
| A2 | skipped | — | — | input absent: diff_path |
| A3 | no | — | — | Date valid, within artifact mtime range |
| A4 | no | — | — | HC0 not run, no verdict value (borderline) |
| A5 | no | — | — | no adversarial; cards log_evidence |
| A6 | no | — | — | no Reference-context column |
| A7 | no | — | — | RUN-SITE resolved; zero producer rows |
| A8 | no | — | — | same-shell, not CI |
| A9 | skipped | — | — | no reference-arm observation |
| A10 | no | — | — | capability viable |

## Notes (consequences applied by the parent, step 3.25)

1. Diagnosis (a) "1-13 on earlier days" contradicts O5 (12-03 = 18) → corrected to "1-18".
2. Evidence 15 "791253-813722 B median" → "min 791253 B, median 813722 B, max 81483866 B".
3. "7.0 change" attribution not shown by cited evidence → parent added Evidence 18 (git: net.py first added in commit 49014b66e on 2026-12-03, inside the 7.0 master range e20e8cce6..51f0c9a13).
4. Memory attribution remains labelled inference.
