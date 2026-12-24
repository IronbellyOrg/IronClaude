---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-032925
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Find a cheaper way to ask Jev in the duplicate check, before the trial of issue 1728

Source: ./source.md
Goal: One file holds the winning Jev request form (questions, criteria, entry text, order, limit) with its measured figures, or says the present form stays.

## Constraints

- Coordinator direction, 2026-12-24, which narrows ./source.md: "This issue changes no file of issue 1728. Its result is one file with the winning request form (questions, criteria, entry text, order, limit) and the measured figures. The issue 1728 worker, who is building jev_trial.py now, puts the form in and updates the test that pins the wording."
- Coordinator direction, 2026-12-24: the present form is the four-copy form measured by the study of issue 1104. Its saved results are the reference; it is never sent again.
- There are 57 pair runs but 43 different pairs. Tune on the 43 pairs (sets `s0` and `holdout`). Sets `s1k` and `s10k` are never read: they are larger than the real issue list and hold issues of another repository.
- Those 43 pairs are only 31 different checks (one new issue against one issue list: 14 in `s0`, 17 in `holdout`). Send each check once and score all its pairs from it.
- Allowed files: `.dev/issues/1731/research/`, `tests/skills/test_issue_jev_forms*.py`, and this package. The folder `.dev/issues/1104/research/` and the raw data folder of that study (named in ./source.md, "Relevant files and systems") are read-only.
- Paid calls are run only by the coordinator. A task that needs one asks the coordinator with the exact command and waits for the answer. The executor never sends a request to Jev.
- Limits: at most 5 million Jev input tokens per form in the sample step and 40 million in all. No made-up issues, nothing above the real issue list, no retry loop, stop on HTTP 402 or a rate limit.
- No large-model call of any kind, and no GLM model anywhere. Only the saved rulings are used.
- Issue text, raw replies and per-issue scores stay in `.dev/issues/1731/research/data/`, which ignores itself in git. Only counts and totals go into tracked files.
- The Jev address and key are read from the environment variables `JEV_API_URL` and `JEV_API_KEY`. Neither value is printed, logged or written anywhere.
- Results on these pairs are tuning results, never proof of accuracy on new filings.
- Coordinator direction, 2026-12-24, which replaces the winner rule the issue was filed with (reason given: "Jev costs a few cents a filing, the larger model that reads Jev's list is the real cost"): "New rule, before anything is frozen: 1) a form must keep every protected issue; 2) a form whose total list over the 31 checks is longer than the present form's cannot win; 3) among the rest the shortest total list wins; 4) lists within 5 percent of each other count as equal, and then the fewest Jev tokens win. The same order picks which form goes from the sample to the full list (use the kept share of the sample), inside the token limits. The limit of a form is its lowest protected score minus 0.08, the movement you measured on protected issues, never below 0.05; it may be above 0.23."

## Phase 1: Fix the forms, the winner rule and the scorer before any paid call

## Task 1: Define the six request forms

Write `.dev/issues/1731/research/jevforms.py`: pure functions that turn one new-issue description and an issue list into Jev requests, one set per form. Load `index_line` and `clean` from `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py`, `kinds_found` from `comment_scan.py` beside it, and the four question texts from `.dev/issues/1104/research/manifest.json` (`settings.jev_questions`), all unchanged.

Six forms, and no other may be added later:

- `A` present (reference): the four-copy form of the study. Saved results only; the module builds no request for it.
- `B` one copy: the trial script's form (`build_requests` of the trial script named in ./source.md). State is `{"new_issue": text, "existing_issues": {"i<n>": line}}`; each of the four questions carries `instructions.existing_issue = "existing_issues.i<n>"`; 32 issues a request; ascending issue number.
- `C` three questions: as `B` without `needs_existing`. Why: on the saved four-copy results the other three questions alone keep every matching issue that all four keep.
- `D` shared work first: as `B`, sent in two passes. Pass one asks only `shared_work`. Pass two asks the other three questions only about issues whose first answer is 0.05 or more.
- `E` richer entry: as `B`, but each line is `#<n> [<STATE>] <title> :: <asks> :: names: <names>`. `<asks>` is the body's list-item lines (starting with `-`, `*`, `+` or a number and a period or bracket, then a space), taken after code fences and HTML comments are removed (M11), passed through `clean`, cut at 600 characters. With no list item the line is the plain `index_line`. No model writes anything.
- `F` shorter wording: as `B`, with these four question, true and false texts.

