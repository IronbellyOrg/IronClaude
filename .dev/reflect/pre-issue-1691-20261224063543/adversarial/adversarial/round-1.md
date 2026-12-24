# Round 1 advocate statements (condensed by the orchestrator, verdicts kept as given)

## Advocate for variant 1 (analyzer card)

- Steelman of variant 2: results are recorded per test name; a file that skips as a whole records no names, so it can be read as a removal, which listing already allows. All ten requirements map to tasks.
- Holds: `tests/ci_support/record.py:136-141` puts such a file only in `skipped_files`; `check_compare` never reads it (`scripts/ci_selection.py:1093-1132`). A passing test moved to a new file that skips as a whole, both names listed plainly, exits 0 under the plan.
- Concedes: with a rename line the case already exits 1 (the pair does not apply, the old name stays unexplained); "newly skipped" was too narrow, a target file already skipped before the change would slip through; the moved-test idea needs results from all groups.
- A-001: REJECT.
- Smallest change: an expected entry (for a rename line its new name) whose file is in `skipped_files` of a candidate record of the group is a problem. One check: old passed, new file skipped as a whole, listed by name and by file, exit 1.
- Winners: S-001 v1 55%, C-001 v1 92%, C-002 v1 65%, C-003 v1 60%, X-001 v1 88%, A-001 v1 97%.

## Advocate for variant 2 (qa card)

- Steelman of variant 1: a whole-file skip leaves no results, so an old name can be accepted without seeing a replacement (`record.py:136-141,329`; `ci_selection.py:1121-1129`).
- Holds: the issue's fix text asks about "a candidate-only id whose result is not passed"; a file skipped before collection is not requested. The moved-test limit is stated openly in the plan.
- Concedes: it did not examine collection-time skips; no check renames a name that itself holds an arrow.
- A-001: QUALIFY (the fact holds; only variant 2 assumed it).
- Winners: S-001 v2 98%, C-001 v2 88% (on whether it blocks), C-002 v2 94%, C-003 v1 94%, X-001 v2 88%, A-001 v1 99% (on the code fact).
