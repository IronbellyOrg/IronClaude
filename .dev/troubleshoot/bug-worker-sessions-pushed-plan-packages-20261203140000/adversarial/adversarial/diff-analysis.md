# Diff Analysis: fix proposal Comparison (FAIL-plan publication, issue 1147)

## Metadata
- Generated: 2026-12-03T15:11:03Z
- Variants compared: 2 (V1 = fix-1.md "FAIL means stop", V2 = fix-2.md "shared read-only gate")
- Total differences found: 27 (convergence denominator 21 = S 3 + C 9 + X 4 + A 5; U 6 are tracked separately)
- Categories: structural (3), content (9), contradictions (4), unique (6), shared assumptions (5: UNSTATED 3, STATED 1, CONTRADICTED 1)
- Focus areas: correctness, risk, test-coverage
- Evidence base read: tier1-observation.md, tier2-root-cause-analyst-hypothesis.md, tier2-quality-engineer-hypothesis.md, tier2-system-architect-hypothesis.md, doc-context.md, candidate-fixes.md (all under the troubleshoot directory), plus remediation.md:25-35 and :80-95, WORKER-CONTRACT.md:23 and :299-302, launch-prompt.md:44-53, remediate.py route() at lines 62-83 (read this turn). The current route() has no >6 clamp.
- Taxonomy tag in the Level column: L1 surface, L2 structural, L3 state-mechanics (priority L3 > L2 > L1).

## Structural Differences

| # | Area | V1 (fix-1.md) | V2 (fix-2.md) | Level | Severity |
|---|------|---------------|---------------|-------|----------|
| S-001 | Scope of "Proposed change" | One rule paragraph plus 3 text files plus a small `route()` edit; no new script | Numbered gate spec (4 items), 4 call sites, route rule, owner exception; new subcommand plus `fsm.py` helper | L2 | Medium |
| S-002 | Number and placement of enforcement points | 3 text sites (remediation.md, launch-prompt submit block, WORKER-CONTRACT) plus order wording | Script called from submit block, `/sc:pr-submit` Wave 0, grant text, order wording; pre-push hook explicitly excluded | L2 | Medium |
| S-003 | Document headings | Problem, Proposed change, Evidence, Risks, Test plan, Constraints (39 lines) | Same headings (41 lines) | L1 | Low |

## Content Differences

| # | Topic | V1 Approach | V2 Approach | Level | Severity |
|---|-------|-------------|-------------|-------|----------|
| C-001 | Enforcement mechanism | A stated rule only; worker reads its contract and stops | Read-only `remediate.py gate`, one parser for every caller, plus text layers | L2 | High |
| C-002 | Contract parsing semantics | Unspecified ("carries `review_verdict: FAIL` or a non-empty `open_blockers`") | Fail-closed: top-level keys only, `artifacts/` never read, touched ids only, deleted paths skipped, duplicate key / symlink / scalar blockers refused, `finding_counts` never read | L3 | High |
| C-003 | Route rule: ordering, loop bound, end at cap | >6 always regenerates "even when forced or already regenerated"; no counter, no cap, nothing said at the cap | >6 first, ahead of forced and ahead of already-regenerated; bounded by a counter that `mark` and `place` carry forward; cap value an owner decision; at cap run ends `blocked`, nothing published | L3 | High |
| C-004 | Owner's explicit exception | "An order that says in its own words to publish a failed plan" | The person types the run line in their own session; no flag an agent can type | L3 | High |
| C-005 | `/sc:pr-submit` coverage and the pre-push hook | No change to pr-submit; hook not discussed | Wave 0 calls `plan_gate_ok` before `gh pr create`; hook out of first release (cannot read plan files under its rules; template change forces re-claim) | L2 | Medium |
| C-006 | What a stopped worker does | Writes `.dev/issues/<N>/result.md` outcome `partial` with blocker ids, ends with `DECISION NEEDED:`, stops | Outcome `blocked`, no commit, no push; gate prints JSON and exits 1 with `E-PLAN-REVIEW-FAIL` or `E-PLAN-CONTRACT` | L2 | Medium |
| C-007 | Test plan | Launch-prompt rendering/text pin tests; route cases (7,0,0), (10,0,0) with forced and prior flags; behaviour needs a live run | `test_plan_gate.py` 22-case matrix, route cases plus counter carry-forward through `place`, launch-prompt gate-before-commit test, `plan_gate_ok` fail-closed test | L2 | Medium |
| C-008 | Evidence presentation | One calibrated card (0.67) | Three cards (0.58, 0.30, 0.30) plus file:line list for hook and pr-submit | L1 | Low |
| C-009 | Risk disclosure | Text can be skipped under context pressure; relayed order without the line unprotected | Odd contract shape blocks a push; gate trusts a worker-written contract; Wave 0 runs after an earlier push; Wave 0 skippable if `fsm.py` is prose-only | L2 | Medium |

