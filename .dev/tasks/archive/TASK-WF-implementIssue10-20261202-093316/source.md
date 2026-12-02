Implement issue 1009 (RP-12, cross-caller integration check and final caller document) as scoped in @.dev/issues/1009/issue-summary.md, the accuracy check and the issue's Done when list: one test that spec-panel and reflect's panel engine resolve the same template and parse through the shared finding model, and the update of docs/reference/review-panel-callers.md to the shipped paths with rollback notes. No production feature code.

Flags: --depth standard --handoff none

## Attached input 1: issue summary (verbatim from .dev/issues/1009/issue-summary.md)

# Summary: #1009 Cross-caller integration check and final caller document (RP-12)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1009
- Type: feature
- Complexity: complex
- Effort estimate: 12 hours

## What the issue asks for

Add one cross-caller test showing that spec-panel and reflect's `panel` engine resolve the same template, parse through the shared finding model and obey RP-5's grading statement. Update the existing caller document to the paths actually shipped, with rollback notes. Under the owner's D2-b answer, workflow continues to call reflect with defaults, not an explicit panel flag; #520 AC4 remains recorded as not covered until reflect's default changes. No production feature code belongs in this issue.

**Claim context:** Start at stage plan, then implement: no tasklist exists for #1009. The owner lifted the rule requiring each prior step to close before the next claim. #1008 (RP-11) is CLOSED / NOT_PLANNED under D2-b.

**Current state:** `origin/integration` at `ef96fe409731e7b41fad154bcd8bc71e208511c8` (2026-12-02). The base caller document exists since merged #1058; the new test does not. RP-5 #1068, RP-6 #1070 and RP-10 #1073 are open plan-only PRs targeting `integration`, not shipped implementations. Reflect currently supports legacy/shadow and rejects `panel`; its default remains legacy.

**What a test can prove now:** existing helper behavior and instruction-text routing, including workflow using reflect defaults. It cannot yet prove both future caller routes use the implemented panel engine and RP-5's final shared model/grading, nor RP-6's planned loop behavior. Plan the dependency checkpoints now; re-read their actual implementations before final assertions, and do not treat mocked, skipped or text-only checks as completed cross-caller integration evidence.

**D2-b evidence:** https://github.com/IronbellyOrg/IronClaude/issues/992#issuecomment-7305142557, dated 2026-12-02, words "D2-B". It already records #520 item 4 as not covered until reflect's default changes. Posting that comment link on #1009 is a later coordinator action.

## Relevant files and systems

