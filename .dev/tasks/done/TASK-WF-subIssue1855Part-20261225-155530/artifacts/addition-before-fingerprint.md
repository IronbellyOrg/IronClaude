# Addition beyond the approved plan text (before the first fingerprint)

Date: 2026-12-25. Ordered by the coordinator in message msg_d81f6cc3d75b: "Use the wait: fix the three follow-ups before the fingerprint, because nothing can change after it."

These three changes to `.dev/eval-workspaces/exp-claim-preflight/plan.md` are not part of Tasks 1 to 7 of the approved task plan. They were made after Task 7 was complete and before Task 8 started. The task plan and the ledger lines of Tasks 1 to 7 are unchanged. No line was added or removed, so the line numbers cited in the ledger still hold.

| Change | Line | Before | After |
|---|---|---|---|
| 1. The saved reader object gets the `kind` field of the answer form | 313 | `{model, label, question, evidence, evidence_date, delivering_pr}` | `{model, label, question, kind, evidence, evidence_date, delivering_pr}` |
| 2. The cases table drops the undefined field | 281 | `null` with `blockers_read_failed: true` when the read failed | `null` with `blockers` in `read_failed` when the read failed |
| 3. The made-up history for Question 4 lists only pull requests the round 1 rule gathers | 517, 518, 527 | pull request 9104 did not refer to issue 9004 | its text ends "Moves the file named in #9004."; the timeline gains "2026-11-15T08:00:00Z cross-referenced by pull request 9104."; the quoted evidence line follows the new text |

Choice in change 1: the field is added to the labels file, not removed from the form, because the final label carries the kind of a wasted start (`wasted:already_fixed` and so on) and the person who settles a disagreement needs each reader's kind to set it.

Effect on earlier acceptance checks: after changes 1 and 2, parts 8.1 and 8.3 of the plan differ from parts 4.1 and 4.3 of the design file in these two places (Task 6 had copied them word for word).

Design correction, 2026-12-25, after the first fingerprint and after a first final review returned `issues` on T6.AC1 for these two places: the coordinator ordered in message msg_e700b70bf4be to correct the design file `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md` in the same two places (part 4.1, line 77; part 4.3, line 109) so that they read exactly as plan lines 281 and 313, and to add one dated line at its end. Nothing else in the design file changed. `plan.md` was not touched: `sha256sum -c` on `plan.sha256` from the repository root still reports OK after the correction. The requirements file names neither `blockers_read_failed` nor the fields of the reader object, so it needed no change. Parts 8.1 and 8.3 of the plan equal parts 4.1 and 4.3 of the design file again.

Review: one fresh reviewer compared the plan with the copy taken before the change. Result PASS, no defect: the diff touches lines 281, 313, 517, 518 and 527 only; `blockers_read_failed` no longer appears in the file; the right answer of the Question 4 history is still wasted, question 4, `stopped_by_other_work`; the evidence quote matches Block 4 word for word; no em dash, en dash or placeholder line.

Check of the other five made-up histories (ordered by the coordinator in msg_a9be41cadf8b, done by the worker on 2026-12-25, nothing changed): all five meet the collector's round 1 rule. History 1: pull request 9101 says "Closes #9001" and its branch is `x/issue-9001`; the commit message carries `#9001`. History 2: no pull request; branch `y/issue-9002`; the commit message carries `#9002`. History 3: pull request 9102 says "Closes #9003", pull request 9103 says "For #9003" on branch `z/issue-9003`; the commit message carries `#9003`. History 5: pull request 9106 says "Closes #9005" on branch `v/issue-9005`. History 6: no pull request, branch or commit is listed.

sha256 of plan.md before the change: 5c38de3192457b1b5c574e990a378df612c59d3cbb359ec1b4fb23ada531f86a. This is a working note, not the first fingerprint; the first fingerprint is written by Task 8 only.

Worker error in Task 8, 2026-12-25T20:27Z, corrected within the same minute: the fingerprint script first ran before the owner's answer was in the plan (the edit had been refused by a tool check and the script ran anyway). It wrote `plan.sha256` with the hash a2b9c26daa937d8a9237a2b3d1bc1cddbc2c24ad48d85ed71e32982c1e24467a, the hash of the plan with point 4 still open. The worker deleted that file and its check log, recorded the owner's answer, and ran the script again. The first fingerprint is the second result, 18261e4c280e2e8eb7fa506655a7448e5d7fbeaba5f77dfa287cdc2953b1a0e7. Nothing was committed, pushed or collected in between.
