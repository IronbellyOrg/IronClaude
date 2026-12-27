```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.78
citations_total: 45
citations_revalidated: 45
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: null
```

## In plain words

Background: This is the review of the plan for the leftovers of issue 716 (the coordinator command and its skill), made before anything is built. Two reviewers on different models read the plan against its source, their two cards were debated and merged, and every quoted file and line was read again by a separate checker.
What each answer does: No answer needed. The plan generator repairs the five blocking findings on a copy of the plan by itself and reviews the copy again.
Risks: If the plan were built as it stands, one required check (`make verify-sync`) could not pass, the user guide would keep a false sentence, and the new startup step could be skipped or could leave out the required `run-use` command after a restart. The review ran no tests; every predicted failure comes from reading the files.

Verdict: FAIL. 13 findings: 5 blocking (M1 to M5), 2 medium (M6, M7), 6 notes (M8 to M13).

Words used: "plan" is `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md`; "spec" is `source.md` in the same folder; a "Run" is Orca's record that groups a project's workers; "worker rules" is `src/superclaude/core/WORKER-CONTRACT.md`.

How the review ran: Tier 2, panel engine. Reviewer 1 (analyzer, pinned to `claude-sonnet-5-6`) and reviewer 2 (qa, pinned to `claude-haiku-5-5`); each card graded blind on a third model class (0.81 and 0.75). The debate reached agreement on 16 of 20 points (0.80, at the 0.80 threshold) and its status is blocked by one unaddressed fault the fault-finding pass found (now M5), so the debate itself ended as partial; the separate checker then kept all 45 citations and all 13 findings. Reviewer 2 described itself as a different model than the one it was pinned to, so this report makes no claim that the two reviewers are verified to be independent.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "Each item must be built and tested, or recorded as dropped." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/source.md:50` | Matched to Task 1 (word overlap 0.6, computed by hand) |
| INF-002 | "The `--take` option merged in from #809 is also not built." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/source.md:50` | Unmapped. No task builds it; the plan holds it as an open question with no owner answer yet (plan line 21). |

Coverage: all 27 parsed requirement ids stand on a `Covers:` line of the plan (27 of 27). With the two inferred rows the figure is 28 of 29 (0.9655).

## Blocking findings

### Deviation D-M1: The guide must keep calling a built step a placeholder

- **Location:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:111-114`
- **Mapped tasklist item:** Task 5
- **Spec section:** n/a
- **Evidence:** `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:15-15` says "Waves 0, 5 and 9 are built"; `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:1-36` has a full body; `docs/user-guide/commands.md:559-559` lists `watch` among the placeholder files, and the plan makes keeping that list a pass condition.
- **Classification:** Blocking (Decision): an acceptance check requires a false statement. Source: reviewer 1 finding F1. The four deviation categories are for finished work and are not used in a review made before the build.
- **Default remediation:** In plan lines 111 and 114 take `watch` out of the placeholder list, keep the seven files of plan line 20, and let the paragraph say which steps are built.

### Deviation D-M2: A restarted session may reuse its Run without the required rebind

- **Location:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:65-65` and `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:54-59`
- **Mapped tasklist item:** Task 2
- **Spec section:** REQ-716005 (`.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/source.md:74-74`)
- **Evidence:** `src/superclaude/core/WORKER-CONTRACT.md:106-106` says "After every restart or resume the coordinator runs `run-current` first and rebinds to the project's existing Run with `run-use`"; the plan's resumed start state expects "a bound Run is reused".
- **Classification:** Blocking (Decision): a required behaviour and its acceptance check. Source: reviewer 2 finding F1.
- **Default remediation:** In plan lines 54 and 65 say that after every restart or resume the session runs `run-use` on the project's existing Run, also when `run-current` still shows it bound; in lines 58 and 59 add a check and a negative test that fail when only that condition is removed.

### Deviation D-M3: A required check cannot pass after the template is deleted

- **Location:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:92-101`
- **Mapped tasklist item:** Task 4
- **Spec section:** REQ-716014
- **Evidence:** `Makefile:128-141` (the sync target only copies files) and `Makefile:196-207` (the verify target reports any difference, an extra file included); `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:25-25` forbids editing the generated copies by hand.
- **Classification:** Blocking (Missing): an acceptance check that cannot pass. Source: reviewer 2 finding F2.
- **Default remediation:** Add one step to Task 4 that removes the generated `.claude/skills/sc-coordinator-protocol/templates/entry.md` and name it as the one exception in plan line 25.

### Deviation D-M4: The test for the new typed-send rule can pass with a clause deleted

- **Location:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:74-79`
- **Mapped tasklist item:** Task 3
- **Spec section:** REQ-716012
- **Evidence:** the plan allows a test that pins only the bullet's opening words; `tests/skills/test_worker_contract.py:565-574`, `tests/skills/test_worker_contract.py:1436-1447` and `tests/skills/test_worker_contract.py:1914-1921` show the file's negative test blanks every phrase of a rule at once, so it proves nothing about one clause.
- **Classification:** Blocking (Decision): an acceptance check passes while a stated behaviour is absent. Source: reviewer 1 finding F4; the judge ruled it blocking against advocate 1's view.
- **Default remediation:** In plan lines 74 and 79 require the test to pin both clauses (the screen read after every typed send, the proxy check after a refused connection) and to fail when either is removed alone.

