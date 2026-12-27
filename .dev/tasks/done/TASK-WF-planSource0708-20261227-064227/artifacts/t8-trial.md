# Task 8: answering calls, readers and the fix round of the trial (2026-12-27)

The first answering call of the final round started at 07:25:19Z.

## Fix round 1 of 2

Fault (found in Task 7): a helper started with a session name is given a message tool, and the leak check fails a call that uses it. Fix, test first: each prompt limits the helper to Read, Grep and Glob, and PLAN.md says to start helpers without a session name. `steps.py void` ran first (`local/void-1/`). All three answering packets changed, so each got one new call. The export did not change.

The new tests failed before the edit (07:23:47Z, 2 failed). That run was not captured to a file; it is only in the worker's session record.

## Fix round 2 of 2

Faults (found by the review of this task): a reader answer `no` or `n/a` in `serious` was counted as a mark, so two of them would be two marks with no check; an answering reply that named an issue as `#12` lost the number. Fix, test first (`./artifacts/t8-red.md`, 2 failed): `readers.rating_rows` reads `no` and `n/a` as `none`; `answer.check_reply` drops a leading `#`. `steps.py void` ran first (`local/void-2/`, 07:44:23Z). Every packet has the same sha256 as before, so every call was collected again from its saved session record; no new helper call was made.

No fix round is left.

## Calls of the final round

| Role | Packet | Status | Served model | Tokens (input, cache read, cache write, output) | Seconds |
|---|---|---|---|---|---|
| answer | answer-TASK-WF-fixRound2Source-20261216-235309.md | valid | claude-sonnet-5-6 | 16, 380672, 66436, 4175 | 30.9 |
| answer | answer-TASK-WF-designSpec-20261212-030419.md | valid | claude-sonnet-5-6 | 10, 165682, 43128, 2012 | 16.3 |
| answer | answer-TASK-WF-buildI2BRequest-20261215-031052.md | valid | claude-sonnet-5-6 | 20, 1688160, 247638, 20673 | 128.0 |
| reader-2 | reader-trial-2.md | valid | qwen4-max | 44521, 340224, 0, 7494 | 123.3 |
| reader-2 | reader-trial-1.md | valid | qwen4-max | 79229, 1167360, 0, 15371 | 234.8 |
| reader-1 | reader-trial-1.md | valid | gpt-6.1-sol | 60399, 1038874, 0, 3039 | 111.1 |
| reader-1 | reader-trial-2.md | valid | gpt-6.1-sol | 40484, 300021, 0, 1194 | 49.4 |
| answer, before the fix rounds | answer-TASK-WF-designSpec-20261212-030419.md | failed:leak tool SendMessage | claude-sonnet-5-6 | 14, 401105, 66103, 4670 | 36.8 |
| lib search, before the fix rounds | lib-search.md | passed | claude-sonnet-5-6 | 6, 67829, 35420, 355 | 6.9 |

- Answer rows: 23, proofs failed: 0.
- Items sent to readers: two packets; rating rows 24; serious marks: none, so there was no check call.
- The first Qwen 4 Max call was started alone: served model `qwen4-max`, the spelling of pass-rule.json. No spelling was corrected (reading R5).
- One hand-step mistake: `check_packets trial` was run before the two reader-1 replies were collected. It saved an empty check list; `local/rows/checks-trial.json` was removed by hand and the step run again after all reader rows existed. The second run also found no check.

## The points of reading R6

- A search pattern with braces, `{/etc,x}/*`: `collect.leak` accepts it. Tried with the search tool from the export root with `{/etc,docs}/host*`: it found nothing outside, so the brace form did not leave the folder.
- An absolute pattern: the search tool lets it override the search folder (`/etc/host*` listed files of `/etc`). `collect.leak` refuses it as `outside the export`.
- A reader answer `no` or `n/a` in `serious`: fault, fixed in fix round 2 (read as `none`). No trial reply used it. In `secret_text`, `n/a` is stored as `yes` (already a printed limit) and `no` stays `no`.
- `item` given as text: read as text by the code. The trial replies used numbers.
- The form of an issue number: a leading `#` is removed from reader replies and, since fix round 2, from answering replies. No trial reply held an issue number.
- Mask markers: no trial reply held one. Tried with a made-up reader reply passed through `readers.rating_rows`: a code quote that holds `[redacted:...]` and is not in the file is dropped; an issue quote that holds a marker is kept when the issue text itself holds those words.
- Reader replies of GPT 6.1 Sol held extra fields (`evidence`, `citation`); the code ignores them.

