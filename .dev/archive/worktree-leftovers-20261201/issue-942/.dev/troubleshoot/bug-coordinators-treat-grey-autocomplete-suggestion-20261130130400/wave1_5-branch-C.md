# Branch C result (semantic restrictions), persisted by the parent on receipt

Rows verified by the worker with Read. Source file for all but the last row: /home/coder/workspaces/worktrees/IronClaude/issue-942/src/superclaude/core/WORKER-CONTRACT.md

| file:line | quoted text | applies_to |
|---|---|---|
| :124 | "S3 idle at prompt ... the screen shows an empty prompt with no tool running; no pending ask" | S3 trigger needs an empty prompt; nothing says how grey suggestion text is treated |
| :132 | "S11 unknown | The deciding evidence is stale or unknown | L1, then as the resulting state; no typed input while S11" | unclassifiable input box falls here |
| :139 | "A3, at 5 minutes, only when the probe positively shows an idle, empty prompt: type ONE copy ..." | answer-ack typed resend |
| :141 | "Input veto: never interrupt; never type into a busy, S11 or S4 session; never answer a person prompt. Without a positive idle identification, skip to A4." | main input veto; gives no way to tell suggestion text from unsent text |
| :156 | "L2 nudge | Typed with --wait-submit ... L1 confirms S3, S9 or S6 at an identified prompt | 1 per incident, 2 per lineage; a nudge with no turn start still counts" | nudge only at an identified prompt |
| :171 | "The read-only observer and model-free sweep never type, detect this state themselves or acquire a send verb." | observer/sweep stay read-only |
| :173 | "These observations are not a screen-text classifier ...; Empty input, an old error, ... alone is never permission to type." | S12 disclaims any screen-text classifier |
| :174 | "L1 must establish ... every S3 idle-at-prompt condition, including ... an empty prompt ... If any condition ... is stale or unknown, use S11, send nothing" | S12 eligibility conjunct |
| :175 | "Never send this message to a busy, unknown or person/permission-prompt session, a worker with a pending ask, a sleeping worker, a person-started session ..." | protected sessions |
| :177 | "Recheck eligibility immediately before the actual send and veto input if it changed." | pre-send veto |
| :178 | "... through the existing L2 typed-send path with --wait-submit, once for the incident and only while eligible." | S12 send |
| :125 | "S4 blocked on a person prompt | agentWait is non-null | ... never answer the prompt" | person prompt |
| :200 | "Never on silence. On silence, a passed deadline, unverifiable liveness or screen text alone, the coordinator never: ..." | screen text alone never authorizes the listed actions |
| :210 | "Silence authorizes only L1, L2 and L3." | |
| :46 | "A worker that announced a long step with expect_silence_min gets no nudge or typed text before that window ends" | WC-10 |
| :323 | "... only when the idle-prompt probe shows an idle, empty prompt, and then sets the run note." | issue-pipeline continuation (line 321 repeats probe-then-send; 324 repeats it for Implement) |
| tests/skills/test_worker_contract.py:306 | pins the line-171 sentence | test pin |

Worker note: no rule defines or mentions the grey autocomplete suggestion. launch-level-guard.sh: no match. cli/sweep/*.py: only FORBIDDEN_TOKENS (--include-remote), unrelated. The worker's claim "ghost text counts as non-empty, so the coordinator skips typing" is an inference, not a contract sentence.
