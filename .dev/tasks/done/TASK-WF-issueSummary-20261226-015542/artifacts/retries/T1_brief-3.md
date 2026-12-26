pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 1: Create docs/designs/decide-call-sites.md with its opening sections and the search evidence
AC ids, in bullet order: T1.AC1, T1.AC2, T1.AC3, T1.AC4, T1.AC5
Acceptance criteria:
- `docs/designs/decide-call-sites.md` exists, its frontmatter's first key is `ask_format: 1`, and its first prose section is `## In plain words` with the three labelled parts, at most 15 lines.
- `What each answer does:` holds four lines with the labels `Top five, automatic`, `Top five, on request`, `None for now` and `Other places`, and the file nowhere says "No answer needed".
- The sections `## How this list was made` and `## Decide today` exist and hold the commit, both counts, the definition, the search terms, the helper read, both limits and the one existing call, each cited path existing on disk. The file does not say that only the steps the searches pointed to were read.
- The three hit files exist and hold file-and-line matches or "no match" for every term listed above, and `./artifacts/places-ledger.md` holds one row for every line of the three hit files.
- `git status --short -- src/superclaude plugins .claude` prints nothing.
Steps:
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
differs-by: `## Decide today` points to the one call and quotes it, and no longer explains how the watch step works; both earlier attempts paraphrased its control flow.
