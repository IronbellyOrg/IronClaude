# Reflect report (UC-1, pre-execution): plan TASK-WF-issueCloseoutCoo-20261201-114645 against its spec

```yaml
contract_version: 1.9.0
status: partial          # forced: the evidence validator dropped 4 citations
mode: pre
tier_reached: 2
confidence_calibrated: 0.83   # mean of the three blind calibrations (0.81, 0.83, 0.85); calibrator diversity degraded
citations_total: 103
citations_revalidated: 103    # the validator re-read all of them although the count is above 20
citations_dropped: 4
citations_inferred: 1         # M-B4 "no agent in scope can produce a pull request number until A5" (stated as an inference by the validator)
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

**Verdict: FAIL.** 5 Blocking, 10 Medium, 9 Note (after the validator; see "Changes after validation"). Merge method: adversarial, convergence 1.0, base variant: reviewer 3 (refactorer). Full merged findings with evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-771/.dev/reflect/pre-issueCloseoutCoo-20261201115430/adversarial/merged-verdict.yaml`.

Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-771/.dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md`.
Spec: `.../source.md` in the same folder.

## Inferred requirements (Pass 2)

The spec has no labelled requirement ids, so 30 requirements (INF-001 to INF-030) were inferred, each pinned to a quote. The validator re-read all 30 quotes: 30 kept, 0 dropped.

Recomputed over the surviving union: `coverage_pct_union` 1.0 (the first card said 0.9667 because INF-014, the owner quote, was shown as unmapped; plan line 37 holds it), `unmapped_requirements_union` [], `S_dev_density` 0.0. Three rows are mapped doubtfully: INF-008 (plan line 36 drops "reports the difference"), INF-024 (plan line 82 says the coordinator "may, after the person's yes"; the spec says it asks the person to run or confirm), INF-030 (Task 1 never says "one notice"; Task 7's walkthrough omits the case). INF-023 is really covered by Task 2, not Task 1. POSTSCRIPT: no INF row was dropped.

## Blocking findings (5)

1. **M-B1 (Decision, plan).** Task 7's required mutation "asks anyway" is caught by no Task 6 phrase, so Task 7 cannot pass its own acceptance check. Fix: add `tells the person and asks nothing until it is fixed` to the Task 6 `cleanup` phrases. Plan lines 105, 111, 129.
2. **M-B2 (Missing, plan).** D2 says the token wins and the coordinator reports the difference; the plan keeps only "never replaces the token". Add the duty to Task 1, a Task 6 phrase and a Task 7 mutation. Spec line 42, plan line 36.
3. **M-B3 (Missing, plan).** No test phrase pins the Lessons prerequisite, the order lessons, unpin, list, question, archive, retire, or the "work done" notice. Plan lines 105 to 111.
4. **M-B4 (Decision, spec then plan; owner ruling).** The notice keys on `result.md`, which is renamed to `result.done` right after `complete` (`src/superclaude/core/WORKER-CONTRACT.md` line 356). It can fire zero times, or at every wake when there is no grant row. Also `SUBMIT_AUTHORIZED = False` (`src/superclaude/cli/issue_pipeline/handoff.py` line 527) and the launch prompt's level rules mean no in-scope agent writes a pull request number until amendment A5. [INFERRED] for the last point. The fix needs five parts, and part 5 is the owner's answer: does the design wait for A5, or name another source for the pull request number?
5. **M-B5 (Missing, spec then plan).** Cleanup has one trigger, and nothing re-asks the question after the person unpins the worktree or posts the Lessons comment. The spec has no re-trigger or resume rule (wording corrected by the validator).

## Changes after validation

- **M-B6 was Blocking, now Medium.** Its claim "no phrase holds `sends nothing`" is false: plan line 109 holds `so a repeated closeout result sends nothing more` and `still exists in orca worktree list`. A weaker residual stays: the idle check is pinned only by the generic phrase `idle-prompt probe`.
- Dropped citations (4): plan line 109 for M-B6, plan line 19 for M-M3, and `launch-prompt.md` line 24 for M-M8 and M-B4. M-M3 and M-M8 and M-B4 keep their other citations.

## Medium findings (10), follow-up candidates only

M-B6 (idle check pinned weakly), M-M1 (result.done fallback missing from the Merge check gate), M-M2 (`list` has no trigger and no per-worktree form), M-M3 (no re-estimate step), M-M4 (no sentence for an issue with no grant row), M-M5 (guide routing row still says "For a person, never a worker."), M-M6 (two command-file lines still say "the person's arguments"), M-M7 (guide still gives `/sc:closeout` only to the owner; the section sits at 499 of 500 words), M-M8 (does a later `pull_request: none` replace a saved number), M-M9 (the not-done send types into the agent's terminal while the test guard checks only the literal `terminal send`).

## Note findings (9)

M-N1 to M-N9: coverage matrix sampling, archive and retire output reporting, send-path wording, header "never pushes" wording, Task 5 is a necessary consumer edit (not drift), ordering check on a missing phrase, Run note bullet not updated, test placement, INF-014 shown unmapped by mistake.

## Discarded card claims (7)

Each is refuted by a quoted line in `merged-verdict.yaml` under `discarded:` (for example, the "no visible result of archive" consequence is refuted by `src/superclaude/commands/worktrees.md` line 55).

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: 1 / 103 = 0.01

## Recommendations

### Recommendation R-001: Get the owner's rulings on the two spec gaps before any plan rewrite

- **File:** `/home/coder/workspaces/worktrees/IronClaude/issue-771/docs/designs/issue-closeout-coordinator-route.md` (D1 step 1, D4 step 1, section 4)
- **Change:** Key the notice on the saved pull request number (run note, `result.done` fallback) with a once-only mark keyed by pull request number; name a read-only checks read; save the number without waiting for `complete`; add a wake-time re-check and a "cleanup pending" mark for the cleanup question; rule whether D1 waits for amendment A5.
- **Verifier:** re-run `/sc:workflow` on the amended design and `/sc:reflect --mode pre`; expect 0 Blocking on M-B4 and M-B5.
- **Linked deviation(s):** M-B4, M-B5
- **Priority:** P0

### Recommendation R-002: Repair the plan-only blockers in the plan built from the amended design

- **File:** the new plan's Tasks 1, 6 and 7
- **Change:** M-B1 add the `cleanup` phrase; M-B2 add "the token wins and the coordinator reports the difference" with a phrase and a mutation; M-B3 add Lessons and notice phrases and extend the ordering check to lessons, unpin, list, question, archive, retire.
- **Verifier:** `uv run pytest tests/skills/test_worker_contract.py -v` passes, and each planned mutation fails its test.
- **Linked deviation(s):** M-B1, M-B2, M-B3
- **Priority:** P1
