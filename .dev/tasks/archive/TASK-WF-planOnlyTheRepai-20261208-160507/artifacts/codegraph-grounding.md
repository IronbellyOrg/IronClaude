# Workflow code grounding

## Run state
- index_state: fresh
- checked_at: 2026-12-08T16:05:48Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1162
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1162
- access: mcp
- tokens: graph:empty (ExecutionLogger lookup returned nothing; actual Logger source read directly). Readiness had no degraded token; switch unset, no active init/index process found. MCP reports 0 added, 0 modified, 0 removed.
- Sources: exact inline prompt in source.md; live issue-summary.md, assessment.md and contract; retained REPORT.md, output-contract.yaml, tier1-hypothesis.md, tier1-observation.md and contract-ledger.md. Original temporary emitted YAMLs are gone; saved captures are historical evidence, not new runs.
- Guard: installed workflow command has Unattended mode; project command copy absent (Read returned File does not exist). Command carries standalone --unattended and one --report-dir; not on never-as-worker list.
- Route: installed and canonical HOW-WE-WORK.md bug-route lines 118-130 read directly. Separate owner-requested plan-only run, not the success-only automatic troubleshooting handoff. Prior blocked diagnosis, runtime-proof FAIL and latch are not changed.
- Initial REPORT.md SHA256: 14a737a49fc120a0ce37d6f11c3160f8df09dcab6afbd2e19f62e91376e9aa0d
- Initial output-contract.yaml SHA256: 12e6664251d198bb1a631a1c372dba59e0ca98bf73f7510965ff7bfd6c858e66
- Negative tool evidence: first Edit of this newly written stub was blocked by freshness hook; recovered with Read, then Edit. No alternate write pathway used.

## Resolved symbols
| Component | Current evidence and planning implication |
|---|---|
| run_cmd, commands.py:1904-1926,2245-2284 | Manifest path, logger and state exist before reduction. Fresh reduction omits artifacts; terminal state and marker follow it. |
| _run_resume_branch, commands.py:2645-2662,2846-2868,3002-3030 | Loads manifest from output root, retires accepted-attempt marker, writes dispatching state; redispatch has logger=None. Resume reduction also omits artifacts. |
| Artifacts, models.py:1531-1580 | Existing five-field bundle; four ordinary absolute references requested; all defaults empty. Fifth done_sentinel unchanged. |
| reduce_wave3, reduce.py:536-558,645-704 | Existing optional artifacts interface; selects Artifacts() when omitted. No-output and emit_to_disk=False remain distinct gates; no reducer discovery change needed. |
| confine_path, state.py:65-124 | Resolves paths against current working directory, checks within resolved output root, rejects escapes. Reuse, do not concatenate a relative output prefix twice. |
| Logger, logging_.py:81-115,118-149 | Stores confined paths; construction alone does not create files. Existing CLI constants use execution-log.jsonl and execution-log.md, not model-doc event-log examples. |
| write_manifest, preflight.py:1486-1524 | Returns absolute confined saved manifest path; use fresh actual path rather than guessing. |
| _stamp_inline_worker_paths, commands.py:1078-1131 | Existing confined worker paths and retain_raw controls are separate; do not widen or rewrite them. |
| tests | test_e2e_user_guide.py:80-114 and test_resume_context.py:70-119 are actual CLI persistence checks but omit four-reference assertions; test_reduce.py:338-371,416-444 covers no-write and supplied bundle; completion guards in test_commands_run.py:902-1043 and test_resume_crash_recovery.py:604-679. |

## Phase structure
| Phase | Goal | Inputs | Outputs | Checkpoint | Dependencies |
|---|---|---|---|---|---|
| 1 | Reproduce at the saved CLI boundary | Issue summary; saved diagnosis; actual fresh/resume tests | Focused fresh and completed/repeated-resume assertion changes, retained old-failure capture | New assertions fail on unchanged product at empty references, not a harness failure | none |
| 2 | Wire one availability rule into both callers | Phase 1 regression, actual models/reducer/path interfaces | Narrow commands.py wiring and fix-applied boundary capture | Same CLI assertions pass; reducer/model interfaces unchanged | Phase 1 |
| 3 | Cover absent files and confined relative roots | Phase 2 wiring; Logger and resume logger=None behavior | CLI-level independent unavailable-file/log and path-confinement regressions | Each available reference is absolute and correct; absent remains empty; escape never advertised | Phase 2 |
| 4 | Protect lifecycle and optional paths | Completion and reducer regression fixtures; worker raw policy | Small guard assertions co-located with existing regression tests, retained final evidence | Publication/retirement, fifth field, optional/no-write paths and existing raw behavior preserved | Phases 2 and 3 |

