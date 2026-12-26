# Review report: plan for issue 1247 (pre-execution)

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.81
citations_total: 55
citations_revalidated: 55
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 55`: the sample is every citation; nothing was left unread.
> - `citations_dropped: 0`
> - `citations_dropped_extrapolated: 0`

> **Debate status: blocked, not converged.** The two reviewer cards agree on 20 of 21 debated points (14 of 21 when a tie does not count as agreement), but two serious points of the independent fault check (INV-001, INV-002) were never answered in the debate. They are carried below as required wording of the corrections for F3 and F6. That is why the status is `partial`.

## In plain words

Background: This is the review of the plan that lets a repository declare its own checks for `/sc:pr-submit` (issue 1247). Two independent reviewers read the plan against the issue summary, a structured debate merged their reports, and every cited line was read again.
What each answer does: No answer needed. The three blocking findings are repaired on a copy of the plan and reviewed again; two of them change the answers proposed for the two open questions that go to the coordinator.
Risks: The repair touches how a Python repository is recognised and which checks always run, so the repaired plan must be reviewed again before anything is built. Reviewer 2 was started on the Haiku model but described itself as an OpenAI model, so the two reviewers may not be as independent as intended.

## Verdict

FAIL: 3 blocking, 4 medium, 5 note findings (none carries the label HIGH).

| # | Grade and finding | Evidence | Reviewer label |
|---|---|---|---|
| F1 | Blocking (Safety): The normal path reads the check list and Python marker from origin/<base> with no fetch; a stale copy makes a newly added list look absent or old, so a fix is pushed with no or weaker checks. | plan:20; plan:66-68; source.md:53 | MAJOR |
| F2 | Blocking (Safety): Python is recognised only by a root pyproject.toml; a setup.py, requirements.txt or subfolder project goes from the full Python gates to no checks at all and still pushes. | plan:19; plan:69; source.md:54; source.md:13 | MAJOR |
| F3 | Blocking (Decision): The plan forbids overriding the component-sync check (VG-5) but skips it in declared mode, on the normal and conflict paths; an applicable sync failure must be judged and must block the push in every mode. | plan:28; plan:68-69; plan:100-102; plan:41; source.md:18 | MAJOR |
| F4 | Medium: No task requires the full test run, lint, the format check or a final look at the fixture evidence on the finished change; acceptance commands are focused pytest runs plus make verify-sync. | source.md:24; plan:52; plan:84-85; plan:111-112; plan:130-131 | MAJOR |
| F5 | Medium: No task updates thread-reply.md ('passing validation commands') or the state-machine.md definition of validated (tests, lint, format green), so a cycle that ran no tests is not disclosed on the pull request. | plan:21; plan:122-125; source.md:55 | MAJOR |
| F6 | Medium: The mode-none bullet never sets validation_status and no acceptance check requires it, so an agent could block the push the plan allows; the value must be validated only when no applicable VG-5 failed or is missing. | plan:69; plan:79-83; plan:102 | MAJOR |
| F7 | Medium: A declaration with no rules, or with rules for only some file types, removes every Python check: declared mode follows from file presence alone and an empty selection is validated, on the conflict path too. | plan:15; plan:38-41; plan:69; plan:101-102; source.md:54 | MAJOR |
| F8 | Note: A rule runs a fixed command with no way to receive the changed files, so shellcheck or markdownlint on changed files needs shell logic written by each repository, and the format text gives no hint. | plan:19; plan:68; source.md:57 | MINOR |
| F9 | Note: The interim Coder rule appears only in the report after the push, no record field notes that the worker ran the checks, and the new text test does not assert the sentence that plan line 83 requires. | plan:69-70; plan:76; plan:83; source.md:58 | MINOR |
| F10 | Note: Under fnmatch a pattern like **/*.sh misses root-level files; a miss means no check and a push, and the planned format text does not warn about it. | plan:19; plan:72 | MINOR |
| F11 | Note: The plan says a pull request cannot change or weaken its own checks; it can still edit a script or make target that a declared command calls. Only the choice of commands is protected. | plan:20 | MINOR |
| F12 | Note: The changed-path list is not defined for deleted files or for both sides of a rename, nor for the moment of the check, which comes before the fix commit stages anything. | plan:40; plan:68 | MINOR |

plan = `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md`; source.md is beside it.

Required wording of the corrections (from the fault check, `adversarial/adversarial/invariant-probe.md`):

- INV-001, qualifies F3: the component-sync check must be in the judged set in every mode. Correcting only plan:68 and plan:100-101 is not enough: plan:41 judges only the selected commands, and plan:69 and plan:102 run nothing when no rule matches.
- INV-002, qualifies F3 and F6: the status of a cycle with no applicable command may be `validated` only when no applicable component-sync check failed or is missing; an unconditional assignment in the plan:69 bullet or at plan:102 would cancel the F3 correction, and the sentence "No check command applies" is wrong when that check did run.

## Coverage

- Labelled requirements: 6 of 6 covered by a task (`coverage_pct` 1.00).
- With inferred requirement rows: 14 of 21 matched by wording (`coverage_pct_union` 0.6667).
- Reviewer 2 read the source body against the matrix and found one requirement-bearing span the matrix lacks (testing on made-up fixtures only, source.md:13 and source.md:20); the plan already honours it at plan:27.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Complex issues always go to brainstorm, and the declaration's file name and format, where it is read from, and how to recognise a Python repository are not decided | source.md:7 | none (0.53) |
| INF-002 | Define the smallest repository-declared path-to-command list and run applicable checks with recorded commands and outcomes; retain Python defaults, explicit no-match records, failure blocking, sync, target and retry safeguards, and the reported interim Coder rule. | source.md:18 | Task 2 (0.62) |
| INF-003 | Accept repository-selected validation results and explicit no-applicable-command evidence without treating missing or failed results as success; preserve independent Python lint and format gates and keep command execution outside the core. | source.md:19 | Task 1 (0.61) |
| INF-004 | Add non-Python changed-path selection, command failure, explicit no-match and missing-evidence cases plus protocol assertions; preserve Python escalation and failure behavior. | source.md:20 | Task 2 (0.63) |
| INF-005 | Align conflict-cycle validation with repository-selected results while retaining equivalent validation requirements and existing conflict behavior; assume shared result aggregation needs a small compatibility adjustment. | source.md:21 | none (0.40) |
| INF-006 | Cover repository-selected conflict validation, rejected incomplete evidence and unchanged Python conflict checks without extending conflict-resolution behavior. | source.md:22 | none (0.50) |
| INF-007 | Align command guidance and manual validation expectations with repository-selected checks and explicit no-match records while preserving monitor limits and required GitHub checks. | source.md:23 | none (0.41) |
| INF-008 | Run focused and full regression checks, lint, format and sync verification; inspect Python and non-Python fixture evidence and confirm required GitHub checks remain independent. | source.md:24 | none (0.47) |
| INF-009 | A repository should be able to declare, in a checked-in list, which check commands apply to which changed paths, and `/sc:pr-submit` should run the ones that apply before pushing a fix. | source.md:33 | Task 2 (0.71) |
| INF-010 | Python repositories keep today's checks by default, including separate lint and format steps and the full test run for wide changes. | source.md:33 | Task 2 (0.82) |
| INF-011 | When no command applies, that is recorded plainly: it is not a failure, not silently skipped and never reported as passing tests. | source.md:33 | Task 2 (0.92) |
| INF-012 | A failing command still blocks the push, and required GitHub checks still gate the merge. | source.md:33 | Task 2 (1.00) |
| INF-013 | Since the issue was filed the format command changed (it now follows `.ruff-version`) and a `--worktree` option was added, and the fix must respect both. | source.md:33 | none (0.40) |
| INF-014 | Guards for today's behaviour; new tests go here. | source.md:44 | none (0.57) |
| INF-015 | Made by `make sync-dev` from `src/superclaude/`; never edit or stage them. | source.md:45 | Task 2 (0.78) |

## Checked and found sound

- Leaving `src/superclaude/pr_submit/conflicts.py` unchanged: the import pin at `tests/pr_submit/test_conflicts_core.py:2526` exists and the conflict push gate needs only the status string.
- The plan's file and line claims about `SKILL.md`, `fsm.py`, `conflict-mechanical.md`, `state-machine.md`, the D07 page and the named tests match the files.
- A pull request that adds the declaration is checked without it: stated and intended.
- The two open decisions are flagged as open; only defects in the proposed answers are reported (F1, F2, F7, F8, F10, F11).

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 55` = 0.00

