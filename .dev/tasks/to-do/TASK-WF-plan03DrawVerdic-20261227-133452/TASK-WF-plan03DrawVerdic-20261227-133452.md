---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan03DrawVerdic-20261227-133452
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Draw the 40 cases, then write the verdict script (issue 1668, part 03)

Source: ./source.md
Goal: a repeatable draw of 40 commits with its feasibility print, and a read-only script that answers "passed", "checking" or "action required" from saved events.

## Constraints

- All code is under `.dev/eval-workspaces/exp-readiness-verdict/`. No installed or live file changes.
- The frozen rules in `plan.md` there are never edited. `events.py`, `replay.py`, `collect.py` and `manifest.py` are imported, not changed. A needed change to `events.py` or `replay.py` stops the run and goes to the coordinator, because it means replaying the census.
- No GitHub read, no model call, no helper worker, no Opus, no GLM. The draw reads only the saved data under `raw/census`.
- Window end 2026-12-25 and collection time 2026-12-27T12:17:35Z, as in the part 02 count.
- F0 is commit `aeb9b1f3de0decf6e394ff928407c55fbae5f6db`, the only commit that wrote `plan.md`.
- Generated files over 1000 lines stay out of git and are listed with sha256.
- The 1500-line budget for all six parts is already exceeded; the pull request says so.
- Readings of the frozen rules that this plan fixes (the coordinator approves them with the plan):
  "a review arriving after tA" is a reviewer answer, security answer or thread root on the commit dated after tA and within 24 hours of it, severity not read.
  "A-wrong" is printed two ways: a Medium-or-higher thread root on the commit in that window from any reviewer, and only from a reviewer still unanswered at tA (the early-stop rule). The first is used for the under-5 check.
  B reads automatic starts as the frozen rules date them (at the push), although a live script would learn of them only later. This helps B and is labelled in the result.
  B answers "action required" for any unreplied Medium-or-higher thread root it can see, also before g; before g that answer is not kept, so a later reply can change it.
  The order key is the plain text joined with nothing between: the F0 commit id, `IronbellyOrg/IronClaude`, the pull request number, the commit id.
- A limit the pull request states: B can pass before it sees a first review request posted after g, while the replay of A sees every request.

## Phase 1: Eligible list

## Task 1: List the eligible commits and freeze it

Add `draw.py` with a subcommand `eligible RAW --out DIR` that loads pull requests with `replay.load`, builds records with `events.commits` (dropping each pull request's `missingCommits`), and keeps a commit when `replay.replay` says eligible and its tA is at least 24 hours before the collection time. It writes one line per commit, sorted, to `draw/eligible.txt`, and the sha256 of `RAW/SHA256SUMS` to `draw/raw.sha256`. Write and test the `cases` subcommand of Task 2 on made-up data in this task too, so `draw.py` is complete before it is hashed. Run only `eligible` on the real data, then record F1 with `manifest.py write plan.md events.py replay.py draw.py draw/eligible.txt draw/raw.sha256` and commit it locally before any real draw is run. If `draw/eligible.txt` is over 1000 lines, stop and tell the coordinator.

Acceptance criteria:
- A test on made-up pull requests in `tests/test_draw.py` fails before the code exists, then shows that a held, dropped, too-recent or missing commit is not listed.
- `draw.py` refuses to run when `replay.recorded_hashes` fails.
- `replay.py RAW` still runs with the larger manifest (its hash check accepts extra files).

## Phase 2: The draw and the feasibility print

## Task 2: Draw the 40, list the never-answered reviews, print the check

Depends on: Task 1

Run `draw.py cases RAW --out DIR`, built in Task 1. It refuses when any recorded file differs from its hash, or the sha256 of `RAW/SHA256SUMS` differs from `draw/raw.sha256`. Order by the sha256 of the order key in Constraints. Take in that order the first 10 with a review arriving after tA, then fill to 40 in the same order, never more than 2 per pull request. Commits of pull requests 1596, 1601 and 1607 are kept out of the 40 and listed as extra rows. List apart every started code review with no answer within 24 hours of its start, over all commits in the window, held ones included, whose 24 hours ended before the collection time, leaving out records whose answer time cannot be recovered. Write `draw/cases.json`, then print both A-wrong counts and the late-review count inside the 40.

Acceptance criteria:
- Tests show: two runs give the same bytes; changing every severity changes no listed case; the cap of 2 holds; late-review commits that sort last are still picked first, up to 10; extra rows are not among the 40; a held commit with an unanswered review is on the never-answered list.
- Fewer than 10 late reviews available gives all of them and says so, not an error.
- On the real data a second run gives the same file. The counts are written to `./artifacts/t2-draw.md`.
- If A-wrong is under 5 or late reviews are under 10, the coordinator is told the pass rule cannot be met as written, and Task 3 starts only on their word.

## Phase 3: The script

## Task 3: Write B as `verdict.py`

Depends on: Task 2

Add `verdict(events, at)` returning `{"answer", "open", "head"}`, following "How B answers" in `plan.md`. It is pure: no file, clock or network. The head is that of the latest push dated at or before `at`. A check run started by `at` but finished later counts as still running (the saved event is dated at completion, so the start time must be read from its data). It walks from g and keeps the first "passed" or "action required" for that head; a check run that starts after that moment reopens the walk. A silent review passes at max(g, latest visible start) plus 1200 seconds and is named; a missing security answer likewise. An answer exactly at a limit counts first. An unreplied thread root below Medium gives "checking"; Medium or higher gives "action required".

Acceptance criteria:
- `tests/test_verdict.py` is written first and fails, then passes for each failing-first test in `./source.md`, on made-up events only.
- Cutting the history as a live read at `at` would (later events dropped; check runs already started kept, with finish time and result blank) never changes the answer, tested at each event time of the made-up histories.
- Tests show: a check restarted after "passed" gives "checking"; an unreplied Medium thread posted before checks finish gives "action required"; `open` lists every open item of a history that has a silent review, a missing security answer and an unreplied thread.
- A new-push test joins the records of two commits without counting a thread twice.
- B never passes before the tA that `replay.replay` gives for the same made-up history.
- A test shows `verdict.py` imports no network or subprocess module, and a search shows nothing under `src/` imports it.

## Phase 4: Record and publish

## Task 4: Record the hashes, run the gates, open the pull request

Depends on: Task 3

Add `verdict.py` to the manifest, keeping the F1 entries unchanged. Run the experiment tests, `make lint`, `make verify-sync` and the evidence check. The full test run is the hosted checks, by the coordinator's order. Open the pull request with `/sc:pr-submit --monitor 3` and the line `Refs IronbellyOrg/IronClaude#1668 (part 03)`.

Acceptance criteria:
- `manifest.py check` passes and the experiment tests pass, recorded in `./artifacts/t4-tests.md`.
- The pull request states the line budget, the readings above, and that three of the 8 early-stop commits depend on one reading of the frozen rules.
- If the launch guard refuses the push, the commit id goes to the coordinator.
