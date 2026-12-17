model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | Why earlier attempts missed it (path:line) | Change |
|---|---|---|
| T1.AC1 | Attempt 3 met it (`review-3.md:3`). Nothing was missed. The risk is that the file is reverted and rewritten, so the commit, line count, section map and checkbox counts could drift from the live repository. | Rebuild sections 1 and 2 from live command output, in attempt 3's table form. Record whatever `git rev-parse HEAD` prints now. Do not copy any earlier value. |
| T1.AC2 | Attempt 3 met it (`review-3.md:3`). | Re-read `src/superclaude/pr_submit/fsm.py` lines 82, 119 and 173 and `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` line 323, then write one row per line. Keep the row saying no template-loading step was found. Name no live-creation experiment. |
| T1.AC3 | Met (`review-3.md:3`), with one minor finding. The count rows for issues 956 and 958 cited a command that prints only the time of the last comment, not how many comments there are (`review-3.md:7`). | For each issue, cite one command that prints the count and one that prints the last comment's time. A raw jq pipe (`\|`) inside a Markdown table cell breaks the table, so use a count command with no pipe (step 6). |
| T1.AC4 | Row 5.2 wrote all six required words the same way, so a reader could not tell that three of them include their own backticks. The test needs `` "`works`" ``, `` "`not run`" `` and `` "`not applicable`" `` with backticks, and `"LC- row"`, `"issue #N"` and `"evidence"` without them (`review-3.md:5`, `tests/core/test_pr_template_launch_contexts.py:15-22`). Row 5.7 described the template but stated no requirement (`review-3.md:6`). A third error the review missed: a row said the template offers lower-case `not applicable` at line 21, but line 21 reads `Not applicable:` with a capital N (`.github/PULL_REQUEST_TEMPLATE.md:21`). The lower-case words appear only at lines 45 and 46 (`.github/PULL_REQUEST_TEMPLATE.md:45-46`). | Give the section-5 table one extra column, **Exact text the check reads**, after Evidence. Fill it by copying the string literals from the test or workflow source byte for byte, keeping their Python quotes, inside double-backtick code spans so the literal backticks show. Write each section-5 claim as "a variant must keep X", then where the incumbent has it. Copy casing exactly. |

differs-by: The must-survive table gets a fifth column holding the exact source literals, copied byte for byte from the test and workflow files with their Python quotes and wrapped in double-backtick code spans. A reader copies the required text from that column, not from the plain-English claim, and every claim says in words which required words carry their own backticks.

steps:
1. Re-read these live files with the Read tool before writing anything:
   - `/home/coder/workspaces/worktrees/IronClaude/issue-961/.github/PULL_REQUEST_TEMPLATE.md`
   - `/home/coder/workspaces/worktrees/IronClaude/issue-961/tests/core/test_default_branch_agreement.py`
   - `/home/coder/workspaces/worktrees/IronClaude/issue-961/tests/core/test_pr_template_launch_contexts.py`
   - `/home/coder/workspaces/worktrees/IronClaude/issue-961/.github/workflows/contract3-generator-constraint-lint.yml`
   - `/home/coder/workspaces/worktrees/IronClaude/issue-961/docs/developer-guide/contributing-code.md` (lines 219-221)
   - `/home/coder/workspaces/worktrees/IronClaude/issue-961/src/superclaude/pr_submit/fsm.py` (lines 82, 119, 173)
   - `/home/coder/workspaces/worktrees/IronClaude/issue-961/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` (line 323)
   - `/home/coder/workspaces/worktrees/IronClaude/issue-961/src/superclaude/commands/pr-submit.md`

   Take every line number and every quoted word from these reads, not from memory or an earlier attempt.
2. Run the measurements again and use their real output:
   - `git rev-parse HEAD`
   - `wc -l .github/PULL_REQUEST_TEMPLATE.md`
   - `grep -cE '^- \[ \]' .github/PULL_REQUEST_TEMPLATE.md`
   - `grep -nE '^- \[ \]' .github/PULL_REQUEST_TEMPLATE.md`
   - `grep -rn PULL_REQUEST_TEMPLATE src/superclaude/commands/pr-submit.md src/superclaude/skills/sc-pr-submit-protocol/SKILL.md src/superclaude/pr_submit/fsm.py` (record the exit status)
   - `gh issue view 956 --repo IronbellyOrg/IronClaude --comments` and `gh issue view 958 --repo IronbellyOrg/IronClaude --comments`
   - `gh issue view <n> --repo IronbellyOrg/IronClaude --json state,closedAt,stateReason`, for both issues
   - `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py -v`
