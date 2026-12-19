model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | Why earlier attempts missed it (path:line) | Change |
|---|---|---|
| T1.AC1 | Not missed in attempt 3. The review marks it met at /home/coder/workspaces/worktrees/IronClaude/issue-961/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/retries/T1/review-3.md:3, and it lists the earlier finding as resolved at review-3.md:9-11. | Keep the version, count and section-map tables. Re-measure every value from the live template (/home/coder/workspaces/worktrees/IronClaude/issue-961/.github/PULL_REQUEST_TEMPLATE.md:1-72) and the current commit. |
| T1.AC2 | Not missed in attempt 3. The review marks it met at review-3.md:3. | Keep the authoring table. Re-read `fsm.py` lines 82, 119 and 173 and `SKILL.md` line 323 before writing their rows again. |
| T1.AC3 | It was met, but the review has a minor finding (F3.6) at review-3.md:7. The command cited for the comment counts prints only the time of the last comment. The count and the last-comment time also share one row, so one command could not back both. | Split each of rows 4.2 and 4.5 into two rows. The count row cites `gh issue view <n> --repo IronbellyOrg/IronClaude --json comments --jq '.comments\|length'`. Escape the pipe inside the table cell, or it splits the cell. The time row keeps the `.comments[-1].createdAt` command. Run both commands again and write what they print. |
| T1.AC4 | The blocking finding (F3.4) is at review-3.md:5. Row 5.2 rewrote the test's required strings in its own words. That dropped the fact that `"`works`"`, `"`not run`"` and `"`not applicable`"` carry literal backticks (/home/coder/workspaces/worktrees/IronClaude/issue-961/tests/core/test_pr_template_launch_contexts.py:17,18,20), while `"LC- row"`, `"issue #N"` and `"evidence"` do not (:16,19,21). The minor finding F3.5 at review-3.md:6 has the same cause: row 5.7 describes the incumbent template instead of stating a requirement. | Keep one row per requirement in the must-survive table, and have every row start by saying what a variant must keep. Row 5.2 says in words which three strings include their backticks. Add a detail table that copies each string or regex the checks read, character for character from the source, with its Python quote marks kept. Each row says whether backticks are part of the required text. |

differs-by: the required strings are no longer rewritten in the executor's own words. A separate detail table quotes each asserted string or regex exactly as it appears on its test or workflow source line, keeps the Python quote marks, and writes it as a double-backtick code span. The quote marks and code span show exactly where the required text starts and ends, including any backticks. A Grep run against the source file then checks every quoted string before the file counts as finished.

steps:
1. Re-read these live sources in full before you write anything:
   - /home/coder/workspaces/worktrees/IronClaude/issue-961/.github/PULL_REQUEST_TEMPLATE.md
   - /home/coder/workspaces/worktrees/IronClaude/issue-961/tests/core/test_default_branch_agreement.py
   - /home/coder/workspaces/worktrees/IronClaude/issue-961/tests/core/test_pr_template_launch_contexts.py
   - /home/coder/workspaces/worktrees/IronClaude/issue-961/.github/workflows/contract3-generator-constraint-lint.yml
   - the plan's Constraints section and Task 1 (plan file lines 17-41)
   
   Also re-read `src/superclaude/pr_submit/fsm.py` (lines 82, 119, 173), `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` (line 323), `src/superclaude/commands/pr-submit.md` and `docs/developer-guide/contributing-code.md` (lines 219-221). Write nothing from memory or from an earlier attempt.
2. Rebuild the file with the same layout as before: six numbered sections, each a table with the columns `| # | Claim | Tag | Evidence |`. Each row holds one claim in one sentence with one tag. There is no prose outside tables and headings. Get every value again from the live sources: commit, line count, checkbox counts and the section map.
3. Section 4 (issues 956 and 958): run `gh issue view 956 --repo IronbellyOrg/IronClaude --json state,closedAt,stateReason`, the same for 958, and `--comments` for each. Run the comment-count query with `--jq '.comments|length'` for each issue. Give the count its own row, tagged `[MEASURED]`, and write the pipe in the table cell as `\|`. Give the last-comment time a separate row that cites `--jq '.comments[-1].createdAt'`. Keep the rows for "what the closing says", for "closure alone proves nothing", and for the boundary with issue 956.
4. Section 5, the must-survive table. Write one row per requirement listed in the plan's Task 1 must-survive paragraph (plan line 35). Each claim sentence starts with "A variant must ..." and then says where the incumbent meets the requirement, or where it does not. Write the rows like this:
   - 5.1: base-branch phrase.
   - 5.2: the launch-contexts line. Say that it must exist exactly once (the `(line,) =` unpacking at test line 14), and that three of its six required strings include their own backticks (`"`works`"`, `"`not run`"`, `"`not applicable`"`) while three are plain (`"LC- row"`, `"issue #N"`, `"evidence"`). Point to the detail rows.
   - 5.3: the real-host line. Say that it must exist exactly once (lines 27-29) and that none of its four strings has backticks (line 30).
   - 5.4: the heading regex, read from the PR body, on the trigger paths.
   - 5.5: the unavailable contribution section.
   - 5.6: truthful `not run` and `not applicable` cases.
   - 5.7: a variant must let the author write a non-closing reference such as `Refs #N`. The incumbent pre-fills only `Closes #` at template line 15.
5. Add a section headed "5b Exact text the checks read (detail for rows 5.1-5.4)", using the same four columns. Make one row per literal, copied character for character from its source line, with the Python quote marks kept, written as a double-backtick code span such as `` "`works`" `` or `` "LC- row" ``. Each claim sentence ends with "backticks are part of the required text: yes" or "...: no". Tag every row `[SOURCE]` and cite the exact line. The rows are:
   - test_default_branch_agreement.py:20, the regex
   - test_default_branch_agreement.py:18 and :22, the branch must match CLAUDE.md's `--base` and the reflect default
   - test_pr_template_launch_contexts.py:14, the prefix
   - test_pr_template_launch_contexts.py:16-21, one row per word
   - test_pr_template_launch_contexts.py:28, the prefix
   - test_pr_template_launch_contexts.py:30, one row per word
   - workflow :43, the grep regex
   - workflow :27-29, the trigger paths
   
   If a literal contains a `|`, escape it as `\|`.
6. Check every 5b literal mechanically. For each one, run the Grep tool against the cited source file with that literal, regex-escaped, and confirm it matches on the cited line. Then Grep the template for each launch-contexts and real-host literal and confirm it appears on line 45 or line 46. Record any mismatch and fix it before you go on.
7. Run `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py -v` once. Write section 6 from its real output: the total, and one row per test, all tagged `[MEASURED]`.
8. Run the Grep checks again on the finished file:
   - pattern `^[^|#\s]` must give 0 matches (no prose lines outside tables and headings)
   - pattern `^\| [0-9]+[a-z]?\.[0-9]+ \|[^|]+\| \[(MEASURED|JUDGMENT|SOURCE|NOT KNOWN)\] \|` must match every data row (each row has its tag in its own cell)
   - the number of tags must equal the number of data rows
   - no claim cell may hold a second sentence
   
   Confirm that no row has both `[MEASURED]` and `[JUDGMENT]`. Write the counts to the extras log.
9. Edit nothing outside `./artifacts/baseline.md`. Make no commit, and post no comment on any issue or PR.

I did not run any command, so I have not checked whether the jq length query prints 4 and 3 today; the review says the parent checked it on 2026-12-17. Risk: in GitHub tables, a pipe inside a code span splits the cell unless it is escaped, so step 5 and the step 3 count rows need the `\|` escape.
