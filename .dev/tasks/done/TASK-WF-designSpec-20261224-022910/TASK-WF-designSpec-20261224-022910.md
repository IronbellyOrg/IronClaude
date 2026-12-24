---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261224-022910
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Record Jev's pick beside the duplicate check on the next 20 filings (issue 1728)

Source: ./source.md
Goal: A recorded-only trial script runs beside the duplicate check of create mode, changes no decision, stops at 20 filings and writes one comparison report.

## Constraints

- Change only these files: `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` (new), `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `src/superclaude/skills/sc-issue-protocol/refs/create.md` and `tests/skills/test_issue_jev_trial.py` (new). Existing tests are not edited; if one breaks, stop and ask.
- `jev_trial.py` uses the standard library only and reuses, unchanged, `index_line` (`scripts/fetch_candidates.py`), `read_origin` (`scripts/origin_repo.py`), `kinds_found` (`scripts/comment_scan.py`) and `parse` and `_cells` (`scripts/merge_related_issues.py`); it adds its own folder to `sys.path` to import them.
- No command takes a repository, a key, an address or a limit as an argument.
- Requirements are in `.dev/brainstorms/20261224-jev-duplicate-check-trial/merged-requirements.md`; "R n" below is requirement n there. The design is `./source.md`.
- No task makes a real call to Jev or any outside service, and none runs `superclaude install`. Tests use a fake server on 127.0.0.1, set `JEV_API_URL` and `JEV_API_KEY` to test values, run in a temporary git repository, so no real trial folder is read or written, and never hold more issues than this repository has.
- A key, a reply body or an exception message is never printed, stored or logged.
- `src/superclaude/` is the source of truth; `.claude/` copies come from `make sync-dev` and are never staged.

## Phase 1: Request building and the count

## Task 1: Add the request-building core of the trial script and name it in the skill

Create `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` with the constants of `./source.md` section 4 and these functions: `repo_records(draft)`, `filing_id(text)`, `build_requests(new_issue, lines)` and `over_limit(bodies)` (rules R3, R6, R11, R16, R17, R19, R23; request shape in `./source.md` section 6). Add the `SKILL.md` table row given in `./source.md` section 7, because `tests/skills/test_issue_protocol.py` requires every script to be named there.

The four questions go in as a constant `QUESTIONS`, word for word, as question / true / false:

- `shared_work`: "Would finishing `existing_issue` also finish part of the work that `new_issue` asks for?" / "Some of what `new_issue` asks for would then already be done." / "All of what `new_issue` asks for would still be left to do."
- `same_code`: "Would the work in `existing_issue` change a command, file or component that the work in `new_issue` also changes?" / "Both name, or clearly need to change, one particular command, file or component." / "They change different things, or share only general words such as issue, agent, skill, test or docs."
- `needs_existing`: "Does the work in `new_issue` have to wait for the work in `existing_issue`?" / "`new_issue` uses something that `existing_issue` has still to build, fix or decide." / "`new_issue` can be done today without anything from `existing_issue`."
- `needed_by_existing`: "Does the work in `existing_issue` have to wait for the work in `new_issue`?" / "`existing_issue` uses something that `new_issue` has still to build, fix or decide." / "`existing_issue` can be done today without anything from `new_issue`."

Each question is `{"type": "noul", "instructions": {"existing_issue": "existing_issues.i<N>", "question": ...}, "criteria": {"true": ..., "false": ...}}` under the id `i<N>_<name>`. The state is `{"new_issue": ..., "existing_issues": {"i<N>": index_line}}`.

Covers: REQ-1728002, REQ-1728004

Acceptance criteria:
- Each issue's index line appears exactly once in the request bodies, in its request's state, and all four of its questions point to it; bodies hold at most 32 issues, in number order, and zero issues give zero bodies.
- A test pins the sha256 of `QUESTIONS`.
- `over_limit` is true one unit above each of the three limits (1,000,000 estimated tokens a filing, 60,000 a request, 28,000 for the state plus the longest question) and false at the limit, with the estimate `ceil(bytes / 3.5)`; no text is ever cut.
- A line with secret-like text (`kinds_found`) is left out and its number returned as withheld; every other line is unchanged.
- `repo_records` returns `None` for another or a missing `origin`, or for any candidate `url` outside `https://github.com/IronbellyOrg/IronClaude/issues/`; the case of owner and repository is ignored.
- `filing_id` is unchanged by a different template heading line or blank lines.
- `uv run pytest tests/skills/test_issue_jev_trial.py tests/skills/test_issue_protocol.py tests/skills/test_issue_fetch_candidates.py -v` passes.

## Task 2: Add the shared trial folder, the lock and the count of 20

Depends on: Task 1

In `jev_trial.py` add `store_dir()`, `locked(store)`, `write_json(path, obj)`, record creation and reading, and the states of `./source.md` sections 2 and 5 (R2, R9, R10, R12, R26, R32).

