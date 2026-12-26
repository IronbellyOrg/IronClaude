# Panel notes

- reviewer-2 (seat t5b-1, qa) was started with the haiku slot (resolution: claude-haiku-5-5). Its card self-reports `claude-fable-5-2`. The served model is therefore unverified; the two reviewers may not be on different model classes. Recorded as a diversity doubt, not corrected.
- reviewer-2 findings block: valid on the first attempt (1 finding, MINOR, not blocking).
- Citation precheck flagged all 5 citations as missing-file with reason not-in-snapshot: the snapshot lists the two inputs by package-relative path, the cards cite them repo-relative. This is a path-form mismatch, not a bad citation. All 5 were re-read by hand: source.md line 55 is 91 characters and holds the quoted text, plan lines 61 to 67 are Task 3, source.md line 83 is the lint acceptance line, source.md line 103 and plan line 90 hold the quoted sentence.
- A calibrator added an observation outside any card: plan lines 38, 53, 69 and 84 check git status for changed tracked files while the package folder is to be staged. Recorded as a Note (wording), not a panel finding.
- reviewer-1 (seat t5a-1, analyzer) was started with the sonnet slot; its card self-reports Claude Fable 5.2 served as claude-gw-tier1b. The harness record of both reviewers shows the same picked model. identity_source: requested-pinned; identity_mismatch_suspected: true. No claim of verified independence is made.
- reviewer-1 findings block: valid on the first attempt (1 finding, MAJOR, blocking). Its final text was cut off in the completion notice; the full card was taken from its saved transcript, not re-asked.
- findings_block_compliance_rate: 1.0 (2 of 2 cards valid on the first parse; valid blocks after re-ask: 2; no re-ask made).
- The panel/cards files hold the whole card plus a calibration section, not only header, findings block and calibration; the cluster command parsed both.
- Debate: judge_identity unknown, judge_class_collision unknown. Advocates, fault finder and executor of the card combination ran on the sonnet slot.
- Evidence validator: 34 citations re-read, 0 dropped; F1 and F2 kept.
