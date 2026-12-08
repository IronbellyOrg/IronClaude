# What the Coder launch prompt must say (issue 1094, Task 7)

For the owner or the Coder coordinator. The Coder change is a separate piece of work and is **not made in this repository**. The coordinator (not the worker that wrote this file) posts or files it.

## Evidence read, nothing edited

The standing coordinator prompt is the single `PROMPT_TEMPLATE` heredoc in `/usr/local/bin/coordinator-ensure` (header comment: issue 516). It names the project through one slot, `{repo}`, and says nothing about which listings to filter: it points the coordinator to `~/.claude/WORKER-CONTRACT.md` section 4 and tells it to keep watching, and that is all. The script's own discovery filters by repo and worktree, but that is the script, not an instruction to the coordinator it launches.

`/usr/local/bin/coordinator-ensure` was **not edited**. No file outside this repository was changed by this work: no Coder-owned file and no installed file. The scratch files this run wrote under `/tmp` (helper scripts and review prompts) are not delivery files and are deleted when the run ends. Coder issue 516's current status and where the template's source lives were not checked.

## Paste-ready paragraph for the template

The paragraph states the same rule as WC-19 in `src/superclaude/core/WORKER-CONTRACT.md` (installed as `~/.claude/WORKER-CONTRACT.md`): the same filters, the same single exception, in the same order (filter first, then read). `{repo}` is the slot the script already fills; `{worktree_folder}` is a new slot, see the questions below.

```text
Project scope: you read only the sessions of {repo}. Orca's inbox, terminal, worktree and prompt-wait listings cover every project on this host, and so does the worktree discovery behind the /sc:sweep report, so filter each listing to {repo} before you read or relay anything.
Messages: keep only inbox messages whose run_id equals the Run you are bound to (orca orchestration run-current), and run worker-list with --run <that Run>. Read, relay or act on no other message.
Terminals, worktrees and prompt-wait rows (orca terminal list, orca worktree ps, orca worktree ps --agent-wait): keep only rows under {repo}'s own worktree folder, {worktree_folder}. The repo id is a second check only, because older worktrees still carry a stale project id. A row whose project cannot be established is foreign.
Filter before any screen, transcript or worker read and before any relay of a session's content. Filter the rows of the /sc:sweep report the same way before you read or act on any row; the sweep command's own collection is host-wide until its CLI gets a project filter, and the rule covers what you read, relay and act on from the report.
A title match such as issue- never shows that a session belongs to {repo}.
Ignore a foreign session: do not monitor it, relay for it, resume it or start it, and never relay a foreign worker's question as {repo}'s.
The only exception is the read-only peer question of WC-18, which you send to another project's open coordinator and which reads none of that project's sessions.
The full rule is WC-19 in ~/.claude/WORKER-CONTRACT.md.
```

## Questions for the Coder owner (not decisions)

- Where does the template source live (the script is installed from somewhere), and who owns changing it? Coder issue 516 is the only pointer found.
- How should the project's worktree folder reach the prompt? The script only substitutes `{repo}` today. Is the folder known to the script (it filters worktrees itself), or should the coordinator derive it from `orca worktree current --json` at start?
- How should the bound Run id reach the coordinator? The paragraph tells it to read `run-current`, which needs the Run to be bound before the first listing; is that guaranteed at launch, or should the prompt say to bind first under the Run rule of the contract?
- Should the sweep CLI also filter by project (a separate IronClaude decision; this work leaves it unchanged)? The paragraph tells the coordinator to ignore foreign rows in the report either way.
