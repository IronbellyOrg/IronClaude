# Requirements: record Jev's pick beside the duplicate check on the next 20 real filings (issue 1728)

<!-- Provenance: base = adversarial/variant-B.md; changes 1-22 = adversarial/refactor-plan.md -->

## In plain words

Background: before `/sc:issue --create` (the command that files a new GitHub issue) posts anything, large models read every existing issue to find repeats. Jev is a cheaper outside yes-or-no scoring model. For the next 20 real filings it runs beside that check, only records what it would have picked, and then one report compares the two.

What each answer does:
- Counting only checks that reached their rulings (proposed) keeps every counted filing comparable; also counting checks that failed partway uses places on filings with nothing to compare against.
- The proposed yes, no and retest readings fix, before any data exists, which result means what; changing them after seeing the data makes the trial weaker evidence.
- Switching on only where filings are actually made, with the Jev key set, gives usable results; elsewhere the trial stays empty or uses up places as "not run".

Risks: too few usable results; the shorter request form has never been tested for accuracy; a session can skip the step without a trace.

## Open for the owner

Confirm or change these before `arm` (the one-time switch-on command). <!-- changes 19, 21 -->

- **Counting boundary.** Proposed: only checks whose rulings were joined count, including those that end in a Duplicate stop or a comment. The brief says "every duplicate check that ran"; on the other reading a started check that failed also ran. "Next 20 real issues" means the next 20 such checks in the one switched-on clone; the same description filed again is not counted again.
- **Readings** (proposed, the owner may change them before `arm`):
  - No answer: Jev ran on fewer than 15 filings, or those filings hold fewer than 20 Duplicate or Overlap rulings.
  - Points to yes: at the score limit 0.23, no Duplicate is missed and at least 95% of Overlaps are on Jev's list.
  - Points to change and retest: the yes reading fails at 0.23 but would be met at 0.15 or 0.10.
  - Points to no: none of those limits meets it.
- **Where to switch on.** Only in the clone where filings are really made, with `JEV_API_URL` and `JEV_API_KEY` set in the sessions that file there.

## Shape and scope

Under `src/superclaude/skills/sc-issue-protocol/`: one new script, `scripts/jev_trial.py` (standard library only); one short section of its own in `refs/create.md` right after Wave 1b (the judging step), where today's rulings are joined (the text of Wave 1b is pinned by a test); one row in `SKILL.md`. Plus one test file. There is no later "record" step, no waiting logic, no counter file, and no change to any existing script or test. Today's screen, judgement, shortlist, rulings, questions and post stay the same; Jev's output never reaches any decision. The trial makes no GitHub write. Only issues of `IronbellyOrg/IronClaude` may be sent to Jev. <!-- base: Shape; hard constraints from seed-brief.md -->

Below, `<D>` is the draft folder of one filing, a "record" is the trial's file for one filing, and the "sender" is the background process that calls Jev.

## Requirements

### Commands, storage, switch-on

1. Commands: `arm`, `start`, `report`, and the internal `send`. <!-- change 1 -->
2. Records, settings and report live in `<main checkout>/.dev/issues/1728/jev-trial/`, so all worktrees share one count. The main checkout is the parent of `git rev-parse --path-format=absolute --git-common-dir`; no literal machine path appears anywhere. `arm` refuses when it cannot be found, and writes a `.gitignore` holding `*` inside the folder. Records are owner-only and replaced atomically. <!-- change 3; base: data recorded -->
3. `arm` is run twice, as two separate Bash calls. The first, `arm --draft <dir>`, refuses if a trial or any record exists, if `JEV_API_URL` or `JEV_API_KEY` is missing, or if the repository check of requirement 6 (`origin` and every candidate `url`) fails; otherwise it saves `check.json` as pending, launches the real check call detached, prints `check started` and exits. Nothing is sent before these checks pass. <!-- change 9 -->
4. The second `arm` prints `check still running` while the check is pending and under 600 s old; an older pending check is failed as `did_not_finish`. A passed check writes the settings, `config.json`. A failed check prints the fixed reason, writes no settings and exits non-zero. It is not rerun or tuned automatically; a person removes `check.json` first. <!-- change 9 -->
5. The switch-on check is one request through the detached sender with 32 real issue lines (the newest 32 whose index line, title and whole body hold no secret-like match); the title and body of the newest of them serve as the new issue. It passes only with all 128 scores, model `jev-1.14.0`, both usage figures, and that issue's own `shared_work` score in the top three of the 32 (at most two others higher). It takes none of the 20 places. A service that ignored the pointers would still pass about 3 times in 32, and a pass says nothing about accuracy. <!-- change 8; base: req 17 -->

