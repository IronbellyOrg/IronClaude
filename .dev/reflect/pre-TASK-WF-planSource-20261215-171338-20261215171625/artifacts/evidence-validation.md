# Evidence validation (evidence-validator, class opus; saved by the orchestrator from the agent's returned text)

verified=44 dropped=2 of 46 sampled (98 citations in all: 60 in the merged findings and 38 inferred-requirement quotes, `artifacts/citations.json`; 46 in the sample, `artifacts/citation-sample.json`)

Dropped (removed, not downgraded):
- B1.c7 (`src/superclaude/cli/asks/net.py:73-74`, `find_net` first-row lookup): backs a repair condition, not the remove-first or recreate-enabled claim of finding B1.
- N4.c1 (plan line 225): shows Task 14 covers the catalogue and routing updates and says nothing about coverage-matrix rows, so it does not support N4. The underlying matrix claim itself was not checked by the validator (the matrix was not sampled); the orchestrator and both advocates searched it.

All 16 sampled inferred-requirement quotes appear word for word on the cited line of source.md.

Partly checked: B1.c7 (close call), B2.c6 (kept: the fake's create path is why the existing `exists` assertions compare rows without the key), N1 (the harness positional argv rests on tests/paid/harness.py:618, not sampled), M2 (only plan line 165 sampled; `bind_run`, `discover_project_run` and policy.py:21-24 not sampled), N6.c1 (path is under the doubled adversarial/adversarial/ folder, which is the real location).

Suggested status: partial (two citations dropped); neither drop removes all support for its finding.
