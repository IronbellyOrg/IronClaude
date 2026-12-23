model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T8.AC1 | The count was right in every file (attempt-3.diff:48, :73, :86, :120). It is unmet only through F3.3 (review-3.md:2, :10). The added sentence says a `blocked` contract "otherwise" can read `working` (attempt-3.diff:57). The code treats a brief with no gate line as `report blocked` (src/superclaude/cli/sweep/classify.py:841-842), so that row waits (classify.py:276-277). | Keep the count edits. Delete the rule-order and doubt bullets, and say nothing about `blocked` contracts. |
| T8.AC2 | Not missed (review-3.md:3). | Restore the accepted limits text with one word weakened (step 6). |
| T8.AC3 | The limit was present (attempt-3.diff:59, :97). It is unmet only through F3.3 (review-3.md:4, :10). | Keep the limit sentence word for word inside text S. |
| T8.AC4 | Not missed (review-3.md:5; extras-3.log:5, :7, :11). | Run the checks again (step 7). |
| T8.AC5 | Not missed (review-3.md:6; attempt-3.diff:135). | Add the same sentence again (step 5). |

differs-by: The guides state only what must be true for a row to read `working` or `live but silent`, and say outright that this is no guarantee. Every earlier attempt wrote "a row is X when ...", which each unlisted exception makes false. Each review found one (review-1.md:8-9, review-2.md:12, repair-3-1.md:3, review-3.md:10), and each fix added another sentence that could be wrong.

steps:

1. Use these two texts exactly, on one line each. Do not add a rule order, a list of exceptions, or any mention of `blocked` contracts, gate lines or the `finished` rule.

   **W (working):**
   ```
   `working` rests on one of two things. The first is the session's log: the session replied, or the log of one of its helpers changed, in the last 45 minutes. This can hold even when Orca does not call the worker live, or has already closed its job (reported it as succeeded, partial or failed). The second is Orca's word: its liveness verdict is `live`, its outcome is `in_progress`, and its `agentWait` field is present and null. Neither is a guarantee: another rule, or doubt about the evidence, can still give the row another class.
   ```
   Checked against classify.py:328-349 and :458-487 (the only two ways to match), :604-616 (other rules), :1086-1091 (reply or helper log) and :1312-1318 (doubt).

   **S (live but silent):**
   ```
   `live but silent` is a request to look at a worker, never a stall verdict: one command that runs longer than 45 minutes can read the same. Only a row with an Orca row and a readable log joined to it can read this. More than 45 minutes must have passed since the session last replied or a helper's log last changed, whichever is later (or since the job start, when the sweep has no usable time for either). Orca must also still call the worker live, or that last reply or change must have come after Orca closed the job. As with `working`, another rule or doubt about the evidence can still give the row another class. A silent session with no Orca row, a doubtful join between a row and its log, or a job that is not closed and that Orca does not call live is not reported silent.
   ```
   Checked against classify.py:423-441 and :1086-1091.

2. `docs/user-guide/orchestrator-mode.md`:
   - Line 65, replace the bullet with:
     ```
     - Every session lands in one of nine classes: `waiting on a person`, `stalled (proved)`, `fenced`, `working`, `finished`, `idle`, `person session (active)`, `could not determine` and `live but silent`.
     ```
   - Line 74, replace the whole `working` bullet with two bullets, W then S. At the end of the W bullet, on the same line, add:
     ```
     The names of those Orca fields were captured from a running worker on 2026-11-16. What a non-null `agentWait` means was never captured and stays UNVERIFIED; a row with one never reads `working`.
     ```
     The last clause holds because rule 4 takes every such row that is still unmatched before `working` is tried (classify.py:371-379, :604-616).
   - In the line that starts "The option table is in [CLI groups]", replace the last sentence with:
     ```
     The group "Settled workers with no contract read" in the sweep report holds only settled workers with no contract read that no other rule classed.
     ```
     Checked against classify.py:599-601 and src/superclaude/cli/sweep/report.py:571.

3. `docs/user-guide/commands.md`:
   - Line 910, change "eight classes" to "nine classes" and end the list in brackets with "could not determine, live but silent)".
   - Line 910, replace the text from "Workers that settled in Orca" up to and including "is not in that group." with:
     ```
     The group "Settled workers with no contract read" inside could not determine holds only settled workers with no contract read that no other rule classed. Having no readable contract never makes a worker finished or safe to close; a worker whose Orca body starts with `guard refused:` can be classed finished without one, by its own rule, and is then not in that group.
     ```
     Leave the rest of the line as it is.
   - Line 918, replace the whole `working` bullet with the same two bullets as in step 2, including the two sentences after W.

