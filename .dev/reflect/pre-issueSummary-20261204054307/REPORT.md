```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.83
citations_total: 90
citations_revalidated: 90
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report: pre-execution review of plan TASK-WF-issueSummary-20261204-053637

Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261204-053637/source.md. Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261204-053637/TASK-WF-issueSummary-20261204-053637.md (10 tasks, 5 phases).

**Verdict: FAIL.** The plan has 6 Blocking findings, 14 Medium and 6 Note. `status` is `partial` because the debate's invariant gate stayed BLOCKED_BY_INVARIANTS (three HIGH items from the fault-finder were not resolved at depth standard); the evidence gate itself dropped nothing (90 of 90 citations re-read, 89 exact, 1 line-range completed).

## How the run went

- Tier 1 card calibrated at 0.83 (below 0.85) and the spec has no labelled requirement ids, so the parse-density guard forced Tier 2 (rule 4 also matched: four domains).
- Tier 2: three reviewers on three model classes (analyzer on the sonnet alias, qa on haiku, refactorer on opus), each card blind-calibrated (0.81, 0.83, 0.86; calibrator class opus, `calibrator_diversity: degraded` because only Anthropic aliases exist). `t2_vendor_diversity: single`, `executor_class_resolved: false` (no flag, env var or task log names the executor), both loud warnings.
- Adversarial merge (depth standard): 26 diff points; unanimous on 20, majority on 6; base variant the refactorer card (combined score 0.869 against 0.768 and 0.703).
- Evidence gate: no citation dropped.

## Inferred requirements (Pass 2)

The spec has no labelled requirement ids (Pass 1 found none), so every requirement row below was inferred with a verbatim quote from the cited spec line. Matching is the deterministic containment rule (threshold 0.6).

| INF id | Verbatim quote | Citation | Match result |
|--------|----------------|----------|--------------|
| INF-001 | "The issue asks for a new `superclaude contract keep` command that the coordinator runs at admit to copy the contract (with a receipt) into `.dev/run-contracts/<dispatch id>/` in the Coordinator checkout" | source.md:11 | containment, Task 9 (0.83); true carrier Task 2 |
| INF-002 | "a `--check` gate that must pass before `orca worktree rm`" | source.md:11 | containment, Task 9 (0.86); also Task 3 |
| INF-003 | "a read-only sweep fallback that reads the kept copy by dispatch id after strict trust checks." | source.md:11 | containment, Task 5 (0.92) |
| INF-004 | "Orca's outcome alone must never finish a row." | source.md:11 | containment, Task 7 (0.86) |
| INF-005 | "Register the new `contract` group (none exists)." | source.md:17 | containment, Task 4 (0.67) |
| INF-006 | "Writer, receipt and `--check`." | source.md:18 | containment, Task 2 (1.00) |
| INF-007 | "`_read_contracts` skips absent candidates; `WORKTREE_GONE_REASON` exists at line 2001 but only for out-of-root paths. Fallback goes here." | source.md:19 | containment, Task 5 (0.63) |
| INF-008 | "Carry dispatch identity, enforce failed/blocked/conflict rules, show kept-copy source." | source.md:20 | none (best 0.50, Task 6); covered by Tasks 1, 7 and 8 by reading |
| INF-009 | "Add keep-at-admit and the pre-removal gate (removal rule at line 292)." | source.md:21 | containment, Task 9 (1.00) |
| INF-010 | "No `.dev/run-contracts/` rule yet." | source.md:22 | containment, Task 1 (1.00, matcher error); true carrier Task 4 |
| INF-011 | "Extend sweep tests; add `tests/cli/test_contract_keep.py` (proposed)." | source.md:23 | containment, Task 4 (0.90); carried by Tasks 2 to 8 |
| INF-012 | "Source of dispatch id and run id; Run binding risk (#755, #786)." | source.md:24 | containment, Task 10 (0.63); also Tasks 5 and 9 |

Postscript: no inferred row was dropped by the evidence gate. `coverage_pct` (parsed-only) is null; `coverage_pct_union` is 0.9167 (11 of 12). `unmapped_requirements_union` is [INF-008], which the three Tasks above cover, so the plan drops no source requirement.

## Findings

Full text, citations and provenance: .dev/reflect/pre-issueSummary-20261204054307/adversarial/merged-output.md. Plan line numbers are lines of the plan file.

| id | grade | headline | plan location |
|----|-------|----------|---------------|
| B1 | Blocking (Decision) | Task 6 derives the slack from fixture times that hold only the worker report time (1 ms from `completedAt`), not the coordinator's admit time | plan:100-110, :160 |
| B2 | Blocking (Decision) | Task 6 skips the window check when only the start time is missing; the issue skips only for a missing end time; no test | plan:104-109 |
| B3 | Blocking (Decision) | Task 7 leaves the old `_contract_for` fallbacks open to kept copies and never compares `kept_dispatch` in `_rule_finished` | plan:114-124 |
| B4 | Blocking (Decision) | Task 5's "parses as a mapping through `_contract_from_text`" refuses nothing; malformed-copy and status-mismatch tests are missing | plan:90-96 |
| B5 | Blocking (Decision) | Task 9 breaks a phrase pinned in tests/skills/test_worker_contract.py:494, so its own acceptance command fails | plan:145-151 |
| B6 | Blocking (Decision) | Task 5 leaves the "worktree removed: contract gone" row beside an accepted copy, which forces could not determine | plan:88-97 |
| M1 to M14 | Medium | receipt serialization; reader must not raise; Task 8 dependency; "writes no file" wording; guard-refused corner; discarded child; vacuous "bound to"; blocked wait age; `--check` not sufficient; default root from cwd; partial write; extra source rows; `source_path` spelling; post-removal outcome | see merged-output.md |
| N1 to N6 | Note | Task 10 dependency field; routing line disposition; `.gitignore` test; `--check` dispatch pattern; retired checkout; constraint wording | see merged-output.md |

## Recommendations

### Recommendation R-1: Fix the slack evidence in Task 6
- **File:** the plan file named above (Task 6)
- **Change:** measure `KEPT_AT_SLACK` only from a recorded coordinator admit time, state that a worker report's `completedAt` is not one, and stop blocked for an owner value otherwise; skip the window check only for an absent `dispatch_ended`.
- **Verifier:** Task 6's acceptance lines name the evidence source and the missing-start test; `grep -n "admit" <plan>` shows the rule.
- **Linked finding(s):** B1, B2
- **Priority:** P0

### Recommendation R-2: Close the attachment and source-row leaks in Tasks 5 and 7
- **File:** the plan file named above (Tasks 5 and 7)
- **Change:** require a real mapping with a string `worker_status` plus malformed and mismatch tests; no "worktree removed" row when a copy is accepted; exclude kept copies from every `_contract_for` fallback and compare `kept_dispatch` in `_rule_finished`, with a test for a row that has no copy of its own.
- **Verifier:** the Task 5 and Task 7 acceptance lists name each case; `uv run pytest tests/sweep/ -q` in the later implementation run.
- **Linked finding(s):** B3, B4, B6
- **Priority:** P0

### Recommendation R-3: Update the pinned rule phrase inside Task 9
- **File:** the plan file named above (Task 9)
- **Change:** name the pinned phrase at tests/skills/test_worker_contract.py:494 and change that entry in the same task as the WORKER-CONTRACT.md edit.
- **Verifier:** `uv run pytest tests/skills/test_worker_contract.py -q` passes in the later implementation run.
- **Linked finding(s):** B5
- **Priority:** P0

### Recommendation R-4: Resolve the Medium findings in the plan text
- **File:** the plan file named above (Tasks 2, 3, 5, 6, 7, 8, 9, 10 and the Constraints)
- **Change:** one sentence or acceptance line per Medium finding (M1 to M14), including the "no file except its own reports" reading for the owner.
- **Verifier:** each M id in merged-output.md maps to a changed line in the new plan.
- **Linked finding(s):** M1 to M14
- **Priority:** P1

## Correctness gaps (advisory, non-gating)

One: a kept `partial` copy with Orca `partial` becomes a forced conflict under Task 7's stricter rule, while an original finishes (classify.py:103, :123-128, :366-378). The source does not say which is wanted.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 90` = 0.01

## Run notes

- Input drift: none (tree hash 1f8ee910...1b84 unchanged at Wave 5).
- Not run: the dual-pass position-bias scoring as separate passes; the `merge-executor` agent (merge done inline); a Round 3 (depth standard has none).
- Open invariants carried forward (graded Medium by consequence above): INV-001 (M9), INV-002 (M10), INV-004 (M2).
