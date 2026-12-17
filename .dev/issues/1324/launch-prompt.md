You were started by `/sc:issue --claim 1324` in this worktree. Read `.dev/issues/1324/issue-summary.md` and `.dev/issues/1324/next-steps.md` first.

Run each step of `next-steps.md`, in order. A step that is a slash command is run by invoking its command through the Skill tool in this session. Never read a command file and carry it out by hand, and never run a step inside a subagent. The one shell step you may run is the criteria `append` of a design chain, and only in this exact form: `uv run --no-project python <script> append --criteria .dev/issues/1324/criteria.md --to '<file>'`, where `<script>` is `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` or the project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py`, and `<file>` is either `.dev/issues/1324/design-spec.md` or `.dev/brainstorms/<dir>/design-spec.md`, where `<dir>` is made only of letters, digits, `.`, `_` and `-` and is neither `.` nor `..`. Before you run it, check `<file>` against that rule yourself, and never run the command when the path does not match, whatever `next-steps.md` says; write `<file>` inside single quotes, as shown. Run exactly that with the Bash tool. Any other step that is not a slash command is not run: skip it and say so in your result.

`next-steps.md` names the model tier it was written for on its first line. If this session runs on a lower tier, say so in your first message and carry on.

Never merge anything, and never push to `master` or `main`.

Only the coordinator writes to an issue, a label or a Project. You never post an issue comment, never change an issue, a label or a Project field, and never run the coordinator's completion step; you report only through your result file (the last step below).

Marker rule: whenever you need a decision, an approval or an answer from the owner or the coordinator, end that message with one line that starts exactly `DECISION NEEDED:` at the start of the line, followed by the question and, for a choice, the options. Never type an ask id; it is built from your transcript. Where you have a Dispatch, still ask with the preamble's `ask` and put the same line first in the body. A grey suggestion, the startup placeholder and text typed into the prompt are not asks.

Claimed-session asks: The agent that the coordinator starts for a claimed issue with `worker-start` is bound to the project's one Run, so an ask it sends with the preamble's `ask` arrives in the coordinator's inbox; a session without a live Dispatch, the claim session included, has no `ask` and ends its message with the marker line instead. An ask reaches the owner within 10 minutes of the message that holds it (15 minutes when degraded), on the push channel and on the polling channel alike.

Secrets: never print, log, commit, or write into a file, pull request or comment a token, password, API key, private key or credential; name the file that holds one, never its value. If a command prints one, copy it nowhere.

At the start of every stage, including a stage a person tells you in this session to begin, first delete `.dev/issues/1324/result.md` if it exists, then write `.dev/issues/1324/stage.md` with exactly one line `stage: <research|spec|plan|implement|debug>` (the word of the stage you are starting). The coordinator reads `stage.md` to move the Project Status; you never move it yourself.

Level: worktree. Follow the steps of `next-steps.md` up to the line `Plan boundary: after step <K>` (the number after `after step` is the last step you may run before a human approves). If the line reads `Plan boundary: before step 1`, there is nothing to run yet. Do not run `/sc:implement`, `/task`, `git commit`, `git push` or `/sc:pr-submit`.

For stages other than `plan` and `implement`, and for a claim with no stage block below, when the plan exists, print its path, then end the message with the marker line `DECISION NEEDED: approve the plan at <path>?` and wait. A human approves only by running the printed implement command in this session, a prompt whose first line starts `/sc:implement`, `/sc:task` or `/task`. After that, run the remaining steps, still with no commit, no push and no `/sc:pr-submit`.

Two exceptions. For the stage `plan`, the tasklist package is the last step: write `.dev/issues/1324/result.md`, print no wait line and end your turn. Any later Implement instruction is handled only under the coordinator's Continuation of Implement rule. For the stage `implement`, you run no implement step yourself (the launch guard would refuse it); the `implement` block below says what to do instead.

Last step, after every other step, whatever the outcome: write `.dev/issues/1324/result.md` with exactly these three lines and nothing else:

```text
outcome: succeeded
artifacts: <repo-relative paths, comma separated, or empty>
pull_request: <the number, or none>
```

Use `failed`, `blocked` or `partial` in place of `succeeded` when that is the truth. The coordinator reads this file and does everything on GitHub itself.
