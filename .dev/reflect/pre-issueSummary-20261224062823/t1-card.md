# Tier 1 reflection card (UC-1)

- Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-062634/source.md`
- Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-062634/TASK-WF-issueSummary-20261224-062634.md`

## Coverage matrix

| Row | Source | Citation | Requirement | Task | Status |
|---|---|---|---|---|---|
| REQ-1734001 | parsed | source.md:56 | The report, tests, guide and wording address the four points | 1-5 | covered |
| REQ-1734002 | parsed | source.md:57 | Address each point without changing scope | 1-5, Constraints | covered |
| INF-001 | inferred | source.md:33 | "Make the role-check report accurately explain who gains or loses approval, including when the retired shared list stops being used." | 1 | covered |
| INF-002 | inferred | source.md:33 | "Strengthen the tests for a failed role read so they catch cleanup being skipped or the issue search starting too early" | 2 | covered |
| INF-003 | inferred | source.md:33 | "Correct the guide's outdated source references" | 5 | covered |
| INF-004 | inferred | source.md:33 | "the repeated step number in the first-run comments" | 4 | covered |
| INF-005 | inferred | source.md:33 | "the skip wording for an organization the computer has left out" | 3 | covered |
| INF-006 | inferred | source.md:33 | "Keep the work within the issue's listed files and preserve the existing approval rules" | Constraints | covered |

## Root-cause and design check

The report's loss loop judges both sides over one list (`cycle.py`, `_roster_read_lines`), so losses cannot occur. Task 1 judges the "after" side over an empty list when `config.approvers_source` is set. `config.approvers_source` is None once roles are on (`load_config`), so only the roles-off source config changes. In the "before" snapshot the launch account is already dropped from a source list, so it is a gain by default and nothing when `approval_launch_account_allowed` is false. The design meaning comes from a coordinator message that the plan quotes; the source says a person must decide it.

## Coverage and acceptance check

Task 2: `record.sweep` abandons any `pending` entry with reason `pending_orphan`; a seeded entry gives one decision line, in memory only on a dry run. Moving the sweep below the stop removes the line; searching first adds the search command. Task 3: the new text holds all five phrases the existing test pins. Task 5: the only `dispatch.py` line numbers in the guide are in the section 12 bullet.

## Structural check

Five tasks in four phases; only Task 5 depends on another (Task 1). Allowed files are respected. Open weakness: Task 1's test needs a fake runner that answers both the list read and the role reads, which the plan does not spell out; the existing helpers in `test_cli.py` each answer only one.

## Verdict

Coverage 1.00 (parsed). No blocking gap found. One Note (the fake-runner detail above).
