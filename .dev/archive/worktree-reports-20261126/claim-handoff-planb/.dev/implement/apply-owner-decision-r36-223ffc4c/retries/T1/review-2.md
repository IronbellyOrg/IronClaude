040075718889f2230ee6fdc016a2f8e3db69bab0
T1 review 2 (R36 withdraw of R31, after one fix pass)

Earlier blocking findings
F1.1 resolved. docs/designs/issue-watcher-status-pipelines.md:65 now reads "The brief states that `In review` fails the project check, so after the coordinator's move to `In review` a relaunch needs the owner to move the Status back to an allowed value (section 9)". It matches src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:17 and docs/designs/issue-watcher-status-pipelines.md:79.
(F1.2 was advisory only. It is also fixed: docs/designs/issue-watcher-status-pipelines.md:77 now says "The approval event id keys it, so a run started on a later approval has a different id", with no R31 cause.)

AC marks
- T1.AC1 Remove: met. T1.AC1@src/superclaude/cli/issue_watch/predicates.py:121-129 (ProjectItem has only status_name and pipeline_name); T1.AC1@src/superclaude/cli/issue_watch/github.py:104-120 and :918 (name only, no value time); T1.AC1@src/superclaude/cli/issue_watch/cycle.py:1014-1025 and :1055-1105 (no value check). A grep over all of the repo for value_changed_after, status_changed_at, pipeline_changed_at and _value_times finds hits only in .dev history/plan files, the requirements.md record, and the history prose at docs/designs/issue-watcher.md:966.
- T1.AC1 Keep: met. T1.AC1@src/superclaude/cli/issue_watch/predicates.py:282-296 (unchanged_since, edited_after_approval); T1.AC1@src/superclaude/cli/issue_watch/cycle.py:1085 and :1096-1104 (approval reread, project_check, then the examined-versus-reread comparison); tests/issue_pipeline/test_complete.py:392-407 still exercises unchanged_since.
- T1.AC1 Reword: met. T1.AC1@src/superclaude/core/WORKER-CONTRACT.md:245 (push rule, no "later than the last Project change"); WORKER-CONTRACT.md:296 and the duties; docs/designs/issue-watcher-status-pipelines.md:65, :77, :79, :83; docs/designs/issue-watcher.md:966 and :997; docs/designs/issue-watcher-setup.md:191; requirements.md R31 withdrawn, R36 built, Task 28 record, open item 4.
- T1.AC1 Retire: met. artifacts/t4-updatedat-observation.md is kept as history, as docs/designs/issue-watcher.md:966 says.
- T1.AC1 tests: met on the evidence given. I did not rerun the suites.

Full-repo grep for any remaining statement of the R31 mechanism (docs/, src/superclaude/, tests/, plugins/): searched "fresh approval", "last Project change", "approval later than", "Project values have changed", "value time", "voids", "relaunch", R31 and R34. No remaining statement that a relaunch or approval must be fresh because the Project values changed, and no value time rule. Remaining R31 mentions are in history prose only (docs/designs/issue-watcher.md:966, :997; docs/designs/issue-watcher-status-pipelines.md:3 listing requirement numbers; src/superclaude/cli/issue_watch/github.py:120 saying the rule was withdrawn). docs/designs/issue-watcher-setup.md:574 and :190 describe only the edit rule (unchanged_since), which is kept.

Findings
None.

Notes (not findings)
- The assumed-shape fixture tests/issue_watch/fixtures/_assumed_shape/graphql_project_items.json may still carry createdAt and updatedAt on the values; extra reply fields, not a read.
