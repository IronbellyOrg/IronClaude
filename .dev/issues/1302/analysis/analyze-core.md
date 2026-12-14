# Code analysis: WC-18 peer coordinator wording

## Scope and grounding

Standard `/sc:analyze` pass, without a depth override, following the installed command's Discover, Scan, Evaluate, Recommend and Report flow. Main target: `src/superclaude/core`; bounded inspection of the two WC-18 clauses, their plugin mirror, two test files and merged peer evidence. Baseline: fetched `origin/integration`, commit `842234ac71128c71f59fb5c4110ffa6281ca3cc9`, on 2026-12-12 UTC. The Coordinator checkout itself lags this baseline, so conclusions use Git object contents and merge diffs, not local source as a substitute.

Codegraph: index_state=fresh, checked_at=2026-12-12T01:19:50Z; degraded: graph:unlisted

Access was CLI readiness only (version 1.6.2); no codegraph lookup MCP or Augment/auggie tool was available in this worker's tool list. The local graph describes the checkout, not fetched integration. Analysis therefore continued with Git revision-aware text search/show/diff, plus Glob, Grep and Read of the captured source. No indexing or source mutation was performed. The issue-protocol templates contain no separately named analysis template; this file follows the output fields of the installed analyze command.

## Severity-rated findings

### Medium — Mandatory discovery route remains stronger than its evidence

`src/superclaude/core/WORKER-CONTRACT.md:391`, `src/superclaude/core/HOW-WE-WORK.md:387` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:387` still require listing through Orca or ListAgents and finding the open peer coordinator. The merged index explicitly judges this a route stated before its check (`docs/designs/peer-coordinator-checks.md:84-86`). PCC-D-R1 is still inconclusive; the reported successful samples are limited and do not establish reliable coordinator identification.

Impact: a coordinator can read a required route as reliable even when the identity or project association cannot be established. This is a guidance inconsistency, not a reproduced runtime failure. Recommendation: remove the asserted listing means/reliable discovery outcome while preserving the read-only peer-first intent and a conservative human fallback when the peer cannot be established. Do not promote the limited Orca samples to a general guarantee.

### Low — The filing's pending-evidence prerequisite and exact locations are stale

#1303 merged the six evidence documents, and #1091 is closed. The two contract test literals are now at `tests/skills/test_worker_contract.py:730,789`; the filing's 729/788 point to structure, not the strings. #1307's contract/test edits concern terminal settlement and do not fix WC-18 or cause this one-line discrepancy: the same pin locations existed in its first-parent base. The guide pins remain at `tests/core/test_how_we_work_routing_table.py:1005,1018`.

Recommendation: plan from the merged evidence and current integration, preserving the unrelated #1307 changes. There is no remaining wait-for-merge prerequisite.

### Low — Reply-wait clarification must not invent a timeout or general wake-up rule

`src/superclaude/core/WORKER-CONTRACT.md:395,398` and both guide copies at 391-392 already avoid a fixed duration. The index classifies the wait phrase as open/example wording, unlike discovery (`docs/designs/peer-coordinator-checks.md:87`). Later R2/R3 observations cover an idle receiver and a foreground shell command, not a coordinator inside an Orca wait or Monitor. They do not establish a reply deadline; some replies can also be held by receiver controls.

Recommendation: retain #1302's request to reword the wait clause but frame it as an evidence-limit clarification. Do not silently drop it just because the index's explicit follow-up singles out discovery. No fixed number, instant wake-up promise or permission-mode promise should be introduced.

## Code quality metrics

- Three rule surfaces, with two target clauses each: six occurrences.
- Four literal pins in two test files: all four still preserve the old text.
- Five explicitly allowed implementation files; six merged evidence documents supply context, not required edits.
- Contract tests check individual phrase deletion and MUST-to-may weakening; guide tests likewise check missing clauses and weakening. Updating the existing phrase entries preserves those checks.
- A contract test also requires source/plugin guide byte equality. Do not update only the contract or only one guide surface.
- Executed tests, lint and sync gates in this pass: zero. No runtime or performance metrics measured.

## Security vulnerabilities

No new vulnerability was established by this bounded static pass. Confidentiality, identity checks, peer-message-as-data, receiving-side refusal and unchanged project supervision are constraints to preserve, not new controls to design. No security-policy relaxation is requested. The explicit no-command/no-duration/no-wakeup/no-permission disclaimer should remain consistent across all three copies.

## Performance issues

Not known yet. This is a text-and-test correction, not a messaging or scheduling implementation; no performance change is proposed or measured.

## Recommendations

1. Use the merged index and latest dated records to choose conservative replacement wording for both clauses. The index's citation interface at `docs/designs/peer-coordinator-checks.md:216-218` excludes every finding in an inconclusive record as a basis for asserted behaviour. Avoid adding any such behavioural claim, rather than treating issue closure as evidence that the checks passed.
2. Change both clauses in the contract and source guide, copy the source guide exactly to its plugin mirror, and update the four existing literal entries in the same change. Keep all other safeguards, MUST requirements, disclaimer text and #1307 changes intact. No new helper or runtime code is needed.
3. Validation plan, not run here: change an existing focused assertion to demand the correction and demonstrate failure with the old rule text, then success with the corrected text. Run the two named test files in full, including deletion/weakening tests and guide mirror equality. Run the full regression suite, lint and dev-copy sync validation; report actual failures without reclassifying them as passes. Review the final diff for only the five allowed tracked files and no installed/dev-mirror staging.
4. Do not repeat #1091's live probes. Assumption: a complete conservative wording correction fits the five allowed files and 4 hours including validation/review. A demand for a newly proven listing route or timeout requires separately scoped work, not an unsupported assertion here.

## Validation and limits

Read-only GitHub calls read #1302's body/comments, #1091's state and merged PR scopes. Integration source, exact pins, merge ancestry and relevant #1303/#1307 deltas were inspected. No source change, test execution, lint/sync execution, live peer message, staging, commit, checkout or GitHub write occurred. The historical regression results in #1091's index are not a current green gate for this fix. Exact replacement wording and current test outcomes are Not known yet; the proposed validation plan is not an approval to implement it.
