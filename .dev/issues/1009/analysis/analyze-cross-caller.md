# Cross-caller code analysis for #1009

## Scope and method

Standard `/sc:analyze` pass, no `--depth`, following the installed command's Discover, Scan, Evaluate, Recommend and Report flow. Output structure follows that command's analysis-output requirements; the issue-protocol template directory has no separate analyze template.

Target: the new cross-caller test and the existing caller document, with read-only inspection of their dependencies. Comparison ref: `origin/integration`, fetched before inspection, commit `ef96fe409731e7b41fad154bcd8bc71e208511c8`. The local checkout is older, so source evidence came from `git show`, `git ls-tree` and `git grep` on that ref, not local runtime imports.

Codegraph: index_state=fresh, checked_at=2026-12-02T09:29:39Z; degraded: graph:unlisted

Access was CLI only, version 1.6.2. The readiness check reported the Coordinator worktree index up to date, but no graph MCP lookup tools or Augment/auggie tools are available in this worker's tool list. A fresh local graph would not establish the contents of the newer comparison ref anyway. Continued with tracked-file discovery and direct ref inspection; no indexing or graph mutation ran.

## Discovery and architecture

- `docs/reference/review-panel-callers.md` exists since merged #1058. It maps spec-panel, reflect shadow, workflow and cli-eval, distinguishes four ledger examples, and documents retired/absent surfaces. It is a starting point, not final RP-12 evidence. It currently has no rollback section.
- `tests/review/test_review_cross_caller.py` is absent on the comparison ref. Existing review tests already cover panel resolution, findings-v1, findings-v2, ledgers, manifests and reflect conversions, so the new test should reuse their fixture patterns rather than introduce a new harness.
- Spec-panel's review-loop prompt invokes panel resolution, merge and ledger revision. The executable merge CLI uses the ledger module; this is an instruction-driven caller route, not a direct Python spec-panel function.
- Reflect's skill accepts `legacy` or `shadow`, defaults to `legacy`, and explicitly rejects `panel`. Its shadow route resolves a panel for measurement while legacy review and debate remain authoritative. A shadow test is not a passing panel-engine test.
- Workflow Wave 4 invokes reflect with defaults, remains advisory, records its status/report location and adds quick depth when required. It has no independent panel call.
- The existing spec-panel loop test declares itself STATIC: it checks instruction text and order, not whether a reviewer follows it. Runtime helper tests and instruction pins answer different questions and must be labelled accordingly.

## Evaluated findings

### High: full G1/G4 integration is not available on integration yet

Evidence: #1073 is OPEN and contains only the RP-10 task package. #1068 is OPEN and contains the RP-5 plan plus review evidence. #1070 is OPEN and contains the RP-6 plan plus review evidence. All target `integration`; none has a merge timestamp or changed production files. Their being PRs does not establish an implemented engine, shared policy or updated loop.

Impact: a test written against guessed interfaces could pass by calling the same resolver twice while never checking either caller. Fabricated finding dictionaries could similarly prove parser behavior without proving that both callers produce the agreed model. This is a coverage risk, not a reason to stop the stage-plan claim.

Recommendation: plan the test now with explicit dependency checkpoints. Before implementing the final assertions, inspect the merged implementation from RP-5, RP-6 and RP-10. Bind assertions to their actual resolution inputs and captured finding formats. Do not mark RP-12 done while an essential path is absent or merely skipped.

### Medium: D2-b requires default routing, not an explicit workflow panel engine

