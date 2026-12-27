model: claude-opus-5-6 family: claude rung: top launch: sonnet

outcome: ready

Attempt 2 failed because nothing tied each sentence of the new rules section to a run, so two sentences were only partly run. One sentence that passed review is also false (step 2).

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | The sentence that a disprove prompt holding an answer or safety tag is refused (`.dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/retries/T4/attempt-2.md:33`) was run with a protected finding, which an earlier check refuses (`.dev/eval-workspaces/exp-find-then-disprove/ftd/disprove.py:37-41`). "Each row function" (`.dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/retries/T4/attempt-2.md:34`) was run for only one of the two (`.dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/retries/T4/review-2.md:8`). | The check script reads the section and fails on any sentence that has no run of its own. |
| T4.AC2 | Not missed (`.dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/retries/T4/review-2.md:4`). | None. Run the two unchanged test files again. |
| T4.AC3 | Not missed (`.dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/retries/T4/review-2.md:5`). | Save the runs again on the final files. |
| T4.AC4 | Not missed (`.dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/retries/T4/review-2.md:6`). | Count the lines again. |
| T4.AC5 | Not missed (`.dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/retries/T4/review-2.md:7`). | Put the test back first and save its failing run before writing the documents. |

differs-by: the section's own sentences are the input to the check script. Each exact sentence is paired with its own run, and any text left unpaired makes the script fail. The first attempt searched the source text, and the second ran hand-written blocks that nothing matched against the wording.

steps:

1. Put back the model-name test in `tests/test_rows.py` and save the failing run. Then put back the two README entries unchanged.

2. Write the rules section with the heading, the opening line ("not owner rulings"), the `- P<n>:` labels and `Known limits:` as before. The `P<n>` labels are the plan's decision numbers. Use these sentences:
   - **P2 (which calls a row lists):**
     - "A row lists, for each ask, the attempt the repeat used: the last one of an ask that was valid, unreadable or lost to the time limit."
     - "The tokens of every other attempt are summed in `invalid_attempt_tokens`."
     - "It is null when a counter of one of those attempts is unknown."
   - **P3 (failed repeat):**
     - "A failed repeat stores null results."
     - "Its findings are empty, except when the find reply was read and the disprove step then failed: the row keeps those findings with no ruling."
   - **P4 (start time):**
     - "`started` is the `started_at` of `eval/timing.json` of the repeat's first unit."
     - "A row built again from the same finished calls is equal."
   - **P5 (repeated finding id):**
     - "In today's review, two findings of one id are both kept."
     - "The later one gets the lowest number of that group that no finding of the reply uses."
   - **P6:** "`claim_sha256` is the sha256 of the claim text, a newline and the place."
   - **P7:** "The claim, place and fix of each finding of a row are saved in `findings/<case>-<arm>-r<repeat>.json` under the private study folder."
   - **P8:** "The disprove step gets the acceptance criteria of the task brief."
   - **P9 (refused prompt):**
     - "`disprove.build_prompt` raises `DisproveError` when the findings section would hold an answer or a safety tag."
     - "`disprove_row` does not catch that error and returns no row."
   - **P10 (reply identifiers):**
     - "Each row function takes the reply identifiers already seen, and a used reply with one of them fails the repeat as `repeated_id`."
     - "It returns the identifiers of its own calls."
   - **P11:** "In today's review, the lines after a finding line belong to its claim, up to the next line that starts with a finding id, is a mark line or is a line of wrapped finding ids."
   - **P12:** "`safety`, then `=` or `:`, then `y`, `n`, `yes` or `no` as a whole word (any letter case, with spaces, bold or code marks) is removed from the claim before it is hashed, and from the claim and fix before they are saved."
   - **Known limits:**
     - "Removing the tag also cuts ordinary words of the same shape, such as `thread safety: no lock is held`."
     - "A tag whose value is in double quotes, single quotes or angle brackets is not removed."
     - "A plain line of closing text after the last finding of today's review becomes part of that claim."
     - "Runs of spaces in a claim or fix are collapsed, also where there was no tag."
     - "The criteria start at the first place the words `Acceptance criteria:` appear in the brief."

   The old sentence that a "quoted" tag value is not removed (`.dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/retries/T4/attempt-2.md:41`) is false. A value in backticks is removed (`.dev/eval-workspaces/exp-find-then-disprove/ftd/rows.py:26-29`).

3. Rewrite `artifacts/t4-doc-checks.py` around a list of `(sentence, check function)` pairs:
   - Find the experiment folder with `Path(rows.__file__).resolve().parents[1]`.
   - Take the text after `## The repeat rows`.
   - For each pair, assert the sentence occurs exactly once, remove it, then run its function.
   - Remove the opening line, the `- P<n>:` labels, the list dashes and `Known limits:`. Assert only white space is left.
   - Use `tempfile.mkdtemp()` with no `dir=`, so no folder has to exist beforehand.

4. Keep attempt 2's runs where they already prove the sentence, and add these:
   - **P2, last attempt:** script `answer("m1", BLOCKS, log=served("other"))` then `answer("m2", BLOCKS)`. Assert the listed attempt number is 2, the discarded sum is 5009 and the returned ids are `{"m1","m2"}`.
   - **P2, unknown counter:** make the first item `{"stream": stream(usage=None, message_id="m1")}`. Assert the sum is null. Also keep the valid, unreadable and time-limit runs.
   - **P3:** run an unreadable today's review, an unreadable find step and a failed disprove step. Assert null results in all three, including the second score (`b_today`) for the two-step rows. Assert the findings for each.
   - **P4:** compare the start time and rebuild with `Fake()` (zero launches) for both row functions. Also rebuild one unreadable row.
   - **P5:** reply with ids `F1.1, F1.1, F1.2` and expect `F1.1, F1.3, F1.2`.
   - **P7:** keep the today's review file. Add a two-step run with `repeat=2` and one protected finding, and assert both ids are in `s1-B-r2.json`.
   - **P9:** call `build_prompt` with the template `"{findings}{blocks}{criteria}"`, an empty word list and this finding: `{"id": "F1.1", "raw": "F1.1 boom", "safety_tag": False, "text": "boom chk=y,n,n,n", "file": "src/a.py", "line": 2, "fix": "mend it"}`. Run it again with `"boom safety=y"`. Both times assert the message contains `would hold an answer or a safety tag`. Keep the stubbed run that shows `disprove_row` lets the error through.
   - **P10:** for both functions, pass `seen={"old"}` and assert the returned ids. Then pass `seen={"m1"}` to today's review and `seen={"m2"}` to the two-step row, and assert `repeated_id`.
   - **P11:** keep attempt 2's four stop cases and the plain added line.
   - **P12:** run `safety=y`, `**Safety:** Yes` and ``safety = `no` `` in the claim. Run `fix=mend it safety=y` and expect the saved fix `mend it`. Run a two-step reply with a later line `safety=y` and expect the saved claim `boom`.
   - **Limits:** check double-quoted, single-quoted and angle-bracket values. Check collapsed spaces in both the claim and the fix.

5. Save the check run to `artifacts/t4-doc-checks.md` with the same command as before. Then redo the passing test, lint, sync-check, style-check and line-count records.

I did not run any of this; the expected values come from reading the code, so a check that fails means the sentence or the input needs a second look. A shorter section would mean fewer checks, but the task requires all eleven decisions and the limits, so I kept them.