Covers: REQ-1728006

Acceptance criteria:
- `store_dir()` returns `<main checkout>/.dev/issues/1728/jev-trial` from the main checkout and from a linked worktree of it, and `None` when the common git folder is not named `.git`; the folder gets a `.gitignore` holding `*`.
- Records are written with mode 0600 by temporary file and `os.replace`.
- Thirty processes creating records at once leave exactly 20; a fresh process sees the count; the same filing id is never recorded twice.
- A held lock makes record creation give up within about 2 seconds; without `fcntl` the result is `skipped`.
- A `started` record older than 600 seconds reads as `not_run` with reason `did_not_finish`, and no later write changes it; no write happens once `comparison.md` exists.

## Phase 2: Sending and reporting

## Task 3: Add the sender with no retry and closed failure reasons

Depends on: Task 2

In `jev_trial.py` add `post`, `check_reply`, `send_all` and the internal `send` command (R15, R18, R20 to R22, R24; `./source.md` sections 4 and 6). `send` reads one JSON job on standard input (store path, record id or the switch-on check, request bodies) and writes the result into that record, or into `check.json` for the check. It reads `JEV_API_URL` and `JEV_API_KEY` from its environment and runs no `git` or `gh`.

Covers: REQ-1728003, REQ-1728005

Acceptance criteria:
- One POST per request body, one at a time, at most 30 seconds each and 300 seconds a filing; the first failure ends the filing and sends nothing further.
- A missing key or an unsafe address gives `not_run` with its closed reason and sends zero requests.
- 402, 429, 529, timeout, network error, redirect (not followed), missing usage, other model and missing or out-of-range score each give `not_run` with their closed reason, after exactly one request for the failed body and none after it.
- `http` is allowed only to a private, loopback or `100.64.0.0/10` IP literal and uses no proxy; `https` is allowed.
- A good reply stores all four scores per issue, the list of issues with any score at or above 0.23, served model, token counts, cost at 0.042 USD per million input tokens and seconds; counts that cannot be known are `unavailable`, never 0, and tokens reported before a failure are kept.
- A test whose fake server echoes the key and issue text in an error body finds neither in any stored file or output.
- Start state: none, reads no runtime id at start: ./source.md:56
- `uv run pytest tests/skills/test_issue_jev_trial.py -v` passes.

## Task 4: Add today's figures and the one comparison report

Depends on: Task 3

In `jev_trial.py` add `today(draft)`, the report text, `maybe_report(store)` and the `report` command (R25, R27, R28, R33; the sections "Data recorded" and "Report contents" of the requirements file). `today` reads `candidates.json`, `shortlist.json`, `related-issues.md` (with `parse` and `_cells`), `index-*.txt` and `group-*.md` of the draft folder and writes nothing there.

Covers: REQ-1728007

Acceptance criteria:
- `today` returns the shortlist numbers, the Duplicate and Overlap numbers, part and group counts, characters handed over, screen and judge seconds from file times, and `unavailable` for today's tokens and cost.
- `comparison.md` is written only when 20 records exist and none is running, by temporary file and `os.link`; a finished report is never rewritten and a write killed midway leaves no partial `comparison.md`.
- The sender that finishes the 20th record leaves `comparison.md` with no further command; if it is due but missing, also after a killed sender's record passes 600 seconds, `report` writes it (F1).
- On a fixture the figures match: Duplicate and Overlap coverage (n of m, per kind and total, "cannot be judged" when m is 0), every miss with score and rank, one row per filing including `not_run` ones, list lengths, times, tokens, cost, withheld targets listed and left out of coverage, and coverage and list length at 0.10, 0.15, 0.23 and 0.35 marked as looked at afterwards.
- The report prints the stored readings beside the figures, marks none as met and holds the limits sentence list of the requirements file.
- `report` prints the report path once it exists, else `<n> of 20 recorded, <r> still running`, and exits 0.
- Start state: none, reads no runtime id at start: ./source.md:56
- `uv run pytest tests/skills/test_issue_jev_trial.py tests/skills/test_issue_build_shortlist.py -v` passes.

## Phase 3: The two commands people and filings run

## Task 5: Add the start command run during a filing

Depends on: Task 4

In `jev_trial.py` add `start --draft <D>` with the order of R7, the output lines of `./source.md` section 3 and the detached sender launch of `./source.md` section 4 (R6 to R8, R12, R13, R19, R23, R26, R27). Before it launches the sender it applies `over_limit` to the built requests and `kinds_found` to the new description, and it writes what `today(draft)` returns into the record.

Covers: REQ-1728001, REQ-1728008, REQ-1728006, REQ-1728004, REQ-1728005

