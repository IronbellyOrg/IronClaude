# Diagnosability Tasklist
**Issue**: Nine session tool tests fail in the full local run but pass alone
**Verdict**: insufficient  **Complexity**: trivial  **failing_component**: src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py  **Round**: 0 of 3  **re-run permitted**: yes  **discriminator-required**: no  **capability-verdict**: n/a
**branch**: ironbelly/issue-1903  **repro-venue-id**: uv run pytest tests/skills/test_issue_research_runner.py tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py

Informational only (soft-warn: insufficient and trivial). The one measurement below already ran in this invocation.

## Emitter search
emitters-found: 0 (no emit call in `curation()` or `load()` reports the module or data source; models.py:1219 prints it only for the command-line status command)
already-read-files: 0
usable-capture-routes: 1
Route: a temporary pytest plugin loaded with `-p` from a folder outside the repository (invocation site only, no source edit) reads `sys.modules["models"].__file__` after every test and writes one line per change to a log file.

## Discriminator rows
core-rows=1, pack-rows=0, total-rows=1
| ID | role | claim | observable | probe | value-if-claim-true | value-if-false | outcome mapping | provenance | state |
|---|---|---|---|---|---|---|---|---|---|
| M1 | core | An earlier test replaces `sys.modules["models"]` with a copy outside the skill folder | `sys.modules["models"].__file__` after each test | pytest with the temporary plugin over tests/skills/test_issue_research_runner.py plus one of the nine | a path under a pytest temporary folder appears after a named test | the repository path throughout | temporary path = consistent; repository path throughout = refuted | tier1-observation.md captured run 1 (probe-run-67s.log) | observed: temporary path from test_the_panel_judges_the_union_and_combines_the_kinds on (consistent); the 2.25 s reproduction (captured run 2) independently shows the nine-type failure follows that test |

## Fix candidate
None here; see REPORT.md Proposed Fix (proposal only).

## Hard Constraints
- INVOCATION SITES only; ADDITIVE only; each task is annotated `# Diagnosability-tasklist instrumentation: revert after defect closed.`

## Implementation tasks
### Task 1: Fixture wrapper (type 2): temporary pytest plugin that records the module table entry
- Invocation site: the pytest command line (`-p ic1903_probe`, `PYTHONPATH=/tmp/ic1903probe`); nothing in the repository changes.
- Linked measurement: M1. Status: done in this run (copy of the plugin: probe-plugin.py.txt).

## Verification
M1 observed; evidence in probe-run-67s.log and repro-min-before.log.

## Rollback
Delete /tmp/ic1903probe. Nothing in the repository was changed.

## Patch-round counter
Not incremented (discriminator-required: no).
