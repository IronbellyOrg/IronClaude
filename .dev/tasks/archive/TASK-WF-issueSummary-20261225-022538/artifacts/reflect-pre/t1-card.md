# Tier 1 reflection card (mode pre)

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md` (called "plan" below)
Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/source.md` (called "spec" below)

## Deviation section (analyzer)

- T1-F1. Task 2 builds a narrower form of item C5 than the spec quotes. Spec line 74 asks to create a Run on first start, store its id and prove it with a kill-and-restart test. Plan line 54 builds one startup step with no stored id, no Run creation and a static order test, and names "the owner ruling of 2026-12-03" held by issue 786 as the reason. The ruling text is not in the package or in `.dev/issues/716/accuracy-check.md` (its row 8, line 32, only says the skill step is missing and issue 786 is open). The narrowing is stated openly, so a reader is not misled, but a reviewer cannot confirm the ruling from disk. [INFERRED: the ruling was read from GitHub while planning.] Suggested grade: Note.
- T1-F2. Spec line 50 says the `--take` option merged in from issue 809 is not built. No task builds it. Plan line 21 holds it as stop-and-ask point B and forbids adding a flag. This follows the coordinator's direction that nothing is built on an unanswered question. Suggested grade: Note.
- T1-F3. Task 3 covers item C12. Spec line 81 lists, as done-when, a playbook file in the skill refs and a test that every worker state has a row and no row approves a permission prompt. Plan line 74 says the worker rules file is the playbook "and that stays so" and adds only the owner's typed-send rule. The plan does not name the existing test that pins the state table, so after Task 3 the status of the older half of C12 rests on Task 1's status record (plan line 37). Suggested grade: Note (wording of evidence, no wrong behaviour).
- No contradiction between tasks was found. Counts in Task 1 (15 done, 2 partly done, 9 dropped, 1 moved; plan line 41) add up to 27 and match the nine dropped items listed at plan line 44.

## Coverage section (qa)

- Parsed requirement ids in the spec: 27 (REQ-716001 to REQ-716027, spec lines 70 to 96). Every id appears on exactly one `Covers:` line of the plan (lines 35, 52, 72, 90). coverage_pct = 27/27 = 1.0.
- Inferred rows (Pass 2): INF-001, spec line 50, quote "Each item must be built and tested, or recorded as dropped." matched to Task 1 by word containment (item, built, dropped of five content words, ratio 0.6, computed by hand). INF-002, spec line 50, quote "The `--take` option merged in from #809 is also not built." matches no task (ratio 0.4 against Task 1), so it is unmapped in the union set.
- coverage_pct_union = 28/29 = 0.9655. S_dev_density = 1/29 = 0.0345. inferred_count 2 is below parsed_count 27, so the parse-density guard does not fire.
- Acceptance checks are runnable: each task names test files or a file listing and a saved log under `./artifacts/`.
- The two `Start state:` bullets of Task 2 (plan lines 64, 65) expect evidence files that say "not run" (plan line 66), because a worker cannot open a coordinator session. That leaves both start states unproven by a live run.

## Structure section (refactorer)

- S_scope = 5 tasks. S_domains = 3 (product source under `src/superclaude/`, tests, docs).
- Order and blast radius: Task 4 depends on Task 2 because both edit `SKILL.md` and `tests/skills/test_coordinator_protocol.py`; Task 5 depends on Task 4. Task 3 touches a different file pair and has no dependency.
- Checked against the code: dispatch verbs first appear in `SKILL.md` at line 61, after `## Waves` (line 53), so a step inserted before line 53 can satisfy the order check of plan line 58. `check_ordering` (`tests/skills/test_coordinator_startup_contract.py:50-76`) allows one `## Wave N` heading only, which is why the plan names the heading `## Run rule step`.
- Checked against the code: the phrases Task 4 forbids occur today only in the lines Task 4 names (`SKILL.md` 33, 34, 66, 68; `refs/return-contract.md` 3, 5, 6; `refs/merge-gate.md` 6; `templates/entry.md` 3; `commands/coordinator.md` 32).
- Risk: the new bullet of Task 3 holds the words `orca terminal send` in the "Answers and acks" part. `tests/skills/test_worker_contract.py:5400-5405` limits those words only inside the Issue pipeline duties section, so the bullet does not trip it.

## Recommendations

- Proceed to build. Before Task 2, save the text of issue 786 that carries the 2026-12-03 narrowing next to Task 1's status record, so the evidence for T1-F1 is on disk (target: `./artifacts/t1-item-status.md`, row C5; check: the row quotes the ruling and its date).
- In Task 1's row for C12, name the existing test that pins the worker state table, or write "evidence path not found" (target: `./artifacts/t1-item-status.md`, row C12).
