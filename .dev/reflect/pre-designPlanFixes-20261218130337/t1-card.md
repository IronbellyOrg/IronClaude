# Tier 1 reflection card (UC-1, pre-execution), second review

Spec: .dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/source.md (236 lines: the design of sections 1 to 9 plus section 10, the findings of the first plan review that the plan must fix)
Tasklist: .dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/TASK-WF-designPlanFixes-20261218-125911.md (11 tasks, 4 phases; a regeneration of a plan whose first review failed with 8 blocking findings)
Author of the card: the orchestrator (single agent). Self-reported confidence: 0.80 (to be re-graded blind).

## Root cause / deviation section (analyzer slice)

I checked each item of section 10 of the spec against the new plan, then looked for defects the regeneration may have introduced.

- Section 10 carried out: the regression gate is in Task 11 acceptance; tests that need a `gh` call moved to Task 4; the scan skips a log that is not proof and the judge in Task 5 owns `version_missing` and `version_mismatch`; the three table rows with `NOT_OUTPUT` and the branch-name cut are Task 2; the Files-table row is in Task 3; the refusal-token exception and the `SCRIPTS` wiring are Task 8; the `refs/run.md:31` edit and the ban test are one task (Task 9); the Will Do and Will Not Do bullets are changed with the command file in Task 7; the `PROMOTED` row is edited in Task 8; the installer is not edited and Task 10 stops and reports instead; the role-values sentences are in Task 7; the whole-word and number-read-back tests are named in Tasks 3 and 6; the seen-flags reset is in Task 1; `release-pipeline.md` is a follow-up note in Task 11; `HOW-WE-WORK.md` lines 239 and 308 are in Task 11; the `PATH` folder without `timeout` is in Task 4.
- C-1 (possible Medium). Task 3's acceptance runs `tests/skills/test_release_testing_baselines.py`, whose A6 scan reads every `gh run ...` or `gh workflow ...` string in a `.sh` file (including header comments and messages). Task 3 documents `gh` command forms in its header and says only in Task 6 how to keep them scoped; Task 3 may fail its own acceptance on an unscoped header line. Ground: plan Task 3 paragraphs 1 and 4, Task 6 last sentence; `tests/skills/test_release_testing_baselines.py:187-244`.
- C-2 (possible Medium). Task 8 acceptance requires three test files to pass in full while `refs/run.md:31` still holds a `gh workflow run ... --repo <coder-repo>` span; the plan says the old exemption stays until Task 9, which is consistent, but Task 8's new `SKILL.md` Wave 3 sentence says the rule is "as `refs/run.md` says" before `refs/run.md` says it. Ground: plan Task 8 and Task 9.
- C-3 (Note). Several task bodies still name source lines by base numbers (`SKILL.md` lines 44, 48, 64, 78 to 80, 100); earlier tasks (Task 2, Task 3, Task 7) add rows and bullets above some of them, so numbers drift between tasks. The tasks quote text to find the place, so the numbers are locators only.
- C-4 (possible Missing). Spec section 7 lists `READ_ONLY` (`tests/skills/test_release_testing_protocol.py:72`) as not extended; the plan does not mention it. No task needs to touch it, so no gap.

## Coverage / acceptance section (qa slice)

Pass 1 (parsed ids by `ID_REGEX`): 0 rows. Pass 2 (inference): 58 quote-pinned rows INF-001 to INF-058 (the 42 of the first review plus 16 for section 10), each a verbatim quote of the line it cites (checked by script, 0 invalid). Containment matching against the new plan (threshold 0.6, stopwords removed): 55 of 58 matched; INF-007 (best ratio 0.571, Task 3), INF-008 (0.545, Task 1) and INF-031 (0.571, Task 7) are unmapped by arithmetic and covered in different words (resume in Task 4, parse_flags in Task 1, STOP rules in Task 7). `coverage_pct` null; `coverage_pct_union` 0.9483; `S_dev_density` 0.0517. `inferred_count (58) > parsed_count (0)`: `coverage_degraded: parsed-sparse`; Tier 1 may not stop.

Acceptance check: every task states a failing-test-first evidence file under `./artifacts/` (Tasks 1 to 10) and names the test files and the tests it needs; Task 11 holds the regression gate with its base comparison.

## Structural section (refactorer slice)

- Order: Task 1 shared parsing; Task 2 settings and their forced test changes; Tasks 3 to 6 the script; Tasks 7 to 9 the text with the tests each edit forces; Task 10 install and release docs; Task 11 user docs and the gate. `Depends on:` names only lower task numbers.
- Blast radius: `parse_flags` has 10 callers in three scripts; Task 1 runs their test files. The text edits are paired with the tests they force in the same task (Will bullets with the command file; `refs/run.md:31` with the ban test; the table rows with `NOT_OUTPUT` and the branch-name cut).
- Size: Task 5 (dispatch to judge, with the largest test list) and Task 8 (SKILL.md edits and eleven generic test changes) are the largest tasks.

## Gaps and degraded notes

- executor_class_source: unknown; anti-self-confirmation guarantee weakened.
- codegraph: index fresh, shell and markdown not indexed (graph:empty); Grep and Read did the lookups.
