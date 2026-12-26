model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | Not missed: the last review marks it met (/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T1/review-2.md:6). | None. Recreate the reviewed text, keeping `Background:` at two sentences. |
| T1.AC2 | Not missed: marked met (/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T1/review-2.md:7). | None. Recreate the four label lines unchanged. |
| T1.AC3 | Both attempts retold the watch step as a short procedure, and each retelling left out a branch. Attempt 1 said the step runs for every relayed question (/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T1/review-1.md:7). Attempt 2 added those limits, but wrote that the helper starts "Unless that command reports that a result already exists" (/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T1/attempt-2.diff:56). That is false, because the source also stops when the build command refuses (/home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:25). The brief never asked for the procedure, only for the call and the rule file, each named with its line number (/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/TASK-WF-issueSummary-20261226-015542.md:39). | Replace the first paragraph of `## Decide today` with a pointer: name the file, quote the call on line 27, say that not every question gets a call, and send the reader to the source for the conditions. Do not describe the build command, the question classes or the order of steps. |
| T1.AC4 | Not missed: marked met (/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T1/review-2.md:9). | None. Keep the three hit files and the ledger as they are. |
| T1.AC5 | Not missed: marked met (/home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T1/review-2.md:10). | None. Edit nothing under `src/superclaude`, `plugins` or `.claude`. |

differs-by: `## Decide today` points to the one call and quotes it, and no longer explains how the watch step works; both earlier attempts paraphrased its control flow.

steps:
1. Read /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md lines 12 to 35, /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/core/WORKER-CONTRACT.md line 166, and /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-decide-protocol/SKILL.md lines 15, 28 and 32. Confirm that the line numbers and quoted words below still match.
2. Recreate /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md from lines 7 to 54 of /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/retries/T1/attempt-2.diff, removing the leading `+` from each line. This covers everything through the `## Decide today` heading and keeps the fixes for the earlier findings on `v0` and the `Background:` length. Run `git rev-parse HEAD` and correct the commit in the file if it differs.
3. Do not copy line 56 of that diff. Write this paragraph in its place:

   ```
   Among the commands and skills, one step calls Decide today: the coordinator's watch step, in `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`. The call is on line 27, which tells a helper agent to "run `/sc:decide` on the printed `request.json` through the Skill tool" for a question from a worker session (a separate Claude session doing one piece of work). Not every such question gets a call. That file sets the conditions, from line 12 on, and they are not summarised here.
   ```

4. Copy line 58 of the diff (the `WORKER-CONTRACT.md` paragraph) unchanged after it. It holds the explanation of a Dispatch question that the first review asked for.
5. Leave these files in /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts untouched: `t1-hits-core.txt`, `t1-hits-wide.txt`, `t1-hits-scripts.txt` and `places-ledger.md`.
6. Check the finished file:
   - The `## Decide today` section does not contain `decide build`, "Unless", "result already exists" or "Line 18".
   - The file has no em dash, no en dash and no "No answer needed".
   - The first frontmatter key is `ask_format: 1`, and `## In plain words` is at most 15 lines.
   - Every cited path exists.
   - `git status --short -- src/superclaude plugins .claude` prints nothing.
7. In the approach note for the reviewer, say that finding F2.1 is resolved by removing the false sentence, not by adding the refusal branch. The new paragraph makes no claim about when the helper starts beyond "Not every such question gets a call", which lines 16, 20, 22, 25 and 26 of `watch.md` support.
