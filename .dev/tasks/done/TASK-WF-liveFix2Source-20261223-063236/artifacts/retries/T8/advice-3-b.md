model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: GPT spawn path none verified
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T8.AC1 | The class count itself was right. The review tied this AC to the `working` bullet, which says "whatever Orca says" and never says that earlier classes win (attempt-2.diff:40, review-2.md:12). The code tests the waiting, stalled and fenced rules first, and tests `silent` before `working` (src/superclaude/cli/sweep/classify.py:604-616). | Steps 1 to 4: count of nine, plus one "first match wins" bullet ahead of the class descriptions. |
| T8.AC2 | The list says a stored row is announced "only after a second scan" (attempt-2.diff:12). A held row is announced at once (src/superclaude/cli/coord_watch/changes.py:394-399), and a row that was asking a question at the first store is taken over silently (changes.py:403-410). The same line says a silent worker is announced when "it changes", but silent to `working` sends no wake (changes.py:273-274). | Step 6: one line per stored-state branch of `detect`, using the exact text below. |
| T8.AC3 | The limit was stated, but next to the false `working` bullet (attempt-2.diff:40-41, review-2.md:4). The fix pass corrected flagged sentences only and did not re-read the rest (approach-2.md:5). | Steps 1 and 2: the same four bullets, byte for byte, in both guides. The last one states the limit. |
| T8.AC4 | Not missed (review-2.md:5, extras-2.log:5-11). | Step 7: run the checks again, because the text changes. |
| T8.AC5 | Not missed (review-2.md:6). | Step 5: the same one sentence as attempt 2. |

differs-by: Earlier attempts wrote each class as a free-standing "X is Y when" sentence and patched exceptions in one file at a time. This one states the code's test order once, words each class as "only if no earlier class took the row", pastes identical bullets into both guides, and writes the wake limits as one line per branch of `detect`.

steps:

1. In `docs/user-guide/commands.md`:
   - **Line 910, class list:** change "eight classes" to "nine classes" and end the list with "could not determine, live but silent)".
   - **Line 910, contract sentence:** replace everything from "Workers that settled in Orca" up to "is not in that group." with:

     `Workers that settled in Orca with no contract read, and that no other rule classed, are listed under "Settled workers with no contract read" inside could not determine. Having no readable contract never makes a worker finished or safe to close. The one exception is a worker whose Orca body starts with "guard refused:": its own rule can class it as finished without a contract, and it is then not in that group.`

     Keep the original backticks around `guard refused:`.
   - **Line 918:** replace the whole `working` bullet with these four bullets:

   ```
   - The first class that matches wins, in this order: `waiting on a person`, `stalled (proved)` or `fenced`; then `live but silent`; then `working`; then `finished`, `idle` and `person session (active)`; and `could not determine` when nothing matches. After that, evidence that could not be read or that conflicts can still turn a row into `could not determine`.
   - In the next two points, a job is closed when its Orca outcome is succeeded, partial or failed. The last reply is the later of the session's own last reply and the last change of a helper's log. It is unknown when only the end of a large log was read and that part holds no reply of the session.
   - `working` applies only to a row that no earlier class took, and it can match in two ways. First, a readable log shows a last reply in the last 45 minutes, whatever Orca says about the job. If the job is closed, its close time must be known and the reply must be more than 60 seconds later. A session with no Orca row that a person started does not match this way; it is left to `idle` and `person session (active)`. Second, Orca's liveness verdict is `live`, its outcome is `in_progress`, and its `agentWait` field is present and null. The names of those fields were captured from a running worker on 2026-11-16 (`classify.py`, `_rule_working`). What a non-null `agentWait` means was never captured and stays UNVERIFIED: an earlier rule takes such a row before `working` is tried.
   - `live but silent` applies only to a row that no earlier class took, that has an Orca row and a readable log joined to it, and whose last reply (or job start, when no reply was read) is more than 45 minutes old. One of these must also hold: Orca calls the worker live and its job is either not closed or closed without matching `finished`; or the session's last reply came more than 60 seconds after a known close and is inside the sweep window. It is a request to look, never a stall verdict: one command that runs longer than 45 minutes reads the same. A silent session with no Orca row, a doubtful join between a row and its log, or a job that is not closed and that Orca does not call live is not reported silent.
   ```

   Sources: classify.py:328-349, 417-450, 458-487, 604-616, 1086-1091 and 1297-1318.

2. In `docs/user-guide/orchestrator-mode.md`:
   - **Line 65:** "nine classes", with the list ending "`person session (active)`, `could not determine` and `live but silent`."
   - **Line 74:** replace the whole `working` bullet with the same four bullets, byte for byte.
   - **Line 100, last sentence:** `The sweep lists settled workers with no contract read, and that no other rule classed, under "Settled workers with no contract read".`

3. In `docs/user-guide/flags.md` line 308, change "8 classes" to "9 classes". Change nothing else; the line already links to the commands reference.