4. `docs/user-guide/flags.md` line 308: change "8 classes" to "9 classes". In `src/superclaude/commands/sweep.md`:
   - Line 14, change "eight classes" to "nine classes" and "stalled (proved), or could not determine" to "stalled (proved), live but silent, or could not determine".
   - Line 14, replace the text from "Workers that settled in Orca" up to and including "it is not in this group." with the same replacement text as in step 3.
   - Directly after line 14, add a blank line and one new paragraph: W, a space, then S. Leave out the two `agentWait` history sentences.
   - Leave the next paragraph alone, because tests/commands/test_sweep_command.py:523-544 pins two sentences in it. Do not point to a `docs/` path, because this file is installed into other projects.

5. `src/superclaude/core/WORKER-CONTRACT.md` line 155, add at the end of the bullet:
   ```
   A wake whose row moves to `live but silent` is the same inspection prompt as `quiet`, never a stall verdict.
   ```

6. Write `artifacts/t8-pr-limits.md` in the task package with the text below. It is the text review 3 accepted, and I re-read it against changes.py and observation.py. The one change is "shows an unknown age" to "can show an unknown age", because a question less than one second newer than the scan start rounds to age 0 (report.py:361-362).
   ```
   ## Known limits

   A settled row is one whose job Orca reports as succeeded, partial or failed. The class lines hold for a row that no earlier rule takes (waiting on a person, stalled, fenced).

   Which rows read `live but silent`:

   - A silent session with no Orca row, a doubtful join between a row and its log, or an unsettled row Orca does not call live is not reported silent.
   - A command longer than the limit reads `live but silent`: a live worker with a readable joined log whose single command runs longer than 45 minutes, with no reply from it or its helpers meanwhile.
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
   - A known row (not held) that is unread sends no wake for its change until a scan reads it. This includes a `live but silent` row whose transcript changed during the read, or whose contract could not be read while its job is open. A row first stored while it was asking a question follows the lines above instead.
   - A silent row that leaves the window wakes once more: when the last reply on a settled job falls out of the sweep window, the row changes class, unless Orca still calls it live and nothing proves it finished.
   - A session on a settled job that replied again more than 60 seconds after the close and then rests for more than 45 minutes reads `live but silent` while that reply is inside the window, and can wake once for each such rest.
   - A move from `live but silent` back to `working` is recorded without a wake when nothing but class, rule and progress changed. So is a move between `working` and `could not determine` for a session with no Orca row, or for a row that was settled when stored and is settled now.
   - A state file written before this change does not say which rows were settled, so a settled row that moved between `working` and `could not determine` across the upgrade can wake once.
   - A change recorded without a wake can be undone when an older unsent watcher message is accepted on resend. A worker that was silent, replied and went silent again in between may then not be announced a second time (found by reading, not reproduced).

   Other:

   - The report still counts the age of a question from the start of the scan, so a question written during the scan can show an unknown age.
   - `make check-plugin-mirror` does not exist and was not run.
   ```

7. Check, in this order:
   - `grep -cF` with the exact text of W, then of S, prints 1 for `orchestrator-mode.md`, `commands.md` and `sweep.md`.
   - `grep -nE "first rule that matches|whatever Orca says|contract on a job that is not closed"` on those three files prints nothing.
   - `grep -rnE "(8|eight) classes" docs src/superclaude plugins` prints nothing about the sweep.
   - Run `make sync-dev`. Then save `make verify-sync` as `t8-sync.log`, `make lint` as `t8-lint.log`, and `uv run pytest tests/sweep tests/coord_watch tests/observe` as `t8-test.log`, all in the package's `artifacts/` folder.
   - `git diff --cached --name-only -- .claude` prints nothing.

8. If a review flags a sentence in W or S, delete or weaken that sentence in all three files at once. Do not add an exception to it: added exceptions caused F2.2 and F3.3 (both marked `fix-induced`).

I checked the wording by reading the code and ran no command or test. The cost of this approach is that the guides no longer explain every edge case, such as the 60-second margin after a job closes. The 60-second margin is still in the limits file; the rule order and the doubt cases are now only in the code.
