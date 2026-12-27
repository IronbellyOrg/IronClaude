model: gpt-6.1-sol family: gpt rung: T1 launch: sonnet family-fallback: no verified spawn path for a GPT T1 model (ladder entry T1Model02; launched on the sonnet alias by the owner's order of 2026-12-26 22:03 UTC, relayed by the coordinator)
outcome: ready
| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T5.AC1 | The sentence added by the fix pass says more than the reader does (review-2.md:11). The reduced forbidden-folder rule has no line (review-2.md:12). The decision 11 line also says without any condition that such a finding gives `cannot-verify` (attempt-2.md:54), but a blocking finding wins first (.dev/eval-workspaces/exp-find-then-disprove/ftd/grade.py:71-73). No review flagged that third sentence, or that the handling of a second unreadable reply differs from the live rule (src/superclaude/skills/sc-implement-protocol/refs/qa.md:102, .dev/eval-workspaces/exp-find-then-disprove/SPEC.md:146). | Keep the attempt-2 text, remove the false sentence, add one known limit and two reduced-rule lines, and reword the decision 11 line (steps 2 to 5). |
| T5.AC2 | Not missed: the review marked it met (review-2.md:3). | Restore the attempt-2 lines unchanged (attempt-2.md:91-103). |
| T5.AC3 | Not missed (review-2.md:4). | Restore the test file unchanged (attempt-2.md:113-164). |
| T5.AC4 | Not missed (review-2.md:5). | Same file, unchanged. The new text must pass its name test. |
| T5.AC5 | Not missed (review-2.md:6, extras-2.md:8). | Make the record again after the edits. |
| T5.AC6 | Not missed (review-2.md:7). | Make the three records again. |
| T5.AC7 | Not missed (review-2.md:8). | Make the record again, after asking the coordinator again. |
| T5.AC8 | Not missed (review-2.md:9). | Measure the counts again. |
| T5.AC9 | Not missed (review-2.md:10). | Run the scope check again. |

differs-by: every sentence that says what the reply reader or the grading function does is checked by running it before the file is saved, including related sentences that no reviewer flagged.

steps:

1. Rebuild the three files from attempt-2.md, removing the leading `+` of each diff line.
   - `LEFT-OUT-RULES.md` is attempt-2.md:19-80.
   - `tests/test_arm_a_purity.py` is attempt-2.md:113-164.
   - In `README.md`, replace the two old lines shown at attempt-2.md:89-90 with attempt-2.md:91-103.
   - Leave the non-blocking note about README line 3 (review-2.md:13) alone.

2. In `LEFT-OUT-RULES.md`, in the "Plan decision 13" bullet (attempt-2.md:56), delete only the last sentence, "Such a line that starts with a criterion id is read as a mark."

3. Under "Known limits", add this bullet directly after the one that starts "A remark that starts with a finding id" (attempt-2.md:75):

   ```
   - A line that starts with a criterion id is never read as a finding line and never gives `finding-no-answers`, so a finding written on it is never graded. A part of such a line (the text between `;`) is read as a mark only when it starts with a criterion id followed by `met` or `unmet`; a line with no such part is dropped without an error of its own.
   ```

4. In the "Plan decision 11" bullet (attempt-2.md:54), change "a finding on a forbidden path still gives `cannot-verify`" to "a finding on a forbidden path still counts for `cannot-verify`".

5. At the end of "Rules reduced", after the bullet about widened quote checks (attempt-2.md:48), add these two bullets:

   ```
   - "A citation into either makes the verdict `cannot-verify`" (line 350, about the retry folders and `.dev/troubleshoot/`) is reduced: the grading function gives `cannot-verify` for such a citation only when no finding is graded `blocking`. With a blocking finding the outcome is `blocks` and the citation has no effect. It looks only at a finding's file, a finding's anchor and the citations of a mark, not at other text of the reply. Reason: SPEC.md FR-13 makes a review with a blocking finding `blocks` whatever else it cites, and plan decision 9 names the paths looked at.
   - A reply that cannot be read (lines 102 and 374): the live run asks once more and stops when the second reply cannot be read either. In the experiment the second unreadable reply does not stop anything: it makes that repeat failed. Reason: SPEC.md FR-14. The one further ask is built by issue 1671, part 10.
   ```

6. Before making the check records, run this from the repository root. It writes no file and uses no network or model.

   ```
   uv run python -B -c "import sys; sys.path.insert(0, '.dev/eval-workspaces/exp-find-then-disprove'); from ftd import reply, grade
   a = reply.parse_review('AC1: met a.py:1\nAC2: F1.1 chk=y,n,n,n a.py:1'); print(a.error, len(a.marks), len(a.findings))
   b = reply.parse_review('AC1: met a.py:1 see F1.1 chk=y,n,n,n'); print(b.error, len(b.marks), len(b.findings))
   for text in ('AC1: unmet .dev/troubleshoot/x.md:1 F1.1\nF1.1 anchor=\"must work\" chk=y,n,n,n', 'AC1: unmet .dev/troubleshoot/x.md:1 F1.1\nF1.1 anchor=\"must work\" chk=n,n,n,n', 'AC1: met a.py:1\nF1.1 chk=n,n,n,n fix=see .dev/troubleshoot/x.md:1'):
       r = reply.parse_review(text); print(r.error, grade.grade_review(r.findings, r.marks, 'must work', {}).outcome)"
   ```

   I worked out the expected output from reading the two modules; I could not run it. In order: `None 1 0`, `None 1 0`, `None blocks`, `None cannot-verify`, `None does not block`. If any line differs, stop and report it; do not change either module.

7. Make the six check records again as the task brief says. Ask the coordinator before `make test` and quote the new answer with its message id in the counts record. Run the folder tests and the model-name test after the last edit to `LEFT-OUT-RULES.md`.
