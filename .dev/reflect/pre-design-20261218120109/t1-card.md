# Tier 1 reflection card (UC-1, pre-execution)

Spec: .dev/tasks/to-do/TASK-WF-design-20261218-115633/source.md (210 lines, a design document, no labeled requirement ids)
Tasklist: .dev/tasks/to-do/TASK-WF-design-20261218-115633/TASK-WF-design-20261218-115633.md (10 tasks, 4 phases)
Author of the card: the orchestrator (single agent). Self-reported confidence: 0.84 (to be re-graded blind).

## Root cause / deviation section (analyzer slice)

Candidate defects found by reading the plan against the spec and the repository, each with its evidence:

- C-1 (possible Decision defect). Task 2 gives `cmd_run` a temporary body that prints `TEMPLATE_BUILD uncertain why=run_unreadable: the build steps are not installed yet` and exits 1 until Tasks 3 and 4 land. The spec (source.md:85) defines `run_unreadable` as a failed read, so the interim line uses a real state word for a state that is not that state. It is declared in Task 2 as temporary and Task 3 replaces it. Ground: plan Task 2 paragraph 3; source.md:73-76.
- C-2 (Note). The plan quotes `SKILL.md` base line numbers (44, 48, 51 to 55, 64, 78 to 80) in Task 6 and `SKILL.md` line 15 in Task 8. Task 6 adds a Files-table row and new wave text, so base line numbers drift for any edit made after them. Task 6 edits top-down and Task 8 targets line 15, which sits above every Task 6 edit, so line 15 is stable; the other numbers are only locators. Ground: source.md:109-118.
- C-3 (Note). Task 4 says the dispatch test passes the three values as explicit arguments and moves the defaults test to Task 6; the spec's test 3 (source.md:180) is one test. Splitting it is consistent with the spec's intent (defaults read from the parameter table) and is stated.
- C-4 (possible Missing). The spec's section 3.4 says `free text clipped with clip` and the output lines are one quoted literal per state; Task 2 carries both. The spec's section 3.1 says the script writes `USAGE_LINES`; Task 2 carries it. No gap found.
- C-5 (possible Missing). The spec's section 4.5 asks for a new opening-list bullet "Builds the Coder test template." and an Outputs-paragraph clause; Task 8 carries both. No gap found.

Not found: a task that edits `scripts/promote.sh`, `file-tests.sh`, `record.sh`, any template or `refs/result.md` (the spec says not to); the plan's Constraints repeat this.

## Coverage / acceptance section (qa slice)

Pass 1 (parsed ids by `ID_REGEX`): 0 rows. The design has no `R-`, `REQ-`, `SPEC-` or `T-` ids (its `F1` to `F10` and `D1` to `D9` do not match the regex). Pass 2 (inference): 42 quote-pinned rows INF-001 to INF-042, each a verbatim quote of the spec line it cites (checked by script: 0 invalid). Containment matching (threshold 0.6, stopwords removed, script `/tmp/reflect_cov.py`, matrix in `artifacts/coverage-matrix.json`): 38 of 42 matched; 4 unmapped by arithmetic: INF-007 (best ratio 0.571, Task 2), INF-008 (0.545, Task 1), INF-009 (0.583, Task 1), INF-031 (0.571, Task 8). Reading them by hand, each is covered by the named task in different words (resume in Task 3, parse_flags in Task 1, STOP rules in Task 8): the near-threshold ratio is a wording effect, but they stay reported as unmapped in the union fields. `coverage_pct` (parsed-only) is null; `coverage_pct_union` is 0.9048; `S_dev_density` is 0.0952. `inferred_count (42) > parsed_count (0)`: the parse-density guard fires, `coverage_degraded: parsed-sparse`, and Tier 1 may not stop.

Acceptance check: every task has `Acceptance criteria` with at least one bullet naming a file, a command or an observable output; each Task 1 to 9 states the failing-test-first evidence file under `./artifacts/`.

## Structural section (refactorer slice)

- Ordering: Task 1 (shared parsing) then the script in Tasks 2 to 5, then text in Tasks 6 to 8, then docs in Tasks 9 and 10. `Depends on:` names only lower task numbers.
- Blast radius: the shared `parse_flags` has 10 callers in three scripts (listed in the grounding artifact); each caller passes its own allowed-names string, so the three new flag names do not become options of those callers. Task 1 runs their test files.
- Test pins touched by the text edits: the plan lists `PLACEHOLDERS`, `placeholder_values`, `concrete`, `command_forms`, `commands_of_text`, the `ROLES` assertion, `len(arms)`, the branch-name test and the `gh workflow run` exemption (source.md:193); I confirmed by Grep that these names exist at the lines the plan now uses (`:106`, `:805`, `:823`, `:791`, `:233`, `:848`, `:899`, `:623`, `:1215`).
- Size: Task 6 (SKILL.md plus the protocol test) is the largest single task.

## Gaps and degraded notes

- executor_class_source: unknown (no `--executor-model`); anti-self-confirmation guarantee weakened.
- codegraph: index fresh, but the changed files are shell and markdown, which it does not index (graph:empty); Grep and Read did the lookups.
