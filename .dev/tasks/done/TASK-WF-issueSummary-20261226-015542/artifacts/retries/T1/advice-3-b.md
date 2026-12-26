model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: GPT spawn path: none verified, launched on opus
outcome: ready

In the table, P = /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542, and watch.md = /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | Not missed in attempt 2: P/artifacts/retries/T1/review-2.md:6 marks it met. In attempt 1 the `Background:` part had three sentences (P/artifacts/retries/T1/review-1.md:10). | None. Reuse the frontmatter and opening section of P/artifacts/retries/T1/attempt-2.diff:7-27 word for word, so `Background:` stays at two sentences. |
| T1.AC2 | Not missed: P/artifacts/retries/T1/review-2.md:7 marks it met. | None. Reuse the four label lines at P/artifacts/retries/T1/attempt-2.diff:22-25. |
| T1.AC3 | Both attempts retold the watch step's branching in their own words, and each retelling dropped a branch. Attempt 1 dropped the question classes (P/artifacts/retries/T1/review-1.md:7). Attempt 2 wrote "Unless that command reports that a result already exists (line 26), line 27 then starts one helper agent" (P/artifacts/retries/T1/attempt-2.diff:56), but watch.md:25 says "When it refuses, stop there". The same paragraph has a second gap that no review named: it says a question of fact gets no Decide run, but watch.md:44 and watch.md:47 start runs for that class while the side-by-side trial is on. | Replace the first paragraph of `## Decide today` with the text in step 3. It names the call, quotes line 27, and points to the lines that hold the conditions without retelling them. Keep everything else from attempt 2. |
| T1.AC4 | Not missed: P/artifacts/retries/T1/review-2.md:9 marks it met. | None. Leave the three hit files and `places-ledger.md` as they are. |
| T1.AC5 | Not missed: P/artifacts/retries/T1/review-2.md:10 marks it met. | None. Write only `docs/designs/decide-call-sites.md`. |

differs-by: `## Decide today` no longer describes when the watch step runs, skips or stops. It names the one call, quotes it, and gives the line ranges where the conditions are. Both earlier attempts paraphrased those conditions.

steps:
1. Read watch.md lines 8 to 48, /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/core/WORKER-CONTRACT.md line 166, and /home/coder/workspaces/worktrees/IronClaude/issue-919/src/superclaude/skills/sc-decide-protocol/SKILL.md lines 15, 28 and 32. Confirm that every line number and quotation used below still matches. Run `git rev-parse HEAD` for the commit line.
2. Create /home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md from the added lines of P/artifacts/retries/T1/attempt-2.diff:7-58, without the leading `+`. Copy them word for word except the paragraph at diff line 56. Change the commit only if step 1 printed a different one. This keeps the accepted fixes: the two-sentence `Background:`, the explanation of `v0`, and the explanation of a Dispatch question.
3. In place of the paragraph at diff line 56, write exactly this:

   One place calls Decide today: the coordinator's watch step, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, line 27. There a helper agent is told to "run `/sc:decide` on the printed `request.json` through the Skill tool and return only the run folder path". The request holds a question that a worker session (a separate Claude session doing one piece of work) relayed to the coordinator. Not every relayed question gets such a run. The conditions are in lines 12 to 35 of that file and, while its side-by-side trial of Decide is switched on, in lines 44 to 48; this list does not repeat them.

4. Add no other sentence to that section about question classes, refusals, existing results, the number of runs or the trial. Keep the second paragraph (diff line 58) unchanged. The basic-setting limit is already stated under "Two limits that apply to every entry" (diff lines 49-52), so do not repeat it here.
5. Do not recreate or edit `t1-hits-core.txt`, `t1-hits-wide.txt`, `t1-hits-scripts.txt` or `places-ledger.md` in P/artifacts.
6. Check the finished file:
   - The first frontmatter key is `ask_format: 1`.
   - `## In plain words` is at most 15 lines and has the three labelled parts and the four answer labels.
   - The file has no em dash, no en dash and no "No answer needed".
   - Every cited path exists.
   - The quotation from line 27 matches watch.md character for character.
   - `git status --short -- src/superclaude plugins .claude` prints nothing.
