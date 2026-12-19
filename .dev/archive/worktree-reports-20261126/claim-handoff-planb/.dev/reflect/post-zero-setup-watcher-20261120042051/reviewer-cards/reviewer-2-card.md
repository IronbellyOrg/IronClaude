# Reviewer card 2 (qa)
reviewer_model_class: claude-gw-tier2 (reported by session context)
self_reported_confidence: 0.91

## Per-task verdicts

Verdicts apply to the plan **as amended by R36**. T4 includes the separate T4a approval-field read.

Task | Verdict | Deviation class | Evidence
---|---|---|---
T1 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_watch/test_predicates.py:479`
T2 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/docs/designs/issue-watcher.md:15`
T3 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/tasks/done/TASK-WF-requirements-20261119-143917-2/artifacts/t3-single-select-value-fields.txt:1`; `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_watch/test_github.py:1581`
T4 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/tasks/done/TASK-WF-requirements-20261119-143917-2/artifacts/t4-updatedat-observation.md:51`; `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/cli/issue_watch/github.py:876`
T5 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/releases/backlog/issue-watcher-zero-setup/amendment-r36-withdraw-r31.md:12`
T6 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/docs/designs/issue-watcher-status-pipelines.md:17`
T7 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_watch/test_launch.py:74`; `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/cli/issue_watch/cycle.py:1100`
T8 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/hooks/test_launch_level_observations.py:97`; `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/cli/issue_watch/cycle.py:1031`
T9 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_watch/test_cycle.py:2884`
T10 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/skills/test_issue_protocol.py:328`
T11 | partially | regression | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_pipeline/test_brief.py:88`
T12 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_pipeline/test_complete.py:147`
T13 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/hooks/scripts/launch-level-guard.sh:665`; `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/hooks/test_launch_level_guard_worker.py:351`
T14 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_pipeline/test_complete_cli.py:91`
T15 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_pipeline/test_stage_status.py:677`
T16 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_watch/test_cycle.py:5248`
T17 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_watch/test_defaults.py:19`
T18 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_watch/test_repos.py:107`
T19 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_watch/test_generate.py:150`
T20 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_watch/test_repo_init.py:194`
T21 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_watch/test_first_run.py:185`
T22 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/cli/issue_watch/cli.py:140`
T23 | partially | regression | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/cli/issue_watch/dispatch.py:229`; `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/cli/issue_watch/dispatch.py:318`; `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/cli/issue_watch/dispatch.py:398`
T24 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_watch/test_dispatch.py:461`
T25 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_watch/test_cli.py:1896`
T26 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/docs/designs/issue-watcher.md:944`
T27 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/docs/designs/issue-watcher-zero-setup-coder-handoff.md:23`
T28 | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:70`
R36 pass | met | none | `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/cli/issue_watch/cycle.py:1014`; `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/cli/issue_watch/cycle.py:1100`

## Deviations

**Total: 4 grounded findings. Verdict: FAIL.**

The shared specification anchor for D1–D3 is `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/tasks/done/TASK-WF-requirements-20261119-143917-2/TASK-WF-requirements-20261119-143917-2.md:331`: the total loop cap is 270 seconds, and a killed or timed-out child consumes the sweep’s launch allowance unless its store proves no new pending or launched entry.

