```yaml
contract_version: 1.9.0
review: 1 of 3
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.8033
citations_total: 36
citations_revalidated: 36
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Repair plan pre-execution review

Review verdict: FAIL, planning only. The three independent cards were blindly calibrated (C=0.81,0.74,0.86; arithmetic mean 0.8033); two initially found a blocker and one found none. Standard adversarial review completed with worker_status partial, convergence_score=1.0 for advocate point agreement, but BLOCKED_BY_INVARIANTS for two unanswered HIGH probes. A numeric agreement score is not a clean convergence verdict. No implementation or test result is claimed.

Plan reviewed: .dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-160507/TASK-WF-planOnlyTheRepai-20261208-160507.md, cited as plan below. Source is its sibling source.md. The authoritative merged candidate findings are in nested/adversarial-1/merged-review.md:31-96 and adversarial/merged-verdict.yaml in that same nested directory; the calibrated inputs remain in reviewer-cards/. Full source paths below use src/superclaude/cli/swarm/ for commands.py, state.py and logging_.py.

Warnings: requested sonnet/haiku/opus reviewer routing is not proof of backend identity; executor class unknown; calibrator pool disjointness degraded. Some calibrators could not resolve abbreviated paths, which is retained in their cards. Final evidence validation uses the real paths, never a guessed plan.md. T1 topic-domain count was corrected to two rubric domains (code/tests). Memory reads missed; unattended single-owner memory writes skipped.

## Inferred requirements (Pass 2)

Spec is .dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-160507/source.md, cited below as source.md:1. Exact quotes and numeric containment results are authoritative in coverage-matrix.json:29-41; this table renders that extraction, not new requirements. Parsed IDs: 0; inferred rows: 13. Union coverage with shared Constraints: 13/13; strict task-body-only: 8/13. The shared Constraints accompany every task under the workflow template; the lexical difference stays visible. parsed-sparse forced Tier 2 rather than allowing a vacuous Tier 1 pass.

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | Plan only the repair for issue 1162 from .dev/issues/1162/issue-summary.md and the evidence-supported omission/default diagnosis independently checked in .dev/issues/1162/reassess-20261208-1542/assessment.md. | source.md:1 | Task 3 plus Constraints, 0.8947 |
| INF-002 | Both fresh and relevant resumed CLI callers omit the existing optional artifact bundle, producing empty result references beside saved files. | source.md:1 | Task 2, 0.6471 |
| INF-003 | Reuse existing artifact/path interfaces and wire actual availability-aware absolute saved paths for manifest_path, state_path, event_log_jsonl and event_log_md at both relevant reduction calls. | source.md:1 | Task 2 plus Constraints, 0.7368 |
| INF-004 | Preserve unavailable references as empty, real execution-log filenames, path confinement, | source.md:1 | Task 3, 0.8 |
| INF-005 | optional/no-output/no-emission behavior, completion/marker publication ordering and the fifth marker field, | source.md:1 | Task 2, 0.7 |
| INF-006 | resume semantics and worker raw-file policy. | source.md:1 | Task 4, 0.8333 |
| INF-007 | Include focused regression work that observes the old failure and later fix-applied success through actual CLI persistence with inert transports, fresh and relevant resumed paths, relative output roots and independently unavailable artifacts/logs. | source.md:1 | Task 2, 0.6429; substantively Tasks 1-3 |
| INF-008 | Read the saved diagnosis and actual current source to specify the smallest correct repair, not an adjacent helper-only proof. | source.md:1 | Task 3 plus Constraints, 0.6923 |
| INF-009 | Owner explicitly requests this separate plan, not automatic success-only remediation. | source.md:1 | Task 2 plus Constraints, 0.75 |
| INF-010 | Retain the old REPORT.md and output-contract.yaml unchanged with overall blocked, runtime-proof FAIL, hardening blocked and waiver latched; | source.md:1 | Task 4, 0.9375 |
| INF-011 | carry these historical facts and the outstanding production-boundary negative/positive verification into the new plan without calling it clean or resetting any status. | source.md:1 | Task 4, 0.6667 |
| INF-012 | Plan product repair only, not framework process changes or historical-status rewrites. | source.md:1 | Task 4, 0.6667 |
| INF-013 | No implementation, tests, installs, commits, pushes or PR in this run. | source.md:1 | Task 1 plus Constraints, 0.7143 |

No parsed-only coverage percentage is invented: coverage_pct=null. The union score is planning coverage only, not completed implementation or repair proof. No runtime or test run occurred.

## Deviations

Validated finding counts: blocking=1, label_high=0, medium=2, note=2. The independent evidence gate revalidated 36/36 citations with zero drops, kept all 13 inferred requirement rows and retained these grades; evidence-validation.md records its limits. zero-drop-flag=true. Only B1 enters workflow remediation; no product repair is proven.

### B1: Escaping-reference outcome is not pinned
- Grade from merged review: Blocking (Decision), label not HIGH, Drift (plan gap). Affected action is Task 2 wiring and Task 3's escaping-reference acceptance check (plan:47,51,68).
- Plan captures after accepted-resume state, requests confinement rejection, but does not explicitly pin the error outcome, candidate file, new-contract presence or final state for that failure case. The merged review says propagating OutputConfinementError and catching it per-field produce different saved outcomes that the 'no saved nonempty reference' check does not distinguish.
- Source support is commands.py:2645-2665 (resume manifest read), :2846-2859 (accepted marker retirement/state write), :3002-3030 (reduction then terminal/marker); state.py:114-124 (confinement exception). Review's claim that only the owner may choose is a candidate scope judgment, not new authority.
- CONTRADICTION: nested/adversarial-1/merged-review.md:119-123 preserves all three advocates' final Medium/PASS reading, including plan:81's accepted no-marker failure behavior; its :43-45 and :25 retain the fault-finder's contrary Blocking/FAIL owner-choice reading. Those remain unresolved in the child, whose status is partial; do not silently promote unanimity or probes to observed product failure.
- Final evidence validator retains Blocking (Decision) on the concrete acceptance flaw, not owner authority: the plan admits different post-acceptance saved outcomes while requiring preserved resume semantics, and its check cannot distinguish them. The validator re-Read all deciding spans. Requested correction is to make the specified rejection outcome and its test discriminating, without weakening confinement, rewriting resume policy, editing product code in this run or manufacturing approval.

### M1: Reduction-only resume hook is unnamed
- Medium, nonblocking: plan:62's dispatch/normalization removal seam is skipped on completed resume, while other post-acceptance hooks exist (commands.py:2859,2883-2893). Fresh/partial cases can satisfy the stated availability matrix, so the merged reviewer did not make this an acceptance blocker. Follow-up candidate only, not a reviser input.

### M2: Fresh symlink-test placement needs care
- Medium in merged review, nonblocking: plan:68 says plant after mandatory input loading with no escaping write. Logger validates stored paths once and later appends (logging_.py:111-115,155-158). A plant before dispatch could redirect fixture log writes; a plant after dispatch avoids it. The wording does not mandate a pre-dispatch plant. This is a test-design warning, not observed escape or a new product-security task; final validator must check whether the merged assertion overstates timing or grade.

### N1 and N2: Notes
- Plan:77 names completion-policy/order fixtures without function names (search convenience). Plan:51's relative-root rationale is mainly relevant to resume, because fresh manifest paths are already absolute (preflight.py:1501-1504 and commands.py:1907-1908). Neither changes a required value or outcome; no fix pass for these notes.

## Inferred-claim audit

- citations_inferred: 0 report claims promoted without citation. The 13 INF rows are quote-pinned extraction, not uncited technical claims.
- No real CLI/test/runtime run occurred. Plan evidence is static review and retained historical captures only. Product repair, negative/positive proof and production closure remain future work.
- Historical REPORT.md:90-112 and output-contract.yaml:4,25-26 under .dev/troubleshoot/bug-completed-swarm-result-contracts-leave-20261207204004/ retain blocked, runtime-proof FAIL, hardening blocked and latched waiver; reviewing this plan cannot reset them.

## Recommendations

### Recommendation R-001: Route only the validated blocker through workflow
- File: the actual reviewed plan named above, Tasks 2 and 3.
- Change: after the independent citation/claim gate, use the installed workflow routing helper on the resulting counts; repair only a surviving blocking finding on a private copy through its prescribed reviser. Do not change the placed plan directly or repair Medium/Note findings.
- Verifier: the workflow full gate on a repaired copy and the protocol's independent changed-lines/prior-blockers re-review. If correction genuinely requires a new owner decision, report the exact blocked question instead of inventing approval.
- Linked deviation: B1 only if it survives evidence validation. Priority: P1.

Follow-up candidates (unattended record only): M1, M2 as validated. No GitHub issue or outward post is authorized. No extra review loop beyond the command's cap, and no implementation handoff.
