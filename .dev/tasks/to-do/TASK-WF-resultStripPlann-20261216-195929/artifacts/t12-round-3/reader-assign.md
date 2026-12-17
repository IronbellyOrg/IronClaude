# Reader report: refs/assign.md
Status: complete
## Findings
none
## Checked
Read refs/assign.md (9 lines) in full and compared each sentence with:
- scripts/iterplan.py `_assign` (1537-1585): refuses unless `state.ends_5` (exit 1, "run select first"); a story with no candidate gives `E-ITER-NO-OWNER` (exit 1, message "fix the input and rerun from wave 5"); `plan/assignment.tsv` and `plan/themes.tsv` are written only after that check passes; registered as wave 6 with `--run`.
- data/error-codes.json: `E-ITER-NO-OWNER`, wave 6, effect "not a stop; fix the input and rerun", exit 1.
- scripts/lib/assignment.py (all 406 lines): `is_candidate` (status active, write access, card `needs`, light profile) never reads a `person` ruling, so a `person` ruling does not make anyone a candidate; `rules_1_to_4` ignores a `person` ruling whose value is not among the story's candidates; the `theme-owner` ruling is read per theme in `assign`.
- data/vocabulary.json: `assign_rules` and `split_rules` exist with the names the file cites; `ruling_kinds_approver_or_cited` holds `person`, `ruling_kinds_approver_only` holds `theme-owner`, so the file lists who may record each.
- scripts/lib/rulings.py `_check_value`: `person` and `theme-owner` are recorded with `ruling add` (verb `ruling add` exists in `ALL_VERBS`).
No other sentence disagrees.
## Counts
blocking=0 medium=0 note=0
