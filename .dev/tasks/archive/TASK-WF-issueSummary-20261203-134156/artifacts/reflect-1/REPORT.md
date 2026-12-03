# Reflect report: pre-execution review of the issue 774 plan

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-134156/TASK-WF-issueSummary-20261203-134156.md`
Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-134156/source.md`

```yaml
contract_version: 1.9.0
status: partial          # forced: the evidence validator dropped 2 citations
mode: pre
tier_reached: 2
confidence_calibrated: 0.81   # mean of the three reviewer-card calibrations (0.84, 0.75, 0.84); the Tier 1 card scored 0.67
citations_total: 67
citations_revalidated: 67
citations_dropped: 2
citations_inferred: 1
citation_budget_policy: full_reread   # total is above 20, but the validator re-read every row of the merged verdict
coverage_degraded: parsed-sparse
reachability_gate_ran: false          # UC-1: the reachability block does not apply
reachability_skip_reason: no-side-effect-requirements
```

## Verdict

**FAIL: 4 Blocking findings, 7 Medium, 5 Note.** The plan covers all 26 requirements of the spec, but four of its tasks would fail their own checks or leave a contradiction if executed as written. All four are fixable in the plan text. Medium and Note findings are not repaired (they never fail a review).

Why Tier 2 ran: the spec has no labelled requirement IDs (0 parsed, 26 inferred), so the parse-density guard (`coverage_degraded: parsed-sparse`) forbids a Tier 1 stop. Debate: depth quick, one round, convergence 95.45% (21 of 22 points), 3 reviewers and 3 advocates.

## Blocking findings

| # | Finding | Evidence |
|---|---------|----------|
| C-001 | Task 1 drops the lineage unit. Each L4 restart creates a new Task and worker, so "five restarts per worker" counted per Task resets on every restart and the cap is never reached. Fix: "five restarts per worker, counted across its lineage". | plan:31,34; WORKER-CONTRACT.md:81,188,196,201; source.md:11,25 |
| C-002 | Task 1 requires an edit to line 199, but its acceptance check allows hunks only in the L4 row, the budget bullet and the Never bullet. A correct execution fails its own check. Fix: allow the line 199 hunk. (2 of 3 advocates; reviewer 3 graded it a Note.) | plan:31,36; WORKER-CONTRACT.md:199; source.md:25 |
| C-008 | Task 2 edits WORKER-CONTRACT.md:463, but a test requires that line to equal the template line word for word, and `brief.py` uses it as the key it swaps at level `full-submit`. Changing 463 alone fails `test_fixed_lines_equal_the_contract_template_word_for_word`; changing the template as well breaks the no-executable-change constraint. Fix: leave 463 unchanged, put the qualifying sentence in prose beside the Full Submit variant at :468-473, and reword the acceptance check at plan:46. | WORKER-CONTRACT.md:463,468-473; tests/issue_pipeline/test_brief.py:28,275,388-408; src/superclaude/cli/issue_pipeline/brief.py:121-127; src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:26; plan:19,178 |
| C-009 | Task 1 rewrites the Never bullet at :442 to forbid only relaunching a worker "not proven dead", while keeping line 406 ("a dead agent is not relaunched and a person decides"). For claimed-issue agents the two now conflict. Fix: limit the :442 change to the restart ladder (WC-6, L4) and state that claimed-issue agents stay with the person. Caveat from the debate: 406 governs sending a stage command to an existing session and L4 creates a new Task, so this is a textual conflict whose reach is arguable. | WORKER-CONTRACT.md:406,442; plan:23,24,31 |

## Medium findings (warnings; follow-up candidates)