## Not exercised by the trial

The check call: no serious mark occurred. Its code is covered by the tests only.

## Helper definition files

There were three batches: the three answering calls, the first Qwen call alone, and the other three reader calls. The hashes were recorded before the first (07:25:14Z), after it (07:28:54Z) and after the third (07:35:48Z); none was taken between the lone Qwen call (ended 07:31:02Z) and the third batch (started 07:31:14Z). The three records are equal:

- decide-seat-claude-sonnet-5-6: 4cc606b20cfb52ffd76ad6bfe244490cf5aef640c19a44f1bf9d3b16287795fb
- decide-seat-gpt-6-1-sol: 226c2fe6d2ed8aa270c09aef3bcc267d2f99cad201294585b2478df0d15032e1
- decide-seat-qwen4-max: 64670eaf2d36df7a83e049481644a12fcb00849729abfeb9de82a294bec8c288

## Gates

All eight are true in trial.json. Counted total after the two fix rounds: 2,103 of 2,200 (the prompt sentences were added to existing lines; readers.py and answer.py one line each). No pass-rule number changed: `./artifacts/t8-passrule.md` holds the diff of pass-rule.json against the development branch, one line, the second reader's model name.

## sha256 of packets and replies

- packets/answer-TASK-WF-buildI2BRequest-20261215-031052.md: 84215056e5eac0b16a4cb0edce3185859d850702c1f3a73d73aad8085aefb15d
- packets/answer-TASK-WF-designSpec-20261212-030419.md: 82219bbc9d67f10b407cde3e27cf0126057ff8d17a8fc48836565e3a9b071b12
- packets/answer-TASK-WF-fixRound2Source-20261216-235309.md: 2d523b02f5b4353aca9e1c07e951f0228da12818881210d24cfd98f5e648c5bd
- packets/reader-trial-1.md: 11b7e117c6888967c3405a1d1b3478b472756be0e5b92d561476df8b12b6b006
- packets/reader-trial-2.md: 4ac592638b350becbeef30dc6e90a01c67a50421b41bdb257383c5c0f560735b
- replies/answer-answer-TASK-WF-buildI2BRequest-20261215-031052.json: e292066cf28634a54a8657407720bf6cc848ded66f12c2d647e97a94b9618a89
- replies/answer-answer-TASK-WF-designSpec-20261212-030419.json: 247c9b7ad136a8cd888cbb97863573eeca2367b4cbcf1b69a17c993560513437
- replies/answer-answer-TASK-WF-fixRound2Source-20261216-235309.json: ed27079b77a024633ba645ae3dda6a5f6a7b7cfdaafaeda5d7dbc2f5ddc7aaf9
- replies/reader-1-reader-trial-1.json: 73b4eba6229603ebbec95229a4651f7a0fb841d79d245c137da62a3d576136cc
- replies/reader-1-reader-trial-2.json: 3d0d4e178931aa1f39a7bcfa4f9138487e56ee8744d53f393a6f675a0758d29e
- replies/reader-2-reader-trial-1.json: eb570b208938b9a4c7d74cce8924ab73b09ff565757ae34dce5787664feaee49
- replies/reader-2-reader-trial-2.json: cf24e460e05f861c35c8647a413b56a91841091d39349919c78c3b783e774c98

The two calls before the fix rounds (from local/void-1/ and local/packets/):

- answering packet of package 32: de848095e473e9db85e9137af1f09c3e398ea6924746dae7aca2e5430fd0850f
- its reply: af592f15bfb38379aaf410023d25c1c00da8f7dfb6a3de1ac3ddba36a6860b64
- search packet lib-search.md: 529b27ad12f41302870762ed7d1f0d94819e647c46e30f38223531b5d351e496
