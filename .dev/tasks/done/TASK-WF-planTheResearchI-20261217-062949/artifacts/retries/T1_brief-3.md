pick: advice-3-c.md; runner-up: none; reason: critique adviser
## Task 1: Write the incumbent baseline
Acceptance criteria:
T1.AC1: `./artifacts/baseline.md` states the commit, the real line count of the template, the section map with line numbers and the checklist line count, each tagged `[SOURCE]` or `[MEASURED]`.
T1.AC2: The automated-authoring part cites `fsm.py` lines 82, 119 and 173 and `SKILL.md` line 323 after re-reading them, says plainly that no template-loading step was found, and names no live-creation experiment.
T1.AC3: The file records the closed state of issues 956 and 958 and what their closing says, and says that closure alone does not show an implemented formatter.
T1.AC4: The must-survive table has one row per requirement above, and the pytest result for the two test files on the incumbent is recorded as `[MEASURED]`, or the reason it could not run.
Steps:
1. Use the Read tool on `.github/PULL_REQUEST_TEMPLATE.md:1-72`, `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:17-41`, `src/superclaude/pr_submit/fsm.py:82`, `:119`, `:173`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:323`, `docs/developer-guide/contributing-code.md:219-221`, `tests/core/test_default_branch_agreement.py:17-29`, `tests/core/test_pr_template_launch_contexts.py:13-31` and `.github/workflows/contract3-generator-constraint-lint.yml:38-47`.
2. Re-run `git rev-parse HEAD`, `wc -l .github/PULL_REQUEST_TEMPLATE.md`, `grep -cE '^- \[ \]' .github/PULL_REQUEST_TEMPLATE.md`, the two `gh issue view <n> --repo IronbellyOrg/IronClaude --comments` calls, and the pytest command exactly as written at `...062949.md:35`.
3. Rewrite `/home/coder/workspaces/worktrees/IronClaude/issue-961/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/baseline.md` from scratch, with no text carried over by copy:
   - Headings: 1 Version and counts, 2 Section map, 3 How the template is filled, 4 Issues 956 and 958, 5 Must-survive, 6 Test run.
   - Under each heading, only a table with columns `| # | Claim | Tag | Evidence |`.
   - Row 0 of section 1 is the tag legend: the four tags `[MEASURED]`, `[JUDGMENT]`, `[SOURCE]`, `[NOT KNOWN]`, tagged `[SOURCE]`, Evidence `...062949.md:21`. This fixes F3.2 (review-2.md:8).
4. Fill the tables with only the rows listed in the change column above. Each Claim cell is one sentence with no tag inside it. Each Tag cell holds exactly one tag. Evidence holds only a `path:line`, a command, or a Grep pattern. Counts go only in `[MEASURED]` rows and opinions only in `[JUDGMENT]` rows, so no cell mixes the two (`...062949.md:21`).
5. Exact checks with the Grep tool on the new file:
   - (a) Pattern `^[^|#\n].*\S` returns nothing, so no prose exists outside the tables and headings.
   - (b) For every data row (`^\| [0-9M]`), pattern `^\|[^|]*\|[^|]*\| \[(MEASURED|JUDGMENT|SOURCE|NOT KNOWN)\] \|[^|]*\|$` matches. The count of data rows equals the count of matches.
   - (c) Pattern `\[(MEASURED|JUDGMENT|SOURCE|NOT KNOWN)\]` with count mode equals the number of data rows, so no tag appears outside the Tag column.
   - (d) Pattern `^\|[^|]*\|[^|]*\.\s+[A-Z]` returns nothing, so no Claim cell holds a second sentence.
   - Fix every failure and repeat until all four pass.
6. Change no file outside `./artifacts/baseline.md`. Make no commit, push or GitHub write.
differs-by: Shrink the number of claims instead of tagging more of them. Every claim the brief and the four ACs do not require gets deleted. The rest become one fixed claim table (`| # | Claim | Tag | Evidence |`) where the tag has its own cell holding exactly one of the four tags, and no prose sits outside a table except headings. The two earlier answers kept all the content, split it into one claim per line, and checked it with rough greps.
