# Pipeline hardening verdict (HC0 to HC5, aggregation per hardening-output-contract.md section 5.4)

| Wave | Status | One line |
|---|---|---|
| HC0 Applicability + boundary scan | PASS | applicable = true (set once); scan in hc0-boundary-scan.md |
| HC1 Runtime-entrypoint verification | N/A (rationale given) | planned witnesses only; no fix-applied run exists; a real restart is the owner's decision |
| HC2 Contract enumeration | PASS | 13 rows classified, sibling sweep done; Coder repo only partly read (stated) |
| HC3 Unmask and sweep | N/A (rationale given) | K_true 3, K_swept 0; fixtures are carried into the implementation |
| HC4 Effective-input proof | N/A (rationale given) | no indirect review selector in the change |
| HC5 Off-path reviewer | FAIL | decision `required` (CLI invokes a subprocess, persisted state affects resume, a fake Orca would substitute for runtime I/O, sibling evaluators diverge); the required off-path review is not yet performed or validly waived |

## Output fields
- pipeline_hardening_applicable: true
- off_path_review_decision: required (HC5 status FAIL until a person runs the off-path review of the implemented change: `/sc:reflect --mode post`, plus the owner's real restart check)
- waiver_status: latched (the mandatory runtime probe of HC1 is absent; one-way)
- backtest_status: not_run
- known_escapes_caught: [] (no passing wave or card would catch E1 to E5; none claimed)
- runtime_entrypoint_card_path: /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/hardening/runtime-entrypoint-card.md
- contract_ledger_path: /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/hardening/contract-ledger.md
- unmask_sweep_path: /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/hardening/unmask-sweep.md
- effective_input_card_path: /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/hardening/effective-input-card.md

## Aggregation
Truth-table row 2 fires first (HC5 is FAIL): **pipeline_hardening_verdict = blocked**. Report language: `NOT PROVEN — failed hardening wave: HC5`. Row 3 also applies (latched waiver with a mandatory probe absent): `NOT PROVEN — mandatory runtime proof waived or absent`. A downstream stage may append findings but may not turn this into `pass`/`success`; a plan built from this report is handed off as `success_with_hardening_blocker`.

Meaning in plain words: nothing has been built yet, so the invariant has not been proven at the real boundary (a real restart). The implementation plan must carry the HC1 witnesses, the HC3 fixtures and the off-path review as acceptance work.