| # | Finding | Evidence |
|---|---------|----------|
| C-003 | Task 1 removes the string pinned at `test_worker_contract.py:443-449` (`1 per rolling 60 minutes, 2 per lineage`); Task 1 says Task 16 updates it, but Task 16 only adds assertions. Dissent: reviewer 1 graded it Blocking, because Task 16 requires `make test` to pass. | tests/skills/test_worker_contract.py:443-449; plan:37,174,178 |
| C-004 | No step fetches or rebases onto origin/integration, which source.md:38 asks for. Dissent: reviewers 1 and 2 graded it Blocking. The checkout equals the baseline today (HEAD 55ee4b49b, read with `git rev-parse` in this run), so the risk is a later change to the contract file before the executor runs. | source.md:38; plan:21 |
| C-005 | Task 16's "Depends on" list leaves out Tasks 4, 5, 7, 11, 12, 13, 14 and 15, while its closing `make test`, `make lint` and `make verify-sync` cover all of them. | plan:164,172,178 |
| C-006 | Task 6 replaces "never run live" with "live, with a minute schedule", but source.md:45 says successful current cycles were not checked. plan:85 already adds that the schedule was read on one host, so the open gap is only the unverified cycles. | plan:85,90; source.md:34,45 |
| C-007 | Task 1 does not say whether the cause classes and the same-class rule at :201 survive; a pin at `test_worker_contract.py:449` depends on the answer. | plan:31; WORKER-CONTRACT.md:201; tests/skills/test_worker_contract.py:449 |
| C-010 | The Constraints say "Documentation and docstring edits only", but Tasks 15 and 16 change Python test assertions. Dissent: reviewer 2 graded it Blocking, because the plan template says a per-task reviewer sees only the task and the Constraints. | plan:19-20,164,174; source.md:37-39 |
| C-011 | The "stops after implementation" message from `claim.md:191` also appears at `sc-issue-claim-pipeline-flag.md:162`; Task 15 narrows only claim.md and Task 8 does not list line 162. | src/superclaude/skills/sc-issue-protocol/refs/claim.md:191; docs/designs/sc-issue-claim-pipeline-flag.md:162; plan:102,164 |

## Notes

| # | Finding | Evidence |
|---|---------|----------|
| C-012 | Task 14 quotes "acceptance pending"; lines 759 and 772 say "awaits your acceptance"; line 801 holds the retry-testing wording. | docs/designs/issue-watcher-setup.md:759,772,801; plan:154,158 |
| C-013 | The plugin-copy parity test already exists. | tests/commands/test_routing_plugin_parity.py:38; plan:174 |
| C-014 | Task 11 asks to check lines 105-106 without an acceptance criterion. [INFERRED] Task 12's "changes only those lines" may conflict with the issue 772 overlap prose; the validator could not confirm where that text goes. | plan:130-142 |
| C-015 | plan:43 attaches the phrase "performs every outward action" (WORKER-CONTRACT.md:77) to line 463, which actually reads "Outward actions: none; the coordinator performs every push, PR, comment, install and paid run." | plan:43,46; WORKER-CONTRACT.md:77,463,468-472 |
| C-016 | The coverage matrix has no row for the end-of-work restart boundary (source.md:45); the plan covers it in Constraints. | source.md:45; plan:25 |

## Evidence-validator result

The validator re-read all 67 citations of the merged verdict (and the grounded observations of the Tier 1 card) and dropped 2, which forces `status: partial`:

- C-006: the suggested replacement wording presented the one-host qualifier as new, but plan:85 already has it. The suggestion is dropped; the finding is narrowed to the unverified cycles.
- C-009: `WORKER-CONTRACT.md:416` concerns the adoption row, not relaunching a dead agent, so it does not support the claim. It is dropped from the evidence.

Corrected without a drop: C-014 (now tagged [INFERRED]) and C-015 (the phrase is attributed to line 77). Not checked by the validator: the 26 inferred-requirement quotes below; the orchestrator compared them with source.md. The HEAD claim was checked with `git rev-parse` in this run (55ee4b49b3ad9f9fe0f9a6f6cbd689503b652ba6).

## Inferred requirements (Pass 2)

