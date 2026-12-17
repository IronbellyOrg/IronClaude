pick: refactor of advice-4-a.md; runner-up: none; reason: escalation 3
## Task 26: Write the eleven step refs

Acceptance criteria:
T26.AC1: Each of the eleven files exists, is at most 60 lines (the two scaffolds at most 25) and names no person, list id, workspace id or iteration title, no `src/superclaude` path, no `orca ` command start, no em dash or en dash and none of the words `gh api` or `gh pr`.
T26.AC2: No ref tells the session to Read `preview.md`, `rollover.md` or `handmade.md`.
T26.AC3: Each ref's statements about codes name only codes in `SB/data/error-codes.json`; a code named in a ref of a step that is not built is marked as such.
T26.AC4: `E0 uv run pytest tests/skills/test_turn_end_marker.py tests/skills/test_worker_contract.py -q` passes with the refs present.

Steps:
1. Start from the refs of attempt 4 as they stand in attempt-4.diff:1-441 (each file's text is its added lines, without the leading plus). They met T26.AC1 to T26.AC4 (review-4.md:9) and resolved F3.1 to F3.5, F4.1 and F4.2 (review-4.md:3-4). Keep every line that steps 2 to 4 do not name.
2. Fix F5.1 (review-4.md:5) by removing the whole class "the session sends or continues with `next`". In return-contract.md replace the second bullet under "After each verb" (attempt-4.diff:314) with: "On a stop or wait, relay the block's `stop`, `escalations` and `next` to the person unchanged. Never Read a file that `next` names." Replace "Continue with the block's `next`." at attempt-4.diff:294 and 295 with "Relay the block's `next` to the person." Replace "Both continue with the block's `next`." at attempt-4.diff:435 with "Both relay the block's `next` to the person." In derive.md (attempt-4.diff:69) change the clause that says the session sends the block's `next` so it says the session relays it. Leave the `resume` line (attempt-4.diff:326) as it stands.
3. Fix F5.2 (review-4.md:6) in handmade.md (attempt-4.diff:107): the test reads "its description links a story of either plan (the issue address not followed by a digit)"; drop "or a custom field value" and add one short sentence: the rows of the read snapshot keep the issue links of the description only, so a custom field value is never read in this version (iterclick.py:1538-1541, iterclick.py:1747-1761). Do not cite lib/rollover.py:661 for what the verb reads.
4. Fix F5.3 (review-4.md:7) in import.md (attempt-4.diff:155): delete the clause that says the earlier iteration's key can meet the wait `E-CLK-ITERATION-KEY`, and keep the rest of that sentence. The import call passes no ruling (iterclick.py:1167), so no ref sentence may say how that wait is answered.
5. Census for every sentence you change or add, saved as .dev/tasks/to-do/TASK-WF-buildIncrementC1-20261214-150147/artifacts/T26-census.md (the only file you may write besides the refs): per sentence, the Grep command and every line under scripts/ that sets or raises the value the sentence names, and the path from the verb handler through `_prepare` (iterclick.py:807) and `_conclude` (iterclick.py:966). A docstring, comment or reason string is a lead and never proof. A sentence a census cannot prove for every listed line is cut, not softened.
6. Add no new rule text. The number of sentences with a condition or quantifier word (when, only, every, each, all, any, except, else, never, no) must not rise in any ref; a replacement says less than the sentence it replaces.
7. Before you finish run the line counts (the two scaffolds at most 25, the other nine at most 60), the dash scan, the grep of the refs for `next`, `custom field` and `ITERATION-KEY` (each hit must be a line named in steps 2 to 4 or a line that only names its own verb's files), and `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG uv run pytest tests/skills/test_turn_end_marker.py tests/skills/test_worker_contract.py -q`.

lessons from A4:
- F5.1 (review-4.md:5): a rule written as "send `next` as printed, except for case Y" failed because a third writer of `next` exists (finish, iterclick.py:3671-3672); this brief gives no send or run rule for `next` at all, it only relays.
- F5.2 (review-4.md:6): a ref that says what a verb reads has to follow the rows the built verb passes in (iterclick.py:1747-1761), not the library rule that could read more (lib/rollover.py:661).
- F5.3 (review-4.md:7): a ref that says how a wait is answered has to follow the call that raises it and see who passes the ruling (iterclick.py:1167 passes none, iterclick.py:1431 binds only the run's own iteration).

differs-by: Attempt 4 told the session what to do with the printed `next` and listed exceptions; this attempt only relays `next` and never sends or runs it, and it removes the custom field claim and the import key wait claim, which no built path supports.
