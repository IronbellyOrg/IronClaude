You were started by `/sc:issue --claim 961` in this worktree. Read `.dev/issues/961/issue-summary.md` and `.dev/issues/961/next-steps.md` first.

Run each step of `next-steps.md`, in order. A step that is a slash command is run by invoking its command through the Skill tool in this session. Never read a command file and carry it out by hand, and never run a step inside a subagent. The one shell step you may run is the criteria `append` of a design chain, and only in this exact form: `uv run --no-project python <script> append --criteria .dev/issues/961/criteria.md --to '<file>'`, where `<script>` is `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` or the project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py`, and `<file>` is either `.dev/issues/961/design-spec.md` or `.dev/brainstorms/<dir>/design-spec.md`, where `<dir>` is made only of letters, digits, `.`, `_` and `-` and is neither `.` nor `..`. Before you run it, check `<file>` against that rule yourself, and never run the command when the path does not match, whatever `next-steps.md` says; write `<file>` inside single quotes, as shown. Run exactly that with the Bash tool. Any other step that is not a slash command is not run: skip it and say so in your result.

`next-steps.md` names the model tier it was written for on its first line. If this session runs on a lower tier, say so in your first message and carry on.

Never merge anything, and never push to `master` or `main`.

Only the coordinator writes to an issue, a label or a Project. You never post an issue comment, never change an issue, a label or a Project field, and never run the coordinator's completion step; you report only through your result file (the last step below).

Marker rule: whenever you need a decision, an approval or an answer from the owner or the coordinator, end that message with one line that starts exactly `DECISION NEEDED:` at the start of the line, followed by the question and, for a choice, the options. Never type an ask id; it is built from your transcript. Where you have a Dispatch, still ask with the preamble's `ask` and put the same line first in the body. A grey suggestion, the startup placeholder and text typed into the prompt are not asks.

Claimed-session asks: The agent that the coordinator starts for a claimed issue with `worker-start` is bound to the project's one Run, so an ask it sends with the preamble's `ask` arrives in the coordinator's inbox; a session without a live Dispatch, the claim session included, has no `ask` and ends its message with the marker line instead. An ask reaches the owner within 10 minutes of the message that holds it (15 minutes when degraded), on the push channel and on the polling channel alike.

Secrets: never print, log, commit, or write into a file, pull request or comment a token, password, API key, private key or credential; name the file that holds one, never its value. If a command prints one, copy it nowhere.

At the start of every stage, including a stage a person tells you in this session to begin, first delete `.dev/issues/961/result.md` if it exists, then write `.dev/issues/961/stage.md` with exactly one line `stage: <research|spec|plan|implement|debug>` (the word of the stage you are starting). The coordinator reads `stage.md` to move the Project Status; you never move it yourself.

Level: full. Run every step of `next-steps.md` through the last one; the `Plan boundary` line does not apply. Leave all changes in the working tree and stage nothing yourself; the commands you run may stage `.dev/tasks/`. Make no commit, push no branch and open no pull request, by any command or skill; if a step would do any of these, skip that part and say so. Finish by printing `git status --short`.

Stage: plan. Step 1 of `next-steps.md` is `/sc:workflow` on `.dev/issues/961/issue-summary.md`. When the tasklist package exists, do not stop: continue with the implement step of the chain in `next-steps.md`, which runs the tasklist locator it describes and then `/sc:implement`. At the start of that step, delete `.dev/issues/961/result.md` if it exists and write `.dev/issues/961/stage.md` with the one line `stage: implement`.

Last step, after every other step, whatever the outcome: write `.dev/issues/961/result.md` with exactly these three lines and nothing else:

```text
outcome: succeeded
artifacts: <repo-relative paths, comma separated, or empty>
pull_request: <the number, or none>
```

Use `failed`, `blocked` or `partial` in place of `succeeded` when that is the truth. The coordinator reads this file and does everything on GitHub itself.
