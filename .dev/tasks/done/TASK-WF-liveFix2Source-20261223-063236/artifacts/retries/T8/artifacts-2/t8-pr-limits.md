## Known limits

- A silent session with no Orca row, a doubtful join between a row and its log, or an unsettled row Orca does not call live is not reported silent.
- A single command that runs longer than 45 minutes reads `live but silent`.
- A follow-up Dispatch in a reused terminal shows on the earlier row.
- The first scan after this change may announce several silent rows. A watcher that has not seeded yet stores every row without a wake, silent ones included, so a worker already silent at that first scan is not announced until it changes. A watcher that is already seeded announces at once a silent row it never stored, and a row it did store only after a second scan confirms the change.
- A silent row that leaves the sweep window wakes once more.
- A session on a closed job that replied again and then rests for more than 45 minutes reads `live but silent` and wakes, once for each such rest; only a session with no job moves between `working` and `could not determine` without a wake as a matter of course.
- A known row (not held) that is unread sends no wake for its change, including a still-open task's `live but silent` row with an unreadable contract or a transcript that changed during the read.
- A state file written before this change does not say which rows were settled, so a settled row whose class differs on the first scan after the upgrade can wake once.
- A log over 4 MiB whose read end holds no reply reads `live but silent` even while one of its helpers is writing.
- After a finished worker's worktree is removed its row can read `live but silent` if Orca still calls it live (how often it does is unverified); the watcher sends no wake for that.
- The report still works out the age of a question from the time the scan started, so a question written during the scan shows an unknown age.
- A change recorded without a wake can be undone when an older unsent watcher message is accepted on resend; a worker that was silent, replied and went silent again in that moment is then not announced a second time (found by reading, not reproduced).
- `make check-plugin-mirror` does not exist and was not run.
