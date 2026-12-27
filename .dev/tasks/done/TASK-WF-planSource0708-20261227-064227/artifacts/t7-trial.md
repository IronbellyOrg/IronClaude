# Task 7: starter, export and the two search gates (2026-12-27)

The coordinator's message msg_8f4342521193 named the trial: "run Task 7, the trial, now".

## Steps without a model

- `steps.py cases`: cases.json is unchanged.
- `steps.py snapshot`: 735 issues (one read-only issue list).
- `steps.py export`: 4335 files in `/tmp/exp-1674-export`.
- `steps.py answer_packets trial`: 3 packets.
- Known-match line of PLAN.md on 5 made-up findings: checked 5, missing none, passed True.

## Calls

| Call | Helper | Status | Served model | Tokens (input, cache read, cache write, output) | Seconds |
|---|---|---|---|---|---|
| answer, package 32 | decide-seat-claude-sonnet-5-6, started with a session name | failed:leak tool SendMessage | claude-sonnet-5-6 | 14, 401105, 66103, 4670 | 36.8 |
| lib search | decide-seat-claude-sonnet-5-6, started without a session name | passed (found `fill_prompt` in a file below `lib/` of the export) | claude-sonnet-5-6 | 6, 67829, 35420, 355 | 6.9 |

## Reads and searches of the search record (M5)

- Read: the packet `local/packets/lib-search.md`.
- Grep: search path `/tmp/exp-1674-export`.

`collect.leak` over these calls returned no reason.

## Fault found, to be handled as a fix round under Task 8

A helper started with a session name is given a message tool. The answering helper tried it twice: the first send was refused as a badly formed input, the second by the launch guard. The leak check refuses any tool other than Read, Grep and Glob, so the call is failed. Its file reads and searches were all inside the export and its packet. The search call, started without a name, had no message tool.

## Helper definition files

The record of step 4 of PLAN.md was missed before the two calls above; these hashes were taken after them (2026-12-27 07:21:06Z, the project copies in the checkout's agents folder):

- decide-seat-claude-sonnet-5-6: 4cc606b20cfb52ffd76ad6bfe244490cf5aef640c19a44f1bf9d3b16287795fb
- decide-seat-gpt-6-1-sol: 226c2fe6d2ed8aa270c09aef3bcc267d2f99cad201294585b2478df0d15032e1
- decide-seat-qwen4-max: 64670eaf2d36df7a83e049481644a12fcb00849729abfeb9de82a294bec8c288

## sha256

- packets/answer-TASK-WF-designSpec-20261212-030419.md: de848095e473e9db85e9137af1f09c3e398ea6924746dae7aca2e5430fd0850f
- packets/answer-TASK-WF-fixRound2Source-20261216-235309.md: 7b4c3cb8dec3665eabed991fc78e97f9d3b76463ef93d3c6ccc45cca0a81a931
- packets/answer-TASK-WF-buildI2BRequest-20261215-031052.md: c60a91d4583ae0cf34603e68cdea2b85a4a88ea42b5edc5bf8c8c5061075c6f4
- packets/lib-search.md: 529b27ad12f41302870762ed7d1f0d94819e647c46e30f38223531b5d351e496
- replies/answer-answer-TASK-WF-designSpec-20261212-030419.json: af592f15bfb38379aaf410023d25c1c00da8f7dfb6a3de1ac3ddba36a6860b64

No pass-rule number changed: `pass-rule.json` differs from the development branch only in the second reader's model name (changed before this task).

