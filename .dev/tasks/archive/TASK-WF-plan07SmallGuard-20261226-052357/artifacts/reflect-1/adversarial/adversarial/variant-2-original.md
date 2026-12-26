persona: qa
model_class: haiku
model: claude-haiku-5-5
model_observed: gpt-6.1-sol

# Reflect Reviewer: Deviation Findings

**Verdict: FAIL**
**Reviewer persona:** qa, coverage and acceptance
**Grounding root:** `/home/coder/workspaces/worktrees/IronClaude/issue-1766`
**Review scope:** Pre-execution plan review, no implementation diff
**Date:** 2026-12-26
**Total deviations:** 1 blocking deviation, plus 1 non-blocking coverage note

## In plain words

**Background:** The plan contains the requested fixes and the repairs from the earlier review, but its added regression run can reach a real browser download.
**What each answer does:** No answer needed.
**Risks:** A temporary home folder does not make a test offline. The regression run needs an explicit guard against external downloads before execution.

| Status | Result |
|---|---|
| DONE | Read the complete brief, source, plan, coverage records and relevant code. |
| NEXT | Correct the regression-run isolation described below. |

## Deviations

| # | Category | Location | What diverged | Evidence | Severity |
|---|---|---|---|---|---|
| F1 | Drift | `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md:149` | **Blocking (Safety):** The added regression run includes an existing test that can download a browser. The affected action is running Task 4's dependent-test command. The command isolates home folders but does not disable the external download path, contrary to the source's no-network rule. | `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/source.md:62`; `/home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/cli/test_install_failures.py:130-139`; `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_user_setup.py:618-643`, `:669-685`, `:706-715` | HIGH |

### F1: Why the temporary home is insufficient

The read-only-folder test replaces only the codegraph installation phase, then invokes the real installer. User setup continues through its browser step even when earlier steps return failure. On Linux, without an existing browser and with `npx` available on the executable search path, that step launches a real browser download.

The plan's environment prefix removes browser-cache overrides and supplies a fresh home, but leaves program discovery unchanged. This does not prevent the download. The test's own assertions can still pass because they inspect the read-only configuration folder, not network activity or the writable browser cache.

The plan must explicitly prevent external user-setup actions during this regression run. Changing the agent or template installers does not fix this verification-path defect.

## Adherence summary

- Supplied inferred requirement rows audited: **48**, plus an independent scan for omitted source clauses.
- Plan-level coverage satisfied: **47** supplied rows.
- Authorized expansion: **0** | Necessary deviation: **0** | Drift: **1** | Regression: **0**.
- Both source acceptance checks and every listed source test have a delivery task.
- The six blocking repairs and three medium repairs from the earlier review are present. Static inspection found no additional defect in the proposed scaffold guard, four-call reuse test, freshness handling or exact warning-name assertions.
- The extra unchanged-files guard test and changelog task are permitted additions, not findings.

## Notes

### F2: Coverage records omit parts of the source

**Note, non-blocking:** The inferred coverage record is incomplete, although the plan itself carries these instructions.

The record at `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/artifacts/reflect-1/artifacts/inferred-requirements.md:29-42` omits requirement-bearing details from `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/source.md`:

- The exact seeded-home recipe at lines 72-73 and the no-parallel-work restriction at line 82.
- The helper placement, unchanged existing helper and never-run disclosure at line 109.
- The common project setup, concrete four link arrangements and case-specific preservation assertions at lines 131-136.
- The link-loop explanation at line 139.
- The third reuse call and required call order at line 141.
- The exact warning-list extraction, ordering assertion and restriction on other test-file changes at line 143.

Correcting this record changes traceability, not the planned product behavior, so it does not block execution.

**Verification limits:** No command or test was run, and no file was changed. Runtime availability of `npx` was not established: the inspected standard locations had no match, and the additional home-directory location checked did not exist. F1 identifies a reachable, unguarded download path, not an observed download.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"Blocking (Safety): Task 4's regression run can invoke a real browser download through the read-only-folder installer test. Temporary HOME does not disable that path, so the run violates the source's no-network rule.","refs":["INF-019"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":149,"line_end":149},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":26,"line_end":27},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/source.md","line_start":61,"line_end":62}]}
{"id":"F2","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: The coverage record omits source clauses for seeded-home contents, parallel-work restrictions, helper disclosures, concrete link cases, case-specific assertions, loop behavior, reuse-call order and exact warning assertions. The plan includes them.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/source.md","line_start":69,"line_end":82},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/source.md","line_start":109,"line_end":109},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/source.md","line_start":131,"line_end":143}]}
```

reviewer_model_self_report: claude-fable-5-2
