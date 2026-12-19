pick: advice-3-c.md; runner-up: none; reason: critique adviser
## Task 26: Write the eleven step refs

Acceptance criteria:
T26.AC1: Each of the eleven files exists, is at most 60 lines (the two scaffolds at most 25) and names no person, list id, workspace id or iteration title, no `src/superclaude` path, no `orca ` command start, no em dash or en dash and none of the words `gh api` or `gh pr`.
T26.AC2: No ref tells the session to Read `preview.md`, `rollover.md` or `handmade.md`.
T26.AC3: Each ref's statements about codes name only codes in `SB/data/error-codes.json`; a code named in a ref of a step that is not built is marked as such.
T26.AC4: `E0 uv run pytest tests/skills/test_turn_end_marker.py tests/skills/test_worker_contract.py -q` passes with the refs present.

Steps:
1. Start from the attempt-2 tree. Apply these edits to the attempt-2 sentences:
   - read.md:3 (attempt-2.diff:274): reduce to the command and "It writes `live/github-<n>.json` and `live/clickup-<n>.json`". Drop "under live/", "records the step" and "like every verb".
   - Drop "the stop is still recorded..." at 310, the step-record clause at 84, and "The codes are also stored in state.json" at 259 (unless step 4 finds its line).
   - Reword "Nothing is written before step 5" at 210 to "No run file is written before step 6 (`refs/return-contract.md`)", and prove that with iterclick.py:1430-1439.
   - Change "no file of this step is written" at 56 and "before anything is written" at 88 to "before `desired.json` is written", or drop them if no derive line proves that.
   - Remove "Under the writer lock" at 63, 153 and 216. The code stays in each stop list, as at 172.
2. In return-contract.md, delete the unasked "What the skill reads of a planning run" part (attempt-2.diff:370-373). Add "## What every verb leaves behind" (at most 7 lines). State each fact with its condition:
   - A record line and state.json entry: only once a run folder is attached and the verb is not `status` (iterclick.py:974, 650).
   - A verb that cannot take run.lock is not attached and writes nothing in the run (iterclick.py:748-749).
   - intake attaches at step 6, so an earlier stop records nothing (iterclick.py:1430-1439).
   - result.md: on a stop or wait, and when `finish` ends ok, only with a run folder, never for `status` (iterclick.py:1003, 1008-1009).
   - The contract file: on a plan-run start, at a stop or wait and at `finish`, also before the run folder exists. Skipped when the planning folder is missing or cannot be written (iterclick.py:1010, 937-938, 950-951). `resume` and `status` take forms that never write it (iterclick.py:2902-2904, 2958).
   - run.lock is released at a stop and after `finish` or `status` (iterclick.py:647-648, 954-955). writer.lock is held for one step and released after it, also after a failure (scripts/lib/state.py:266-273). Either one existing is E-CLK-RUN-LOCKED (scripts/lib/state.py:232, 241-248).
   - The ClickUp client has no write entry (iterclick.py:727-732).
3. Fix attempt-2.diff:339 to "with a run folder, `status` excepted". Move the "sends no write" claims at 7, 325 and 433 so they rest on the iterclick.py:727-732 line in the owner section.
4. Build T26-claims.md from all eleven refs. Search for: every, each, all, only, never, nothing, none, no, always, any, also, whole, written, writes, records, sends, request, lock, read-only, number words, backticked file and key names. Each hit sentence gets a row with a line you Read in iterclick.py or scripts/lib/*.py. Without one, it becomes a pointer or is dropped. Check closely "deletes nothing" (325; the planning cleanup form is another program), "the only file this skill writes in a planning run folder" (357), and "changes no other file" (335; run.lock is created and removed, iterclick.py:740-749).
5. Check the line counts: return-contract.md at most 60, scaffolds at most 25. Then run make sync-dev and the AC4 command under E0, and add the two pass lines to the table's footer.

differs-by: the implementer must write a claim table to `.dev/tasks/to-do/TASK-WF-buildIncrementC1-20261214-150147/artifacts/T26-claims.md` before review. It has one row per ref sentence that holds a universal or limit word, a count, a list, or a file or field name, with columns ref:line, claim, proving driver file:line, verdict (keep, reword, pointer, drop). A sentence with no proving line may not ship, and the reviewer checks the refs against the table, not against the prose.
