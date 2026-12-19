You are taking over issue 942 of IronbellyOrg/IronClaude from a session that was replaced. Continue exactly where it stopped.

Read this first, in full: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/handoff/issue-942/handoff.md

Where you work:
- Worktree: /home/coder/workspaces/worktrees/IronClaude/issue-942 (an Orca worktree; run every command from there, never cd to another checkout)
- Branch: ironbelly/issue-942 (HEAD aa48fb18e, no commits of its own)
- The issue: https://github.com/IronbellyOrg/IronClaude/issues/942 (coordinators treat Claude Code's grey autocomplete suggestion in a worker's input box as unsent user text and so do not prompt the worker)

Then read, in this order: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/issues/942/launch-prompt.md, /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/issues/942/issue-summary.md, /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/issues/942/next-steps.md, /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/issues/942/result.md and /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/REPORT.md.

State in one line: step 1 of next-steps.md (`/sc:troubleshoot ... --fix`) already ran and ended `partial` (confidence 0.30, cause undetermined, no plan built). Step 2 (`/sc:implement`) has not run and cannot run: there is no plan path. The eight terminal checks D1-D8 in .dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/diagnosability-tasklist.md are all pending.

Do not do any of these:
- No `git commit`, `git push`, `git add` of anything outside what a skill requires, merge, or `/sc:pr-submit`; never push to master or main.
- No issue comment, label, Project field, GitHub or ClickUp write, and do not run the coordinator's completion step. Only the coordinator writes to the issue; you report through .dev/issues/942/result.md.
- No Orca link flags (`--issue`, `--pr`); never touch SuperClaude-Org/SuperClaude_Framework.
- Do not start, message or type into any other session or terminal (the launch-level guard blocks it at level worktree); do not create worktrees.
- Do not run `/sc:implement`, `/task` or any edit of src/ or tests/ until a person has approved by typing that command line in this session.
- Never stage or commit anything under `.claude/` except `.claude/settings.json`.
- Use UV for Python (`uv run ...`), never `python -m` or bare pip.
- Do not invent terminal behaviour: what `orca terminal read` returns for a grey suggestion or a real draft is unobserved. Mark it UNVERIFIED until a captured file shows it.

Style: plain English, full absolute file paths, the DONE / NEXT table, one question at a time with an answer line for each option.

First action: in your first message say which model tier you run on (next-steps.md was written for claude-gw-tier1b; say so if you run lower and carry on). Then ask the coordinator, as one question with two answer lines, which way to get the terminal evidence: (A) someone authorized runs rows D1-D8 on a disposable Claude Code session and saves the raw `orca terminal read --terminal <handle> --screen --json` output, after which you re-run step 1 with those files; or (B) skip the captures (not recommended; the contract change would rest on documentation only). Wait for the answer. Do nothing else first. If the answer is A and the captured files arrive, re-run step 1 as written in next-steps.md through the Skill tool, stop at "Waiting for approval" when a plan path is printed, and finish by rewriting /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/issues/942/result.md with exactly its three lines (outcome, artifacts, pull_request).
