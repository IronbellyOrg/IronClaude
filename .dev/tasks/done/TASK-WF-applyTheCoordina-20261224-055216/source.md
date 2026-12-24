# Apply the coordinator order of 2026-12-24 to the Jev trial (issue 1728)

## The order, word for word

> Coordinator answer: not a plain yes. Make one new small change now, before any commit, and write one short issue text for the rest. Leave the finished package in .dev/tasks/done unedited; write a new small plan (quick depth), have it reviewed, and with 0 blocking findings run /sc:implement on it without asking me again. The change: 1) Put the four-copy request form back exactly as /home/coder/workspaces/worktrees/IronClaude/issue-1731/.dev/issues/1731/research/winning-form.md says (build_requests and _question). Keep the question texts, 32 issues a request, limit 0.23 and the order. 2) FILING_TOKENS becomes 2,000,000; leave the other two limits. 3) Close the secret gap: before a filing, check each issue's title, whole body and summary line, and hold the issue back when any of them looks secret-like. Use one helper for the filing and the switch-on check. Do not change comment_scan.py or fetch_candidates.py. 4) Correct two texts: the build_requests description that says each line sits once, and the report sentence that the form had no accuracy test (it was tested only on pairs already seen, not on new filings). 5) Tests: update every place that pins existing_issues; add a password in backticks after character 500 and a token cut at character 500 (issue held back, number recorded, no part of the value sent), and the four-copy form on about 700 issues staying under the limit. 6) Record that this overrides the once-per-line rule, the 1,000,000 limit and the index-line-only secret check of the approved requirements, by coordinator order of 2026-12-24. No real call to Jev. Issue text: short, first item is that a second arm while paused switches the trial on again and rewrites the stored readings; save it as a file and give me the path. When the tests, lint and sync pass and the final review has no blocking finding, report with an orca orchestration message; I do the commit and the pull request.

## The request form, copied from the named file

One request:

```json
{
  "model": "jev-1.14.0",
  "state": {"new_issue": "<the description without its heading line>"},
  "questions": {
    "i<number>_shared_work": {
      "type": "noul",
      "instructions": {"existing_issue": "<that issue's index line>", "question": "<question text>"},
      "criteria": {"true": "<true text>", "false": "<false text>"}
    }
  }
}
```

Each issue has four such entries: `i<number>_shared_work`, `i<number>_same_code`, `i<number>_needs_existing`, `i<number>_needed_by_existing`. Entry rule: the line is `index_line(record)` from `fetch_candidates.py`, unchanged; a line that `kinds_found` flags is left out. Order: ascending issue number. Batch: 32 issues (128 questions). Limit: an issue is on Jev's list when any of its four answers is 0.23 or more.

Its section "What the trial script must change": make the state `{"new_issue": new_issue}` only; put the index line itself in `instructions.existing_issue`; keep `QUESTIONS`, `entry_text`, `BATCH = 32`, `LIMIT = 0.23` and the withheld rule; update the test that pins the request shape.

Its size figures: about 875,000 estimated tokens on 658 issues (21 requests, largest about 47,200) and about 911,000 at 685 issues. These are tuning results on pairs already seen, not proof of accuracy on new filings.

## Files as they are

The build of the first package (`.dev/tasks/done/TASK-WF-designSpec-20261224-022910/`, not committed) is the base:

- `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`: `_question`, `build_requests`, `FILING_TOKENS`, `LIMITS_OF_REPORT`, `_fill_and_send` (the filing), `begin_check` (the switch-on check).
- `tests/skills/test_issue_jev_trial.py`: its tests.
- `.dev/brainstorms/20261224-jev-duplicate-check-trial/merged-requirements.md`: the approved requirements (requirement 17: each line once; requirement 19: 1,000,000 tokens a filing; requirement 23: the secret check on the issue line; "Report contents": the accuracy-test sentence).

`index_line` keeps the first 500 characters of the cleaned body and lists names, a backticked word among them, taken from the whole body.

## Where the issue text goes

`.dev/issues/1728/follow-up-issue.md`. Points to hold, first one first:

- A second `arm` while the trial is paused (settings file renamed) switches it on again and rewrites the stored readings.
- A counted filing can print `skipped` (error while counting or writing the report after sending).
- If the trial lock is busy for over 2 seconds, today's figures are not saved although the requests go out.
- A reply with no declared length that is cut off reads as `bad_reply`, not `network`.
- An empty `--draft` value is treated as the second `arm` call.
- The score limit saved in the settings is never read back.
- A partly failed filing counts as "known" in the report's token and cost totals.
- Two filings can get the same position number in a very unlikely case (another repository's record removed while a second filing is counted).

## Revision 1

- Replaces package: TASK-WF-applyTheCoordina-20261224-054203 (archived under .dev/tasks/archive/TASK-WF-applyTheCoordina-20261224-054203/)
- Review report: .dev/reflect/pre-applyTheCoordina-20261224054325/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
