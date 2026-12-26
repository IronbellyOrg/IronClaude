# Pipeline hardening: applicability check (HC0)

pipeline_hardening_applicable: false
Reason: the defect is state shared between test files inside one test process (the interpreter's table of loaded modules); no product pipeline boundary carries it.

## Mechanism statement

A helper loaded for a test registers a module under a short global name in the process-wide module table and never removes it. A later consumer in the same process asks for that name and silently receives the earlier copy, whose data file is missing, so it falls back to a built-in minimum. The escape lives at an in-process naming boundary of the test run, not at a runtime, generated-artifact, shared-contract or review-input boundary of the product.

## Boundary scan

| boundary_type | producer / transformers / consumer | evidence_source | risk | decision | rationale |
|---|---|---|---|---|---|
| CLI/subprocess | none in the failing path: the nine tests run the proxy in the test process with runpy.run_path | tests/unit/test_ccsession_tiers.py:3010; tier1-observation.md (probe run) | A subprocess would get its own module table and would not see the leak | not_applicable | The failing path never crosses a process boundary; a fresh process is exactly the case that passes. |
| file-stdin-prompt | none | producers.md | no file, standard input or prompt delivery is involved in the wrong value | not_applicable | The wrong value comes from a module object in memory, not from delivered text. |
| generated-artifact-parser | none | src/superclaude/skills/ccsession-tag/models.py:233-244 | the data file is read correctly when the right module copy is used | not_applicable | The reader is correct; it is handed a copy of the module that sits beside no data file. |
| gate-status-enum | none | repro-three-files-before.log | no gate or status value is computed wrongly | not_applicable | The failures are plain assertion failures on model lists. |
| duplicate-evaluator | none | wave1_5-branch-B.md | no second implementation of the same rule exists | not_applicable | One module, loaded twice from two paths; not two evaluators. |
| persisted-state | producer: .dev/issues/1104/research/run.py:87; consumer: local-gateway-alias-proxy.py:212 | tier1-observation.md | the module table outlives one test, but not the process | not_applicable | The state is in memory only and ends with the test process; nothing is written and resumed. |
| review-selector | none | none needed | no review or audit input is selected | not_applicable | No review step is part of the failing path. |
| sibling-pipeline | tests/skills/test_issue_research_jev.py imports the same fixture | tests/skills/test_issue_research_jev.py:24 | a sibling test file could plant the same entry | not_applicable | The sibling is covered by the same fixture because it imports it by name; it is a test file, not a product pipeline. |
| prior-escape-unmask | none | make-test-clean.log of the earlier run | the fix could unmask the tenth failing test | not_applicable | The tenth test runs before the planting file and passes alone; the full run at the end checks it. |

known_escapes_caught: none claimed.

HC1 to HC5: not run (skipped because applicable is false).
