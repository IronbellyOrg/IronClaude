model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path
outcome: ready

I found no basis for a dispute. Both open findings match the skill text: your session starts the agents (SKILL.md:15), and code 2 also covers a failed program step (SKILL.md:134).

Paths below are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1402/`. Short names:
- `review-2.md`, `attempt-2.diff`, `approach-2.md`, `extras-2.log`: in `.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/retries/T36/`
- `SKILL.md`: `src/superclaude/skills/sc-handoff-protocol/SKILL.md`
- `handoff.md`: `src/superclaude/commands/handoff.md`
- `handoff_cmd.py`: `src/superclaude/cli/review/handoff_cmd.py`
- `publish.py`, `intake.py`, `contract.py`, `roles.py`, `safety.py`: in `src/superclaude/cli/review/handoff/`

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T36.AC1 | Attempt 2 met it (review-2.md:5). The attempt failed on two false statements in the same section (review-2.md:8-9). The agent sentence is at attempt-2.diff:74 and the code 2 row at attempt-2.diff:86. The implementer says both were written from memory, not from the skill text (approach-2.md:5). | Restore the four docs files from the failed tree, then replace the whole handoff section with the text in step 2. Record both searches again. |
| T36.AC2 | Attempt 2 met it (review-2.md:6). No miss. | No test change. Run the command test again after the edit. |
| T36.AC3 | Attempt 2 met it (review-2.md:7). `make lint` exited 0 (extras-2.log:4). | Run lint and sync again and record what you see. Record `make test` as left to CI on the coordinator's authority. |

differs-by: the code table is keyed on the program's own closed list of reason words (publish.py:57-71), so each row explains words the user sees in the printed line, instead of paraphrasing causes per code.

I rejected pointing only to the skill's failure table. Its code 2 row (SKILL.md:128) also omits the failed program step and the log with no conversation, so the reader would hit the same gap.

steps:
1. After the revert to the start tree, restore the four docs files:
   `git restore --source=742f63483425d463a3d4d54a08e83e3c6a5deed6 --worktree -- docs/user-guide/commands.md docs/developer-guide/coordinator-standing-interface.md docs/testing/v6.4.1/post-release-manifest.json docs/testing/v6.4.1/post-release-report.md`
   Keep the table row and its link (attempt-2.diff:49) and the other three files (attempt-2.diff:10, 23, 36) as restored.

2. In `docs/user-guide/commands.md`, replace everything from the heading `### /sc:handoff - Session Log to Handoff Document` through its `**MCP servers:** none` line with exactly this:

~~~~markdown
### `/sc:handoff` - Session Log to Handoff Document

**When to use:** The coordinator restarts an agent in a worktree and gives the new agent a handoff document made from the prior agent's session log. Merging several logs, scoring and an unattended mode are a separate issue and are not part of this command.

**Syntax:**

```
/sc:handoff <session-log-path> [--output <file>]
```

- `<session-log-path>` is one session log: a Claude transcript (`.jsonl`) or any text log.
- `--output <file>` is where the document is written. Without it the document goes to `.dev/handoffs/<log file name>.md` under the current directory.

**How it works:** your session does not read the log. A helper program (`superclaude review handoff`) redacts the secrets it recognizes, cuts the log into chunks and decides each next step. Your session starts the agents the program names and hands their replies back to it: agents that each summarize one chunk, up to three at a time, an agent that writes the draft, and a panel of reviewer agents that checks the draft against the redacted log. The redacted log text is sent to the models behind those agents, and a secret in a format the program does not recognize can get through. The run's working files go to the hidden folder `.handoff-runs/` beside the output.

**What it writes:** one document for the agent that resumes the work. Its sections are resume checks (git commands to run first), goal and current status, next steps, pending question or permission prompt, standing instructions from the person, decisions made and why, what was ruled out, files and branches, commands and tests, open problems, and gaps (including the parts of the log that no model summarized).

**Result line:** the command ends with a line that starts `handoff:`. On success it holds `status=COMPLETE` or `status=PARTIAL`, and the next line is the absolute path of the document. `PARTIAL` means that no model summarized part of the log, or that a reviewer failed at least once. On failure the line holds `code=` and `reason=`. If the `superclaude` command is not found, you see the shell's error instead.

