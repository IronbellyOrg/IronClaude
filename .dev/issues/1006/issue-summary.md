# Summary: #1006 [Review Panel RP-9] Shared telemetry record

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1006
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`; coordinated schema, reconciliation and compatibility tests in one telemetry area)
- Effort estimate: 12 hours
- spec-route: design — Medium with explicit acceptance criteria for new optional fields, old-record validation and the G-A gate.

## What the issue asks for

Extend the existing `review-telemetry/1` record with attributable served-model information for reviewer and grader calls, a token-accounting lane and a reconciliation check; dollar fields stay optional. Also record the finding format, parser and ledger schema used by the run (G3, added 2026-12-01), without requiring these fields in old records. Keep the shared format in review so #487 can extend it rather than invent a copy, without implementing lab or changing its spec. Existing model labels and token counts already exist and should be reused; the missing work is call-level evidence, explicit lane/reconciliation semantics and format provenance.

Start at **stage plan: plan, then implement**. No tasklist exists for #1006. The owner lifted the predecessor-close ordering rule; #1005 was closed as not planned under D6-b, and D12-a is answered. Open PRs #1071, #1070, #1068, #1067 and #1064 for #1004, #1003, #1002, #1001 and #1000 are branch-only plans/research, not merged implementation and not reasons to wait for predecessor closure.

The 12-hour estimate covers 2 hours to settle record/lane/reconciliation semantics, 4 hours for additive validation, persistence and CLI behavior if needed, 4 hours for compatibility and negative tests, and 2 hours for gates and evidence. Assumption: the change stays in the existing telemetry subsystem, within the issue's later 350-changed-line estimate, and needs neither a new proxy collector nor a database data migration. The exact field names, token-lane vocabulary and reconciliation equation are Not known yet; the plan must define them and check existing SQLite database compatibility before implementation. Re-estimate if it requires producer changes or a data migration outside the three allowed files.

## Relevant files and systems (cheatsheet)

Paths below are repository-relative. The accuracy check used fetched `origin/integration` at `ef96fe409731e7b41fad154bcd8bc71e208511c8`, not the older Coordinator source files.

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/review/telemetry.py` | Owns `review-telemetry/1`, required reviewer/model/cost groups, strict unknown-key validation, append-only JSONL, SQLite flatten/load and model-score view. New fields must be optional, validated when present and retained on persistence. |
| `src/superclaude/cli/review/telemetry_cmd.py` | Existing `taskvars`, `append`, `load` commands. Append already accepts supplied JSON; change only if the chosen reconciliation/reporting behavior needs it. No reconciliation command exists today. |
| `tests/review/test_review_telemetry.py` | Required-key test remains at line 111 on the fetched ref; reviewer/outcome fixtures cover legacy records, append-only storage, idempotent loading, score arithmetic, supersession and stratum separation. Add paired new/legacy cases and invalid-proof/reconciliation cases. |
| `docs/reference/model-aliases.md` | Read-only evidence rules: resolved labels do not prove the backend model; unknown attribution must stay unknown; do not pair concurrent proxy lines by proximity. |
| `docs/reference/review-panel-callers.md` | Merged RP-2 reference for caller paths and the distinction between telemetry, finding ledger and stoprule ledger. |
| `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` | Merged RP-1 G-A baseline: sync, lint and named pytest selection passed; no failures to excuse. |
| `tests/cli/reflect/test_panel_contract_lint.py` | RP-1's contract-version example test already exists and is included in the stated `tests/cli/reflect` G-A selection. Do not defer it as future work. |
| `.dev/research/review-panel-unify/rp-4-unification-plan.md` on `origin/ironbelly/issue-1001` | Branch-only [PR #1067](https://github.com/IronbellyOrg/IronClaude/pull/1067): port-list row 3 covers reviewer and grader model per call; Convergence assigns G3 to RP-9; stoprule transcript checking stays in stoprule. Distinguish its labelled plan decisions from settled owner cards. |
| #487; #1040; #1043 | Sibling lab consumer and future ledger/parser owners. Record the format actually used; do not implement these issues or require future formats to exist first. |
| Makefile and G-A | Preserve `make sync-dev`, `make verify-sync`, `make lint`, then the issue's broad pytest selection and at least 38 verdict tests. PRs #953 and #951 remain open; rerun baseline if they merge. Gates were inspected, not executed by this check. |

Allowed edits remain the three telemetry source/test files above. Do not change tier files, templates, reflect contract 1.9.0 stable fields, verdict expectations, Wave 4R, protected evidence folders or lab. The current 350-line figure is an estimate, not an observed diff. Keep append-only behavior, privacy constraints, old reviewer/outcome records and stratum separation intact.

Acceptance must include the focused telemetry tests, paired G3 present/absent tests, reconciliation match/mismatch/unknown cases, saved/read-back values, and the full G-A sequence from the issue. Final evidence identifies the integration commit and scoped diff. Use the existing fork-only PR route through `/sc:pr-submit --monitor 3` under the applicable approval workflow; this check performs no source edits, gate execution or GitHub writes.

## Analysis

- [Accuracy check](accuracy-check.md): stale pickup gates, existing model/token fields, current test anchors and merged/branch-only distinctions.
- [Telemetry analysis](analysis/analyze-telemetry.md): standard `/sc:analyze` pass, scope, compatibility risks and test recommendations. Codegraph MCP and Augment were unavailable; the local CLI index describes the older checkout, so the analysis used fetched-ref source inspection instead.