Match method: hand-applied containment against the task text (the deterministic matcher was not scripted in this run).

| INF id | Verbatim quote | Citation | Match result |
|--------|----------------|----------|--------------|
| INF-001 | positive Orca proof for restarting a dead worker, no hourly cap, five restarts per worker, sleeping is not dead, and a stalled live worker waits for a person | source.md:11 | Task 1 |
| INF-002 | without changing executable behavior or replacing R38 | source.md:11 | Constraints, Tasks 10, 11 |
| INF-003 | Keep the historical backlog rows with a supersession note | source.md:11 | Task 11 |
| INF-004 | clarify chat yes and closeout approval | source.md:11 | Tasks 11, 12 |
| INF-005 | record approvers-file-only and the accepted runbook risk | source.md:11 | Task 12 |
| INF-006 | the accepted runbook risk | source.md:11 | Task 14 |
| INF-007 | preserve that work and the newer Full Submit exception | source.md:11 | Constraints, Tasks 2, 3 |
| INF-008 | Remaining stale live-status header, five-minute cadence, approval-label terminology, person-opened role and unconditional None flow. | source.md:19 | Task 6 |
| INF-009 | Explain organization issue field plus internal pseudo-label representation, not a new event model. | source.md:21 | Task 10 |
| INF-010 | None-only baseline and approval-label descriptions need current qualification or explicit dating. | source.md:22 | Task 7 |
| INF-011 | Align with person-or-script origin and existing permission rules. | source.md:23 | Task 4 |
| INF-012 | Guide and plugin copy are identical at the baseline; retain alignment. | source.md:24 | Task 3 |
| INF-013 | Apply S12's five-per-worker/no-hourly-limit clarification, sleeping/dead distinction and live-stall person gate, preserving WC-6. | source.md:25 | Task 1 |
| INF-014 | Keep its ordinary-worker prohibition and distinguish the Full Submit variant. | source.md:26 | Task 2 (see C-008) |
| INF-015 | Preserve #1131 ack screen check, #1134 WC-21, #1130 separate Status/relaunch rule and #1133 hand-back rounds/stops. | source.md:27 | Constraints, Task 1 |
| INF-016 | Qualify current prose or explicitly date research quotations. | source.md:28 | Task 5 |
| INF-017 | Amend or date them; preserve conditional None rules. | source.md:29 | Task 8 |
| INF-018 | Remaining watcher-always-None statements. | source.md:30 | Task 9 |
| INF-019 | Keep R9/R17/R19/R25 with the owner-selected one-line supersession note. | source.md:32 | Task 11 |
| INF-020 | Replace pending approver choice with approvers file only | source.md:33 | Task 12 |
| INF-021 | Qualify Nothing manual and update the old five-minute example. | source.md:34 | Task 13 |
| INF-022 | Restrict any edit to the acceptance note and ownership link. | source.md:35 | Task 14 |
| INF-023 | Reconcile narrowly if included; preserve new shared Full/manual-watcher checks. | source.md:37 | Task 15 (see C-011) |
| INF-024 | Future validation: focused issue-protocol and contract text tests, relevant issue-pipeline tests, full suite, lint, sync-dev and verify-sync. | source.md:39 | Tasks 3, 10, 15, 16 |
| INF-025 | Fixtures, cron changes and #717 W15 rewrite are excluded. | source.md:39 | Constraints |
| INF-026 | Re-read latest integration before implementing this shared-file change. | source.md:38 | partial: Constraints say re-read each line, not re-fetch (C-004) |

`coverage_pct` (parsed): null (0 parsed IDs). `coverage_pct_union`: 25 of 26 = 0.9615 (the partial INF-026 is counted as unmatched). `unmapped_requirements_union`: INF-026 (partial).

## Telemetry and limits

