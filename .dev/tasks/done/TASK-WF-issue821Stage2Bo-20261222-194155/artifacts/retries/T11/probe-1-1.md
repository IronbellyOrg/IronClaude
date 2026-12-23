29514506ac2ec7178be4c25bce0ec845ce4cf844
family: t18-field-effects
defect form: the T-18 field-effects cell states a rule for every row that holds only for a claimed row
command: grep -n -E "pending_at. = the row|saves the entry back" docs/designs/issue-watcher.md
before:
516:| T-18 | compact row | ... | `pending_at` = the row's `floor`; a cycle saves the entry back and drops the row, `discover` and `status` only read the entry and save nothing | ...
coupled sites: the diagram lines of section 7.3 (compact row --issue examined ... --> its entry again) and the FU-11 row of section 14, both in docs/designs/issue-watcher.md
family: t18-dry-run
defect form: a statement that a cycle saves, without the dry-run exception
command: grep -n -E "saves the entry back|a cycle saves" docs/designs/issue-watcher.md docs/designs/issue-watcher-setup.md
before:
516:... a cycle saves the entry back and drops the row, ...
coupled sites: none other found
after (both families):
516:| T-18 | compact row | the issue is examined by a cycle, or read by `discover` or `status` | its entry again (a `claimed` entry, or the `attempts_exhausted` tombstone) | for a `claimed` row, `pending_at` = the row's `floor`; an `exhausted` row becomes the 
