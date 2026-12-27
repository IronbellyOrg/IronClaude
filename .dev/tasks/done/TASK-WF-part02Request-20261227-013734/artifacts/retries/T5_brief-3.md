pick: advice-3-b.md; runner-up: advice-3-a.md; reason: 2 vs 0 review findings cited
## Task 5: Write the list of left-out rules, update the README and record the checks of the whole change
Acceptance criteria:
- `LEFT-OUT-RULES.md` holds every rule named in this task with its line numbers in the live file and its reason, starts with the section `## In plain words`, names plan decision 4 as a reading of SPEC.md FR-14, holds the rule of line 31 of the live file (M9), records plan decisions 11, 12 and 13, and ends with the sentence that the rebuilt review is weaker than the live review and with the known limits.
- `README.md` names `ftd/numbered_diff.py`, `prompts/arm_a.txt`, `ftd/arm_a_prompt.py`, `ftd/reply.py`, `ftd/grade.py` and `LEFT-OUT-RULES.md`, each with one line on what it does, and no longer says that part 02 builds the numbered display.
- `tests/test_arm_a_purity.py` asserts, for each of the four modules, that every import is of `re`, of `typing` or of a module of the package `ftd`, and that the source holds no call of a name `open`; it fails when a line `import os` is added to a copy of one module's source.
- The model-name test passes on the thirteen files it reads, fails when one of its names is added in upper case to a copy of the text of `ftd/grade.py`, and does not fail for a copy to which a longer ordinary word that only contains one of the names is added.
- `./artifacts/t5-all-tests.md` is the saved passing run of `uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q`.
- `./artifacts/t5-make-lint.md`, `./artifacts/t5-make-verify-sync.md` and `./artifacts/t5-ruff-folder.md` are the saved runs of the three checks, each with its command and exit code.
- `./artifacts/t5-make-test.md` is the saved run of `make test` with its command and exit code, made after the coordinator's word, which `./artifacts/t5-counts.md` quotes with its message id; when the coordinator answers that the pull request's checks serve instead, the file says so in place of a run and quotes that answer.
- `./artifacts/t5-counts.md` holds the counted changed lines, measured with `git diff --numstat <starting commit of ./artifacts/t1-start.md> -- . ':(exclude).dev/tasks'` plus the lines of new untracked files of the folder, as added, deleted and total; the total is below 1,500, or the task stops and reports.
- `./artifacts/t5-counts.md` also holds the scope check: every changed or new path is under the folder or under `.dev/tasks/`; the untracked-file remainder equals the one in `./artifacts/t1-start.md`; `git hash-object` of the live file equals the value saved in `./artifacts/t1-start.md`; `git diff --stat <starting commit> -- .dev/eval-workspaces/exp-find-then-disprove/SPEC.md .dev/eval-workspaces/exp-find-then-disprove/DESIGN.md .dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py` is empty.
Steps:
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
differs-by: every sentence that says what the reply reader or the grading function does is checked by running it before the file is saved, including related sentences that no reviewer flagged.
