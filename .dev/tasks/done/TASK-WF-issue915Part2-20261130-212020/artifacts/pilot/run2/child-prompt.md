# Pilot run for issue 915 part 2 (run in a FRESH session)

You are a short-lived pilot session. Do only what is written here. The pilot directory is `/home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2` (an absolute path). Do not edit any file except the files named below under `/home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/raw/`. Do not use `claude -p`, direct HTTP, or environment changes. Do not commit. Do not interpret which model served a call: the parent reads the proxy log.

Seven scratch agent types should be listed as available: `issue915-probe-base`, `-sol`, `-terra`, `-wonder`, `-sol1m` (and `-tier`, `-ember`, not used here). If one of the five you need is missing, write "NOT DISCOVERED: <type>" to `/home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/raw/missing.txt` and stop.

## Inputs

Read these three files once: `/home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/cardA.md`, `/home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/cardB.md`, `/home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/questions.md`.

## The 8 pilot calls (strictly one at a time, never in parallel)

Use exactly this order of (type, card) pairs:

1. issue915-probe-base, cardA
2. issue915-probe-sol, cardA
3. issue915-probe-terra, cardA
4. issue915-probe-wonder, cardA
5. issue915-probe-base, cardB
6. issue915-probe-sol, cardB
7. issue915-probe-terra, cardB
8. issue915-probe-wonder, cardB

For each pair:

a. Run Bash `date +%Y-%m-%dT%H:%M:%S` and note it as `start`.
b. Call the Agent tool with `subagent_type` set to the type, NO `model` argument, and this prompt (fill in the card text and the questions text):

```
Here is a decision card.

<the full text of the card file>

Here are nine questions about the card.

<the full text of questions.md>

Answer with exactly nine lines, `Q1: PASS` or `Q1: FAIL` and so on up to Q9, and nothing else.
```

c. Wait for the call to finish. Run Bash `date +%Y-%m-%dT%H:%M:%S` and note it as `end`.
d. Write the returned text, byte for byte, to `/home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/raw/<type>-<card>.txt` (for example `issue915-probe-sol-cardA.txt`).
e. Append one JSON line to `/home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/raw/calls.jsonl`: `{"type": "<type>", "card": "<cardA|cardB>", "start": "<start>", "end": "<end>"}`.

Never start the next call before step e of the previous one is done.

## The 9th call (receipt)

Same steps a, c, e, with card `receipt`: call `issue915-probe-sol1m` with the prompt `Return the receipt.` and no `model` argument. In step d write the returned text to `/home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/raw/issue915-probe-sol1m-receipt.txt`.

## Stop

After the 9 calls, stop and say "pilot calls done". Do not score anything.
