observation-kind: categorical
producer-count: 2 tokens, 3 producers (grep of src/superclaude for REASON_COVERAGE / RUN_MISMATCH, 2026-12-14T21:50Z: 3 assignment hits)

## Producers

| id | line | statement | exit statement | before/after started marker | wall-time compatible | cheap observable | surviving |
|---|---|---|---|---|---|---|---|
| P1 | src/superclaude/cli/sweep/module.py:335 | reason = REASON_COVERAGE (when ask_coverage.complete is not True) | none | after scan | yes (91-92 s ticks) | yes: reason_code in engine-tick.log | yes |
| P2 | src/superclaude/cli/coord_watch/observation.py:242 | return _unusable("runs", RUN_MISMATCH) when len(scope.runs) != 1 | none | after scan | yes | yes: scope.runs length in sweep JSON | yes |
| P3 | src/superclaude/cli/coord_watch/module.py:92 | return Unusable(RUN_MISMATCH, "run_id") | none | after scan | unknown | no | yes |
