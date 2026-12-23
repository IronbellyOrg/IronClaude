# Plan review: the fix for the C4 and C5 failures

## In plain words

Background: an independent reviewer checked the plan against the code and the saved files of the second paid run, before any code is written.
What each answer does: No answer needed.
Risks: the review ran nothing, so its findings are read from the code and files, not shown by a test.

## Result

Verdict FAIL: 1 blocking finding, 8 Medium, 1 Note. Tier 1 (quick depth). Calibrated confidence 0.30: the second grader upheld the citations and scored it low because nothing was run; its advice to escalate is not followed at quick depth.

## Coverage of the required behaviour

| source.md item | Plan task |
|---|---|
| 1, 2, 3 (what answers an ask) | Task 1 |
| 4 (background notice does not split a question) | Task 2 |
| 5, 6 (harness reads the question and plain results) | Task 3 |
| 7 (coordinator only, background variable) | Task 4 |
| 8 (free tests shown failing first) | Tasks 1 to 4 |
| Third paid run | Task 5 |

All items have a task (8 of 8).

## Findings

The finding text and citations are in `reviewer-card.md` beside this file. The citation check found all 20 citations on the right lines. It narrowed three claims:

- F6: the cited redelivery is a coordinator's inbox. That a session which has an open ask receives a reply twice is [INFERRED].
- F7: the support for "stays open" is plan lines 33 and 34, not only source.md lines 25 to 30.
- F8: plan line 33 does not say where `--wait` is looked for; "in the whole command" is a reading of it.

Also noted by the graders: F3 needs the question file to be written after the background notice; F5's two notices are sent on the paired-remote path (`peer_question_unpaired`), and whether a local worker can receive them is not established.

| id | grade | correction asked of the plan |
|---|---|---|
| F1 | Blocking (Decision) | Read JSON results as JSON (skip keep-alive lines), judge each reply on its own, add JSON reply tests. |
| F2 | Medium: | Record the ledger split as a follow-up. |
| F3 | Medium: | Record the file-plus-command double relay as a follow-up. |
| F4 | Medium: | Give a reply only to an ask that was sent and is waiting. |
| F5 | Medium: | Exclude the two other automatic notices. |
| F6 | Medium: | Let each reply message id answer once. |
| F7 | Medium: | List both unread reply routes as follow-ups. |
| F8 | Medium: | Look for `--wait` outside quoted text. |
| F9 | Medium: | Write the steps of the short model session. |
| N1 | Note: | Not required. |

## Not done

No test run and no replay. How Orca lays out several messages in one plain-text check is not confirmed.

## Findings block

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "anchor": "or `\"subject\": \"Re: Question\"` in JSON", "claim": "A reply read as compact JSON would not close the question."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "A background-task notice does not split one question into two", "claim": "The decision ledger still splits one question in two; record it as a follow-up."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "In `is_copy` only, do not count such a record as a person's reply.", "claim": "A question file plus a background ask can be relayed twice; record it as a follow-up."}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "One reply answers the latest still-open ask that came before it.", "claim": "A refused or failed ask can take the reply of the ask before it; give a reply only to an ask that was sent and is waiting."}
{"id": "F5", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "is Orca's own notice and does not count", "claim": "Two more automatic notices (may already be answered. Check the replies; will not be answered. Decide without it) would count as answers."}
{"id": "F6", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "One reply answers the latest still-open ask that came before it.", "claim": "A reply message id delivered twice could answer two asks; let each id answer once."}
{"id": "F7", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Otherwise a later result of a Bash `orchestration check` command", "claim": "A reply read from a background wait's output file or returned by ask --resume leaves the question open; list both as follow-ups."}
{"id": "F8", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "for a command without `--wait`, starts with", "claim": "--wait could be matched inside the question text; look for it outside quoted text."}
{"id": "F9", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "First one short model session that shows whether a waiting command", "claim": "The short model session has no steps; write them."}
```
