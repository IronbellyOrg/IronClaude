```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: null   # blind calibration not run (see Run limits)
citations_total: 14
citations_revalidated: 14
citations_dropped: 0
citations_inferred: 3
citation_budget_policy: full_reread
coverage_degraded: null
coverage_undefined: true
finding_counts: {blocking: 1, label_high: 0, medium: 3, note: 6}
```

# Reflect report: plan TASK-WF-issueSummary-20261203-140923 against its source

Verdict: **FAIL** (one blocking finding, found by the opus reviewer and re-checked by the orchestrator at plan line 88).

Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-140923/source.md`
Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-140923/TASK-WF-issueSummary-20261203-140923.md`
Cards: `reviewer-cards/reviewer-1-card.md` (sonnet, PASS), reviewer-2 (haiku, PASS, no findings, card returned inline), `reviewer-cards/reviewer-3-card.md` (opus, FAIL).

## Coverage

The source has no labeled requirement IDs, so coverage is judged by content. All four requirements are covered: the claim.md ban reason (Tasks 3, 4), the design F12 labels (Tasks 5, 6), the WORKER-CONTRACT run-line sentence (Tasks 1, 2), and the test updates without widening approval (Tasks 2, 4, 6 and the Constraints). Nothing is missing.

## Blocking findings

### Finding B1: Blocking (Missing): Task 6 compares against a run nobody records

- Location: plan line 88: "`uv run pytest tests/skills tests/issue_pipeline -q` shows no new failure compared with the same run before Task 1."
- Evidence: no task runs or saves that earlier result, and by Task 6 the files have changed, so the check cannot be evaluated.
- Fix: run the command at the start of Task 1 and save the failure list under `./artifacts/`, or reword the check to say the run has no failure in the touched test files.

## Medium findings (follow-up candidates, never repaired)

- M1. Task 1's example sentence "Only the governed work agent ... types the run line" can be read as barring the person, whose own typed `/sc:pr-submit --monitor 3` line stays a valid go in WORKER-CONTRACT.md:301. Safer: "No worker other than the governed work agent at level `full-submit` types the run line, and never the coordinator."
- M2. Task 6 does not fix the phrase line 3 of the design must carry, so a loose substring assertion would pass.
- M3. Task 3's new clause must not contain "For `worktree`:", "For `full`:" or "waits for a person", because `tests/skills/test_issue_protocol.py:2545-2560` splits claim.md line 191 on them.

## Notes

- Task 5's `Depends on: Task 1` is not needed.
- Task 2 gives the test range as 4418-4460; the function ends at 4455.
- The "never the coordinator" assertion in Task 2 is redundant with the whole-sentence assertion.
- Task 6 puts the design pin in `tests/skills/test_worker_contract.py` while other design pins live in `test_issue_protocol.py`; allowed by source.md.
- The Pipeline-plus-Approved rule is stated in WORKER-CONTRACT.md:301, not handoff.py; the plan names both.
- "A hand launch carries no go" is a policy statement; `orca_worktree.py:2150` permits `--submit` with `--level full` technically.

## Run limits (why status is partial)

- Blind calibration (`confidence-calibrator`) was not run on the three cards, so `confidence_calibrated` is null.
- The Wave 4 adversarial merge (`sc-adversarial-protocol`) was not run: the only conflict (opus FAIL against two PASS) was settled by re-reading plan line 88, which confirms the opus finding.
- The evidence-validator agent was not run; the orchestrator re-read the one blocking citation itself.
- `reviewer-2-card.md` was not saved to disk; its text was PASS with no findings and confidence 0.94.
- No tests were run (pre-execution review).
