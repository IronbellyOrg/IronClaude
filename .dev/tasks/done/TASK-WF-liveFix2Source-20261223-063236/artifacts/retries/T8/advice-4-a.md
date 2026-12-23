model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T8.AC1 | The count was right. It is unmet only through F3.3 (`review-3.md:2`, `review-3.md:10`). The false sentence, "it does when the brief says `report blocked` or the contract names a halt", was added to explain the rule order (`attempt-3.diff:57`). The code also treats a brief with no gate line as `report blocked` (`src/superclaude/cli/sweep/classify.py:841-842`). | Nine classes in all four files. Remove the rule-order bullet and the doubt bullet completely (steps 2 to 5). |
| T8.AC2 | Not missed (`review-3.md:3`). | Same list, with two wording changes explained in step 7. |
| T8.AC3 | The limit was present (`attempt-3.diff:59`, `attempt-3.diff:97`). It is unmet only through F3.3 (`review-3.md:4`). | Keep the limit sentence word for word (text L). |
| T8.AC4 | Not missed (`review-3.md:5`, `extras-3.log:1-11`). | Run the checks again, because the text changes (step 8). |
| T8.AC5 | Not missed (`review-3.md:6`, `attempt-3.diff:135`). | Add the same sentence again (step 6). |

differs-by: The guides stop restating the classifier. Every earlier attempt tried to give the full conditions for each class, and each repair added another condition that could be wrong. This one says what each class tells the reader, using only "can" and "only ... can" statements. It has no rule-order list, no `blocked` contract sentence, no 60-second or sweep-window condition and no doubt paragraph.

steps:

1. Use these texts exactly. The files are assumed to be back at the task's start.

   **W (working)**
   ```
   `working` rests first on the session's own log: a reply, its own or a helper's, in the last 45 minutes can make a session `working`, even when Orca reports its job as succeeded, partial or failed (a closed job). The rules for `waiting on a person` are tried before it and can take the row.
   ```
   Source: `classify.py:328-349`, `:466-475`, `:604-616`, `:1086-1091`; `models.py:30` (45 minutes).

   **F (Orca fields, guides only)**
   ```
   Without such a reply, a worker can still be `working` when Orca's liveness verdict is `live`, its outcome is `in_progress`, and its `agentWait` field is present and null. The names of those fields were captured from a running worker on 2026-11-16. What a non-null `agentWait` means was never captured and stays UNVERIFIED: an earlier rule takes such a row before `working` is tried.
   ```
   Source: `classify.py:371-379`, `:476-486`.

   **S (live but silent)**
   ```
   `live but silent` is a request to look at a worker, never a stall verdict. Only a worker with an Orca row and a readable log joined to it can get it, when the sweep read no reply from the session in the last 45 minutes and either Orca still calls the worker live, or a reply, its own or a helper's, came after Orca closed the job. One command that runs longer than 45 minutes can look the same.
   ```
   Source: `classify.py:417-450`. These are necessary conditions only, so a finished worker that Orca still calls live does not contradict them.

   **L (first limit)**
   ```
   A silent session with no Orca row, a doubtful join between a row and its log, or a job that is not closed and that Orca does not call live is not reported silent.
   ```
   Source: `classify.py:424-431`, `:1312-1318`.

2. `docs/user-guide/orchestrator-mode.md`
   - Line 65: `- Every session lands in one of nine classes: `waiting on a person`, `stalled (proved)`, `fenced`, `working`, `finished`, `idle`, `person session (active)`, `could not determine` and `live but silent`.`
   - Line 74: replace the whole bullet with two bullets: `- ` + W + space + F, then `- ` + S + space + L.
   - Line 100, last sentence: `The sweep lists settled workers whose contract it could not read, and that match no other rule, under "Settled workers with no contract read".`

3. `docs/user-guide/commands.md`
   - Line 910: change "eight classes" to "nine classes" and end the list with "could not determine, live but silent)".
   - Line 910: replace the sentence that starts "Workers that settled in Orca" with:
     ```
     Workers that settled in Orca, have no readable contract and match no other rule are listed under "Settled workers with no contract read" inside could not determine, and having no readable contract never makes a worker finished or safe to close; the one exception is a worker whose Orca body starts with `guard refused:`, which its own rule can class as finished without a contract, and which is not in that group.
     ```
     "Can class" replaces "is classed", because `live but silent` and `working` are now tried before `finished` (`classify.py:529-535`, `:604-616`).
   - Line 918: replace the whole bullet with the same two bullets as in step 2.

4. `docs/user-guide/flags.md` line 308: change "8 classes" to "9 classes". Change nothing else.

5. `src/superclaude/commands/sweep.md`
   - Line 14: change "eight classes" to "nine classes", and make the examples "(for example working, waiting on a person, idle, finished, stalled (proved), live but silent, or could not determine)".
   - Line 14: replace the two sentences from "Workers that settled in Orca" to "it is not in this group." with:
     ```
     Workers that settled in Orca, have no readable contract and match no other rule are listed under "Settled workers with no contract read" inside could not determine; having no readable contract never makes a worker finished or safe to close. The one exception is a worker whose Orca body starts with `guard refused:`: its own rule can class it as finished without a contract, and it is not in this group.
     ```
   - After line 14, add a blank line and one paragraph: W + space + S + space + L. Leave F out.
   - Leave the next paragraph ("The report also states, as facts to review") untouched. `tests/commands/test_sweep_command.py:523-544` pins it.

6. `src/superclaude/core/WORKER-CONTRACT.md` line 155, at the end of the bullet, add:
   ```
   A wake whose row moves to `live but silent` is the same inspection prompt as `quiet`, never a stall verdict.
   ```

7. Write `artifacts/t8-pr-limits.md` in the task package with exactly the text below. It is attempt 3's list with two changes:
   - The long-command line now says the job is open, because a finished worker that Orca still calls live reads `finished` (`classify.py:439`).
   - The unread-row line no longer says "until a scan reads it", because a row that starts waiting on a person is stored without a wake even while unread (`changes.py:411-418`).
   ```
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
   ```
   Source: `changes.py:209-258`, `:261-278`, `:316-322`, `:338-438`; `src/superclaude/cli/coord_watch/observation.py:371-399`, `:503-511`; `src/superclaude/cli/sweep/report.py:357-362`.

8. Check, in this order:
   - `grep -cF` with the exact text of W, S and L prints 1 for each in `orchestrator-mode.md`, `commands.md` and `sweep.md`. F prints 1 in the two guides only.
   - `grep -nF -e 'first rule that matches wins' -e 'report blocked' -e 'more than 60 seconds'` on `docs/user-guide/orchestrator-mode.md`, `docs/user-guide/commands.md` and `src/superclaude/commands/sweep.md` shows no line added by this task.
   - `grep -rnE "(8|eight) classes" docs src/superclaude plugins` prints nothing about the sweep.
   - Run `make sync-dev`. Then save `make verify-sync` as `t8-sync.log`, `make lint` as `t8-lint.log`, and `uv run pytest tests/sweep tests/coord_watch tests/observe` as `t8-test.log`, all in the package's `artifacts/` folder.
   - `git diff --cached --name-only -- .claude` prints nothing.

9. If a later review finds a sentence false, delete or weaken that sentence in all three files. Do not add a condition to it: F3.3 came from adding one.

Skipped: the exact conditions for each class stay in `classify.py`, not in the guides, so a reader who wants them must look there. I checked the wording by reading the code only and ran no command or test. The resend limit rests on reading `src/superclaude/cli/coord_watch/pending.py`, not on a reproduction.