Acceptance criteria:
- Without `config.json` it prints `jev trial: off`, sends nothing and creates no record; without `related-issues.md` it prints `skipped` and creates no record.
- A description with secret-like text sends zero requests and leaves a counted `not_run: secret_in_description` record.
- A filing over any of the three size limits, also when only a later request is over, sends zero requests, leaves a counted `not_run: over_token_limit` record and exits 0.
- A filing without a key sends zero requests, is counted, and its line says `this one not run: no_key`.
- After `start` returns and the draft folder is renamed, the record, both `ok` and `not_run`, holds every `today` field of `./source.md` section 5 matching a fixture, with tokens and cost `unavailable`.
- After a successful filing and after a failed one, no file in the trial folder holds the planted title, body, index line or description text.
- It prints exactly one line from the fixed set, never a score, an issue number or a list length, and exits 0 on any exception; an error after the record is created leaves it `not_run` with `error_<class name>`.
- With the trial off, on, failing, and disagreeing with every ruling, every file in the draft folder is byte-identical before and after.
- It returns while the fake server still holds its reply; the sender runs in its own session with its output discarded and completes the record.
- Another repository or a foreign candidate url sends nothing and leaves no record.
- The same description counts once; a 21st filing sends nothing and prints `full`.
- A 20th filing that is `not_run` before sending still produces `comparison.md`, and any later `start` writes it if it is due but missing (F1).
- An issue whose line holds secret-like text is in no request, and after `start` its number is in the record's `withheld` list, for an `ok` and for a `not_run: no_key` record; an `ok` filing sends all other issues (F2).
- Start state: none, reads no runtime id at start: ./source.md:56
- `uv run pytest tests/skills/test_issue_jev_trial.py -v` passes.

## Task 6: Add the two-step switch-on command

Depends on: Task 5

In `jev_trial.py` add `arm --draft <dir>` and the second `arm` (R3 to R5, R29). The first call writes `check.json` as pending, launches the sender with one request for 32 issues, prints `check started` and exits. The 32 are the newest issues whose index line, title and whole body all have no `kinds_found` match; the title and body of the newest of them are the new issue. The stored readings are: no answer if Jev ran on fewer than 15 filings or those hold fewer than 20 Duplicate or Overlap rulings; yes if at limit 0.23 no Duplicate is missed and at least 95% of Overlaps are listed; change and retest if that holds only at 0.15 or 0.10; no otherwise.

Acceptance criteria:
- The first call sends nothing and refuses when `config.json`, `check.json` or any record exists, when `JEV_API_URL` or `JEV_API_KEY` is missing, when the main checkout cannot be found, when `repo_records(dir)` is `None`, or when the request is over a size limit; otherwise it returns while the fake server holds its reply and writes no `config.json`.
- A secret placed in a code block after character 500 of the newest issue's body appears in no request, and that issue is not among the 32.
- The second call prints `check still running` while pending and under 600 seconds old, fails an older pending check as `did_not_finish`, and prints `trial on` and writes `config.json` (model, limit 0.23, target 20, time, readings) only when all 128 scores, the model `jev-1.14.0`, both usage figures and the posed issue's own `shared_work` score among the top three of the 32 are present.
- Otherwise it prints `check failed: <reason>` (`wrong_ranking` for the ranking), exits non-zero and writes no settings; it never reruns the check by itself.
- The check takes none of the 20 places.
- Start state: none, reads no runtime id at start: ./source.md:56
- `uv run pytest tests/skills/test_issue_jev_trial.py -v` passes.

## Phase 4: Wire the trial into create mode

## Task 7: Add the recorded-only step to the create instructions

Depends on: Task 6

In `src/superclaude/skills/sc-issue-protocol/refs/create.md` add the section of `./source.md` section 7: the heading `## Jev trial: recorded only (orchestrator)` and its one paragraph word for word, placed directly before `## Wave 1c: find a solved precedent (orchestrator)` (R14). Do not edit any existing section: `tests/skills/test_issue_protocol.py` pins the text of Waves 1, 1a and 1b by hash. Then run `make sync-dev` and `make verify-sync`.

Covers: REQ-1728001

Acceptance criteria:
- A test shows the new section sits after the `## Wave 1b` section (which holds the `merge_related_issues.py` command) and before `## Wave 1c`, runs `start` as its own Bash call through `<skill base>`, and tells the session to go on whatever it returns and never to open the trial folder.
- The diff of `refs/create.md` is that one added heading and paragraph, so no screen, judge, ruling, question or post instruction changes.
- `uv run pytest tests/skills/test_issue_create_kinds.py tests/skills/test_issue_create_question_scenarios.py tests/skills/test_issue_judge_agents.py tests/skills/test_issue_estimate_constants.py tests/skills/test_issue_protocol.py -v` passes.
- `uv run pytest`, `make lint` and `make verify-sync` pass, and no `.claude/` path is staged.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/create.md:11
