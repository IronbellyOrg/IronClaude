```yaml
contract_version: 1.8.0
status: partial
mode: pre
tier_reached: 1
confidence_calibrated: 0.61
citations_total: 9
citations_revalidated: 9
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (pre-execution): issue-watcher claim handoff plan

Plan: `.dev/tasks/to-do/TASK-WF-planDecision6BFo-20261114-174909/TASK-WF-planDecision6BFo-20261114-174909.md`
Source: `.dev/tasks/to-do/TASK-WF-planDecision6BFo-20261114-174909/source.md`

## Honest status

- Tier 1 only. The rubric forces Tier 2 here (the source has no labeled requirement IDs, so the parse-density guard sets `coverage_degraded: parsed-sparse`, Step 1B.2b). Tier 2 (three reviewers plus an adversarial debate) was NOT run: the orchestrator skipped it on cost grounds. That is recorded as unresolved, not as a pass.
- Blind calibration gave 0.61, below the 0.70 line, and the calibrator advised escalation.
- One citation clause was dropped by the evidence validator, so status is `partial`.
- Coverage numbers come from the author's own reading of the source (Pass 2 inference). There was no deterministic matching, because no labeled IDs exist.

## Inferred requirements (Pass 2)

| INF id | Requirement (source quote, shortened) | Mapped task |
|---|---|---|
| INF-001 | coordinator starts the plan-writing agent as a supervised worker with ask/reply approval | Tasks 9, 10 |
| INF-002 | B1b: watcher claims with `--pipeline none`; coordinator runs the worktree step, then `worker-start` | Tasks 11, 12, 9 |
| INF-003 | Q34 = G1 for one test issue; acceptance must cover guard loss; owner writes issue text | Task 8, Constraints |
| INF-004 | G2 before any other issue | Tasks 13, 14 |
| INF-005 | approval label with Status move | Tasks 4, 9 |
| INF-006 | "approved" comment channel and its rules (exact text, author, after plan reply, unedited, position binding, same key, forgery accepted) | Tasks 2, 3, 4, 5 |
| INF-007 | latency open point with options | Task 18 (Q36) |
| INF-008 | startable now: record helper, plan hash, stage-status | Tasks 1, 3, 4, 5, 6 |
| INF-009 | waiting pieces: claim-side, watcher prompt, coordinator duties, worker spec, contract, G2 | Tasks 7 to 15 |
| INF-010 | documentation: design doc, setup guide, claim text, worker contract | Tasks 9, 10, 12, 16, 17 |
| INF-011 | name merged-spec work items without editing it | Task 18 |
| INF-012 | FU-1 preconditions a to j | Task 8 (adds k) |
| INF-013 | order, dependencies, tests per piece | Depends lines and acceptance criteria |
| INF-014 | open owner decisions from Q35 with options, recommendation, default | Task 18 |
| INF-015 | partly reverses the D2 revision recorded by PR #548 | Task 16 |

Coverage by this reading: 15 of 15. `coverage_pct` (parsed only) is undefined; `coverage_pct_union` is 1.0 by inference.

## Findings

Severity grade: blocking means wrong behaviour or a false claim; minor and medium never block.

- F1, minor, wrong test reference. Tasks 8 and 16 refer to "existing docs-pin tests" for the issue-watcher design docs. `tests/docs` has zero files that mention issue-watcher (validated, 0 matches). The checks would pass vacuously. Fix: write a small text check in the task, or drop the claim.
- F2, minor, vacuous check. Task 11's grep `claim [0-9]*"` cannot match `launch.py:92`, which returns the f-string `f"/sc:issue --claim {n}"` (validated). Fix: grep for `--pipeline none` in `PROMPT_PATTERN` and `build_claim_prompt` instead.
- F3, medium, ordering gap. Task 11 depends on Tasks 8 and 9 but not Task 10 (validated). The governed agent could be removed before the worker's plan-approval rule exists. Fix: add `Task 10` to Task 11's `Depends on`.
- F4, medium, gap. Task 14 does not mention the launch marker or the brief template (validated); Task 13's note says binding needs both (`launch-level-guard.sh:318-330`, `:376-387`). Fix: Task 14 also edits the Task 7 brief template and creates the pending file.
- F5, medium, unflagged tension. Task 12 has the coordinator run `orca_worktree.py worktree`, which creates a worktree with no `--agent` (validated, `orca_worktree.py:681-697`), against the project rule that every worktree gets an agent. The script closes the plain first tab, and `worker-start` supplies the agent moments later. The plan should tell the owner; it does not.
- Minor wording: Task 11 calls its test list "the 113-mention set across 11 files", but that count includes docs and source files, not only tests.

follow-up candidates (medium findings, no issue opened; the top-level session asks the owner once): F3, F4, F5.

## Evidence validator

9 citations re-read, 8 verified, 1 dropped. The dropped item was the reviewer brief's clause "every other orca verb adds ESCAPE": the guard also allows `status`, `help`, `worktree current|list|show` and `terminal list|show|read` (lines 475-476), and exempts a trailing `--help` or `-h` (line 477). The plan and the Stage 1 note state the allow-list correctly, so no plan text rests on the dropped clause. A drop count above zero forces `status: partial`.

## Not done

- Tier 2 ensemble and adversarial merge: not run. To run it: `/sc:reflect --mode pre --spec <package>/source.md --tasklist <package>/<id>.md --tier 2`.
- Deterministic requirement matching: not possible without labeled IDs.
- Model-class aliases were not enumerated in this run (audit step 0.5).
- The plan was NOT edited from these findings (the workflow protocol forbids it). The owner or a plan revision decides whether to apply F1 to F5.
