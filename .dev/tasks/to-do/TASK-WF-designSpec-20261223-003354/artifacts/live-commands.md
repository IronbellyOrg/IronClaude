# Last live checks of issue 1402 (the coordinator runs them)

## In plain words

Background: the Haiku worker agent is now `handoff-claude-haiku`, named by family (`claude-gw-current-claude-haiku`). Two live checks are left: that this name reaches a Haiku model, and one real run of the handoff command.
What each answer does: No answer needed; send the printed counts and results.
Risks: the proxy installed for this user does not know family names, so both steps must start from this checkout as written below.

## Start one session from the checkout

The installed model-name proxy has no family names (0 matches for them in `~/.claude/skills/ccsession-tag/local-gateway-alias-proxy.py`), so both the launcher and its proxy must come from the checkout. Not run or tested by the worker.

```bash
cd /home/coder/workspaces/worktrees/IronClaude/issue-1402
export CC_SHIM_SCRIPT="$PWD/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py"
export PATH="$PWD/.venv/bin:$PATH"
bash src/superclaude/skills/ccsession-tag/ccsession
```

The session's own model should not be Haiku.

## Step 1: route proof, 3 live calls

Paste into the session:

```text
Call the agent handoff-claude-haiku with the Agent tool 3 times, one call at a time, each time with exactly this prompt:
"Reply with exactly: OK. Do not use any tool."
Then say how many of the 3 calls replied. Change no file.
```

Count:

```bash
grep "AGENT asked=claude-gw-current-claude-haiku " /home/coder/.cache/ccsession/proxy.log
```

Pass: 3 new lines, each ending `served=claude-haiku-5-5` (or a newer Haiku). Send the worker the lines' count, the served name and the time.

## Step 2: the one real run (approved, 2 to 5 million input tokens estimated)

In the same session, first make the output folder:

```bash
mkdir -p -m 700 /home/coder/.cache/handoff-eval/real-run-1402
```

then paste:

```text
Use the Skill tool with skill "sc:handoff-protocol" and args "/home/coder/.cache/handoff-eval/handoff-1402-20261224e/cases/m01/log.jsonl --output /home/coder/.cache/handoff-eval/real-run-1402/handoff.md"
```

- Check after the reading step (12 reader calls, about 0.8 million input tokens expected) before letting it go on.
- The command stops itself at 30 minutes.
- The run folder appears under `/home/coder/.cache/handoff-eval/real-run-1402/.handoff-runs/`.
- Send the worker: the command's last lines, the run folder path and the input tokens. The worker reads the run folder and writes the result down.

## Rerun after the failed run of 2026-12-25 (fix: `effort: medium` on the Haiku agent)

Start a new session from the checkout as above (agents load at session start).

### Step 3: the deciding call (one review, under 1.3 million input tokens)

Paste:

```text
Call the agent handoff-claude-haiku with the Agent tool once, with exactly this prompt, then say how many seconds it took and change no file:
Brief: /home/coder/.cache/handoff-eval/real-run-1402/.handoff-runs/handoff-hf-20261225T002044Z-3ee3aa48-1578826/briefs/reviewer-brief.md
Frozen: /home/coder/.cache/handoff-eval/real-run-1402/.handoff-runs/handoff-hf-20261225T002044Z-3ee3aa48-1578826/frozen.jsonl
Draft: /home/coder/.cache/handoff-eval/real-run-1402/.handoff-runs/handoff-hf-20261225T002044Z-3ee3aa48-1578826/draft-1.md
Summaries: /home/coder/.cache/handoff-eval/real-run-1402/.handoff-runs/handoff-hf-20261225T002044Z-3ee3aa48-1578826/summaries.json
Lens: operations
Reviewer id: rb-2
Schema id: findings-v2
```

Pass: the call takes 90 seconds or less (the failed one took 146, and the command counted 20 more for starting and recording it). If it takes longer, stop and send the worker the time.

### Step 4: the full run again, only after step 3 passes

Same as step 2 with a new folder, `/home/coder/.cache/handoff-eval/real-run-1402b`, in both the `mkdir` and the pasted line. Expect about 12 million input tokens in all, counting the session.

## Step 5: margin check for the Haiku review (only if the 240 s limit is agreed)

In a session started from the checkout, paste (about 3 to 4 million input tokens):

```text
Call the agent handoff-claude-haiku with the Agent tool 3 times, one call at a time, each time with exactly this prompt. After each, say how many seconds it took. Change no file.
Brief: /home/coder/.cache/handoff-eval/real-run-1402b/.handoff-runs/handoff-hf-20261225T004406Z-3ee3aa48-1728973/briefs/reviewer-brief.md
Frozen: /home/coder/.cache/handoff-eval/real-run-1402b/.handoff-runs/handoff-hf-20261225T004406Z-3ee3aa48-1728973/frozen.jsonl
Draft: /home/coder/.cache/handoff-eval/real-run-1402b/.handoff-runs/handoff-hf-20261225T004406Z-3ee3aa48-1728973/draft-1.md
Summaries: /home/coder/.cache/handoff-eval/real-run-1402b/.handoff-runs/handoff-hf-20261225T004406Z-3ee3aa48-1728973/summaries.json
Lens: operations
Reviewer id: rb-2
Schema id: findings-v2
```

Pass: each of the 3 calls takes 180 seconds or less (240 less about 20 for starting and recording, less 40 of margin).
