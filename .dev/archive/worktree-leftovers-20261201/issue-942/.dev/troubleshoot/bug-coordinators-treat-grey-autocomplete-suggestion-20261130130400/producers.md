observation-kind: trace
producer-count: 6

The observed datum is a decision ("the coordinator sent nothing to the worker"), not a token, so the producers are the written gates in /home/coder/workspaces/worktrees/IronClaude/issue-942/src/superclaude/core/WORKER-CONTRACT.md that turn "the input box is not provably empty" into "send nothing". Row count equals the number of gates found by the branch C search (6); none is excluded because no taken exit statement was observed on the failing run (the incident transcript was never captured).

## Producers

| id | line | statement | exit statement | before/after started marker | wall-time compatible | cheap observable | surviving |
|---|---|---|---|---|---|---|---|
| P1 | src/superclaude/core/WORKER-CONTRACT.md:124 | S3 idle-at-prompt trigger needs "the screen shows an empty prompt with no tool running" | no S3 state, so no L2/L3 typed text | before the nudge | yes | screen read `tail` text and `draft` field | yes |
| P2 | src/superclaude/core/WORKER-CONTRACT.md:132 | S11 unknown: "no typed input while S11" when deciding evidence is stale or unknown | L1 then as the resulting state | before | yes | same read | yes |
| P3 | src/superclaude/core/WORKER-CONTRACT.md:139 | A3 typed resend "only when the probe positively shows an idle, empty prompt" | skip to A4 (L5 report) | before the typed copy | yes | same read | yes |
| P4 | src/superclaude/core/WORKER-CONTRACT.md:141 | Input veto: "never type into a busy, S11 or S4 session ... Without a positive idle identification, skip to A4" | skip to A4 | before | yes | same read | yes |
| P5 | src/superclaude/core/WORKER-CONTRACT.md:174 | S12 API-error continuation needs "an empty prompt" among the S3 conjuncts; stale or unknown goes to S11 | send nothing, L5 | before | yes | same read plus transcript | yes |
| P6 | src/superclaude/core/WORKER-CONTRACT.md:323 | Issue-pipeline continuation: send "only when the idle-prompt probe shows an idle, empty prompt" (line 321 order, line 324 repeats for Implement) | file left for the next wake, nothing sent | before | yes | same read | yes |

## Mechanism rows
