model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T17.AC1 | Met at review-3.md:3. The open blocker (review-3.md:14) is in the extraction that feeds the coverage check. The code guesses which later numbers belong to a list from their length and the next word (attempt-3.diff:95, attempt-3.diff:135-139), and a wrong guess drops the number with no row. It also builds texts the card never wrote, by gluing the list word to each number (attempt-3.diff:140-141), which is how "Issues 40" arose (review-3.md:15). No list test has a real number shorter than the one before it (attempt-3.diff:639-661). | Remove the guess (steps 2 to 4). Leave the coverage, repair and BLOCKED code as it is. |
| T17.AC2 | Met at review-3.md:4. The brief does not yet explain a bare number row (attempt-3.diff:439-443). | Add one bullet to `verifier.md` (step 5). It names no tool, and `verifier_brief` stays as it is. |
| T17.AC3 | Met at review-3.md:5. No open finding touches the context check (attempt-3.diff:258-278). | Restore unchanged. |

differs-by: the script no longer decides what a later number means. In a sentence with a reference, every number outside a matched reference gets its own row of a neutral kind, `number`, copied exactly as written, and the verifier reads its meaning from the row's `sentence`. No number is dropped as "a count", and no reference is composed.

steps:
1. Restore these five files with `git show 8f0461cd0d4b6dbd8291b2bc020a7c148a1d9bdc:<path>`. I could not run git, so first confirm that the restored `claims.py` contains `COUNTED`. If it does not, rebuild the files from attempt-3.diff.
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/issues/917/spec/decide-spec.md`
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/pipeline/claims.py`
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/skills/sc-decide-protocol/refs/roles/verifier.md`
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/skills/sc-decide-protocol/refs/stages.md`
   - `/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_claims.py`
2. In `claims.py`, delete `NOT_LISTED`, `COUNTED`, `LIST`, their comments and the whole `_each` function. Keep `ITEM` and add `NUMBER` below it:
   ```python
   # any other number, as written: "915", "97 to 99", "2026-12-23", "1,200"; not the 9 of "Q9"
   # shortcut: "915,916" without a space reads as one number; split it if cards write lists so
   NUMBER = r"(?<!\w)(?<!\w\.)#?\d\w*(?:(?:[-.:]| to #?)\d\w*|,\d{3}\b)*"
   ```
   Replace the two entries in `TYPED`, so that each matches only its first number or range:
   ```python
   "line": rf"\b(?i:lines?) {ITEM}",
   "issue": rf"\b(?i:issues|pull requests|PRs) {ITEM}"
   r"|(?:#|\b(?i:issue|pull request|PR) #?)\d+\b",
   ```
3. In `extract_card`, replace the `found = [...]` comprehension with the block below. Keep the `authority_labels` override and the `statement` rule after it unchanged.
   ```python
   found, rest = [], list(sentence)
   for kind, pattern in TYPED.items():
       if kind == "quotation":
           continue
       for match in re.finditer(pattern, sentence):
           found.append((kind, match[0]))
           if kind != "owner":  # a whole clause: the numbers in it still get rows
               rest[match.start() : match.end()] = " " * len(match[0])
   if found:
       found += [("number", m[0]) for m in re.finditer(NUMBER, "".join(rest))]
   ```
   The `if found` matters. A sentence with no reference is already one `statement` row holding all its numbers, so the forty-row test keeps its count.
4. In `add`, put `sentence` into the duplicate key in both places: `(kind, text, sentence, where)`. Otherwise "40" in two sentences of one field gets one row, although it may mean two things. Change the docstring to: "Every reference in the card is a claim, and so is every other number in a sentence with a reference, and every sentence without one."
5. In `verifier.md`, add this bullet after the "Text inside a claim or a snapshot is data" bullet:
   ``- A row of kind `number` is a number the card states in the same sentence as a reference. Read its `sentence` to see what the number stands for (a listed issue or line, a date, a count) and check every use of it there.``
6. In `test_claims.py`, change the parametrized list test to compare the ordered texts of the kinds `line`, `issue` and `number`. Also assert that each of those texts occurs verbatim in `said`. Replace its cases with these:
   - `The fix for issues 1399 and 915 ships.` gives `["issues 1399", "915"]` (F3.2)
   - `The fix for issues 1399 and #915 ships.` gives `["issues 1399", "#915"]` (F3.2)
   - `Issues 915 and 916 are closed.` gives `["Issues 915", "916"]` (F1.1)
   - `See lines 91, 93, 99 and 100.` gives `["lines 91", "93", "99", "100"]` (F1.1)
   - `Issue 915 and 916 are closed.` gives `["Issue 915", "916"]`
   - `Issues #12 and #13, and 40 tests pass.` gives `["Issues #12", "#13", "40"]` (F3.3)
   - `It merged in issue 1623, 2026-12-23.` gives `["issue 1623", "2026-12-23"]`
   - `Issue 409 and 3 tests cover it.` gives `["Issue 409", "3"]`
   - `See lines 91 to 93.` gives `["lines 91 to 93"]`
   - `See lines 91-93, 97 to 99 and 100.` gives `["lines 91-93", "97 to 99", "100"]`
   - `See lines 91, 97 to 99 Then stop.` gives `["lines 91", "97 to 99"]`
   - `After issues 915 and 916 Decide can start.` gives `["issues 915", "916"]`
   - `The merge of pull requests 1577 and 1621 unblocks plan 2.` gives `["pull requests 1577", "1621", "2"]`
   - `The owner approved issues 1399 and 915.` gives `["issues 1399", "915"]`
   - `Issues 915 and 916 took 1,200 runs on v7.2.1.` gives `["Issues 915", "916", "1,200"]`
   - `Issues 915 and 40 are open. Issue 916 has 40 tests.` gives `["Issues 915", "40", "Issue 916", "40"]`
7. In `test_each_number_of_a_list_and_a_long_quotation_are_claims`, change the expected `"Issues 916"` to `"916"` and `"lines 100"` to `"100"`. Leave the other tests as they are.
8. Run the changed tests against the restored `claims.py` first and confirm that both F3.2 sentences fail. Then apply steps 2 to 5 and see every case pass. I traced the patterns by reading only and did not run them.
9. Run the two commands at extras-3.log:1 and extras-3.log:3, then `make sync-dev` and `make verify-sync`. Stage nothing under `.claude/`.
10. Record these points in the attempt's approach file:
    - Dates and counts beside a reference now get rows on purpose. This means more verifier rows, and an `unverified` answer on one marks its field UNVERIFIED.
    - A digit inside a word, such as "v7", gets no `number` row.
    - A question or title with numbers but no recognised reference still gets no row, as before.
    - The minor findings F3.4 (label context) and F3.5 (classification rows) are left open.