The texts for `F`:

- `shared_work`: "Is any part of what `new_issue` asks for also asked for by `existing_issue`?" / "At least one thing, even a small one, is asked for by both." / "Nothing is asked for by both."
- `same_code`: "Do `new_issue` and `existing_issue` change the same command, file or component?" / "Both change one particular command, file or component." / "No. General words such as issue, agent, skill, test or docs do not count."
- `needs_existing`: "Must `existing_issue` be done before `new_issue` can be?" / "`new_issue` needs something `existing_issue` has yet to build, fix or decide." / "`new_issue` needs nothing from `existing_issue`."
- `needed_by_existing`: "Must `new_issue` be done before `existing_issue` can be?" / "`existing_issue` needs something `new_issue` has yet to build, fix or decide." / "`existing_issue` needs nothing from `new_issue`."

The new-issue text is the case's `description.md` with its template heading removed, as the study's `jev_request` does. A line for which `kinds_found` reports anything secret-like is left out and its number returned, as the trial script does; a richer entry that is flagged falls back to the plain line before that rule applies.

Covers: REQ-1731002

Acceptance criteria:

- `tests/skills/test_issue_jev_forms.py` pins, on small fixtures, the request body of `B` (state keys, the pointer, 32 issues a request, ascending order, at most 128 questions) and that the four question texts of `B` equal `settings.jev_questions` of the study's manifest word for word.
- The same file covers the question set of `C`, both passes of `D` including an answer of exactly 0.05, the entry of `E` with and without list items, with a fenced list and a list inside an HTML comment that must both be ignored, and with a marker that has no space after it, the texts of `F`, and a secret-like line being left out.
- The module opens no network connection and starts no subprocess that calls a model.

## Task 2: Write the winner rule and the scorer

Depends on: Task 1

Write `.dev/issues/1731/research/jevscore.py`. It reads the study's saved records from a data folder given as an argument (read-only): `records/<freeze>/baseline/<set>/<pair>.json` (`attempts[-1].rulings`) and `records/<freeze>/jev/<set>/<pair>.json` (`existing`, `attempts[-1].jev_probabilities`, `jev_tokens`, `seconds.screen`), with cases in `cases/<set>/<pair>/` and pools `pools/s0.json` (set `s0`) and `pools/today.json` (set `holdout`).

The rules, fixed here:

- Checks: pairs with the same set and new issue form one check. There are 31.
- Protected issues of a pair: its target plus every issue its saved ruling calls Overlap or Duplicate, kept only where the present form keeps it (highest of its four saved answers 0.23 or more). A check protects the union over its pairs. A left-out secret-like line protects nothing, for every form, and is counted.
- Sample of a check: every target and every saved Overlap or Duplicate, plus 60 others from the same case list, taken in the order of `sha256("<set>:<new>:<number>")`.
- Limit of a form: its lowest protected score minus 0.08, never below 0.05; it may be above 0.23. Compute it with the study's `threshold_for` in `.dev/issues/1104/research/run.py`, margin 0.08, floor 0.05 and ceiling 1.0, applied to the protected scores (it cuts to a whole hundredth). The present form stays at 0.23.
- A form passes a step only if every check of that step has a complete record and every protected issue reaches the form's limit.
- Order of forms: drop any form whose total list is longer than the present form's (no 5 percent allowance here). Of the rest, every form whose total list is at most 1.05 times the shortest counts as equal to it, and among those the fewest Jev input tokens comes first. The next place is filled the same way from the forms left.
- From sample to full list: apply that order to the forms that pass the sample, taking as a form's list the share of the sample it keeps (the present form's share is counted on the same issues) and as its tokens the projected full-list tokens. The first goes, and then the second, each only while tokens already spent plus the projections of the forms sent stay within 40 million. Projected tokens (M7) are the sum over the 31 checks of sample tokens x N / S, where N is the length of the check's list and S of its sample. For `D` only pass one is scaled so; pass two adds its sample tokens per issue sent x (k + r x (N - K)), or nothing if none was sent, where K counts the check's targets and saved Overlap or Duplicate issues, k those of K that passed pass one, and r is the share of the 60 other sample issues that passed. At the full step each form's limit is worked out again from that step's scores.
- Winner: the first form in that order among those that pass the full list, with the total list counted over the 31 checks. If none is left, `A` at 0.23.

