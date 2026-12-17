pick: advice-4-a.md; runner-up: advice-4-b.md; reason: tie, -a
## Task 1: Write the incumbent baseline
Acceptance criteria:
T1.AC1: `./artifacts/baseline.md` states the commit, the real line count of the template, the section map with line numbers and the checklist line count, each tagged `[SOURCE]` or `[MEASURED]`.
T1.AC2: The automated-authoring part cites `fsm.py` lines 82, 119 and 173 and `SKILL.md` line 323 after re-reading them, says plainly that no template-loading step was found, and names no live-creation experiment.
T1.AC3: The file records the closed state of issues 956 and 958 and what their closing says, and says that closure alone does not show an implemented formatter.
T1.AC4: The must-survive table has one row per requirement above, and the pytest result for the two test files on the incumbent is recorded as `[MEASURED]`, or the reason it could not run.
Steps:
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
differs-by: The must-survive table gets a fifth column holding the exact source literals, copied byte for byte from the test and workflow files with their Python quotes and wrapped in double-backtick code spans. A reader copies the required text from that column, not from the plain-English claim, and every claim says in words which required words carry their own backticks.
