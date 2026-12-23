# HC0 Applicability + Boundary Scan

**Decided**: 2026-12-22T23:58:59Z
**pipeline_hardening_applicable**: false

Mechanism statement: the defect is a wrong constant inside a pure in-process arithmetic helper of a standalone 5-line script. No data crosses a process, file, parser, gate or persisted-state boundary, so no proof substitution at a boundary is possible for this issue.

| boundary_type | producer / transformers / consumer | evidence_source | risk | decision | rationale |
|---|---|---|---|---|---|
| CLI/subprocess | none; the script is run directly by `uv run python` and spawns nothing | check_total.py:1-5 (whole file read: no imports, no subprocess) | none in the script | not_applicable | The file has no subprocess or CLI parsing code. |
| file-stdin-prompt | none | check_total.py:1-5 | none | not_applicable | The script reads no file, stdin or prompt. |
| generated-artifact-parser | none | check_total.py:1-5 | none | not_applicable | Nothing is generated or parsed. |
| gate-status-enum | none; the only output is an AssertionError and exit code 1 | tier1-observation.md run-1 | none | not_applicable | No gate, severity or status enum is involved. |
| duplicate-evaluator | `total` is defined once and called once | Grep `\btotal\b` in the scope folder: 2 hits (lines 1 and 5) | none | not_applicable | There is no second implementation of the same rule. |
| persisted-state | none | check_total.py:1-5 | none | not_applicable | No state is stored or resumed. |
| review-selector | none | check_total.py:1-5 | none | not_applicable | No review or audit selector is consumed. |
| sibling-pipeline | none; the scope folder holds only check_total.py | Glob of the t11-fail folder: 1 file | none | not_applicable | No sibling pipeline shares this code. |
| prior-escape-unmask | none | doc-context.md (no release docs or prior escapes found) | none | not_applicable | No earlier escape is being unmasked. |

known_escapes_caught: none claimed (no passing hardening wave or card exists to justify any).