### The `start` step (run during each filing)

6. The command is `start --draft <D>`. The script reads `origin` itself with `read_origin`, compares it without case against `IronbellyOrg/IronClaude`, and also requires every `url` in `<D>/candidates.json` to be an issue of that repository. <!-- change 4 -->
7. Order inside `start`: (a) trial switched on, else print `jev trial: off`; (b) origin matches and `<D>/related-issues.md` exists, else `skipped`; (c) take the lock and create the record from the description alone; (d) only then read the other files, check them and launch. Any error after (c) marks the record `not_run`. One exception: a foreign issue url deletes the record just created, because another project's filing must not be counted. <!-- change 10 -->
8. Every check whose rulings were joined counts, however the run ends. A run that stops earlier does not count. <!-- base: req 4 -->
9. One record per filing is the count. Under a file lock: count the records, refuse at 20, create the record. There is no separate reservation. <!-- base: choice 3 -->
10. The lock is tried without blocking for at most 2 seconds, then `start` prints `skipped` and returns; a check skipped this way is not counted. The lock is never held during a request. <!-- change 11 -->
11. A filing is identified by the first 16 hex characters of the sha256 of its description (`description.md`) without the template heading (`# Description given to /sc:issue --create`), with runs of whitespace collapsed to one space. A reworded rerun counts again; two identical descriptions count once. <!-- change 12 -->
12. `start` copies all it needs from `<D>` into the record and the sender's input before returning, because `<D>` is renamed later. It never writes inside `<D>`. It waits for no network reply and always exits 0. <!-- base: reqs 5, 6 -->
13. `start` prints exactly one fixed line: off, skipped, already counted, full, or for a counted filing `filing k of 20, m not run`. When this filing is known before sending to be not run, the line adds why, for example `this one not run: no_key`. The report path is named only after the file exists. No score, issue number or list length is ever printed. <!-- changes 14, 16; base: req 7 -->
14. The new `create.md` paragraph says: run `start`, repeat its line in the final output, ignore any failure, never open anything in the trial folder. The question to the person and the posting come later in the same run (`refs/create.md` lines 123-131), so what protects those steps is the fixed output line and this ban. <!-- change 2; base: req 8 -->

### Sender and requests

15. The sender starts in its own session, gets its input on a pipe that is then closed, has stdout and stderr pointed at nothing, and runs no `git` or `gh`. Only the switch-on check proves that it survives the command that started it. <!-- change 17 -->
16. Requests hold fixed groups of 32 issues (128 questions). Each request's shared state holds `new_issue` plus `existing_issues.i<N>` for its own lines. A filing sends one request at a time; its first failed request ends it as "not run". Nothing waits for Jev. <!-- base: choices 1, 4 -->
17. The four questions (`shared_work`, `same_code`, `needs_existing`, `needed_by_existing`) and their criteria are copied unchanged from the study of issue 1104 (Jev as the first pick): `.dev/issues/1104/research/manifest.json` lines 111-131 in that issue's worktree (local, not committed). Only the `existing_issue` value changes, from the line itself to the pointer `existing_issues.i<N>`. Each line is `index_line(record)` and appears once per filing. <!-- base: req 9 -->
18. The model is `jev-1.14.0`; the 0.23 limit and the study's figures belong to it. A reply naming another model is "not run". <!-- base: choice 6 -->
19. Estimated tokens per request = bytes of the JSON request body / 3.5, rounded up. Limits, all checked for every request before the first send: 1,000,000 a filing, 60,000 a request, 28,000 for the state plus the longest question. Text is never cut. <!-- change 5 -->
20. No retry of any kind. No redirect is followed. Timeout 30 s a request, 300 s a filing. <!-- base: req 10 -->
21. The key goes only over https, or over http to a private, loopback or Tailscale IP address, without a proxy. <!-- base: req 11 -->
22. A reply counts only with integer input and output token counts, the requested model, and every requested score present as a number from 0 to 1. <!-- base: req 12 -->
23. No text is altered. Secret-like text (as found by `kinds_found` in `comment_scan.py`, used as it is) in the description: nothing is sent, `not_run: secret_in_description`. In an issue line: that issue is left out and its number recorded as withheld. <!-- change 6 -->
24. Failure reasons come from a closed list: `no_key`, `unsafe_address`, `over_token_limit`, `secret_in_description`, `http_<code>` (covers 402, 429, 529), `timeout`, `network`, `bad_reply`, `wrong_ranking` (switch-on check only), `did_not_finish`, `error_<exception class>`. No key or raw service error appears in any record, report or printed line: no reply body, exception message or header is stored or printed. <!-- change 6; base: req 13 -->

