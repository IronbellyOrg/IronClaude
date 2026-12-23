model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T8.AC1 | The count text itself was right (attempt-2.diff:31, :54, :67, :99). It is marked unmet only through F2.1 (review-2.md:2, :12). The commands guide says a fresh reply is `working` "whatever Orca says" and leaves out the earlier rules (attempt-2.diff:40), but the open-question rule runs before `working` (src/superclaude/cli/sweep/classify.py:397-398, :604-616). | Say nine (or 9) in all four files, and paste one shared rule text that starts with the rule order (steps 1 to 4). |
| T8.AC2 | The sentence says a stored row is announced "only after a second scan" (attempt-2.diff:12). A held row is announced at once (src/superclaude/cli/coord_watch/changes.py:389-399). A row the seed stored during a question is recorded with no wake (changes.py:403-410). | Replace that sentence with one line per stored state, in the order `detect` tests them (step 6). |
| T8.AC3 | The limit was present (attempt-2.diff:41, :77). It is marked unmet only through F2.1 (review-2.md:4, :12). | Keep the limit word for word in the shared text (step 1, text S). |
| T8.AC4 | Not missed (review-2.md:5; extras-2.log:2-11). | Run the checks again and save the three logs (step 7). |
| T8.AC5 | Not missed (review-2.md:6; attempt-2.diff:112). | Add the same sentence again (step 5). |

differs-by: The class rules are written once, in the order of `RULES`, and pasted byte for byte into both guides and `sweep.md`. The wake limits are written as one line per branch of `detect`. Both earlier attempts paraphrased the rules separately in each file and then patched only the flagged sentences (approach-2.md:5), so each review found another wrong paraphrase.

steps:

1. Use these four texts exactly. Do not shorten or reword them in any file.

   **O (order):**
   ```
   The first rule that matches wins. `waiting on a person`, `stalled (proved)` and `fenced` are tried first, so a session with an open question is never `working`, however fresh its last reply. `live but silent` is tried next, then `working`, `finished`, `idle` and `person session (active)`; a session that fits none of them reads `could not determine`.
   ```
   Source: classify.py:604-616.

   **W (working):**
   ```
   `working` rests first on the session's own log: the log is readable and shows a reply, its own or a helper's, in the last 45 minutes, whatever Orca says about the worker. Two limits apply. Once Orca reports the job as succeeded, partial or failed (a closed job), the close time must be known and the reply must be more than 60 seconds after it. A session with no Orca row that a person started is never `working`; the person rules class it. When only the end of a large log was read and that part holds no reply, a helper's log does not count. Without such a reply, a worker is still `working` when Orca's liveness verdict is `live`, its outcome is `in_progress`, its `agentWait` field is present and null, and it is not `live but silent`.
   ```
   Source: classify.py:328-349, :458-487, :1086-1091.

   **S (live but silent):**
   ```
   `live but silent` is a worker with an Orca row and a readable log joined to it, whose last reply, its own or a helper's (or the job start, when no reply was read), is more than 45 minutes old, when one of these holds: the job is not closed and Orca calls the worker live; the job is closed, Orca still calls the worker live and the `finished` rule does not match; or the job is closed and the last reply came more than 60 seconds after the close and inside the sweep window. It is a request to look, never a stall verdict: a live worker whose one command runs longer than 45 minutes reads the same. A silent session with no Orca row, a doubtful join between a row and its log, or a job that is not closed and that Orca does not call live is not reported silent.
   ```
   Source: classify.py:417-450.

   **D (doubt):**
   ```
   A row that would read `working` or `live but silent` reads `could not determine` instead when the join between the row and its log is doubtful, when Orca returned rows for the same job that disagree, or when the log could not be read. An unreadable contract, or a file that changed while it was read, does this only to a `working` that rests on Orca's words alone.
   ```
   Source: classify.py:453-455, :659-660, :1312-1318.

2. `docs/user-guide/orchestrator-mode.md`:
   - Line 65: "one of nine classes", with `could not determine` and `live but silent` last.
   - Line 74: replace the bullet with four bullets: O, W, S, D. After W, on the same line, add:
     ```
     The names of those fields were captured from a running worker on 2026-11-16. What a non-null `agentWait` means was never captured and stays UNVERIFIED: an earlier rule takes such a row before `working` is tried.
     ```
   - The "The option table is in [CLI groups]" line under "Keeping the return contract": end it with
     ```
     The sweep lists settled workers whose contract it could not read, and that match no other rule, under "Settled workers with no contract read".
     ```

3. `docs/user-guide/commands.md`:
   - Line 910: "one of nine classes", with `live but silent` added last in the list. Start the next sentence with "Workers that settled in Orca, have no readable contract and match no other rule (such as `working` or `live but silent`) are listed under". Leave the rest of the line as it is.
   - Line 918: replace the bullet with the same four bullets, with the same two sentences after W.

4. `docs/user-guide/flags.md` line 308: "one of 9 classes". `src/superclaude/commands/sweep.md` line 14:
   - Change "eight" to "nine" and add "live but silent" to the examples.
   - Use the same "Workers that settled in Orca, have no readable contract and match no other rule" wording as in step 3.
   - Add one new paragraph directly after line 14 holding O, W, S and D, separated by single spaces.
   - Do not point to a `docs/` path there, because this file is installed into other projects.

5. `src/superclaude/core/WORKER-CONTRACT.md` line 155, at the end of the bullet, add: "A wake whose row moves to `live but silent` is the same inspection prompt as `quiet`, never a stall verdict."

6. Write `artifacts/t8-pr-limits.md` in the task package with exactly this text. Do not copy the second half of F2.2's suggested fix literally. It is true only for a row stored by the seed. A row first seen during a question after the seed is announced at once when the question ends (changes.py:382-386).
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

   - The report still counts the age of a question from the start of the scan, so a question written during the scan shows an unknown age.
   - `make check-plugin-mirror` does not exist and was not run.
   ```
   Sources: changes.py:209-258 (seed), :261-278 (moves without a wake), :316-322 (second scan), :350-438 (branches); src/superclaude/cli/coord_watch/observation.py:371-399 (unread rows), :503-511 (removed worktree); src/superclaude/cli/sweep/report.py:357-362 (question age).

7. Check, in this order:
   - For each of O, W, S and D, `grep -cF` with the exact text prints 1 for `orchestrator-mode.md`, `commands.md` and `sweep.md`.
   - `grep -rnE "(8|eight) classes" docs src/superclaude plugins` prints nothing about the sweep.
   - Run `make sync-dev`, then save `make verify-sync` as `t8-sync.log`, `make lint` as `t8-lint.log`, and `uv run pytest tests/sweep tests/coord_watch tests/observe` as `t8-test.log`, all in the package's `artifacts/` folder.
   - `git diff --cached --name-only` lists no `.claude/` path.

8. If a later review flags one of the shared sentences, change it in step 1's text and paste it again into all three files. Never patch one file alone.

I checked these texts by reading the code; I ran no command or test.
