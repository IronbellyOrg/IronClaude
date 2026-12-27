model: claude-opus-5-6 family: claude rung: top launch: sonnet (ladder entry T1Model01; launched on the sonnet alias by the owner's order of 2026-12-26 22:03 UTC, relayed by the coordinator)
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T5.AC1 | The fix pass added a sentence about the reply reader that is wider than the code: a line that starts with a criterion id is a mark only if it matches the mark pattern (attempt-2.md:56, .dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:188). The copied prompt promises `cannot-verify` for any forbidden citation (src/superclaude/skills/sc-implement-protocol/refs/qa.md:350), but the grading function returns `blocks` first (.dev/eval-workspaces/exp-find-then-disprove/ftd/grade.py:71), and the reduced rules have no line for that (attempt-2.md:39-48). | Keep the attempt 2 list, correct its false or too-wide sentences, and add the missing rules (step 3). |
| T5.AC2 | Not missed: met (review-2.md:3). | Re-apply the same README lines (attempt-2.md:85-105). |
| T5.AC3 | Not missed: met (review-2.md:4). | Re-create the same test file (attempt-2.md:113-164). |
| T5.AC4 | Not missed: met (review-2.md:5). | Same test file (attempt-2.md:160-164). |
| T5.AC5 | Not missed: met (review-2.md:6, extras-2.md:8). | Make the all-tests record again. |
| T5.AC6 | Not missed: met (review-2.md:7). | Make the three check records again. |
| T5.AC7 | Not missed: met (review-2.md:8). | Make the `make test` record again. |
| T5.AC8 | Not missed: met (review-2.md:9). | Measure the counts again. |
| T5.AC9 | Not missed: met (review-2.md:10). | Run the scope check again. |

differs-by: every new or changed sentence about what the reader or grader does is checked by running the module on a made-up input before the task is closed, and the list also covers what the copied prompt promises but the modules do not do.

steps:
1. Write `tests/test_arm_a_purity.py` first, byte for byte from attempt-2.md:113-164 without the leading `+`. Run it while `LEFT-OUT-RULES.md` does not exist yet, so the model-name test fails, and save that run as `./artifacts/t5-red.md`.
2. Apply the README change of attempt-2.md:85-105 unchanged.
3. Create `LEFT-OUT-RULES.md` from attempt-2.md:19-80 without the leading `+`. Make only the changes in 3a to 3g.
   - 3a. In the "Plan decision 13" bullet (attempt-2.md:56), replace `when the key stands directly after other text (`(chk=` or `[chk=`), only when` with ``otherwise (as in `(chk=` or `[chk=`), only when``.
   - 3b. In the same bullet, replace the last sentence, "Such a line that starts with a criterion id is read as a mark.", with: ``A line that starts with a criterion id never becomes a finding and never gives that error. It is read as a mark only where `met` or `unmet` follows the id, and a finding written on it can be lost without any error.``
   - 3c. Add this bullet at the end of "## Rules reduced" (after attempt-2.md:48): ``- The rule that a citation into a retry folder or into `.dev/troubleshoot/` makes the verdict `cannot-verify` (line 350, inside the copied prompt): the grading function gives `blocks` when any finding is graded `blocking`, and the forbidden citation then has no effect (SPEC.md FR-13). It gives `cannot-verify` only when nothing blocks. It looks only at a finding's file, a finding's anchor and a mark's citations (plan decision 9), not at `fix=`, `covers=` or the finding's text.``
   - 3d. In the "Plan decision 11" bullet (attempt-2.md:54), replace ``a finding on a forbidden path still gives `cannot-verify`.`` with ``a finding on a forbidden path still counts towards `cannot-verify`, which only a review with no `blocking` finding gets.`` As written it is false: such a finding has no line, so it is not capped and can itself be `blocking`.
   - 3e. Replace the line 31 bullet (attempt-2.md:46) with: ``- "cite `path:line` in the produced diff" (line 27) and "citations into files not in this task's touched set unless the AC required reading them" are invalid evidence for a mark (line 31): reduced to "any `path:line` is a citation". The reply reader compares neither the file nor the line of a mark's citation with the change.``
   - 3f. Replace the two-spaces limit (attempt-2.md:67) with: ``- A finding line behind a list mark that is followed by two or more spaces is not recognised as a finding line. With `chk=` after white space the reply is then `finding-no-answers`; without any `chk=` the finding can be lost without an error.``
   - 3g. Add these two bullets at the end of "## Rules left out" (after attempt-2.md:37):
     - ``- The stop after a second unreadable review (lines 102 and 374): left out. SPEC.md FR-14 makes the repeat failed instead; part 10 builds the one re-ask and the failed repeat.``
     - ``- The rules about the run around a review: pinned trees, the notes file and the accepted-minor path, probes, halts and rulings, the final reviews, the inline review and saved prompts (lines 174-182, 198-301, 309-317 and 365-386): left out. Each review of the experiment stands alone, and no fix, retry, halt or archive step follows it.``
4. Before saving the check records, run these four replies through `reply.parse_review` with `uv run python` (set `PYTHONDONTWRITEBYTECODE=1` and write no file). I have not run them; the expected results are read from reply.py. If one differs, the sentence in the list is wrong: correct the sentence, never the module.
   - `"AC1: met a.py:1\nAC2: F1.1 chk=y,n,n,n a.py:1"` gives no error and no findings.
   - `"AC1: met a.py:1\nAC2: met a.py:1 F1.1 chk=y,n,n,n"` gives no error and no findings.
   - `"AC1: met a.py:1\n-  F1.1 chk=y,n,n,n at=a.py:1"` gives `finding-no-answers`.
   - `"AC1: met a.py:1\n-  F1.1 at=a.py:1"` gives no error and no findings.
5. Make the check records again: the folder tests, `make lint`, `make verify-sync`, the folder `ruff check`, then `make test` after the coordinator's word for this run, then `t5-counts.md` with the line counts, the quoted word with its message id, and the scope check.
