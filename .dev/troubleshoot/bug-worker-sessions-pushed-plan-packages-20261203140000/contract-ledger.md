# HC2 Contract Ledger: `review_verdict: FAIL` and `open_blockers` in a plan package contract

Discovery: Grep over `src/` and `tests/` for `review_verdict|open_blockers` (9 files and 21 hits in `src/`; 2 files and 16 hits in `tests/`), plus the publish-path components found in the transcripts. Sibling sweep: every implementation that consumes the token is a row; the publish-path components that do not consume it are rows too.

| contract_token | role | component_path | discovery_method | classification |
|---|---|---|---|---|
| review_verdict / open_blockers | producer | `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (`mark`, lines 557-607) | exact grep, read | classified |
| same | transformer (contract merge keeps the lines) | `sc-workflow-protocol/SKILL.md:109`, `refs/return-contract.md:25-26, 45` | exact grep, read | classified |
| same | documentation of the producer | `src/superclaude/commands/workflow.md:95` (unattended escalate ends `partial`, last package keeps FAIL) | exact grep, read | classified |
| same | consumer (refuses) | `sc-implement-protocol/refs/managed-workspace.md:10`, `SKILL.md:47` (`E-MANAGED-REVIEW-FAIL`, before any write) | exact grep, read | classified |
| same | consumer (fails closed) | `sc-reflect-protocol/refs/remediation-handoff.md:74, 82` (FAIL is a blocker: no `remediation_plan_path`, surface `open_blockers`) | exact grep, read | classified |
| same | consumer (fails closed via the implement refusal) | `remediation-handoff.md:145` (`superclaude reflect run --fix` wrapper; non-zero apply rc handled fail-closed) | exact grep, read | classified |
| same | consumer (skips) | `sc-issue-protocol/refs/claim.md:117` (tasklist locator ignores a package whose contract says FAIL) | exact grep, read | classified |
| same | test consumers | `tests/skills/test_workflow_remediation.py` (13 hits), `tests/skills/test_issue_protocol.py` (3 hits) | exact grep | classified (tests of the producer and of the locator) |
| same | publish path, NOT a consumer (the gap) | `sc-issue-protocol/templates/launch-prompt.md:46-53` submit block; `sc-pr-submit-protocol/SKILL.md` (0 matches, validator-confirmed across 23 files); `src/superclaude/hooks/scripts/launch-level-pre-push.sh:17`; coordinator-relayed order text | exact grep (0 hits), transcripts | classified as gap: reads nothing, publishes |
| same | dead/legacy | none found | sibling scan | n/a |

Unclassified live consumers: 0. Row count 11 (at least the consumer count found by Grep, 7 non-test consumer or producer files plus the publish-path rows). The sibling pipeline that already fails closed (reflect handoff, implement) shows the pattern the publish chain lacks.

Status: PASS.
