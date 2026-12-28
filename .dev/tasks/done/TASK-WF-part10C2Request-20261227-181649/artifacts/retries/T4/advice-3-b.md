model: gpt-6.1-sol family: gpt rung: T1 launch: sonnet family-fallback: no GPT spawn path is verified

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | The finding is still open: .dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/retries/T4/review-2.md:3 and .dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/retries/T4/review-2.md:8. Several sentences claim more than one run can show. The refusal sentence speaks of stopping "the run", and no run code exists (.dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/retries/T4/attempt-2.md:33, .dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/retries/T4/attempt-2.md:56). The protected-finding check stops the call before the answer or tag check is reached (.dev/eval-workspaces/exp-find-then-disprove/ftd/disprove.py:37-41). The test only checks that each decision number has a bullet, not that each sentence is run (.dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/retries/T4/attempt-2.md:86-87). | Narrow the sentences as in step 2. Key the check script by sentence text, so a sentence without a run fails the script. |
| T4.AC2 | Not missed: .dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/retries/T4/review-2.md:4 | Leave both purity test files untouched and run them again. |
| T4.AC3 | Not missed: .dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/retries/T4/review-2.md:5 | Save the five records again on the new files. |
| T4.AC4 | Not missed: .dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/retries/T4/review-2.md:6 | Count the lines again, since the documents change. |
| T4.AC5 | Not missed: .dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/retries/T4/review-2.md:7 | Restore the test first, save its failing run, then write the documents. |

differs-by: the check script reads the bullet sentences from `LEFT-OUT-RULES.md` and fails unless each exact sentence has its own run, so the sentences are narrowed until each one has an input that only the code it names can handle.

steps:

1. Restore the README lines and the model-name test as in attempt 2 (.dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/retries/T4/attempt-2.md:49-87). Save the failing run of the test to `artifacts/t4-red.md` before writing the rules section.

2. Write the section with the same layout, one line per bullet. Keep P4, P6, P7, P8, P10 and the first and last known limits as they were. Replace the others with these:
   - P2: "A row lists the last attempt of each ask, except the last ask of a step lost to a fault from outside the arm. `invalid_attempt_tokens` is the sum of the counters of the attempts not listed, and null when one of those counters is unknown."
   - P3: keep both sentences.
   - P5: "In today's review, two findings of one id are both kept, and the later one gets the lowest number of its group that no finding of the reply uses." The two-step review refuses duplicate ids, so the old wording was too wide.
   - P9: "The disprove prompt builder refuses a findings section that holds an answer or a safety tag. The two-step row function does not catch that refusal."
   - P11: "In today's review, the lines after a finding line belong to its claim, up to the next line that starts with a finding id, a mark line or a line of wrapped finding ids."
   - P12: "The safety tag is removed from the claim before it is hashed, and from the claim and fix before they are saved."
   - Second known limit: "A tag whose value is in double quotes or angle brackets is not removed." A value in backticks is removed, so "quoted" was too wide.
   - Third known limit: "A closing sentence after the last finding of today's review becomes part of that claim."

3. Restructure `artifacts/t4-doc-checks.py`. Keep attempt 2's runs, put each in a small function, and map the exact sentence to it in one dictionary. Then:
   - Read the text after `## The repeat rows`.
   - Take the lines starting `- `, strip any `P<n>: ` prefix, and split at a full stop followed by a space.
   - Assert that this set of sentences equals the dictionary's keys.
   - Run every function.
   - Use `tempfile.mkdtemp()` with no `dir=`, which also clears the note about `/tmp/ic1671`.

4. Give these functions inputs that reach the named code:
   - **P9, first sentence:** build an unprotected finding with `id`, `file`, `line`, `fix`, `safety_tag` False and a clean `raw`, and use an empty word list. First assert `protect.signals(finding, []) == []`. Then call `build_prompt` with the text `boom chk=y,n,n,n`, and again with `boom safety=y`. Each time, assert the message contains "would hold an answer or a safety tag" (.dev/eval-workspaces/exp-find-then-disprove/ftd/disprove.py:40-41).
   - **P9, second sentence:** keep the patched `build_prompt` that raises, and show that `disprove_row` lets the error out.
   - **P10:** for `review_row`, show it returns `{"m1"}`, and that `seen={"m1"}` gives `repeated_id`. For `disprove_row`, show it returns `{"m1", "m2"}`, and that `seen={"m2"}` gives `repeated_id`. Do not assert that `seen` is unchanged through the `build` test helper. The helper passes a copy, so that assert proves nothing, and no sentence claims it.
   - **P11:** use `(F1.1)` for the wrapped-ids stop. The bare `F1.1` that attempt 2 used also starts with a finding id, so it may never reach the wrapped-ids rule. Use `F1.1 resolved` for the finding-id stop and `T1.AC2 met src/a.py:1` for the mark stop.
   - **P2:** script a first reply with `usage=None` and then a good reply. This shows the last attempt is the one listed and that the token sum is null. For the outside fault, assert the exact sum `3 * 5009`.
   - **P12 and the spaces limit:** check the saved `fix` as well as the claim, with `mend it safety=n` and `mend  it`.
   - **P3, P4 and P7:** run both row functions, since each sentence covers both.

5. Run the script into `artifacts/t4-doc-checks.md`. If a sentence fails, narrow that sentence to what the run shows and do not change the code. Then save the test, lint, sync and ruff records again, quote the `make test` message, and recount the lines.

I ran nothing, because I only have read tools, so the new sentences and inputs rest on reading the code. The main risk is that the clean `raw` in the refusal check trips the safety word scan, and the `signals == []` assert would show that.