### Finishing and stopping

25. An issue is on Jev's list when any of its four scores is 0.23 or more. `arm` writes the limit into the settings; it is not changed during the trial. <!-- base: req 14 -->
26. A filing beyond the 20th sends nothing. Under the lock, the sender writes nothing once `comparison.md` (the report) exists or its record is older than 600 s. Such an unfinished record reads as `did_not_finish`. <!-- change 13; base: req 15 -->
27. `comparison.md` is written by whoever finds 20 records and none still running: the last sender, `start` right after it saves the 20th record (so a 20th filing with no sender still produces it), any later `start`, or `report`. <!-- change 14 -->
28. To write it: write a temporary file in the same folder, hard-link it to `comparison.md` (atomic, fails if it exists), remove the temporary file. A finished report is never rewritten. <!-- change 15 -->
29. `arm` stores the readings listed under "Open for the owner" in `config.json`; the report prints them beside the figures, and the code marks none as met. <!-- change 19 -->
30. Run `superclaude install` before `arm`, so filing sessions have the new step. The first `arm`, run through the real Bash tool, must return in about a second; this is the hand check of the detached path and it uses none of the 20 places. <!-- change 20; change 22 -->
31. To pause, rename `config.json`; to resume, rename it back. Records are kept. Never delete the trial folder to restart: that loses the count. After the owner decides, remove the script, its test, the paragraph and the row, filed as a follow-up. <!-- change 20; base: req 18 -->
32. Where the file lock does not exist (Windows), the script prints `skipped` and does nothing. <!-- base: risks -->
33. The trial gives no verdict and switches nothing over. The owner alone decides: yes, no, or change and retest. <!-- base: report contents -->
34. No Jev test runs before the trial beyond the switch-on check, and no test uses a list larger than the real one. <!-- base: paid steps -->

## Data recorded

One file per filing, `records/<id>.json`, where `<id>` is the identity of requirement 11. <!-- base: data recorded; changes 6, 7 -->

- Filing: id, start time, position in the 20.
- Today's check: issues read, screen parts, judge groups, shortlist numbers, Duplicate and Overlap numbers; characters read by screens and judges, labelled "characters handed over, not tokens billed", with no cost derived; screen and judge elapsed time from file timestamps (includes the orchestrator's own steps and retries); tokens and cost `unavailable`.
- Jev: status (`started`, `ok`, `not_run`), reason, model served, requests planned and sent, estimated tokens, billed input and output tokens (partial when it failed, else `unavailable`), cost at 0.042 USD per million input tokens (labelled list price), wall time.
- Lists: all four scores per sent issue, Jev's list, withheld issue numbers.
- No titles, no bodies, no index lines, no description text.

## Report contents

`comparison.md` holds: <!-- base: report contents; changes 6, 7, 18, 19 -->

- Head: dates, settings, the proposed readings, usable filings out of 20, "not run" count by reason.
- Coverage: of all Duplicate and Overlap rulings in usable filings, how many were on Jev's list (n of m, per kind and total). If m is 0 it says coverage cannot be judged. Withheld Duplicate or Overlap targets are listed by number on their own line and left out of the coverage figure.
- Every miss: filing, issue number, kind, highest score and rank.
- One row per filing, all 20: status, Jev list length, today's shortlist length, issues read, coverage, times, tokens, cost.
- Totals: median, smallest and largest list length for both; median times; total Jev tokens and cost.
- A table of coverage and list length at 0.10, 0.15, 0.23 and 0.35, marked "looked at afterwards, not a test".
- Limits, stated plainly: judges only ruled what today's screen picked, so the report cannot say whether Jev found anything that screen missed; today's tokens and cost are unavailable; Jev's time is for one-at-a-time sending; the request form had no accuracy test before this; a session that skips the step leaves no trace, so this counts recorded filings only; a check that stopped before its rulings were joined is not counted.
- No verdict. Stored scores let another score limit be tried with no new calls.

## Paid steps

| Step | Size | Cost | Decision it can change |
|---|---|---|---|
| Switch-on check | 1 case x 1 request x about 22,000 estimated tokens | about 0.001 USD | Whether to switch the trial on |
| The trial | 20 filings x about 22 requests x about 21,500 = about 9.5 million estimated | about 0.40 USD; at most 0.84 USD at the limit | The owner's yes, no, or change and retest |