| ID / Location | Class | Rationale | Default remediation |
|---|---|---|---|
| **D1 — Grounded:** `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/cli/issue_watch/dispatch.py:398` | Regression — HIGH | **Blocking (Decision): the dispatcher does not enforce the required sweep deadline.** The time check precedes configuration generation, first-run checks and pre-child checks. After those finish, line 439 starts the child without another deadline check. A child can therefore **start after** 270 seconds. It also always receives another 255 seconds at line 316. The test explicitly accepts a 300-second sweep at `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_watch/test_dispatch.py:288`, rather than proving the specified total cap. | Enforce the sweep deadline across setup, checks and child execution. Add a fake-clock case where pre-child checks cross the deadline, and make the cap test assert the specified bound rather than accepting an overrun. |
| **D2 — Grounded:** `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/cli/issue_watch/dispatch.py:318` | Regression — HIGH | **Blocking (Decision): a signal-killed child can allow a second launch in the same sweep.** Only `timed_out=True` sets `ChildResult.killed`. The runner preserves a subprocess’s return code with `timed_out=False` at `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/cli/issue_watch/runner.py:122`. A child killed by a signal, with a negative return code and no printed launch line, therefore bypasses the store check at dispatch line 449—even if it already wrote a pending entry or started an agent. The existing “killed” test simulates only a timeout at `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_watch/test_dispatch.py:227`. | Treat signal termination as an uncertain launch outcome and apply the required store check. Add a negative-return-code case with a newly pending entry and assert that no later repo starts. |
| **D3 — Grounded:** `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/cli/issue_watch/dispatch.py:229` | Regression — HIGH | **Blocking (Decision): timestamp precision can defeat the one-launch brake after a timeout.** `since = now()` retains fractional seconds, but persisted entry timestamps lose them: `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/cli/issue_watch/record.py:292` calls the whole-second formatter at `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/cli/issue_watch/predicates.py:57`. For example, a sweep beginning at `00:00:00.500` and a pending entry created at `00:00:00.800` reload as `since=.500` versus `pending_at=.000`. The newly created entry is wrongly treated as older than the sweep, permitting another child after the timeout. The existing pending-entry test places the entry ten seconds later, avoiding this boundary. | Compare timestamps at compatible precision conservatively, or compare against the pre-child store state. Add a fractional-second sweep-start case with an entry created later in that same second. |
| **D4 — Grounded:** `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_pipeline/test_brief.py:88` | Regression — MEDIUM | **Blocking (Missing): Task 11’s required Spec-judgment acceptance test is absent in substance.** The criterion at `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/tasks/done/TASK-WF-requirements-20261119-143917-2/TASK-WF-requirements-20261119-143917-2.md:194` requires well-defined and ill-defined **issues** to produce the corresponding route and a recorded reason. The test supplies `"design"` and `"brainstorm"` directly, so it tests rendering after the decision, not the judgment. The following test only searches instruction/template text; it never checks a generated summary or recorded reason. | Add concrete issue-input cases that exercise the judgment and inspect the resulting route and summary reason, including the high-complexity handoff. Keep the existing rendering and instruction-pin tests. |

## Grounding gaps

- The brief supplies the uncommitted worktree, not a separate immutable reviewer snapshot. This is explicit at `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/reflect/post-zero-setup-watcher-20261120042051/reviewer-briefs/reviewer-2.md:6`. I used only the supplied root and diff; isolation from concurrent writers was not established.
- The approval-field reread test checks query fragments but does not execute the projection against a recorded raw REST reply: `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_watch/test_github.py:1705`. The organization-field reply shape is explicitly unverified at `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/cli/issue_watch/repo_init.py:14`. These are verification gaps, not proven API-shape defects.
- The CLI dry-run snapshot test replaces the dispatcher with a fake. It proves CLI wiring and the absence of CLI lock writes, not the complete real dispatcher path: `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/issue_watch/test_cli.py:1908`.
- Test execution and sync results were supplied or recorded by the executor; I did not rerun them. The reported passing suites do not exercise the counterexamples in D1–D3.

## Notes

- **Adherence:** 30 task-level work units audited when T4a is counted separately; 28 met under the amended specification and 2 partially met. Finding counts: authorized expansion 0, necessary deviation 0, drift 0, regression 4. The four findings affect two task units.
- R36 is an explicit amendment, not an unauthorized weakening. Its instructions specifically remove the value-time tests while retaining the issue-edit rule, approval read, closed ship gate and examined-versus-reread comparison. Those retained checks remain in the source.
- The new modules have meaningful failure-path tests; the problem is not simply missing negative tests everywhere. The dispatcher’s signal, timestamp-boundary and deadline cases remain uncovered.
- The deadline overrun was already recorded at `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/tasks/done/TASK-WF-requirements-20261119-143917-2/artifacts/retries/T23/notes.md:1`. That acknowledgement supplies neither an owner-approved change to the limit nor a constraint making the required behavior infeasible.
- Default disposition: remediate D1–D4 before accepting the combined work. No files were changed and no commands were run; the runtime counterexamples are source-grounded, not execution-confirmed.

```yaml
calibration:
  calibrator_class: opus
  calibrator_diversity: degraded
  self_reported_confidence: 0.91
  calibrated_confidence: 0.80
```
