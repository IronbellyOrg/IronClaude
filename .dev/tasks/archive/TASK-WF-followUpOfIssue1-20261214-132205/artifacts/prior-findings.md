# Re-review 2 of 3 of the repaired plan TASK-WF-followUpOfIssue1-20261214-130527 (fix cycle 1)

Candidate: .dev/tasks/to-do/TASK-WF-followUpOfIssue1-20261214-130527/TASK-WF-followUpOfIssue1-20261214-130527.md (sha256 6594a8b21f83607f6594d8638eaa2df38aa6c2b58f8a66434791893b99ea7645). Baseline: .dev/tasks/archive/TASK-WF-followUpOfIssue1-20261213-054337/ (sha256 8116257b6d75dd4172e2cfc8ed8b0729a769fba1dde02c3a5c98f8dbe0ff176b). Prior report: .dev/reflect/pre-followUpOfIssue1b-20261213054625/REPORT.md. Diff supplied to the reviewers: diff-w.txt in this folder. Reviewers (reflect-reviewer, read-only): opus-class (refactorer plus qa) and haiku-class (qa). Both returned verdict PASS. The reports were returned as messages (reviewers have no Write tool) and are persisted here by the orchestrator; the haiku report arrived truncated after its verdict section, the opus report in full on request.

## Verdict: PASS (both reviewers). Blocking open, regressed or new: 0.

## Prior findings (both reviewers): F-1 to F-10 all resolved.

Opus answering text, in brief: F-1 quoted `"Ruling relayed"` pinned (candidate lines 107/114/146) and `DECISION NEEDED:` scoped to the `Ruling halt:` paragraph (134/144); F-2 one allowed intro edit (21/55), freeze counts `"Ruling relayed"` 2, long label 2, no test pins WORKER-CONTRACT.md:349; F-3 ack only for a reply to the agent's own `ask` (line 76); F-4 no-edit sentence edited (line 61); F-5 all nine RELAY_LIMIT pieces listed (line 21); F-6/F-7 lines 41 and 57; F-8 A1b and A3 exceptions appended after the pinned text (line 59; pins are substring checks, tests/skills/test_worker_contract.py:1269-1270); F-9 block from WC:178 to 187 (lines 59/66/134/143); F-10 Lifting row only, Table E intro line left alone (146, 122).

## New findings (opus; haiku found none)

| id | grade | origin | where | finding | repair |
|---|---|---|---|---|---|
| N-1 | Medium | changed | candidate 76 against 41 | Task 3 says the ack is sent "only when the Ruling came from a reply to your own `ask`"; Task 1's F-6 sentence says a later coordinator reply to the same ask is acked under WC-12; WC:70 and WC:66 require the ack. Read literally they disagree (a consistent reading exists). No Ruling is lost. | after "(F-3)" in line 76 insert "; a coordinator reply to that `ask` that arrives after you recorded a Ruling from chat is still acked (WC-12) and appends nothing" |
| N-2 | Medium | changed | candidate 107 and 55 against 61 | Table E and Task 2's sub-bullet say the governed no-edit rule ends "at its `worker_done` or its final message", the contract sentence says only "until its resumed run ends"; WC:23 puts `worker_done` after the whole chain, so it is not the end of `/sc:implement`. | line 107: "until the agent's resumed `/sc:implement` run ends; F-4"; line 55: "ends when the agent's resumed `/sc:implement` run ends, as the Fourth edit below writes (F-4)" |
| N-3 | Note | changed | candidate 53 | "in four places (the fourth is F-4)" but Task 2 has seven edit sites. | "in seven places (the intro sentence and the new sub-bullet of item 2, the section-4 bullet, the new Answers bullet, the A1b and A3 lines, and the no-edit sentence of item 2)" |
| N-4 | Note | changed | candidate 41 | the late reply's ack word is not named (WC:70). | "is acked with `ack <message_id> applied (duplicate)` (WC-12) and appends nothing" |

## Coverage and limits
Opus read the diff, the candidate in full, the merged findings, tests/skills/test_confirmation_channels.py 1-410, WORKER-CONTRACT.md 20-69, 174-191, 338-369 and 457, launch-prompt.md 1-34, the Table E rows 907-924 and the pins in tests/skills/test_worker_contract.py. Counts after all planned edits: freeze `"Ruling relayed"` 2, `relay record refused:` 2, long label 2; every RELAY_LIMIT, RELAY_RECORD and UNATTENDED piece 1 in its scope. No test was run; banned tokens were checked against the plan's Constraints list, not against the test source. scoped PASS: changed lines + prior blockers; 2 critical or major finding(s) deferred, demoted or withdrawn (N-1, N-2, both Medium).

## Findings block (opus)
```findings-v1
{"id":"N-1","severity":"MAJOR","blocking":false,"category":"contradiction","anchor":"sending the ack for that ask (WC-12) only when the Ruling came from a reply to your own `ask` (F-3)","anchor2":"a later coordinator reply to the same ask is acked under WC-12 and appends nothing","refs":["WORKER-CONTRACT.md:66","WORKER-CONTRACT.md:70"],"claim":"Read literally, the prompt forbids acking a late reply that the F-6 sentence says to ack."}
{"id":"N-2","severity":"MAJOR","blocking":false,"category":"contradiction","anchor":"until the agent's resumed `/sc:implement` run ends, at its `worker_done` or its final message; F-4","anchor2":"add after `settles` the words `or, for a governed work agent, until its resumed run ends`","refs":["WORKER-CONTRACT.md:23","WORKER-CONTRACT.md:354"],"claim":"Table E names worker_done as the end event while the contract sentence does not, and worker_done comes after /sc:implement ends."}
{"id":"N-3","severity":"MINOR","blocking":false,"category":"other","anchor":"Edit `src/superclaude/core/WORKER-CONTRACT.md` in four places (the fourth is F-4).","refs":[],"claim":"Task 2 has seven edit sites, not four."}
{"id":"N-4","severity":"MINOR","blocking":false,"category":"missing-requirement","anchor":"is acked under WC-12 and appends nothing (the reuse rule) (F-6)","refs":["WORKER-CONTRACT.md:70"],"claim":"The ack word for the late reply is not named."}
{"prior":"F-1","status":"resolved"}
{"prior":"F-2","status":"resolved"}
{"prior":"F-3","status":"resolved"}
{"prior":"F-4","status":"resolved"}
{"prior":"F-5","status":"resolved"}
{"prior":"F-6","status":"resolved"}
{"prior":"F-7","status":"resolved"}
{"prior":"F-8","status":"resolved"}
{"prior":"F-9","status":"resolved"}
{"prior":"F-10","status":"resolved"}
```