No phase executes in this planning run. All future evidence outputs belong under ./artifacts/. The plan is not approval or proof of repair.

## Dependents
- reduce_wave3 caller graph: shown 5/49, capped at 5; graph:truncated. Listed rows are test definition leads only, resolution: def-line; none is promoted to a call-site citation. Native exact-call search under src/superclaude found the three production callers below, then each call span was Read.
- run_cmd -> reduce_wave3 at commands.py:2245-2260, resolution: call-site-verified, in Task 2.
- _run_resume_branch -> reduce_wave3 at commands.py:3002-3017, resolution: call-site-verified, in Task 2.
- reflect ensemble -> reduce_wave3 at cli/reflect/ensemble.py:404-419, resolution: call-site-verified, same optional interface deliberately unchanged and outside CLI repair scope.
- run_cmd -> _run_resume_branch at commands.py:1717-1722, resolution: call-site-verified; graph caller shown 1/1. Accepted resume semantics stay in scope as guards, not product changes.
- Early failure envelope at preflight.py:1120-1125 is separate, read and excluded. No model/reducer or schema widening is planned.
- run_cmd impact query reported 107 symbols. Its output supplies advisory leads, not a claim that all were inspected. Concrete guard consumers read: test_commands_run.py:902-1043; test_resume_crash_recovery.py:604-679; test_resume_context.py:70-119; test_raw_retention.py:150-189; test_reduce.py:338-371,416-444; test_contract_emission.py:261-307. Task 4 reuses their scoped safety behavior without source-policy edits.
- Callees query for _run_resume_branch shown 20/30 (graph:truncated), used only as leads. Misresolved generic resolve/loads rows were not cited or used. Exact current source controls the plan.
- Output-confinement test names were located through native Grep in test_output_confinement.py; state.confine_path's body was Read. Source worker path stamping read at commands.py:1078-1131. Existing raw-file inventory check was read at test_raw_retention.py:150-189.
- Baseline negative/positive proof must exercise CLI persistence; generic Artifacts passthrough and model roundtrip are supporting guards only.

## Pre-check
Wave 3 full gate: PASS (native heading/placeholder search plus direct schema and requirement audit). Frontmatter has all workflow-plan/1.2 fields; slug equals the package and filename, source is ./source.md, version 1, Medium priority, UTC date 2026-12-08. Four phases, four contiguous tasks, four Acceptance criteria sections; each dependency names a lower task. Grep found no template/RF placeholders, comments, checkboxes or numbered task lines in the plan. All operational paths are package/repo-relative. No deliverable under .claude mirrors. Each phase has an implementable test/code change, not a verification-only task.

Wave 4 advisory pre-check: 4/4 tasks have existing file targets and verified symbol/source spans; 0 unresolved target symbols. Test 1 names the two actual CLI fixture tests; Task 2 names both current reduce_wave3 call sites and the existing optional bundle/path APIs; Task 3 reuses those test files and confinement semantics; Task 4 names the existing completion/resume and reducer no-write tests. Native filesystem/source reads and graph symbol outlines supplied those checks, not producer assertions alone.

Known same-contract production dependents deliberately not changed: reflect ensemble caller and preflight early-failure envelope (both Read and classified above). No claim that capped graph test callers or all 107 impact symbols were inspected; existing regression suites remain future executor gates. This pre-check changes no plan field/status and is not the independent review.

Requirement mapping: four exact absolute available-file references and both callers -> Tasks 1,2; relative roots and per-field unavailable/log paths -> Task 3; confinement -> Tasks 2,3; actual saved CLI negative/positive pair -> Tasks 1,2; resume semantics/context -> Tasks 1,3,4; optional/no-output/no-emission -> Tasks 2,4; marker order/fifth field and raw-file policy -> Constraints and Task 4; historical blocked/FAIL/latch preservation and no framework repair -> Constraints and every relevant proof criterion. No product edits, tests, runtime transport or setup run during generation.

Machine full-gate check (bounded stdlib-only UV invocation, not a product test) returned exit 0: {"full_gate":"PASS","phases":4,"tasks":4,"acceptance_sections":4,"forbidden_markers":[],"plan":".dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-160507/TASK-WF-planOnlyTheRepai-20261208-160507.md"}.

Post-review input snapshot recomputation returned exit 0, 19/19 hashes unchanged, before=after ac1900ca623e8bd87307e111985a4e838b42519009bfd4638286263008ca85d2; input_drift_detected=false. The snapshot includes both protected historical report/contract files, current commands/reducer and relevant tests. This is byte preservation, not product verification.

Final historical-file hash comparison is recorded in the worker contract/handoff after review. A later Edit attempt on this note hit the 30-minute freshness horizon, then recovered through a bounded Read and the same surgical Edit; no bypass.
