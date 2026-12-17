# Pipeline Hardening Closure (Wave 4.5), issue 1147

## HC0: applicability, boundary scan, mechanism

`pipeline_hardening_applicable = true`.

| boundary_type | producer / transformers / consumer | evidence_source | risk | decision | rationale |
|---|---|---|---|---|---|
| gate-status-enum | producer `remediate.py mark` writes `review_verdict: FAIL` and `open_blockers`; transformer Wave 5 contract merge; consumers: `/sc:implement`, reflect plan handoff, claim locator; missing consumer: the publish chain | `remediate.py:557-607`, `refs/return-contract.md:25-26,45`, `managed-workspace.md:10`, `launch-prompt.md:46-53` | A verdict that exists in a contract can be unread at the step that publishes (the incident) | applicable | The FAIL verdict gates implement but not commit, push or PR |
| persisted-state | the contract file under `.dev/tasks/to-do/<id>/`, edited as text by `mark`, `place`, `archive` | `remediate.py:224-270`, QE card parser shapes | A text-edited contract has inline and block lists, stale `finding_counts`, nested reflect contracts | applicable | A gate reading it must parse those shapes or fail closed |
| sibling-pipeline | launch-prompt submit block, coordinator-relayed orders, `/sc:pr-submit`, L2 pre-push hook, reflect `--remediate` handoff | tier1-observation.md; `remediation-handoff.md:74,82,145` | Three publish entry points with no shared check; the reflect handoff already fails closed on FAIL | applicable | One sibling (reflect) honours the contract, the publish siblings do not |

Mechanism statement (feature-agnostic): a result recorded by an earlier stage in a persisted contract is honoured by the stage that consumes it for execution but not by the stages that publish its output, so a proof of "reviewed" (a verdict) can be substituted by an adjacent proof ("the plan was disclosed as FAIL in the PR text") while the real boundary (publication) is never checked.

Candidate `known_escapes_caught`: none earned (see anti-inflation below).

## HC1: runtime-entrypoint verification, status FAIL (NOT PROVEN)

Card: `runtime-entrypoint-card.md`. producer: `mark --review-fail`; transformers: Wave 5 contract merge, worker's commit step; consumer/evaluator: the publish chain (`git push` then `/sc:pr-submit`); boundary crossed: persisted-state to publication; replay_command: none exists for a fix because no fix is built; production_boundary_reach_proof (for the unfixed behaviour): the two worker transcripts show the production boundary was reached (881 L1544 to L1588 and 706 L5361 to L5444: real pushes and real PRs 1129 and 1137); forbidden_interpretation: "FAIL plan is publishable"; negative witness: historical log (accepted substitute class), the transcripts above show the forbidden interpretation accepted; positive witness: absent (no gate built). Per FR-4 a green HC1 needs both, so HC1 is FAIL until the gate is built and run through the real entrypoints (the launch-prompt step and `/sc:pr-submit` Wave 0).

## HC2: contract enumeration, status PASS

Ledger: `contract-ledger.md`. Zero unclassified live consumers; the sibling sweep covered every implementation found by Grep over `src/` and `tests/` for `review_verdict|open_blockers` (9 files in `src/`, 2 in `tests/`) and the publish-path components found in the transcripts.

## HC3: unmask-and-sweep, status N/A with rationale

Rationale: HC3 tests a heuristic classifier over generated artifacts after a fix. The proposed gate's text parser is a hard-fatal heuristic over contract text, but it does not exist yet, so there is nothing to sweep. Its positive, near-miss and full-artifact fixtures are pre-registered as cases A1 to A22 of the quality-engineer card (stale counts, nested reflect contracts, quotes, case, unknown value, duplicated key) and must be run when it is built; severity per consumer is HALT (refuse the push or PR). Card: `unmask-sweep.md`.

## HC4: effective-input proof, status N/A with rationale

Rationale: the escape is not an indirect review selector choosing a surface. The review ran on the plan text it was given. Card: `effective-input.md`. One related gap is recorded there: the verdict is not bound to the plan text it reviewed (706 edited the plan text after its review in commit c3baea944 without a new `/sc:reflect` run), which the gate would not catch; it is listed as an open point, not a wave failure.

## HC5: off-path reviewer rule

`off_path_review_decision = required` (a gate that controls HALT of a push; a persisted contract affects resume; heuristic parsing in a hard gate). The independent reviews so far (three specialists, calibrators, the debate, the validator) reviewed the diagnosis and the proposal, not a built gate and its effective-input proof. Not performed and not waived: HC5 status FAIL (decision-to-status mapping), `waiver_status = none`.

## Verdict aggregation (truth table 5.4)

Row 2 (any HC1-HC5 status is FAIL) matches first: `pipeline_hardening_verdict = blocked`. Report language: `NOT PROVEN — failed hardening wave: HC1 (runtime entrypoint, no positive witness) and HC5 (off-path review required, not performed)`. `waiver_status = none`. `backtest_status = not_run`. Anti-inflation: `known_escapes_caught = []` (no passing wave or card exists that would catch any of E1 to E5 for this issue). The `blocked` verdict is the correct state for a proposal that has not been built; it does not make the diagnosis report `blocked` (only `blocked-on-authorization` does).

Paths: runtime_entrypoint_card_path = /home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/troubleshoot/bug-worker-sessions-pushed-plan-packages-20261203140000/runtime-entrypoint-card.md; contract_ledger_path = .../contract-ledger.md; unmask_sweep_path = .../unmask-sweep.md; effective_input_card_path = .../effective-input.md.
