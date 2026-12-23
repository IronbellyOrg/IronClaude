## Known limits

A settled row is one whose job Orca reports as succeeded, partial or failed. The class lines hold for a row that no earlier rule takes (waiting on a person, stalled, fenced).

Which rows read `live but silent`:

- A silent session with no Orca row, a doubtful join between a row and its log, or an unsettled row Orca does not call live is not reported silent.
- A command longer than the limit reads `live but silent`: a worker with an open job that Orca calls live and a readable joined log, whose single command runs longer than 45 minutes with no reply from it or its helpers meanwhile.
- A follow-up Dispatch in a reused terminal shows on the earlier row when it runs in the same session.
- A log over 4 MiB of which only the end was read, with no reply in that part, can read `live but silent` even while a helper is writing, because the time is then counted from the job start.
- After a finished worker's worktree is removed, its row can read `live but silent` if Orca still calls it live (how often it does is unverified). The watcher sends no wake for that when it had stored the row as `finished` and nothing else about the row changed.

When the watcher wakes:

- The first scan after this change may announce several silent rows. What happens to a silent row depends on what the watcher had stored:
  - The watcher has not seeded yet: its first complete scan stores every row without a wake, silent ones included, so a worker already silent then is not announced by that scan. A seed that follows a state file set aside as unusable sends one full-state message instead.
  - The watcher is seeded and has no record of the row: it wakes at once.
  - The row is held (first seen as `could not determine` and not announced yet): it wakes at once.
  - The row was first seen after the seed while it was asking a question: it is announced at once when the question is gone.
  - The row was stored by the seed while it was asking a question: its first state after the question is recorded without a wake, `live but silent` included.
  - Any other stored row: it is announced only after a second scan, at least 4 minutes after the first, reads the same change.
- A known row (not held) that is unread sends no wake for its change. This includes a `live but silent` row whose transcript changed during the read, or whose contract could not be read while its job is open. A row first stored while it was asking a question follows the lines above instead.
- A silent row that leaves the window wakes once more: when the last reply on a settled job falls out of the sweep window, the row changes class, unless Orca still calls it live and nothing proves it finished.
- A session on a settled job that replied again more than 60 seconds after the close and then rests for more than 45 minutes reads `live but silent` while that reply is inside the window, and can wake once for each such rest.
- A move from `live but silent` back to `working` is recorded without a wake when nothing but class, rule and progress changed. So is a move between `working` and `could not determine` for a session with no Orca row, or for a row that was settled when stored and is settled now.
- A state file written before this change does not say which rows were settled, so a settled row that moved between `working` and `could not determine` across the upgrade can wake once.
- A change recorded without a wake can be undone when an older unsent watcher message is accepted on resend. A worker that was silent, replied and went silent again in between may then not be announced a second time (found by reading, not reproduced).

Other:

- The report still counts the age of a question from the start of the scan, so a question written during the scan shows an unknown age.
- `make check-plugin-mirror` does not exist and was not run.
