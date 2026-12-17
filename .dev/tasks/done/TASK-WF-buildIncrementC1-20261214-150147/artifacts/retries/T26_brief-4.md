pick: advice-4-b.md; runner-up: advice-4-a.md; reason: 5 vs 2 review findings cited
## Task 26: Write the eleven step refs

Acceptance criteria:
T26.AC1: Each of the eleven files exists, is at most 60 lines (the two scaffolds at most 25) and names no person, list id, workspace id or iteration title, no `src/superclaude` path, no `orca ` command start, no em dash or en dash and none of the words `gh api` or `gh pr`.
T26.AC2: No ref tells the session to Read `preview.md`, `rollover.md` or `handmade.md`.
T26.AC3: Each ref's statements about codes name only codes in `SB/data/error-codes.json`; a code named in a ref of a step that is not built is marked as such.
T26.AC4: `E0 uv run pytest tests/skills/test_turn_end_marker.py tests/skills/test_worker_contract.py -q` passes with the refs present.

Steps:
1. Start from the attempt-3 refs (attempt-3.diff:1-454).
2. return-contract.md: delete 311-317 and 341-349. In their place add two lines: after a verb, read its ITERCLICK line; on a stop or wait, relay `stop`, `escalations` and `next`, and send `next` as printed. At 339, keep only the five outcome words (data/vocabulary.json:48) and the contract table (attempt-3.diff:355-363). Drop finish's rule for picking the outcome, its exit numbers and the resumable list. At 309, drop the clause saying other refs point here.
3. Remove the pointers that now lead nowhere: 79, the tail of 124, the clause at 200, the parenthesis at 298, and the parenthesis at 164.
4. import.md 164: change "a held lock" to "a held `writer.lock`" (iterclick.py:1194).
5. preview.md: delete the last sentence of 233.
6. rollover.md 407: in the action cell write: "`close`, after its tasks, when the read snapshot shows at least one subtask under it (listed or read by id) and each is closed or being closed by this review; else `leave`, also when it shows none." (iterclick.py:2107-2112; rollover.py:293-308). Keep the other action cells as they are.
7. return-contract.md 331: delete "besides `run.lock` it writes no other file". Keep "records no step" (iterclick.py:649-650).
8. Keep everything else as it is. Mechanical check: grep refs/*.md for `run\.lock|state\.json|RUN-LOCKED|requires|read by id|resume command`. Each hit must be one of 54, 164, 206, 329, 407 (or 233 if F3.1 is kept), or a line where a verb names its own files. Then run line counts and the AC4 command.

differs-by: The refs stop stating any rule the driver works out and prints (next, waits, the outcome choice, lock and record bookkeeping). The session relays the printed field. The only rule text left is the closed tables the task body names (plan:348: the outcome rules, the action table, the contract outcome table), each written at the level of the whole verb.
