---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-applyTheCoordina-20261224-055216
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Send the four-copy request form and hold back secret-like issues (issue 1728)

Source: ./source.md
Goal: The trial script sends each issue's line inside each of its four questions, allows 2,000,000 estimated tokens a filing, and sends nothing of an issue whose title, body or line looks secret-like.

## Constraints

- Change only `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, `tests/skills/test_issue_jev_trial.py`, `.dev/brainstorms/20261224-jev-duplicate-check-trial/merged-requirements.md` and `.dev/issues/1728/follow-up-issue.md`. `make sync-dev` may also rewrite the ignored copy under `.claude/` (F1). Do not change `comment_scan.py` or `fetch_candidates.py`. Do not edit anything under `.dev/tasks/done/`.
- This plan overrides the approved requirements on three points, by coordinator order of 2026-12-24: each issue line once in a request, the 1,000,000 token limit a filing, and a secret check on the index line only.
- Keep the question texts, `BATCH = 32`, `LIMIT = 0.23`, ascending issue order, `REQUEST_TOKENS` and `QUESTION_TOKENS`.
- No real call to Jev or any outside service, no `superclaude install`, no commit and no push. Tests use a fake server on 127.0.0.1 inside a temporary git repository and hold at most 685 issues.
- A key, a reply body or an exception message is never printed, stored or logged.

## Phase 1: The request and the secret check

## Task 1: Send the four-copy request form and allow 2,000,000 tokens a filing

In `jev_trial.py`, change `build_requests` and `_question` to the form of `./source.md` section "The request form": the state is `{"new_issue": ...}` only and each question's `instructions.existing_issue` is the issue's index line itself. Set `FILING_TOKENS = 2_000_000`. Rewrite the `build_requests` docstring, which says each line sits once, and replace the report sentence "The request form had no accuracy test before this trial." with one saying the form was tested only on issue pairs already seen, not on new filings. In `tests/skills/test_issue_jev_trial.py`, update every test that reads `existing_issues` and the report-sentence expectations.

Acceptance criteria:
- A request body is `model`, `state` with only `new_issue`, and `questions`; each of an issue's four questions holds that issue's index line in `instructions.existing_issue`; a request holds at most 32 issues in ascending order.
- The question texts, `BATCH`, `LIMIT`, `REQUEST_TOKENS` and `QUESTION_TOKENS` are unchanged; `FILING_TOKENS` is 2,000,000.
- No docstring or comment in `jev_trial.py` says a line appears once or that a question points to the state, and the report says the form was tested only on pairs already seen, not on new filings.
- A test builds the requests for 685 issues whose lines are long enough to pass 1,000,000 estimated tokens in all, and shows `over_limit` is false.
- The callers of `build_requests` in `jev_trial.py` (the filing and the switch-on check) work with the new bodies, and no test reads `existing_issues`.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:957
- `uv run pytest tests/skills/test_issue_jev_trial.py -v` passes.

## Task 2: Hold back an issue whose title, body or line looks secret-like

Depends on: Task 1

In `jev_trial.py`, add one helper that says whether an issue record looks secret-like, using `kinds_found` on its title, its whole body (alone and joined after the title, as the switch-on posts it) and its `entry_text` line. Use it in the filing (`_fill_and_send`) and in the switch-on check (`begin_check`) in place of the check there. In the filing, a held-back issue is in no request and its number is in the record's `withheld` list.

Acceptance criteria:
- A filing with an issue whose body holds `password:` followed by a backticked value after character 500 sends no part of that value, lists the issue's number in `withheld`, and sends every other issue.
- The same holds for a token that the 500-character cut of the index line leaves too short to be recognised: the test shows the line alone is not flagged, and no part of the token is in any request.
- A secret-like title alone also holds the issue back.
- The switch-on check and the filing call the same helper; the switch-on tests still pass.
- `comment_scan.py` and `fetch_candidates.py` are unchanged.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:957
- `uv run pytest tests/skills/test_issue_jev_trial.py -v`, `uv run pytest`, `make lint` and, after `make sync-dev` (F1), `make verify-sync` pass.

## Phase 2: The record and the issue text

## Task 3: Record the override and write the follow-up issue text

Depends on: Task 2

Append a short section to `.dev/brainstorms/20261224-jev-duplicate-check-trial/merged-requirements.md` saying that the coordinator order of 2026-12-24 overrides requirement 17 (each line once), requirement 19 (1,000,000 tokens a filing), requirement 23 (the secret check on the index line only) and the accuracy-test sentence of "Report contents", and what holds instead. Change no existing line of that file. Write the issue text of `./source.md` section "Where the issue text goes" to `.dev/issues/1728/follow-up-issue.md`: a title, a `## In plain words` section, then the points, the second `arm` point first.

Acceptance criteria:
- The requirements file gains one section at its end naming the order, its date, the three overridden rules and what replaces each; no existing line changes.
- `follow-up-issue.md` is at most 40 lines, its first listed point is that a second `arm` while paused switches the trial on again and rewrites the stored readings, and every point is true of the current `jev_trial.py`.
- The text holds no secret value and asks for nothing to be done to another repository.