### Deviation D-M5: The new startup step can be skipped

- **Location:** `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:48-48` and `src/superclaude/skills/sc-coordinator-protocol/refs/orca-guide.md:13-13`
- **Mapped tasklist item:** Task 2 (`.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:54-59`)
- **Spec section:** REQ-716005
- **Evidence:** both lines tell the session to "go to Wave 1" straight after the guide is loaded, and the plan edits neither.
- **Classification:** Blocking (Decision): a required behaviour. Source: the debate's fault-finding pass (INV-001); neither reviewer raised it.
- **Default remediation:** Add to Task 2 the edit of both sentences so they send the session to the Run rule step first, with an acceptance check and a negative test.

## Medium findings (follow-up candidates)

### Deviation D-M6: A resumed session is not told to repeat the step

- **Location:** `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:40-40`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:54-54`
- **Mapped tasklist item:** Task 2
- **Spec section:** REQ-716005
- **Evidence:** the step is tied to the end of Wave 0, which runs once; `src/superclaude/core/WORKER-CONTRACT.md:106-106` requires the rebind after every restart or resume.
- **Classification:** Medium: the worker rules still impose the duty from another file. Source: INV-002.
- **Default remediation:** Say in the step that it is repeated on every restart or resume, in the same edit as M2.

### Deviation D-M7: The guide would contradict itself about what is built

- **Location:** `docs/user-guide/commands.md:48-48`; `docs/user-guide/commands.md:555-555`
- **Mapped tasklist item:** Task 5 (`.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:111-115`)
- **Spec section:** n/a
- **Evidence:** both guide lines say only Wave 0 is built; `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:15-15` says waves 0, 5 and 9 are; guide line 555 quotes `src/superclaude/commands/coordinator.md:16-16`.
- **Classification:** Medium: no plan check requires the two old sentences. Source: INV-005 and reviewer 1 finding F1.
- **Default remediation:** Let Task 5 correct guide lines 48 and 555 and the quoted command-file line in the same change.

## Notes

- **M8** (reviewer 1 F2). Task 2 gives "the Run id is always read from Orca" as the reason no Run id field is printed; that is a reason not to store the id. Cited: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:54-54`; `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md:34-34`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/source.md:72-72`; `.dev/issues/716/accuracy-check.md:30-30`.
- **M9** (reviewer 1 F3). Task 3 tells the coordinator to probe the worker's proxy port but names no place to find it. Cited: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:74-74`; `src/superclaude/skills/ccsession-tag/ccsession:1391-1395`.
- **M10** (reviewer 1 F5, INV-006). Task 2 runs `run-list` only when no Run is bound; the worker rules say to run both commands before any worker start. Cited: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:54-54`; `src/superclaude/core/WORKER-CONTRACT.md:105-105`.
- **M11** (INV-003). The new bullet goes directly after `Input veto`, where two existing bullets point by position at another rule. Cited: `src/superclaude/core/WORKER-CONTRACT.md:198-203`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:74-77`.
- **M12** (INV-008). The planned order check needs the first occurrence of three verbs in `SKILL.md`, but the plan does not say what happens when a verb is absent. Cited: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:58-58`; `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:61-61`; `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:79-79`.
- **M13** (INV-011). The worker rules may make the coordinator ask the person before a change that deletes a skill file is admitted; Task 4 deletes a template and does not mention it. Cited: `src/superclaude/core/WORKER-CONTRACT.md:446-446`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:92-92`; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/source.md:83-83`.

Dropped in the debate: reviewer 1 finding F6 (withdrawn by its own advocate, the plan line only removes old mentions) and reviewer 2 finding F3 (true, but about the reviewer's own brief and not the plan).

## Checked and found consistent

- The item counts 15 done, 2 partly done, 9 dropped and 1 moved add up to 27 and match the accuracy check.
- The new skill section does not break the startup-order test or the allowed-command test as written; the command table goes from 3 rows to 6, under the limit of 12.
- Task 4 depends on Task 2, so their edits to the same files do not collide.
- Not checked: no test, `make` target or live Orca command was run; issue 786 on GitHub was not read by the reviewers.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 45` = 0.02
- [INFERRED] The plan's statement that the owner ruling of 2026-12-03 on issue 786 narrowed item C5 could not be confirmed from a file on disk (Tier 1 card, T1-F1).

## Recommendations

### Recommendation R-001: Repair the five blocking findings on a copy of the plan

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md`
- **Change:** Apply the default remediation of M1 to M5 above, one finding per edit, and leave every other line as it is.
- **Verifier:** A second review of the repaired copy reports no blocking finding; each of M1 to M5 is marked fixed with the changed plan lines.
- **Linked deviation(s):** D-M1, D-M2, D-M3, D-M4, D-M5
- **Priority:** P0

### Recommendation R-002: Repair the two medium findings in the one medium pass

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md`
- **Change:** After no blocking finding is open, apply the default remediation of M6 and M7.
- **Verifier:** The final review lists neither M6 nor M7 as open.
- **Linked deviation(s):** D-M6, D-M7
- **Priority:** P1