## Contradictions

| # | Point of Conflict | V1 Position | V2 Position | Level | Impact |
|---|-------------------|-------------|-------------|-------|--------|
| X-001 | "No script" vs "gate" inside V1 | Title and body: "no new script" | V1's own re-frame paragraph (shared text, line 39): "the fix is a new rule plus a gate, not a bug"; V1 also needs the worker to read a contract with no stated parser | L2 | Medium |
| X-002 | Route rule vs the constraints each variant says it honours | Constraint list keeps `remediation.md:84` ("a regenerate runs at most once per run; a second is `escalate`") yet the route rule makes >6 regenerate "even after already regenerated"; `remediation.md:31` says a forced `regenerate` with `--regenerated-already` still gives `escalate` | Same conflict: clamp ahead of forced and ahead of already-regenerated contradicts `:84` and `:31` | L3 | High |
| X-003 | Owner exception vs the grant and the gate | Exception is free text in an order; WORKER-CONTRACT.md:301 says orders are relayed by the coordinator and "a worker or the coordinator never types the run line"; any order wording that says "open a PR" can be read as opt-in (881 L1828 order asked to open a PR with no review condition, tier1-observation.md) | Exception is the person's own session, but Wave 0 and the submit block both refuse unconditionally, so the person has no gate-honouring path; the system-architect card proposes a head-bound approval record, which needs a coordinator-written record that line 301 does not allow without amendment | L3 | High |
| X-004 | "Stop" channel for a worker with no user | `remediation.md:84` says "report to the user"; V1 redefines it as `result.md` + `DECISION NEEDED:` | V2 says outcome `blocked` and does not say how the block is reported | L2 | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | V1 | Defines what "stop and report" means for a launched worker (`result.md` outcome `partial`, blocker ids, `DECISION NEEDED:` line) in `remediation.md` | High |
| U-002 | V2 | Parser hardening from real shapes: top-level only, nested `artifacts/` contracts excluded, stale `finding_counts` ignored, touched ids only, deleted paths skipped (quality-engineer card, cases A12-A18) | High |
| U-003 | V2 | `/sc:pr-submit` Wave 0 `plan_gate_ok` as the one place every path converges, and the reasoned deferral of the pre-push hook (system-architect card) | Medium |
| U-004 | V2 | Regeneration counter carried forward by `mark` and `place`, because `place` writes a fresh contract with no counter (remediate.py:683 per quality-engineer card) | High |
| U-005 | V2 | 22-case test matrix across four test files | High |
| U-006 | V1 | Preserves the owner-requested "publish a FAIL plan for review" flow (881 L1828: the owner merged 1129 and then ordered a revision; root-cause-analyst caution) | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Level | Impact | Status |
|-------|-----------|------------------|----------------|-------|--------|--------|
| A-001 | The worker-written `return-contract.yaml` (`mark --review-fail`) is current and true at publish time | Both key the stop on `review_verdict` and `open_blockers` | UNSTATED in V1, STATED in V2 risks ("trusts a contract the worker writes") | L3 | High | Promoted |
| A-002 | A package with no `review_verdict` and no `open_blockers` is safe to publish (absence passes), including a freshly placed package with no verdict yet | Both stop only on FAIL or blockers | UNSTATED (quality-engineer case A22 notes the hole) | L3 | Medium | Promoted |
| A-003 | The coordinator's order wording ("if the plan review fails, stop and report") will be added and followed; the template location is not known | Both list order wording as a layer | UNSTATED (root-cause-analyst: "where that template lives is not observed"; system-architect: "template wording is untested") | L2 | Medium | Promoted |
| A-004 | The worker reads the named text sites at the moment it pushes (context pressure does not skip them) | Both rely on text layers | STATED (both Risks sections) | L2 | Medium | Not promoted |
| A-005 | Clamping >6 ahead of already-regenerated cannot create an unbounded loop | V1 states the clamp with no bound; V2 adds a counter | CONTRADICTED for V1: doc-context.md says the workflow plan check was designed as a pass that cannot loop; tier1-observation.md item 5 shows the once-per-run flag already resets across runs (881 L2707, L3138) | L3 | High | Promoted |

## Summary
- Total structural differences: 3
- Total content differences: 9
- Total contradictions: 4
- Total unique contributions: 6
- Total shared assumptions surfaced: 5 (UNSTATED: 3, STATED: 1, CONTRADICTED: 1)
- Highest-severity items: C-001, C-002, C-003, C-004, X-002, X-003, A-001, A-005
- Taxonomy coverage of the 21 convergence points: L1 = 2 (S-003, C-008); L2 = 11 (S-001, S-002, C-001, C-005, C-006, C-007, C-009, X-001, X-004, A-003, A-004); L3 = 8 (C-002, C-003, C-004, X-002, X-003, A-001, A-002, A-005). Total 21.
- Similarity check: differences are well above 10%; debate is not skipped.