- `tests/review/test_review_cross_caller.py`: new target test; one of only two allowed change paths. Must check actual caller resolution/parsing boundaries rather than call the same helper twice under different labels.
- `docs/reference/review-panel-callers.md`: existing RP-2 base from #1058. Update actual shipped paths and add rollback notes; do not recreate it.
- `src/superclaude/cli/review/panel.py` and packaged `data/review-default.json`: shared resolver and default template selection. Read-only dependencies.
- `src/superclaude/cli/review/findings.py`, `findings_v2.py`, `ledger.py`, `merge_cmd.py`: current parsing and merge paths. RP-5 must supply the final common grading/model contract; RP-12 must not invent a replacement.
- `src/superclaude/commands/spec-panel.md` and `src/superclaude/rules/prompts/document_review_loop_prompts.md`: instruction-driven caller path through resolution, merge and ledger revision. RP-6 #1070 is a plan for further loop/prose changes.
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md`: engine choice and shadow route. `panel` is not implemented on integration; RP-10 #1073 is a plan. Protect stable contract 1.9.0 and legacy verdict expectations.
- `src/superclaude/skills/sc-workflow-protocol/SKILL.md`: Wave 4 invokes reflect defaults and stays advisory under D2-b. No explicit panel forwarding and no Wave 4R changes.
- `tests/skills/test_spec_panel_review_loop.py`: existing static instruction checks explicitly do not prove agent execution.
- `tests/review/` fixtures and existing panel/finding/ledger tests: reuse deterministic fixture patterns.
- `tests/cli/reflect/test_panel_contract_lint.py`: RP-1 #1055 already added the contract-version example test.
- `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md`: earlier baseline 1325 passed, 1 skipped, 38 verdict tests at its recorded commit; a comparison record, not fresh results.
- #1002 / #1068 (RP-5): shared grading acceptance includes four v1/v2 boundary rules: anchor/citations, prior rows, empty coverage and reflect_category blocking. Final interface: Not known yet.
- #1003 / #1070 (RP-6); #1007 / #1073 (RP-10): implementation dependencies for the final cross-caller test, not reasons to block planning.
- #992 D2-b; #1008 (RP-11): settled default-only workflow routing, parent AC4 non-coverage record, not-planned closure.

**Completion evidence still required:** The new targeted test passes against the implemented dependencies; final documentation includes rollback notes; G-A runs in the issue's stated order (sync-dev, verify-sync, lint, the named review/reflect/spec-panel/workflow/model-policy pytest suite, minimum-38 verdict-test check) on a current integration-based checkout with fresh output and commit SHA; the existing contract test participates; at least 38 verdict tests remain. PR submission targets this fork's `integration` branch.

## Attached input 2: accuracy check, decisions that change the plan (condensed from .dev/issues/1009/accuracy-check.md, verdict out_of_date)

- G1 (one test: spec-panel and reflect `panel` engine resolve the same template and parse one finding model): still the requested result; reflect currently rejects `panel`; shadow is not a substitute.
- G2 under D2-b: do not add explicit panel forwarding or a direct workflow-panel leg. Assert default routing. "No panel" describes today's legacy default, not an unconditional promise after a future approved default change.
- #520 AC4: parent record exists on #992; link-back on #1009 is a later coordinator action. Do not duplicate the owner answer.
- G3: the base document exists (merged #1058); updating it for the final shipped routes and adding rollback notes remain work. There are no rollback notes in it today.
- G4: both callers' findings parse through the core finding model and obey RP-5's grading statement (#1002 goals G2 and G5); not demonstrated by current parser tests.
- Allowed files: `tests/review/test_review_cross_caller.py` (new), `docs/reference/review-panel-callers.md`. No new feature code. A failure needing production changes goes back to RP-5/RP-6/RP-10. The under-350-line figure is an estimate.
- Test depth depends on what RP-5, RP-6 and RP-10 shipped; all three are open plans, so before merge tests can check current helpers and instruction text only; mocks may isolate model output but may not replace the selection/parsing boundary under test.

## Attached input 3: analysis findings (condensed from .dev/issues/1009/analysis/analyze-cross-caller.md)

- High: full G1/G4 integration is not available on integration yet. A test on guessed interfaces could pass by calling the same resolver twice or by parsing fabricated finding dictionaries. Plan dependency checkpoints; bind assertions to actual merged interfaces; do not mark RP-12 done while an essential path is absent or merely skipped.
- Medium: D2-b requires default routing; a permanent "workflow never uses panel" claim conflicts with D2-b's own condition.
- Medium: RP-5 acceptance covers four v1/v2 rules (optional anchor when citations exist; prior lines refused inside findings-v2; empty findings-v2 completeness only with assigned and fully observed coverage rows; reflect_category forces MAJOR to be blocking). Reuse RP-5's interface; do not define a competing policy.
- Low: document and gate prerequisites moved forward (#1058, #1055). Never present old baseline numbers as a fresh run.
- Rollback notes must name actual shipped routes and how to undo the RP-12 test/document change; do not promise that reverting this PR reverses another step's production behavior. Preserve reflect's stable contract 1.9.0 fields, verdict expectations and Wave 4R.

## Attached input 4: next-steps rule for the implement stage

If the reflect panel engine and the shared finding model are not yet built and merged on origin/integration when implementation starts, the cross-caller test cannot run for real. Do not fake them and do not build them. Write the part that can be written (the document update, the test skeleton marked as waiting) and in the pull request body list exactly which parts of the test wait for which issue (1002 or 1007). The coordinator reruns the step after those issues merge. Post nothing on any issue; delete no worktree or branch.
