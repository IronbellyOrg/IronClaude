# Stored re-review cards: graded blocker count against the findings block (T2)

Method: every `artifacts/prior-findings.md` under `.dev/tasks/*/*/` whose last closed `findings-v1` block exists. Graded count = table rows (lines starting with `|`) above the block that carry `Blocking (Decision)`, `Blocking (Missing)` or `Blocking (Safety)`. Block count = JSON lines of the last block with `"blocking": true`. A card whose block has a non-JSON line is flagged. The shared checker is not used; this is a plain text count.

| card | graded count | `"blocking": true` count | non-JSON lines | block is last | result |
|---|---|---|---|---|---|
| .dev/tasks/archive/TASK-WF-designRegen-20261204-231529/artifacts/prior-findings.md | 0 | 0 | 0 | yes | n/a: the card holds no `Blocking (` grade word anywhere (older grading format) |
| .dev/tasks/archive/TASK-WF-designSpecR1-20261129-013127/artifacts/prior-findings.md | 0 | 2 | 0 | yes | mismatch |
| .dev/tasks/archive/TASK-WF-designSpecR1-20261129-030501/artifacts/prior-findings.md | 0 | 1 | 0 | yes | mismatch |
| .dev/tasks/archive/TASK-WF-designSpecR1-20261129-032432/artifacts/prior-findings.md | 0 | 0 | 0 | yes | n/a: the card holds no `Blocking (` grade word anywhere (older grading format) |
| .dev/tasks/archive/TASK-WF-followUpOfIssue1-20261214-132205/artifacts/prior-findings.md | 0 | 0 | 0 | yes | n/a: the card holds no `Blocking (` grade word anywhere (older grading format) |
| .dev/tasks/archive/TASK-WF-issueSummary-20261201-073231/artifacts/prior-findings.md | 2 | 2 | 0 | no | match |
| .dev/tasks/archive/TASK-WF-runuseSource-20261202-002517/artifacts/prior-findings.md | 1 | 1 | 0 | no | match |
| .dev/tasks/done/TASK-WF-briefFixSource-20261208-155926/artifacts/prior-findings.md | 0 | 1 | 0 | yes | n/a: the card holds no `Blocking (` grade word anywhere (older grading format) |
| .dev/tasks/done/TASK-WF-createQuestionEv-20261126-170815/artifacts/prior-findings.md | 0 | 1 | 0 | yes | n/a: the card holds no `Blocking (` grade word anywhere (older grading format) |
| .dev/tasks/done/TASK-WF-designRegen-20261205-001301/artifacts/prior-findings.md | 0 | 0 | 0 | yes | n/a: the card holds no `Blocking (` grade word anywhere (older grading format) |
| .dev/tasks/done/TASK-WF-designRev1-20261126-152428/artifacts/prior-findings.md | 0 | 2 | 0 | yes | mismatch |
| .dev/tasks/done/TASK-WF-designSpec-20261204-064630/artifacts/prior-findings.md | 1 | 1 | 0 | yes | match |
| .dev/tasks/done/TASK-WF-designSpec-20261211-130756/artifacts/prior-findings.md | 0 | 1 | 0 | no | n/a: the card holds no `Blocking (` grade word anywhere (older grading format) |
| .dev/tasks/done/TASK-WF-designSpec-20261211-182727/artifacts/prior-findings.md | 0 | 1 | 0 | yes | mismatch |
| .dev/tasks/done/TASK-WF-designSpecRegen-20261210-193051/artifacts/prior-findings.md | 1 | 1 | 0 | yes | match |
| .dev/tasks/done/TASK-WF-finishIssue721Th-20261203-205450/artifacts/prior-findings.md | 0 | 2 | 0 | yes | mismatch |
| .dev/tasks/done/TASK-WF-foldDiffgate2-20261202-000932/artifacts/prior-findings.md | 2 | 0 | 0 | yes | mismatch |
| .dev/tasks/done/TASK-WF-implUnattendedR1-20261214-172718/artifacts/prior-findings.md | 1 | 1 | 0 | yes | match |
| .dev/tasks/done/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/prior-findings.md | 0 | 1 | 0 | no | mismatch |
| .dev/tasks/done/TASK-WF-issueSummary-20261126-212655/artifacts/prior-findings.md | 0 | 1 | 0 | yes | mismatch |
| .dev/tasks/done/TASK-WF-issueSummary-20261201-013033/artifacts/prior-findings.md | 0 | 3 | 0 | yes | mismatch |
| .dev/tasks/done/TASK-WF-issueSummary-20261201-074621/artifacts/prior-findings.md | 1 | 1 | 0 | no | match |
| .dev/tasks/done/TASK-WF-issueSummary-20261203-232113/artifacts/prior-findings.md | 1 | 1 | 0 | no | match |
| .dev/tasks/done/TASK-WF-issueSummary-20261204-055812/artifacts/prior-findings.md | 1 | 1 | 0 | no | match |
| .dev/tasks/done/TASK-WF-issueSummary-20261204-062107/artifacts/prior-findings.md | 0 | 1 | 0 | yes | n/a: the card holds no `Blocking (` grade word anywhere (older grading format) |
| .dev/tasks/done/TASK-WF-ownerDecisionC-20261201-011127/artifacts/prior-findings.md | 0 | 1 | 0 | no | mismatch |
| .dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322/artifacts/prior-findings.md | 0 | 2 | 0 | yes | mismatch |
| .dev/tasks/done/TASK-WF-remediationSourc-20261129-003342/artifacts/prior-findings.md | 0 | 1 | 0 | yes | mismatch |
| .dev/tasks/done/TASK-WF-remediationSourc-20261211-145955/artifacts/prior-findings.md | 0 | 0 | 0 | no | n/a: the card holds no `Blocking (` grade word anywhere (older grading format) |
| .dev/tasks/done/TASK-WF-runuseSource-20261202-020043/artifacts/prior-findings.md | 1 | 1 | 0 | no | match |
| .dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/prior-findings.md | 0 | 0 | 0 | yes | n/a: the card holds no `Blocking (` grade word anywhere (older grading format) |
| .dev/tasks/to-do/TASK-WF-releaseTesting-20261212-052702/artifacts/prior-findings.md | 0 | 2 | 0 | yes | n/a: the card holds no `Blocking (` grade word anywhere (older grading format) |
| .dev/tasks/to-do/TASK-WF-remediationSourc-20261126-143726/artifacts/prior-findings.md | 0 | 2 | 0 | yes | mismatch |
| .dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/prior-findings.md | 0 | 1 | 0 | yes | mismatch |

