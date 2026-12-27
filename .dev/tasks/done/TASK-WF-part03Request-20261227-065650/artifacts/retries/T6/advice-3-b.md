model: claude-sonnet-5-6 family: claude rung: top launch: sonnet family-fallback: no GPT adviser path; the owner ruled sonnet for retry advisers
outcome: ready
| AC | why earlier attempts missed it | change to make |
|---|---|---|
| T6.AC1 | Not missed: review-2.md:2 says it is met. | None. Leave the purity test as it is and re-run it with the rest. |
| T6.AC2 | The limits were written as general rules that covered more inputs than the code does: capitals (review-2.md:7) and "any other line" (review-2.md:8). The one fix pass left the second sentence untouched. | State each limit about named inputs, run each input, and narrow the other sentences listed in steps 1 to 3. |
| T6.AC3 | Not missed: review-2.md:4 says it is met. | Re-capture the saved runs on the final tree. |
| T6.AC4 | Not missed: review-2.md:5 says it is met. | Recount after the wording edit and update `t6-counts.md`. |
| T6.AC5 | Not missed: review-2.md:6 says it is met. | None. Keep `t6-red.md`. |

differs-by: each reader limit says what happens to a specific input that was run first, not what happens to a whole class of inputs ("any other line", "a listed word joined behind capitals").

steps:
1. In `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md`, under "Known limits of the find and disprove readers", replace these bullets. Leave the renamed-file bullet and the bullet about a `kept` line that lacks a field as they are.
   - First bullet (lines that make a reply unreadable):
     - `- An opening sentence such as `Here are my findings.` before the first finding makes a find reply unreadable. A sentence such as `Here are my rulings.` makes a disprove reply unreadable, wherever it stands. Both readers skip blank lines and a line that is only three backticks.`
   - Safety tag bullet:
     - `- A finding line with `anchor="if chk=None"` before its own `chk=` loses its safety tag. The finding is then protected.`
   - Word list bullet:
     - `- The word list is English. `DBPASSWORD` and `DBpassword` are not matched by the listed word `password`, while `DBPassword` is. A finding with no matched word is left to the disprove step unless the `tag` signal (D2, D8) or the safety scan protects it.`
   - `disproved` quote bullet. The old "two characters are enough" left out that they must be found:
     - `- A `disproved` quote is only looked up. Nothing checks that it contradicts the finding: `==` quoted from an added line is enough.`
   - `kept` bullet. Blank values are checked, and a range that holds one added line passes:
     - `- A `kept` ruling whose path has no line, or cites only unchanged lines, is `unproven`. `trigger=` and `wrong=` must not be blank; what they say is not checked.`
   - Code marks bullet. The old wording covered the whole reply, but only the `path=` value is affected:
     - `- `path=`a.py`:2` (code marks around the file name alone) in a `kept` line makes the disprove reply unreadable.` Write this one with double backticks around the example so the inner marks show: ``- ``path=`a.py`:2`` (code marks around the file name alone) in a `kept` line makes the disprove reply unreadable.``
2. In the same file, replace D5. The code removes only `path:line` places that hold a dot or a slash (`_PATH_LINE` in `ftd/protect.py`), so `Makefile:3` in running text stays.
   - `- D5: each find record carries its raw lines. Protection scans them without the path that opens the finding line's `at=` value and without `path:line` places whose path holds a dot or a slash. The path after `at=` stays in when an odd number of double quote marks stands before that `at=`.`
3. In D6, replace the first sentence only, because "after the prefixes" also covered a small-letter prefix in the middle of a word (`preinject`).
   - `- D6: a word of the list matches in either case where it starts a word (`_` separates words), at a change from a small to a capital letter, where a capital followed by a small letter comes after a capital (`HTTPToken`), or directly after `un`, `in`, `de`, `non`, `mis`, `over` or `re` when that prefix starts a word (`unauthorized`) or is written with a first capital after a letter (`isUnauthorized`, `HTTPUnauthorized`).`
   - In D4, change "blank lines and code-fence lines are skipped" to "blank lines and bare code-fence lines (three backticks, alone or followed by letters) are skipped".
4. Before committing, run one throwaway script with `uv run python` from the experiment folder, outside the tracked files. It should assert the result for every input named above, plus `Makefile:3`, `preinject` and `isUnauthorized`, through `parse_find`, `parse_disprove`, `check_rulings` and `signals`. If a result differs, change the sentence, not the code.
5. Re-capture the four runs, update `t6-counts.md` under `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part03Request-20261227-065650/artifacts/`, and commit. I only read the code and ran nothing, so the example results above are unconfirmed until step 4. I did not re-check D1 against the prompt files.
