# Summary: #1009 Cross-caller integration check and final caller document (RP-12)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1009
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`; the acceptance check spans shared review, spec-panel and reflect/workflow subsystems)
- Effort estimate: 12 hours
- spec-route: brainstorm — Complex issues use brainstorm before design; this classification does not override the explicit stage-plan start for this claim.

## What the issue asks for

Add one cross-caller test showing that spec-panel and reflect's `panel` engine resolve the same template, parse through the shared finding model and obey RP-5's grading statement. Update the existing caller document to the paths actually shipped, with rollback notes. Under the owner's D2-b answer, workflow continues to call reflect with defaults, not an explicit panel flag; #520 AC4 remains recorded as not covered until reflect's default changes. No production feature code belongs in this issue.

**Claim context:** Start at stage **plan**, then implement: no tasklist exists for #1009 in the scout lookup. The owner lifted the rule requiring each prior step to close before the next claim; this is normal planning context, not a blocker. #1008 (RP-11) is CLOSED / NOT_PLANNED under D2-b.

**Current state:** Checked fetched `origin/integration` at `ef96fe409731e7b41fad154bcd8bc71e208511c8` on 2026-12-02, using source from that ref because this checkout is older. The base caller document exists since merged #1058; the new test does not. RP-5 #1068, RP-6 #1070 and RP-10 #1073 are open **plan-only** PRs targeting `integration`, not shipped implementations. Reflect currently supports legacy/shadow and rejects `panel`; its default remains legacy.

**What a test can prove now:** existing helper behavior and instruction-text routing, including workflow using reflect defaults. It cannot yet prove both future caller routes use the implemented panel engine and RP-5's final shared model/grading, nor RP-6's planned loop behavior. Plan the dependency checkpoints now; re-read their actual implementations before final assertions, and do not treat mocked, skipped or text-only checks as completed cross-caller integration evidence.

**D2-b evidence:** [Parent card and owner answer](https://github.com/IronbellyOrg/IronClaude/issues/992#issuecomment-7305142557), dated 2026-12-02, words “D2-B”. It already records #520 item 4 as not covered until reflect's default changes. #1009 currently has no comments, so posting that comment link back remains a later authorized action; no new decision or duplicate parent recording is needed.

**Effort basis:** 3 hours to plan and recheck the merged contracts, 5 hours for deterministic caller/fixture integration assertions, 2 hours for the final caller document and rollback notes, and 2 hours for gates and evidence. Total 12 hours is an estimate, not measured time, and excludes upstream feature implementation, live model evaluation and waiting for merges. The suggested under-350-line diff remains an estimate. Complexity is complex because multiple subsystems are involved, independently of the hourly total.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `tests/review/test_review_cross_caller.py` | New target test; one of only two allowed change paths. Must check actual caller resolution/parsing boundaries rather than call the same helper twice under different labels. |
| `docs/reference/review-panel-callers.md` | Existing RP-2 base from #1058. Update actual shipped paths and add rollback notes; do not recreate it. |
| `src/superclaude/cli/review/panel.py` and packaged `data/review-default.json` | Shared resolver and default template selection. Read-only dependencies for this issue. |
| `src/superclaude/cli/review/findings.py`, `findings_v2.py`, `ledger.py` and `merge_cmd.py` | Current parsing and merge paths. RP-5 must supply the final common grading/model contract; RP-12 must not invent a replacement. |
| `src/superclaude/commands/spec-panel.md` and `src/superclaude/rules/prompts/document_review_loop_prompts.md` | Instruction-driven caller path through resolution, merge and ledger revision. RP-6 #1070 is a plan for further loop/prose changes. |
| `src/superclaude/skills/sc-reflect-protocol/SKILL.md` | Engine choice and shadow route. `panel` is not implemented on the comparison ref; RP-10 #1073 is a plan, not proof of shipment. Protect stable contract 1.9.0 and legacy verdict expectations. |
| `src/superclaude/skills/sc-workflow-protocol/SKILL.md` | Wave 4 invokes reflect defaults and stays advisory under D2-b. No explicit panel forwarding and no Wave 4R changes. |
| `tests/skills/test_spec_panel_review_loop.py` | Existing static instruction checks explicitly do not prove agent execution. Reuse its distinction between text coverage and executable integration. |
| `tests/review/` fixtures and existing panel/finding/ledger tests | Reuse deterministic fixture patterns for the smallest new cross-caller check. |
| `tests/cli/reflect/test_panel_contract_lint.py` | RP-1 #1055 already added the contract-version example test, so its availability is no longer conditional. |
| `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` | Earlier baseline: 1325 passed, 1 skipped, 38 verdict tests at its recorded commit. A comparison record, not fresh gate results for this claim. |
| #1002 / #1068 (RP-5) | Shared grading acceptance includes four v1/v2 boundary rules: anchor/citations, prior rows, empty coverage and reflect_category blocking. Final interface: Not known yet. |
| #1003 / #1070 (RP-6); #1007 / #1073 (RP-10) | Implementation dependencies for the final cross-caller test, not reasons to block planning until issue closure. |
| #992 D2-b; #1008 (RP-11) | Settled default-only workflow routing, parent AC4 non-coverage record and not-planned closure. |

**Completion evidence still required:** The new targeted test passes against the implemented dependencies; final documentation includes rollback notes; G-A runs in the issue's stated order on a current integration-based checkout with fresh output and commit SHA; the existing contract test participates; at least 38 verdict tests remain. Authorized later posting links the D2-b record, implementation PR, gate output and affected old acceptance items on #1009. PR submission targets this fork's `integration` branch through the required submit workflow. No test, lint, sync, live quality evaluation, GitHub write or PR submission ran during this read-only check.

## Analysis

- [Cross-caller source analysis, dependency limits and validation roadmap](analysis/analyze-cross-caller.md)
- [Accuracy check and claim-by-claim evidence](accuracy-check.md)

Codegraph readiness was checked once; no graph MCP lookup or Augment/auggie tools were available, so analysis used direct inspection of the fetched comparison ref. These files are local handoff inputs; repository links work on GitHub only after a separate authorized commit and push.