Cards with a findings block: 34. Cards graded with `Blocking (` words: 23 (matches 9, mismatches 14). Cards of the older grading format, where a count cannot be compared: 11.

## Risk for rule V6

Rule V6 refuses a call whose `--blocking` differs from the `"blocking": true` count of the current card, in the narrow state only. A mismatch below means the card's own table and its findings block disagree, so a coordinator that counts from the table would pass a `--blocking` that V6 refuses, and one that counts from the block (remediation.md section 1, later cycles) would pass the block count. No task edits a card to hide a mismatch.

- .dev/tasks/archive/TASK-WF-designSpecR1-20261129-013127/artifacts/prior-findings.md: graded 0, block 2
- .dev/tasks/archive/TASK-WF-designSpecR1-20261129-030501/artifacts/prior-findings.md: graded 0, block 1
- .dev/tasks/done/TASK-WF-designRev1-20261126-152428/artifacts/prior-findings.md: graded 0, block 2
- .dev/tasks/done/TASK-WF-designSpec-20261211-182727/artifacts/prior-findings.md: graded 0, block 1
- .dev/tasks/done/TASK-WF-finishIssue721Th-20261203-205450/artifacts/prior-findings.md: graded 0, block 2
- .dev/tasks/done/TASK-WF-foldDiffgate2-20261202-000932/artifacts/prior-findings.md: graded 2, block 0
- .dev/tasks/done/TASK-WF-ironclaudeAddend-20261208-015508/artifacts/prior-findings.md: graded 0, block 1
- .dev/tasks/done/TASK-WF-issueSummary-20261126-212655/artifacts/prior-findings.md: graded 0, block 1
- .dev/tasks/done/TASK-WF-issueSummary-20261201-013033/artifacts/prior-findings.md: graded 0, block 3
- .dev/tasks/done/TASK-WF-ownerDecisionC-20261201-011127/artifacts/prior-findings.md: graded 0, block 1
- .dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322/artifacts/prior-findings.md: graded 0, block 2
- .dev/tasks/done/TASK-WF-remediationSourc-20261129-003342/artifacts/prior-findings.md: graded 0, block 1
- .dev/tasks/to-do/TASK-WF-remediationSourc-20261126-143726/artifacts/prior-findings.md: graded 0, block 2
- .dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/prior-findings.md: graded 0, block 1

## Reading of the result (read by hand for two cards, not for all fourteen)

- The graded count is a plain text count of table rows. A card that grades its findings in prose or in a list shows 0 even when it has blockers: `TASK-WF-designRev1-20261126-152428` (lines 16 and 18 carry the grades in prose, its block has two `"blocking": true` lines) is of that kind. For such cards the difference is about how the grade is written, not about the block. The other graded-0 rows were not opened one by one, so their cause is unverified.
- `TASK-WF-foldDiffgate2-20261202-000932` is a real disagreement of the other direction: its findings block lines carry the grade as `"grade": "Blocking (Decision)"` (lines 27 and 28) and no `"blocking": true` key, so its block count is 0 while it holds two blockers. Rule V6 would refuse a call that passes `--blocking 2` for a card of that shape, and the retry rule would send the coordinator to pass 0, which leaves the narrow state. That card predates the findings-v1 shape of `document_review_loop_prompts.md`, so it is not a card the new reviewer brief would write.
- Count: 34 stored cards hold a closed findings block (the table column "block is last" says which ones end with it); 11 use the older grading format and cannot be compared; of 23 graded with `Blocking (` words, 9 match and 14 differ by this text count.
- Risk for rule V6: a stored or hand-written card whose block does not carry `"blocking": true` for each graded blocker is refused in the narrow state. The new reviewer brief (Task 13) asks for the findings-v1 shape of the shared prompt file, where `blocking` is a required key, so the risk applies to old cards only. No task edits a card to hide it.