For every form and step it reports: labelled targets kept, saved Overlap or Duplicate issues kept, median and total list length, Jev input tokens, and summed screen seconds. The present form's figures come from its saved records, one record per check for tokens, time and length: that of the check's pair with the lowest existing-issue number.

Covers: REQ-1731002

Acceptance criteria:

- `tests/skills/test_issue_jev_forms_score.py` covers on small fixtures: union of pairs into one check, a protected set that excludes what the present form dropped, the fixed sample order giving the same members twice, a limit held at the 0.05 floor and one above 0.23, a failing form, a form dropped for a longer list than the present form's, the shortest list winning, two lists within 5 percent decided by tokens, a second form that fits inside 40 million and one that does not, the fallback to `A`, the record used for a check with several pairs, and the projected size of a one-pass form and of `D`.
- Run on the real data folder with no candidate records, it reports 43 pairs, 31 checks and 42 of 43 targets protected (the present form misses one), and writes nothing into that folder.

## Phase 2: Build the paid runner and freeze the inputs

## Task 3: Write the runner with size records, limits and a hard stop

Depends on: Task 2

Write `.dev/issues/1731/research/jevrun.py` with the commands `freeze`, `send` and `score`, each taking `--data <folder>` (the study's data folder). `send` also takes `--step sample|full`, `--forms <letters>`, `--first <N checks>` and `--dry-run`.

Reuse the study's sender: load `.dev/issues/1104/research/run.py` with its own `load_module` pattern, set `JEV_WAITS = ()` so that `call_jev` sends each request exactly once, and send a check's requests in waves of 8 with `send_jev`. The first call whose status is not `ok` (HTTP 402, 429, any other error, or an invalid reply) stops the run after that wave with a non-zero exit. A later run by a person skips checks already saved under the current freeze and sends the rest. Each saved check records its elapsed seconds from first request to last reply, which are its screen seconds (M8).

Before the first request of a `send`, print and append to `research/sizes.jsonl`: step, forms, checks, requests, estimated tokens (request bytes divided by 3.5; M3: for `D`, pass two is counted for every issue), and the decision the step can change. Refuse, sending nothing, when the estimate plus what the ledger in `data/` shows as spent would pass 5 million for one form in the sample step or 40 million in all. Check both limits again before every wave with that wave's estimate, and stop with a non-zero exit before a wave that would pass one (M3). Spent is the reported input tokens of every reply, and the estimate for a request that reported none.

`freeze` writes `research/freeze.json` with the sha256 of `jevforms.py`, `jevscore.py`, `jevrun.py`, the study's `run.py` and `manifest.json`, `fetch_candidates.py`, `comment_scan.py`, and every data file the scorer or the forms read. It refuses to overwrite once the ledger holds a request, except with `freeze --again` (M9): on a runner fault the executor stops and reports, and only the coordinator may order that command, which keeps the old freeze file under a numbered name and the spent total. Each saved check records the sha256 of the `freeze.json` it was sent under, and after `freeze --again` a check saved under an earlier freeze is refused: `send` sends it again and `score` does not read it. `send` and `score` refuse on any mismatch. Exception (M1): `send --dry-run` needs no freeze file and never refuses on a limit. Raw results go to `research/data/`, which gets a `.gitignore` holding `*` before anything is written there.

Covers: REQ-1731001

Acceptance criteria:

- `tests/skills/test_issue_jev_forms_run.py`, with a fake transport and no network, shows: an HTTP 402 and an HTTP 429 reply each stop the run after one wave with no request sent twice (the study's sender would have retried the 429); a rerun sends only the missing checks; a send over either limit sends nothing; a changed frozen file blocks `send`; `--dry-run` sends nothing and needs no freeze file; a wave that would pass a limit is never sent and the run exits non-zero; the estimate for `D` counts pass two for every issue (F1); no key or address appears in output or files; `score` reads what a fake-transport `send` saved (M6); a saved check holds its elapsed seconds; `freeze` refuses to overwrite once a request is logged; after `freeze --again` a check saved under the old freeze is sent again and is not scored.
- `uv run pytest tests/skills/` passes, and `uv run ruff check .dev/issues/1731/research tests/skills` is clean.
- Start state: none, reads no runtime id at start: .dev/issues/1104/research/run.py:470

## Task 4: Freeze the inputs and write the run steps

Depends on: Task 3

Run `uv run python -I .dev/issues/1731/research/jevrun.py send --dry-run --data <data folder>` (M1) for both steps and all five candidate forms against the real data folder, then `freeze`. Write `.dev/issues/1731/research/RUNBOOK.md` with the exact commands of Task 5 and Task 6, the two environment variable names, and what to do on a stop (report it; rerun only by a person's decision).

Covers: REQ-1731001

Acceptance criteria:

- `research/freeze.json` exists, was written before any request (the ledger is absent or empty), and lists the forms, scorer, runner and data inputs.
- `./artifacts/t4-sizes.log` holds the dry-run sizes: checks, requests and estimated tokens for each candidate form and step, with no issue text.
- Each sample estimate is under 5 million tokens per form.

## Phase 3: Run the paid steps, sent by the coordinator

## Task 5: One check first, then the whole sample step

Depends on: Task 4

Ask the coordinator to run `send --step sample --forms BCDEF --first 1`. From its reported tokens, project the rest of the sample step and the full list for each form and record the projection. Only then ask for `send --step sample --forms BCDEF`. A form whose projection passes 5 million in the sample step is left out and the reason recorded. Then run `score`, which names the one or two forms that go to the full list.

Decision the one check can change: which forms are worth sampling, and whether one or two forms can fit on the full list inside 40 million.

Covers: REQ-1731001

Acceptance criteria:

- `./artifacts/t5-sample.log` holds the one-check measured tokens, the projection, and per form the five measures, its limit, and pass or fail, with counts and totals only.
- `research/sizes.jsonl` has a line before each send, and no form passed 5 million tokens.
- If a send stopped on a refusal, the log says which status and the task is reported blocked; the executor starts no rerun.

## Task 6: Run the full issue list for the forms that advanced

Depends on: Task 5

Ask the coordinator to run `send --step full --forms <the letters score named>`, then run `score`. If no form advanced, send nothing and record that the present form stays.

Decision this step can change: which form, if any, replaces the present one.

Covers: REQ-1731001

Acceptance criteria:

- `./artifacts/t6-full.log` holds per form the five measures over 31 checks and 43 pairs, its limit, pass or fail, and the present form's saved figures beside them.
- Total spent Jev tokens are stated and are at most 40 million. No request used a list larger than the case's own issue list.

## Phase 4: Deliver the result

## Task 7: Write the one result file

Depends on: Task 6

Write `.dev/issues/1731/research/winning-form.md` for the issue 1728 worker and for a reader coming in blind. It opens with `## In plain words` (`Background:`, `What each answer does:`, `Risks:`). Then: the winner or the present-form fallback, with the exact questions, criteria, entry rule, order, batch size and limit; what the trial script must change to use it (for the fallback, its questions must carry the issue line again, the four-copy form, because the script now sends one copy); the figures of every form in both steps; the sizes written before each paid step; the five steps of the issue (M2: define at most six forms and fix the winner rule before any paid call; build the small samples from saved rulings and add offline tests; record each paid step's size and purpose, run one case, project, then run the sample and full-list steps; record the five measures and apply the fixed rule; put the winning form or fallback into the trial script, which the coordinator changed so that this issue only writes it here and the issue 1728 worker puts it in) and their limits, including the one-case projection, with any that did not run and why; the winner rule as frozen. It states that the figures are tuning results on pairs already seen. It gives the measured repeat figures: between identical saved requests a score moved by up to 0.19, and a protected issue's by up to 0.08, so a narrow miss at the limit may be noise. If the winner's limit is above 0.23, it says that the raised limit is tuned on pairs already seen and that the trial stores all scores, so it can be checked.

The trial script and its test are not edited here; the issue 1728 worker does that before the switch-on, so that worker's build is not stopped. End the task by sending the coordinator the file's path and asking that the switch-on wait until the form is in (M5).

Covers: REQ-1731003, REQ-1731001

Acceptance criteria:

- The file holds the exact form and limit in a shape that can be copied into the trial script, and its figures equal those of the `score` output.
- It holds no issue title, body, index line or per-issue score.
- It records each of the five steps with its limits and states the one-case projection, or says why one is missing (M2).
- The estimated tokens of one filing on the full list under the chosen form are stated against the trial script's limits (`FILING_TOKENS`, `REQUEST_TOKENS`, `QUESTION_TOKENS`).
- Every file this task changed is one of the allowed files in Constraints, and `git check-ignore` prints the path of a raw file in `research/data/` (M10).
