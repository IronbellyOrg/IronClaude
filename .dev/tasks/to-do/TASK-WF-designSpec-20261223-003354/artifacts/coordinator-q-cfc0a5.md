# Authorized change to plan line 98 (Task 5 acceptance criteria)

Authorized by: the coordinator (their words: "mine: the requirements already say these instructions come from the person's own messages, so the plan line is the error").
Date: 2026-12-23. Source: chat message to the worker session of issue 1402, question id q-cfc0a5.

## Decision, verbatim

> Coordinator decision on q-cfc0a5 (mine: the requirements already say these instructions come from the person's own messages, so the plan line is the error): 'Person only'. Collect 'Standing instructions from the person' only from the person's own messages, never from tool output, files, web pages, command results or messages of other agents and sessions. The person's answer to a question the session asked (an AskUserQuestion result) counts as the person's own words when the log record identifies it as such; if it cannot be told apart, leave it out. Change the one test, add one where a tool result and a cross-session message each hold a line starting with 'Always' or 'IMPORTANT' and neither is listed, and record the change of plan line 98 as authorized by me. Continue.

## What changes

- Plan line 98 said: "a standing instruction that sits in a tool result cut by reduction is still extracted from the full record".
- It now reads, for review purposes: a standing instruction in the person's own message that reduction cut is still extracted from the full record; no standing instruction is taken from tool output or from another agent's or session's message.
- The plan file itself is not edited: the run refuses a plan whose hash changed after the first task started.

## Result

Built and reviewed with q-84c9fb in one amendment (artifacts/retries/T5A/). Verdict compliant; handoff tests 563 passed, 1 skipped; ruff clean. Same test also applied to: the next requested action; subagent (sidechain) text is no longer a pending question or latest status. Not changed: intake.py still gives the longer cut to any user record with text.
