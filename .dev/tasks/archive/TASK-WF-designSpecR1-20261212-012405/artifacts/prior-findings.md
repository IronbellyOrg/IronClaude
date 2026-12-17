```yaml
contract_version: 1.9.0
status: success            # the review ran clean; the VERDICT on the plan is FAIL (3 blocking findings)
mode: pre
tier_reached: 2
confidence_calibrated: 0.70
citations_total: 106
citations_revalidated: 106
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (pre-execution): regenerated plan for the whole-run draft guard of `/sc:pr-submit` (issue 1047), revision 1

- Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/tasks/to-do/TASK-WF-designSpecR1-20261211-190727/TASK-WF-designSpecR1-20261211-190727.md` (11 tasks, 5 phases; replaces `TASK-WF-designSpec-20261211-171521`, now archived)
- Design: `source.md` in the same folder (the design plus a Revision 1 section that lists the nine blocking, twelve medium and ten note findings the first plan had)
- Run: tier 2 (rule 4: three domains; also rule 5, rule 6 and the parsed-sparse pre-filter), three reviewers (analyzer on the sonnet alias, qa on haiku, refactorer on opus), adversarial merge convergence 1.00 (34 of 34 points), evidence validator re-read all 106 citations and dropped none.

**Verdict: FAIL.** 3 blocking, 16 medium, 7 note. The first plan's nine blockers are repaired: no reviewer reported any of M1 to M9 as still open. Three new blockers remain, all in wording and test assignment, none in the design.

## Coverage

Parsed ids: 10 (the nine `REQ-1047001` to `009` are on `Covers:` lines; the tenth, `REQ-1047`, is a cut token and not a requirement). Parsed coverage 0.90. Union with 59 inferred rows: 42 of 69 matched by containment, 0.6087; S_dev_density 0.3913. `coverage_degraded: parsed-sparse` forced Tier 2. Reviewer 2 walked the 27 unmapped rows: 24 covered, 2 not requirements, 1 not covered (INF-040, the pre-flight path, which is blocker M1). Limit of the review itself (M26): the coverage matrix has no rows for source spans 266-277, 331-339, 381-388 and 477, which is why it did not expose M2.

## Blocking findings

| Id | What is wrong | Repair |
|---|---|---|
| M1 | Task 1's pre-flight runs `git log origin/integration --oneline -- scripts/set-draft-state.sh ...`. That path does not exist at the repository root (the helper is under `src/superclaude/skills/sc-pr-submit-protocol/scripts/`), so a change by issue 1153 to the read script is invisible, and the acceptance line (landed or open) passes on a wrong "not landed". | Use the real path; the acceptance line lists the log output for the script, `SKILL.md` and `merge_guard.py` and states whether `--read` or the parsed read type changed. |
| M2 | The source's test plan names tests of the order in which `post_ready_outcome` picks an outcome. Task 2 tests only the `None` case, and no other task writes them. Swapping two priorities would pass every listed test. | Task 2: a parameterized test group over adjacent priority pairs, both `rounds_left` branches, clean, pending and each input `None`. |
| M3 | Task 7's acceptance says the ready-call bound holds on "each of the three paths"; the task and the source name two (auggie fallback, CI fix). | Say "two paths", one test node id per path, or define the third. |

## Medium findings (16): M4 to M19

M4 PR-body notes for 1153 have no writer; M5 probe cells: the CI row is `not applicable`, not `unknown`; M6 name the exact-key-set test and two docstring lists in Task 1; M7 CI-proof corner tests (wait-SHA mismatch, missing required list) have no writer at the evidence-builder layer; M8 four shipped texts still describe the per-cycle release (command options row, script header, `models.py`, `fsm.py` comment); M9 the fake `gh` cannot record create, branch lookup or comment posts; M10 the driver's request helper copies `original_is_draft` from the read, so a created-draft request records true; M11 the retry request of a failed ready carries no `purpose`; M12 the Task 6 grep also hits `full_cycle`'s release step, which Task 11 owns (move it into Task 6); M13 the trigger rule is only in prose; M14 Task 8 rewrites the ref but does not own the write-verb classification keys; M15 Task 8's update list omits two pin tests; M16 Task 8 needs Task 7 as a dependency; M17 `RETRY_RELEASE` must re-run the final decision; M18 Task 9's acceptance qualifier is not runnable and two suites are in no task's run; M19 the stale-text test scans test files that hold the phrases as literals.

## Notes (7): M20 to M26

Wrong locator for the flipped assertion at scenarios line 633; checkpoint test count 8, not 7; Task 8 acceptance should give node ids; the no-backticks rule should say upper-case tokens except `OPEN` and `GuardAction` names; a locator in the engage-table test; the section comment near line 596; the review's own matrix limit.

## Grounding Gaps

None. The pre-flight facts (state of issues 1153, 956 and 618) are unchecked in this run on purpose: Task 1 records them.

## Reviewer notes

- All three reviewers and the debate dropped the Tier 1 finding F1 (Task 8's `-k` filter selects SKILL.md pins that fail): the selected tests read an unchanged SKILL.md at the end of Task 8.
- Reviewer cards arrived by message in parts (reviewers cannot write files) and were saved by the orchestrator. Self-reports match the pins (`claude-gw-tier1b`, `claude-gw-tier2`, `claude-gw-tier1a`): no identity mismatch this run.
- The panel engine was not used (gateway cell, rule D4); the legacy rotation ran. `calibrator_diversity: degraded`; executor class unresolved.
- Zero-drop flag: the validator's 106-citation pass dropped nothing; two independent scripts and the debate had already checked every quote.

## Inferred-claim audit

Citations inferred: 0 of 106.

## Recommendations (by priority)

### R-001 (P0): repair M1 to M3
Three small edits (path, one test group, one number). Replacement wording is in the "Plan-wide repairs" section of `adversarial/merged-output.md`.

### R-002 (P1): apply the medium repairs M4 to M19 in the same pass
Most are one-line additions to Tasks 1, 4, 5, 7, 8, 9 and 11; the largest group is the Task 8 list (M14 to M17).

### R-003 (P2): note M26
Extract atomic table rows into the coverage matrix in a later review.