| Code | Reason | Meaning |
|---|---|---|
| 0 | none | The document is at the printed path, newly written or reused from an earlier run of the unchanged log |
| 2 | `internal_usage` | Wrong arguments, or a step of the helper program itself failed |
| 2 | `unreadable_log`, `empty_log`, `no_conversation` | The log cannot be read, holds no complete line of text, or is a Claude transcript with no user or assistant message |
| 2 | `output_dir_not_writable` | The output folder cannot be created or written |
| 3 | `prefix_changed`, `source_missing` | The part of the log that the run covers changed, or the log could no longer be read when the program checked it again |
| 4 | `secret_left` | The final scan still found a secret in the finished document, so it was not published |
| 5 | `degraded` | The result is not good enough to publish, for example because too little of the log was summarized or reviewed, a serious review finding stayed open, or the draft could not be completed or fitted to its size limits. The output is not written, and the line names a diagnostic file |
| 6 | `env_not_gateway`, `route_unproven` | The session does not run against the gateway, too few models have passed the live route check, or the agent file of a model is missing |
| 7 | `out_changed`, `out_edited` | The output file changed during the run, or was edited after an earlier run of the same log wrote it |

**It does not:** change the log, the code or git; merge several logs, score a log or pick the most relevant one (the caller picks one log first); or write a document when the log cannot be read, is empty, or is a transcript with no conversation.

**MCP servers:** none
~~~~

3. Check each statement against its source before saving:

| Statement | Source |
|---|---|
| When to use, and what is out of scope | handoff.md:12 |
| Syntax, log types, default output path | handoff.md:17, 20, 21; handoff_cmd.py:400-402 |
| Your session does not read the log | handoff.md:20, 25; SKILL.md:24 |
| The program redacts, chunks and decides each step | intake.py:381, 393; handoff_cmd.py:447-452; SKILL.md:15 |
| Your session starts the agents and returns their replies | SKILL.md:15, 153 |
| One chunk per agent, at most three at a time | SKILL.md:45, 114 |
| Draft agent; reviewers get the redacted log and the draft | SKILL.md:68, 82; handoff_cmd.py:1647-1650 |
| Redacted text goes to the models; unknown formats can pass | SKILL.md:45, 82; safety.py:41-69 |
| `.handoff-runs/` beside the output | handoff.md:41; handoff_cmd.py:102, 403 |
| Section list, resume checks and gaps | contract.py:33-46; publish.py:298-310, 330-359 |
| Result line and path line | SKILL.md:138-147; publish.py:498-518 |
| PARTIAL | publish.py:228-235 |
| Shell error when `superclaude` is missing | SKILL.md:25 |
| Reason words are a closed list | publish.py:57-71 |
| Code 0, new or reused | SKILL.md:38; publish.py:605-614, 724-731 |
| Code 2, `internal_usage` | SKILL.md:23, 134; handoff_cmd.py:503-505, 1821-1824 |
| Code 2, log reasons | intake.py:131-134, 364-365, 392, 400-401; handoff_cmd.py:497-499 |
| Code 2, output folder | handoff_cmd.py:238-245, 500-502 |
| Code 3 | publish.py:666-671; intake.py:185-186 |
| Code 4 | publish.py:662-665 |
| Code 5 | publish.py:192-217, 656-661; SKILL.md:131 |
| Code 6 | handoff_cmd.py:292-293, 300-309; roles.py:213-224 |
| Code 7 | publish.py:676-678, 702-706; SKILL.md:133 |
| It does not | handoff.md:46, 48; intake.py:131-134, 364-365, 400-401; handoff_cmd.py:497-499 |
| No MCP servers | SKILL.md:10 |

4. Search `docs/` again, ignoring case, for `temporary v0`, `temporary-v0`, `schandoff---session-log` and `temporary.*handoff`. Write the commands and their real output to `artifacts/t36-docs.md`, and name all four changed docs files there. The `temporary.*handoff` search matters because it catches the wording review 1 found in the coordinator page (fixed at attempt-2.diff:10).

5. Run:
   - `uv run pytest tests/commands/test_handoff_command.py -v`
   - `uv run pytest tests/cli/test_coordinator_standing_interface_doc.py tests/docs/test_post_release_docs.py -v` (these read two of the edited pages)
   - `make lint`
   - `make verify-sync`

   Write the observed results to `artifacts/t36-offline-suite.txt`, with `make test` recorded as not run locally.

6. Change nothing else. Do not add back these attempt 2 sentences:
   - "also when that log is too large for one session to read" and "The command first shipped in 6.4.1" (attempt-2.diff:61). The table row already says "new in 6.4.1".
   - The separate Requirements paragraph (attempt-2.diff:77). The code 6 row covers it.
   - "It states only what the log shows" (attempt-2.diff:79). That is an instruction to the agents, not something the program guarantees.

Not checked: I ran no tests or git commands, so the restore command and the test results still need confirming in the run. One fact outside this task: every model in `src/superclaude/cli/review/data/handoff-roles.default.json` (lines 8-15) is still marked as not having passed the route check. Until that changes, a real run that uses the gateway stops with code 6. The section text stays correct either way.
