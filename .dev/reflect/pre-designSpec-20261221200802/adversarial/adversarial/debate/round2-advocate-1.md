# Round 2 advocate for Variant 1 (rebuttals)

Paths are relative to the repo root. "plan" = `.dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md`, "source" = `source.md` in the same folder. Every line cited was opened this round. I re-ran `gh pr list --help`: its only size flag is `-L, --limit int` (output line 28); there is no page or cursor flag.

## D1. C-002 (gh paging): I move to Blocking (Decision)

Steelman of the opponent: Task 10 (plan:181) accepts "exactly one template" ending `--limit 100` and rejects "every other `gh` argv"; its criterion (plan:184) rejects "an extra flag". `check` compares token by token at equal length (`src/superclaude/cli/engine/allowlist.py:55-58`). Task 11 (plan:195) wants "at most 3 pages of 100" and its criterion (plan:198) wants tests for "paging with reordered and missing pages". Both are runnable acceptance lines in one plan, and no argv that `gh pr list` accepts can ask for page 2.

What I concede: my Round 1 reason for Medium was that the flaw starts in source:119-121 and the fix is wording. True, but it does not change what the executor faces: two criteria that cannot both be met. It is worse than I said. A test double that returns "page 2" on a repeat of the same argv would pass plan:198 while modelling a gh feature that does not exist, so the criterion can go green on fiction. And a result capped at 100 with no truncation signal reads as "PR 101 is gone", the false `pr_gone` that plan:195 forbids.

Final: Blocking (Decision). Fix wording:
- Task 10 template: change `--limit 100` to `--limit 300` (still one template).
- Task 11: replace "Paging is bounded (at most 3 pages of 100)" with "One call, no paging (gh has no page flag). A result with exactly 300 rows is recorded as unscanned (truncated, unknown coverage), never as pull requests disappearing."
- Task 11 criterion (plan:198): replace "paging with reordered and missing pages" with "a result of exactly 300 rows gives an unscanned source and no `pr_gone`; reordered rows are not a change; a row missing after a complete read gives `pr_gone`".
- Add a note that the plan departs from source:121 ("3 pages of 100") on purpose.

## D2. X-003 / C-005: Task 8 and Task 2 are both Blocking (Missing)

Gate (`src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:32`): a task that "adds or changes a CLI command or flag, an automation or its prompt, a hook, or a rule an agent reads at session start" needs a `- Start state:` bullet; the only opt-outs are two exact `none` texts, and "any other `none` text is a STOP `E-GATE`". A failed gate deletes the plan (`quality-gates.md:47`). A grep of the plan finds the bullet only at plan:173 (Task 9) and plan:241 (Task 13).
- Task 8 (plan:151-159): changes the text and JSON output of `status_command`; no bullet. Task 9, in the same function, got one. Firm.
- Task 2 (plan:46-59): I said Medium; the opponent is right. Its own prose (plan:50) says a hand tick inside an Orca terminal and a cron tick launch differently, and the change is to the environment the tick gives its worker. Neither opt-out would be true ("reads no runtime id at start" and "launch path unchanged" are both false), so only a real bullet passes the gate, and the plan has none.
- Fix Task 2: `- Start state: hand tick inside an Orca terminal with ORCA_AGENT_SESSION_ID and ORCA_TERMINAL_HANDLE set; the worker environment lacks both (test_root_tick_drops_orca_identity)`. Fix Task 8: `- Start state: none, reads no runtime id at start: src/superclaude/cli/engine/cli.py:181` (line as named in plan:155; I did not open cli.py).
- Note (ungraded): read literally, "an automation" could also pull in Tasks 3-7 and 11, which change watcher behaviour inside the same cron tick. I read the gate as being about how something is launched, which only Task 2 changes. The merged verdict should say so, so nobody over-fixes.

## D3. C-006 (fail-before records): Medium

I was wrong in Round 1 to say the plan "records" fail-before for Tasks 2, 3, 5. They state the criterion (plan:57, 80, 116) but keep no record. Source:177 says "the plan records both runs". What exists:
- Record kept: Task 1 only (`./artifacts/t1-mutation.md`, plan:42). Task 14 states "fail against the text as it is before the edit" (plan:254), no artifact.
- Criterion stated, no record: Tasks 2, 3, 5.
- Neither: Tasks 4 (plan:94), 6 (131), 7 (145), 8 (158), 9 (170), 10 (184), 11 (198), 12 (215-217), 15 (268 lists tests, no fail-before).
Counter-evidence: a plan-wide rule at plan:24 says every new test is shown to fail first, recorded in the task's artifact file. That is why this is Medium, not Blocking: the executor is told once, and the gap is that no task's acceptance line checks it. The Q5 claim that Task 10's tests "pass before" stays dropped (no `check_gh` exists, so they fail).
Fix: add to Tasks 2 to 12 and 15 one bullet: "each new test fails before the change and passes after; both runs recorded in `./artifacts/t<N>-red-green.md`".

## D4. C-009 (Q8) Note; Q9 Medium

Q8: the matrix is the review run's own file, `.dev/reflect/pre-designSpec-20261221200802/artifacts/coverage-matrix.json` (`coverage_pct_union` 0.6875 at line 5; REQ-1347003 at line 28, REQ-1347004 at line 38). The REQ criteria are at source:281-282 (opened). The spans Q8 lists are delivered by tasks (wire cap in Task 6, guide and runbook in Task 14, status in Task 8), so no plan task is missing; the defect is in the review's matrix. Final: Note, no plan change.
Q9, four items checked:
- Q-D1 runbook row: source:239 says "Record this in the runbook". Plan:22 states the default, but Task 15 (plan:266) lists D-1, the line form, LC4, LC8, LC9 and the live check with no Q-D1 row, and Task 14 has none. Undelivered. Medium.
- I5 second half: source:223 "the watcher's durable state is never reset to turn health green". The only related plan line is Task 7's "`watch.json`, which stays absent" (plan:142). Source section 6 (source:181-194) has no test row for it either. Undelivered, but nothing in the plan resets state; Medium only because the invariant has no test. One bullet in Task 7 fixes it.
- Start-up sentence: Task 13 (plan:233) reads `superclaude engine status` once with no module filter, so `asks` is not excluded. Note.
- Read-only D-1 run: source:166 says "any agent, read-only"; plan:19 and Task 15 leave host steps to the coordinator and default the row to "not run" unless evidence exists. A scope choice, honestly recorded. Note.
Final for Q9 as a whole: Medium (Q-D1 row and I5 bullet); the other two Note.

## D5. Q10 (one pull request): Medium

Source:141 says the pull request that records LC4, LC8 and LC9 also carries the WC-16 correction; source:213 leaves the pull request split "for the plan"; the criterion (source:281) says "same pull request". Task 13 (plan:222-241) and Task 15 (plan:258-268) say nothing about a shared pull request, and no `Depends on` joins them. I said Note; since the spec hands the decision to the plan and the plan never makes it, it is a missing item, not wording. Medium, not Blocking: one run of `/sc:implement` ends in one pull request by default. Fix: Task 15 bullet "the Task 13 contract edits and these rows ship in one pull request".

## Changes to my Round 1 table
C-002 Medium to Blocking (Decision); X-002 likewise. C-005 and X-003: Task 2 Medium to Blocking (Missing). C-006 Note to Medium. C-010: Q9 Medium (two of four items), Q10 Note to Medium. Unchanged: C-001 and C-004 Blocking (Decision), C-003 and X-001 Medium, C-007 and C-008 Medium, C-009 Note, C-011 Note, C-012 not a finding.
