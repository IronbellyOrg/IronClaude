b569293116e6fd7d32406a70a843fb5707fd7ded
family: nested-result (F1.1)
defect form: the reference cites the nested-result rule and then departs from its blocked branch without saying so
command: grep -n -E -e 'nested-result|graph:absent|E-NO-RULING|every other code' src/superclaude/skills/sc-implement-protocol/refs/unattended.md
before:
18:- `--force`: `parse` reports `stop_code` `E-NO-RULING`. Pass `--stop E-NO-RULING`. The status is `blocked` and the helper writes its own fixed question; no question file is needed.
21:`parse` itself reports only `E-NO-RULING`, `E-LEGACY` and the waiver conflict. `E-SOURCE-MISSING` and the empty-invocation, two-path and `.claude/` path `E-NO-SOURCE` cases come from Wave 0 step 3 of the skill, unchanged, not from `parse`; so a stale managed path still resolves to its `done/` package, and a re-run of finished work still ends as finished. The `E-NO-SOURCE` of an inline prompt comes from the replacement clause below, not from step 3 and not from `parse`.
126:| every other code of the STOP table | `--stop <code>` | `failed` |
130:- **Ruling halts (`E-HALT-QA`, `E-NO-RULING`).** The `blocked` and `halt` lines are written as today. The step that asks a targeted question does not run: no question is asked. The question goes in `blocked_question` through the question file (task id, unmet criterion or blocking finding, proposed acceptance, reason, cost if wrong; `Next: fix | resume` for the three ineligible halts). A `Ruling:` line is never written for any input, because it records the person's own confirmation, and a brief or a coordinator's reply is another agent's message. An eligible Ruling already in the ledger is honoured: resume row R appends the post-ruling `complete` line as today, and a task completed that way makes the run `partial`.
141:- **Nested calls.** The `sc:impact-protocol` calls at Q1 and Q6 receive `--unattended --output-dir <report-dir>/nested/impact-<n>/` in place of the ledger-directory output paths. `<n>` counts from 1 and is never reused. Read the nested `return-contract.yaml` by the nested-result rule of `~/.claude/WORKER-CONTRACT.md`; a nested `blocked`, `failed` or missing contract counts as `graph:absent`. The helper lists the nested contracts that exist in `artifacts`. Reviewers and `implement-retry-adviser` are Agent-tool subagents and get no `--unattended`. The optional managed delegates (`sc:adversarial`, `sc:reflect`) are not run; record a skip in `--unresolved-json` only when a plan asked for one.
coupled sites: the Nested calls bullet and the section 1 and 6 mentions of E-NO-RULING; plugin copy

family: stop-table (F1.2)
defect form: the closed stop table's last row hides E-NO-RULING
command: grep -n -E -e 'nested-result|graph:absent|E-NO-RULING|every other code' src/superclaude/skills/sc-implement-protocol/refs/unattended.md

family: nested-result (F2.1) command-file side
defect form: the command file's Nested invocations bullet cites the nested-result rule for the impact contract, the reference says the impact call is exempt
command: grep -n -E -e 'nested-result|graph:absent|nested contract' src/superclaude/commands/implement.md
before:
106:- **Contract.** `<report-dir>/return-contract.yaml` is written once, last and only by the helper, on every outcome that has a report directory, with the implement-specific facts in one `implement:` mapping (`staging: deferred` among them). `worker_status` is computed from the ledger, never from memory; `report_path` is the ledger and `artifacts` lists the product files, the task notes files, `codegraph.md` and the nested contracts, leaving out paths git ignores and paths outside the repository (WC-4), except that a `--plan-only` run and a refusal before any plan is read write `report_path: null` and `artifacts: []`. A killed run leaves no contract; the next Task resumes from the ledger.
110:- **Nested invocations.** The `sc:impact-protocol` calls at Q1 and Q6 receive `nested/impact-<n>/` together with `--unattended` and `--output-dir <report-dir>/nested/impact-<n>/`, `<n>` counting from 1 and never reused. Reviewers and `implement-retry-adviser` are Agent-tool subagents and get no `--unattended`; the optional delegates are not run. Each nested contract is listed in `artifacts`, also when the call failed, and is read by the nested-result rule of `~/.claude/WORKER-CONTRACT.md`.
coupled sites: src/superclaude/commands/implement.md Nested invocations bullet and plugins/superclaude/commands/implement.md copy; refs/unattended.md section 7 Nested calls bullet