- Reviewers: sonnet (analyzer), haiku (qa), opus (refactorer) were requested. The harness reported different identities: reviewer 2 stated it could not verify the haiku class and reviewer 3 reported `claude-gw-tier1a`. `identity_source: requested-pinned`, `identity_mismatch_suspected: true`; no claim of verified model independence is made.
- Executor class: unknown (`executor_class_source: unknown`), so the anti-self-confirmation guarantee is weakened.
- Calibration: per-card scores 0.84 (reviewer 1), 0.75 (reviewer 2), 0.84 (reviewer 3), Tier 1 card 0.67. All three calibrators ran on the sonnet class, which is also a reviewer class (`calibrator_diversity: degraded`).
- Debate: depth quick, so Round 2, the invariant probe (Round 2.5) and Round 3 were skipped. Steps 1, 3 and 4 of the adversarial pipeline were run by the orchestrating session, with a reduced scoring rubric recorded in `adversarial/adversarial/base-selection.md`; advocates and the merge executor were agents.
- Codegraph: `index_state=fresh` with 108173 unresolved references from an interrupted index run (`graph:degraded`); the review was prose-only and used Read, Grep and Glob.
- No tests were run. Every claim that a test fails or passes comes from reading the test sources.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 67` = 0.01

## Recommendations

### Recommendation R-001: Fix Task 1 (restart cap, acceptance check, Never bullet)

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261203-134156/TASK-WF-issueSummary-20261203-134156.md (Task 1, lines 29-37)
- **Change:** Say "five restarts per worker, counted across its lineage (line 188)"; add line 199 to the allowed hunks of the third acceptance bullet; limit the Never-bullet change to the restart ladder (WC-6, L4) and state that claimed-issue agents (line 406) stay with the person.
- **Verifier:** Re-read Task 1 and grep it for "lineage", "199" and "406"; re-run `/sc:reflect --mode pre` and confirm C-001, C-002 and C-009 are gone.
- **Linked deviation(s):** C-001, C-002, C-009
- **Priority:** P0

### Recommendation R-002: Fix Task 2 so line 463 stays byte-identical

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261203-134156/TASK-WF-issueSummary-20261203-134156.md (Task 2, lines 39-48)
- **Change:** Leave WORKER-CONTRACT.md:463 unchanged, add the Full Submit qualification as prose beside lines 468-473, and reword the first acceptance bullet to say line 463 is unchanged and `uv run pytest tests/issue_pipeline/test_brief.py -q` still passes.
- **Verifier:** `uv run pytest tests/issue_pipeline/test_brief.py -q` after the future edit; re-run `/sc:reflect --mode pre` and confirm C-008 is gone.
- **Linked deviation(s):** C-008, C-015
- **Priority:** P0

### Recommendation R-003: Close the test and freshness gaps in the Constraints and Task 16

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261203-134156/TASK-WF-issueSummary-20261203-134156.md (Constraints, Task 16)
- **Change:** Add a Constraints line that test-only edits are allowed for Tasks 15 and 16; add a step to fetch origin/integration and compare it with the baseline before the Phase 1 edits; make Task 16 replace the pin at test_worker_contract.py:447 and depend on Tasks 4, 5, 7 and 11-15.
- **Verifier:** Grep the plan for "origin/integration" and "447"; confirm Task 16's "Depends on" line lists the tasks.
- **Linked deviation(s):** C-003, C-004, C-005, C-010
- **Priority:** P1

### Recommendation R-004: Cover the second copy of the claim message and tighten Task 6 and Task 1 wording

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261203-134156/TASK-WF-issueSummary-20261203-134156.md (Tasks 6, 8, 15)
- **Change:** Add docs/designs/sc-issue-claim-pipeline-flag.md:162 to Task 8 or Task 15; in Task 6 keep "live" out of the header text unless successful cycles are verified; in Task 1 say the cause classes and the same-class rule at :201 stay.
- **Verifier:** Grep the plan for "162" and for the Task 6 header wording.
- **Linked deviation(s):** C-006, C-007, C-011
- **Priority:** P2