## Recommendations

### Recommendation R-001: Repair the three blocking findings on a copy of the plan

- **File:** the plan (a new package placed by the workflow repair route)
- **Change:** refresh the base branch before reading the declaration and fail closed when it cannot be refreshed (F1); stop treating "no root `pyproject.toml`" as "no checks" for a repository with Python files (F2); keep the component-sync check judged in every mode with the wording of INV-001 and INV-002 (F3).
- **Verifier:** a re-review of the placed plan marks F1, F2 and F3 resolved.
- **Linked deviation(s):** F1, F2, F3
- **Priority:** P0

### Recommendation R-002: Repair the medium findings in the one Medium pass

- **File:** the plan
- **Change:** add a final full test, lint and format step (F4); update `refs/thread-reply.md` and the `validated` definition in `refs/state-machine.md` (F5); set the status in the mode-none bullet under the INV-002 condition (F6); decide what an empty or partial declaration means for a Python repository (F7).
- **Verifier:** the final review after the Medium pass reports no blocking finding.
- **Linked deviation(s):** F4, F5, F6, F7
- **Priority:** P1

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"The normal path reads the check list and Python marker from origin/<base> with no fetch; a stale copy makes a newly added list look absent or old, so a fix is pushed with no or weaker checks.","refs":["REQ-1247001","REQ-1247004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":20,"line_end":20},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":66,"line_end":68},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/source.md","line_start":53,"line_end":53}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"Python is recognised only by a root pyproject.toml; a setup.py, requirements.txt or subfolder project goes from the full Python gates to no checks at all and still pushes.","refs":["REQ-1247002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":19,"line_end":19},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":69,"line_end":69},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/source.md","line_start":54,"line_end":54},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/source.md","line_start":13,"line_end":13}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"The plan forbids overriding the component-sync check (VG-5) but skips it in declared mode, on the normal and conflict paths; an applicable sync failure must be judged and must block the push in every mode.","refs":["INF-002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":28,"line_end":28},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":68,"line_end":69},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":100,"line_end":102},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":41,"line_end":41},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/source.md","line_start":18,"line_end":18}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"No task requires the full test run, lint, the format check or a final look at the fixture evidence on the finished change; acceptance commands are focused pytest runs plus make verify-sync.","refs":["INF-008"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/source.md","line_start":24,"line_end":24},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":52,"line_end":52},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":84,"line_end":85},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":111,"line_end":112},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":130,"line_end":131}]}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"No task updates thread-reply.md ('passing validation commands') or the state-machine.md definition of validated (tests, lint, format green), so a cycle that ran no tests is not disclosed on the pull request.","refs":["REQ-1247003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":21,"line_end":21},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":122,"line_end":125},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/source.md","line_start":55,"line_end":55}]}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The mode-none bullet never sets validation_status and no acceptance check requires it, so an agent could block the push the plan allows; the value must be validated only when no applicable VG-5 failed or is missing.","refs":["REQ-1247003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":69,"line_end":69},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":79,"line_end":83},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":102,"line_end":102}]}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"A declaration with no rules, or with rules for only some file types, removes every Python check: declared mode follows from file presence alone and an empty selection is validated, on the conflict path too.","refs":["REQ-1247002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":15,"line_end":15},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":38,"line_end":41},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":69,"line_end":69},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":101,"line_end":102},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/source.md","line_start":54,"line_end":54}]}
{"id":"F8","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"A rule runs a fixed command with no way to receive the changed files, so shellcheck or markdownlint on changed files needs shell logic written by each repository, and the format text gives no hint.","refs":["REQ-1247001","REQ-1247005"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":19,"line_end":19},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":68,"line_end":68},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/source.md","line_start":57,"line_end":57}]}
{"id":"F9","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The interim Coder rule appears only in the report after the push, no record field notes that the worker ran the checks, and the new text test does not assert the sentence that plan line 83 requires.","refs":["REQ-1247006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":69,"line_end":70},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":76,"line_end":76},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":83,"line_end":83},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/source.md","line_start":58,"line_end":58}]}
{"id":"F10","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Under fnmatch a pattern like **/*.sh misses root-level files; a miss means no check and a push, and the planned format text does not warn about it.","refs":["REQ-1247001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":19,"line_end":19},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":72,"line_end":72}]}
{"id":"F11","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The plan says a pull request cannot change or weaken its own checks; it can still edit a script or make target that a declared command calls. Only the choice of commands is protected.","refs":["REQ-1247004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":20,"line_end":20}]}
{"id":"F12","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The changed-path list is not defined for deleted files or for both sides of a rename, nor for the moment of the check, which comes before the fix commit stages anything.","refs":["REQ-1247001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":40,"line_end":40},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-020232/TASK-WF-issueSummary-20261225-020232.md","line_start":68,"line_end":68}]}
```