No other paid step; all tests are offline. At 680 issues a filing is about 473,000 estimated tokens in about 22 requests, and the limits leave room for about 1,400 issues (an offline measurement, not re-measured for this document). <!-- change 5; refactor-plan paid steps -->

## Tests

File `tests/skills/test_issue_jev_trial.py`, with a fake service and a temporary git directory. <!-- base: tests 1-12; change 22 -->

- T1. Request structure: each line once in the state, four questions per issue pointing to it, texts equal to the study's, groups of 32.
- T2. Unchanged check: after `start` with the trial off, on, failing and disagreeing with every ruling, every file in `<D>` is byte-identical; the printed line holds no Jev data.
- T3. `start` returns while the fake service is still holding its reply.
- T4. Not run, one case each: no key, unsafe address, 402, 429, 529, timeout, redirect, missing usage, wrong model, missing or out-of-range score, over each size limit. No further request is sent after any of them.
- T5. Each of the three size limits, at the limit and one above; zero requests when over.
- T6. A planted key and secret appear in no record, report or printed line, even when the fake error body echoes them. A secret in the description sends nothing; a secret in a line withholds that issue only and the rest is unaltered.
- T7. Another repository, or a foreign `url` in the list, sends nothing, counts nothing and leaves no record.
- T8. Counting: the same description counts once, also with a changed blank line or heading; a fresh process sees the count; 30 parallel processes give exactly 20 records; filing 21 sends nothing; a held lock makes `start` return `skipped` within about 2 seconds.
- T9. A killed sender leaves a counted `did_not_finish` and the report is still written once; a sender finishing after 600 s, or after the report exists, writes nothing; a 20th filing that is `not_run` before sending still produces `comparison.md`; a write killed midway leaves no partial `comparison.md`.
- T10. Report arithmetic on a small fixture, including zero Duplicate or Overlap rulings and a withheld issue.
- T11. The first `arm` returns while the fake service holds its reply and writes no settings; the second writes them only on a pass; the pass rule uses `shared_work`.
- T12. `create.md` holds the `start` command after the merge command; the existing skill and script tests pass unchanged.
- T13. An error raised after the record is created leaves it `not_run`.

## Risks

<!-- base: risks; changes 3, 8, 20 -->
- **Most filings "not run".** A session without the key still uses up a place as `not run: no_key`. The switch-on check proves only one session. Watch the running count on the first real filings and pause if needed (requirement 31).
- **The new request form may be less accurate**, or Jev may not follow the pointer. The switch-on check cannot settle this; the trial is the measurement.
- **The step is an instruction, not a mechanism.** A session can skip it and nothing detects that. Sessions with an older installed skill never run it.
- **The harness may kill the detached sender** when the command or session ends. The check covers the command case only; a session ending early shows as `did_not_finish`.
- **The key and issue lines cross our network unencrypted** if the gateway is plain http.
- **Outside text:** an IronClaude issue or a description may quote another project; only pattern-matched secrets are held back, and patterns are not proof.
- **Records live under the main checkout's `.dev/`.** `git clean -x` would delete them, and they are lost if the repository is re-cloned.
- **A model retirement or gateway change mid-trial** turns later filings into "not run".

## Override by coordinator order of 2026-12-24

The coordinator's order of 2026-12-24 replaces parts of the text above. The lines above stay as they were approved; where they differ, this section holds.

- Requirement 17 (each issue line once): replaced. Each issue's index line is repeated inside each of its four questions (`instructions.existing_issue`), the form measured by the study of issue 1104. The question texts are unchanged.
- Requirement 16 (lines in a shared state): the state now holds `new_issue` only. Groups of 32 and the sending rules are unchanged.
- Requirement 19 (1,000,000 estimated tokens a filing): replaced by 2,000,000. The limits of 60,000 a request and 28,000 for the state plus the longest question stay.
- Requirement 23 (the secret check on the issue line): replaced. An issue is left out and its number recorded as withheld when its title, its whole body (alone and joined after the title) or its index line looks secret-like. The check of the description is unchanged.
- "Report contents" (the request form had no accuracy test before this): the report now says the form was tested only on issue pairs already seen, not on new filings.
- Older wording that follows from the replaced rules: where "In plain words", requirement 5, test T1 or "Risks" speak of pointers or of a shorter new request form, there is none now. Test T6's secret in a line now covers title, body and line.
- The size and cost figures in "Paid steps" and under it are for the old form. The study of issue 1731 gives about 911,000 estimated tokens a filing at 685 issues, so 20 filings are about 18.2 million, about 0.77 USD at the list price, and at most 1.68 USD at the new limit. These are tuning figures on pairs already seen.