3. Write `/home/coder/workspaces/worktrees/IronClaude/issue-961/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/baseline.md` as six tables with columns `| # | Claim | Tag | Evidence |`: one claim per row, one tag per Tag cell, and no prose outside headings and tables. Only the section-5 table differs (step 4).
4. Give the section-5 table the header `| # | Claim | Tag | Evidence | Exact text the check reads |`. Put the new column last so the row pattern in `extras-3.log:4` still matches. Fill each Exact text cell by copying from the source, not by retyping:
   - 5.1 (base branch): the regex literal from `tests/core/test_default_branch_agreement.py:20`, plus the template's line-35 phrase. The claim says the backticks around `origin/<branch>` are part of the required text.
   - 5.2 (launch contexts): the line-14 prefix literal and the six tuple literals from `tests/core/test_pr_template_launch_contexts.py:16-21`, comma-separated as in the source. The claim states that `` `works` ``, `` `not run` `` and `` `not applicable` `` must include their own backticks, and that LC- row, issue #N and evidence are plain words.
   - 5.3 (real host): the prefix literal from lines 27-29 and the four literals from line 30. The claim says none of the four has backticks.
   - 5.4 (heading workflow): the regex from workflow line 43, the trigger paths from lines 27-29, and the fact that it is case-sensitive and reads the PR body.
   - 5.5 (unavailable contribution section): the template line-17 heading.
   - 5.6 (truthful not run and not applicable): the template line-45 and line-46 wording in lower case. Quote line 21 as `Not applicable:` with its capital N, and do not claim the lower-case words appear there.
   - 5.7 (non-closing references): the claim states the requirement first: a variant must let the author write a reference that does not close the issue. It then records that the incumbent pre-fills `Closes #` at line 15 with no such alternative. The Exact text cell holds `Closes #`. Do not invent an example keyword unless a source shows one.

   Write 5.4 to 5.6 in the same "a variant must keep X, and the incumbent has it at line N" form. Use only "and" inside a claim, never a second sentence.
5. Wrap any exact text that contains or touches a backtick in a double-backtick code span (`` "`works`" ``), padding it with a space where the content starts or ends with a backtick. None of these literals contains a `|`, so no escaping is needed. If you add any text that does contain a pipe, escape it as `\|`.
6. For the 956 and 958 count rows (section 4), first run `gh issue view <n> --repo IronbellyOrg/IronClaude --json comments --template '{{len .comments}}'`. If it prints the count, cite it as the count command. If not, cite the jq form `--jq '.comments\|length'` with the pipe escaped. Cite the existing `--jq '.comments[-1].createdAt'` command separately for the last-comment time. Write the counts the commands actually print.
7. Keep the attempt-3 rows that passed, rebuilt from step 2 output:
   - the closure-is-not-proof row tagged `[JUDGMENT]`
   - the boundary row for issue 956
   - the issue 958 "related only" row
   - the `[MEASURED]` pytest rows naming each test and its result
8. After writing, run the four Grep checks listed at `extras-3.log:3-6` and confirm each gives the same kind of result. Then add these two checks:
   - (e) For each of the 15 test literals, the 2 prefixes and the workflow regex, Grep `baseline.md` for that exact string with backticks included, and confirm the match is in a section-5 row.
   - (f) Grep `baseline.md` for any lower-case `not applicable` claimed at line 21, and expect 0 matches.

   Record the outputs in the extras log the executor already keeps.

I did not run pytest, gh or any Grep checks myself; I only read the files. I have not confirmed that `gh --template '{{len .comments}}'` prints the count, which is why step 6 keeps the jq form as a fallback. The one real risk: a reviewer could object that section 5 has five columns while the other tables have four. That column is the change this approach depends on, so keep it.