4. In `src/superclaude/commands/sweep.md` line 14:
   - Change "eight classes" to "nine classes" and add "live but silent" to the examples in brackets.
   - Replace the text from "Workers that settled in Orca" up to "it is not in this group." with the paragraph below.
   - Leave the rest of the line, and the next paragraph, as they are. `tests/commands/test_sweep_command.py:523-544` pins two sentences there.

   ```
   The first class that matches wins: waiting on a person, stalled (proved) and fenced come first, then live but silent, then working, then the others, and evidence that could not be read or that conflicts can still turn a row into could not determine. When no earlier class took the row, a reply in the session's own log in the last 45 minutes makes it `working`, even if Orca has closed the job, as long as the reply came more than 60 seconds after a known close; a session with no Orca row that a person started is left to the idle and person session classes instead. When no earlier class took the row, `live but silent` is a worker with an Orca row and a readable log that shows no reply for more than 45 minutes, and that either Orca calls live while its job is not closed or not proved finished, or that last replied more than 60 seconds after its job closed, inside the sweep window. It is a request to look, never a stall verdict. A silent session with no Orca row, a doubtful join between a row and its log, or a job that is not closed and that Orca does not call live is not reported silent. Workers that settled in Orca with no contract read, and that no other rule classed, are listed under "Settled workers with no contract read" inside could not determine; having no readable contract never makes a worker finished or safe to close. The one exception is a worker whose Orca body starts with `guard refused:`: its own rule can class it as finished without a contract, and it is then not in this group.
   ```

5. In `src/superclaude/core/WORKER-CONTRACT.md` line 155, append to the end of the bullet: `A wake whose row moves to "live but silent" is the same inspection prompt as "quiet", never a stall verdict.` Use backticks in place of the inner quotes.

6. Write `artifacts/t8-pr-limits.md` in the package folder with exactly this text. Do not use the second half of the reviewer's suggested fix in F2.2 as worded. It is true only for a row that was asking at the watcher's first store (changes.py:236-237, 403-410). A row first seen asking after that is announced at once when the question ends (`src/superclaude/cli/coord_watch/observation.py:536`, changes.py:382-386).

   ```
   ## Known limits

   - A silent session with no Orca row, a doubtful join, or an unsettled row Orca does not call live is not reported silent.
   - A command longer than the 45-minute limit reads `live but silent`. The session writes no reply while the command runs, so a busy worker can look the same as an idle one.
   - A follow-up Dispatch in a reused terminal shows on the earlier row.
   - The first scan may announce several silent rows. When a `live but silent` row wakes the coordinator depends on what the watcher already holds:
     - A watcher with no stored state stores every row of its first complete scan without announcing any of them, silent ones included. If it starts over after an earlier state file was set aside, it sends one message that lists up to 20 rows. A worker already silent in that scan is not announced until its row makes a later change that wakes; going back to `working` is not one.
     - A running watcher announces at once a silent row it does not hold yet.
     - It also announces at once a row still in its holding period (first seen as `could not determine`) that turns silent.
     - A row first seen by a running watcher while it was asking a question is announced at once when the question ends, whatever it reads then.
     - A row that was asking a question in the watcher's first stored scan is different: what it reads after the question is stored without a wake, `live but silent` included.
     - Any other stored row that turns silent wakes only when a later scan, at least 4 minutes after the first scan that showed the change, shows the same change.
   - A silent row that leaves the window wakes once more: when the last reply of a closed job becomes older than the sweep window, the row can stop reading `live but silent`, and that is one more change to confirm and announce.
   - A known row (not held) that is unread sends no wake for its change, including a `live but silent` row that is unread because its contract was unreadable or its transcript changed during the read. The one exception is a row first seen by a running watcher during a question, as above.
   - A session that replied more than 60 seconds after its job closed, and then rests for more than 45 minutes, can read `live but silent` even when its contract says the job finished, and can wake once for each such rest.
   - A state file written before this change does not say which rows were settled, so a settled row that moves between `working` and `could not determine` right after the upgrade can wake once.
   - A log over 4 MiB whose read part holds no reply of the session can read `live but silent` even while one of its helpers is writing.
   - After a finished worker's worktree is removed, its row can read `live but silent` if Orca still calls it live (how often is unverified). The watcher sends no wake for that move when it had stored the row as `finished` and the removed worktree is the only reason the contract could not be read.
   - The report measures the age of a question from the start of the scan, so a question written during the scan can show an unknown age.
   - A change recorded without a wake can be undone when an older unsent watcher message is accepted on resend. A worker that was silent, replied and went silent again in that moment may then not be announced a second time (found by reading, not reproduced).
   - `make check-plugin-mirror` does not exist and was not run.
   ```

7. Run `make sync-dev`, then these checks:
   - `make verify-sync`, saved to `t8-sync.log`.
   - `make lint`, saved to `t8-lint.log`.
   - `uv run pytest tests/sweep tests/coord_watch tests/observe`, saved to `t8-test.log`.
   - `uv run pytest tests/commands/test_sweep_command.py tests/skills/test_worker_contract.py`, because these two files read the edited texts. This goes beyond the check list in the constraints, but it is not the whole suite.
   - `grep -rnE "(8|eight) classes" docs src/superclaude plugins`, which must print nothing about the sweep.
   - `git diff --cached --name-only -- .claude`, which must print nothing.

8. Before handing over, confirm that the four bullets are identical in both guides. Then check every sentence with a class name or the word "wake" against `RULES` (classify.py:604-616) and the row loop of `detect` (changes.py:338-438). If a later fix changes one guide bullet, change it in both guides and in the matching sentence of `sweep.md` in the same pass. I checked the wording by reading only; I ran no tests.