Evidence: [#992 card D2](https://github.com/IronbellyOrg/IronClaude/issues/992#issuecomment-7305142557), owner answer dated 2026-12-02, words “D2-B”. #1008 is CLOSED / NOT_PLANNED. The shipped workflow skill invokes reflect defaults; shipped reflect defaults to legacy. RP-10's open plan also states no default flip and G-Q1 not run.

Impact: hardcoding a permanent “workflow never uses panel” claim would conflict with D2-b's condition that coverage changes if reflect's default changes. Passing an explicit panel flag would instead implement rejected D2-a scope.

Recommendation: assert workflow's documented default-only invocation and describe the resulting engine at the tested commit. Record #520 AC4 as not covered until the default changes. The parent card already contains the date, words and coverage statement; the missing link-back on #1009 is a later posting action, not a missing owner decision.

### Medium: shared grading acceptance extends beyond basic parsing

Evidence: #1002 G2/G5 require one grading statement and reconcile four existing v1/v2 differences: optional anchor when citations exist; refusal of prior lines inside findings-v2; empty findings-v2 completeness only with assigned and fully observed coverage rows, with no assigned rows refused; and reflect_category forcing MAJOR to be blocking. #1009 G4 requires both callers to obey the shared statement.

Impact: success parsing a single happy-path finding cannot establish the full requirement. RP-12 also must not define a competing policy or take over RP-5's production changes.

Recommendation: reuse the eventual RP-5 core parser/grading interface and a compact set of representative inputs from each caller. Assert the core/reflect-extension boundaries that RP-5 settles. Keep detailed rule ownership in RP-5 and exercise their cross-caller applicability here. Exact merged interface names: Not known yet.

### Low: document and gate prerequisites have moved forward

Evidence: #1058 provides the caller document. #1055 adds the contract-version example test to panel-contract lint tests and records RP-1's earlier clean G-A run. The RP-1 record reports 1325 passed, 1 skipped and 38 verdict tests at its own commit, not at this comparison tip. #951 and #953 remain open when checked.

Recommendation: update the existing caller map to actual shipped paths, label static versus executable checks, preserve useful glossary scope and add rollback notes. Include the existing contract-version test in G-A rather than treating it as future work. Run fresh gates after implementation; never present the old baseline numbers as a new run.

## What can be checked before dependency implementation and merge

Can check now:

- The existing panel resolver and its packaged default template, current finding parsers and ledger behavior using deterministic fixtures.
- Instruction text showing spec-panel's present helper route, reflect's legacy/shadow-only choices, and workflow's default-only reflect invocation.
- The caller document's existence, current route descriptions and absence of rollback notes.
- The settled D2-b answer and parent coverage record, plus the closed/not-planned state of RP-11.

Cannot establish now:

- That spec-panel and reflect's future `panel` engine actually select the same intended template through their real caller routes.
- That outputs from those two shipped paths pass RP-5's final common model and grading policy.
- RP-6's revised review/revise/re-review behavior from its open plan alone.
- Agent compliance, live review quality, a G-Q1 result or an approved default flip from a deterministic pytest test.
- A passing final cross-caller gate on integration before the necessary implementations are merged.

Mocks may isolate model output and external execution, but may not replace the selection/parsing boundary the test is intended to prove. Do not call an incomplete or skipped test a completed acceptance check.

## Smallest complete implementation and validation roadmap

1. Start at stage plan: no tasklist for #1009 exists in the scout lookup. The owner lifted the prior-step-close rule, so planning does not wait for #1007 to close. These are workflow facts, not problems.
2. Plan only the two allowed changes: one new cross-caller test and one edit to the caller document. Keep the proposed under-350-line size as an estimate until a diff exists.
3. Re-read RP-5/RP-6/RP-10 implementation when available, then implement the test against real shared helpers and actual caller input/output contracts. Production defects return to the owning step.
4. Add rollback notes that name actual shipped routes and how to undo the RP-12 test/document change; do not promise that reverting this PR reverses another step's production behavior. Preserve reflect's stable contract 1.9.0 fields, verdict expectations and Wave 4R.
5. Run the new test, then the issue's G-A order: sync-dev, verify-sync, lint, the named review/reflect/spec-panel/workflow/model-policy pytest suite, and the minimum-38 verdict-test check. Compare failures with the RP-1 record and include the already-shipped contract-version test. This worker ran none of these commands because it is read-only and the checkout is not the comparison tip.
6. Have the authorized orchestrator link the existing parent D2-b record on #1009, then later attach the implementation PR, fresh integration SHA and gate output. Do not claim #520 AC4 covered without evidence of the required default change.

## Quality, security and performance assessment

Scope is tests and documentation only. No production performance change or new security exposure was identified in this static scope inspection; this is not a repository security audit or a runtime benchmark. Main risk is false confidence from a test of helpers mistaken for a test of both caller routes.

Metrics: two allowed change paths, one absent target test, one existing base document, three relevant open plan PRs, two relevant merged baseline/document PRs. Current cross-caller test pass count: Not known yet. Measured execution time and final changed-line count: Not known yet.

Estimated work: 12 hours, excluding implementation of RP-5/RP-6/RP-10 and waiting time. Complexity is complex under the claim rubric because the acceptance check spans shared review, spec-panel and reflect/workflow subsystems, even though the estimate is under 16 hours.
