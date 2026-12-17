cb8e63bbf4f72c0584d865ffe6188e77893f3e10
family: gate-plan-only-exemption (F1.1)
defect form: the Gates bullet states the gate rule without the --plan-only exemption
command: grep -n -E -e 'required unless|Without a passing report|report_path|artifacts lists|every invocation' src/superclaude/commands/implement.md
before:
106:- **Contract.** `<report-dir>/return-contract.yaml` is written once, last and only by the helper, on every outcome that has a report directory, with the implement-specific facts in one `implement:` mapping (`staging: deferred` among them). `worker_status` is computed from the ledger, never from memory; `report_path` is the ledger; `artifacts` lists the product files, the task notes files, `codegraph.md` and the nested contracts, and leaves out paths git ignores and paths outside the repository (WC-4). A killed run leaves no contract; the next Task resumes from the ledger.
109:- **Gates.** The plan-review gate runs before any ledger or product write, on every invocation: `--plan-review <report>` must be the final report of the review panel on this plan, with verdict PASS and no blocking finding, bound to the plan's current text. Without a passing report the run stops with `E-PLAN-NOT-REVIEWED` (`failed`, or `blocked` when the panel's last verdict was FAIL), builds nothing and never runs or grades a review itself. `--plan-only` runs the same checks and builds nothing. `--waive-plan-review` replaces the report only when the coordinator passes it in the brief after the owner approved the waiver for that issue; it is never given together with `--plan-review`, and a run that finishes under it ends `partial`. Every other point where the protocol would ask a person resolves as a documented default or as `blocked`, with the question in `blocked_question`, never as a question to a person; every blocked outcome is reported, whatever the brief's blocked-gate policy says. The run never writes a `Ruling:` line. The N>=20 notice, the optional auggie call and the one codegraph check never stop it.
coupled sites: the Options row for --plan-review, the Gates bullet, the Contract bullet of the same section; plugins/superclaude/commands/implement.md copy

family: contract-report-path (F1.2)
defect form: the Contract bullet states report_path and artifacts without the plan-only and pre-plan exceptions
command: grep -n -E -e 'required unless|Without a passing report|report_path|artifacts lists|every invocation' src/superclaude/commands/implement.md
coupled sites: the Contract bullet, the Usage and Behavioral Flow step 4 text that prints the contract path
