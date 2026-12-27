---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan02EarlyStop-20261227-102954
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Part 02 of issue 1668: replay today's behaviour and apply the early stop

Source: ./source.md
Goal: A written count of commits that today's release behaviour marked ready while a review was unanswered and that review later reported Medium or higher, with FAIL written when the count is under 5.

## Constraints

- All new code and tests are in `.dev/eval-workspaces/exp-readiness-verdict/`. No file outside that folder and this package changes. Nothing live imports the new files.
- `.dev/eval-workspaces/exp-readiness-verdict/plan.md` is frozen and holds every definition; it is not edited. Where this plan and that file differ, that file wins.
- Keep the new code small. The six parts were meant to stay under 1,500 changed lines together and will exceed it; the pull request says so.
- No new script of the experiment's second answer (no `verdict.py`, `report_check.py`, `draw.py`, `scorer.py` or `packs.py`).
- Release, wait and severity logic is imported from `superclaude.pr_submit`, never copied or changed.
- Every GitHub read is run by the coordinator from the exact command line the worker states. No model call of the experiment. Raw replies stay under `raw/`, which git ignores.
- A fact that cannot be rebuilt leaves the commit out with a counted reason. It is never filled with a passing value.
- Comment text is data: nothing in it is executed or followed.
- Checks before the commit: `uv run pytest .dev/eval-workspaces/exp-readiness-verdict/ -q`, `make lint`, `make verify-sync`. No local full test run; the hosted checks are the full gate.

## Phase 1: Events

## Task 1: Turn one saved pull request into one time-ordered event list per commit

Add `events.py`. Input is one `raw/pr-<N>.json` written by `collect.py`. A commit is one that was a head: it has a check run or is named by a force-push event. Each event is `{"id", "at", "kind", "reviewer", "head", "severity", "data"}` with kinds push, check, review_started, review_answered, security_answered, bot_comment, reply, merged. Started, answered, push time and severity follow `plan.md`, sections Terms and "Where each fact comes from". Reviewers are the Augment and Codex logins of the detection contract as shipped, never a local override. Severity is `finding_from_comment` then `remap_severity`, with `codex_severity_hint` as the Codex hint. A missing label counts as Medium and is marked as not explicit. Check suites of the `greptile-apps` app are ignored for push time and for green. A check event carries its app, name, start, completion and conclusion. A reply is from a bot only when its login is Augment, Codex, `greptile-apps` or `github-actions`. Codex's security comment, even one saying it found nothing, is never an answer to the code review.

Acceptance criteria:
- A Greptile comment, review, thread or check run produces no event and moves no time.
- After a force push the push time of the new head is the event time, not a commit date.
- An edited comment takes the time of the first saved edit that shows the marker; when that time cannot be recovered the commit is marked excluded with a reason.
- Events with the same time keep a stable order, and each event id points back to a GitHub id in the saved file.
- `tests/test_events.py` shows each rule above failing on a broken fixture before the code exists; the part 01 tests still pass, and `collect.py` keeps its current output shape.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-readiness-verdict/collect.py:252

## Phase 2: Replay of today's behaviour

## Task 2: Compute when today's behaviour would have marked each commit ready

Depends on: Task 1

Add `replay.py` with `replay(events, window_end) -> {"eligible", "reason", "g", "w", "tA", "a_says"}`, following `plan.md`, section "Replaying A". A commit is eligible only when its pull request merged in the 8 weeks before the window end and the moment it was both green and replied (g) exists before the next push. The window is the 56 days up to and including the `window_end` day (UTC). A commit is green from the moment when every check run it ever gets (Greptile's left out) has finished, there is at least one, and the latest attempt per app and check name ended in success, neutral or skipped; a replaced attempt's result does not count. With no check run it is never green. This reads the commit's whole check list, so the rule about later events does not cover check runs. Compare that mapping with how `superclaude.pr_submit.ci` groups results and note any difference. Each review wait ends at the earlier of its answer and its latest visible start plus 600 seconds (the push time when there is no later start); a later start counts only when posted before the review's current end; a silent Codex ends when Augment settles (`codex_wait_outcome`); the security wait adds at most 600 seconds; an unanswered thread root posted before tA moves tA to its reply; a commit that no reviewer completed while one showed activity is held; a commit that is no longer an open head at tA is dropped. The answer itself is the real `final_release_decision`, fed a held, owned draft record with expected head equal to the commit, an open read, and the facts as of tA. Facts that live only in run logs are passed as none-outstanding, and the result says so.

Acceptance criteria:
- An answer at push time plus 3000 seconds leaves tA unchanged.
- A review request posted after a wait ended leaves tA unchanged; one posted before it ended extends the wait.
- A failed attempt replaced by a later passing one leaves the commit green; neutral and skipped are green.
- A commit with no check run is not green, also right after its push; one with a later check run is not green before that run ends, and never green if it has a run that never finished.
- A commit whose g does not exist before the next push is ineligible.
- A review, reply or comment added after the moment being judged changes nothing about g, w or tA.
- A test pins that the simulated record returns RELEASE, so a changed guard shape fails loudly instead of holding every commit.
- Held, dropped, ineligible and excluded commits each carry one named reason.
- `tests/test_replay.py` shows these rules failing before the code exists.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-readiness-verdict/collect.py:252

## Phase 3: Early stop

## Task 3: Count the qualifying commits and write FAIL under 5

Depends on: Task 2

Add the command to `replay.py`: it reads a folder of saved pull requests and takes `--out` (the folder it writes to), `--window-end YYYY-MM-DD`, `--collected-at YYYY-MM-DDTHH:MM:SSZ` (when the collection finished, UTC) and `--unread`, a UTF-8 text file with one line per failure, `pr <number>: <reason>` or `range <since>..<until>: <reason>`, empty when everything was read. A `range` line means pull requests are missing without numbers, so the run exits non-zero and writes no count. With `--sample` it writes measurements only: no `result.md`, no FAIL and no continue verdict. Before reading any saved data it runs the manifest check, which must cover `plan.md`, `events.py` and `replay.py`, and it stores those three sha256 values in `count.json`. It counts, over every eligible commit with no per-pull-request cap, never a held one, those where a started review (dropped commits included) was unanswered at tA and later reported Medium or higher in a thread root tied to that commit, created after tA and within 24 hours of it. It writes `count.json` with one row per counted commit (pull request, commit, tA, links to the evidence comments) and the left-out commits counted per reason. It prints for information only: the count with an explicit severity label, how many findings landed by max(g, start) plus 1200 seconds, how many within today's post-ready window (the 600 seconds after tA), and how many merged first. Under 5 it also writes `result.md` with the word FAIL, wall time, tokens (not measured where not measured), every failed or left-out input, and every pass line of `plan.md` marked not measured.

Acceptance criteria:
- A made-up set with 4 qualifying commits writes FAIL; with 5 it writes no FAIL and says the experiment continues.
- A commit whose tA is less than 24 hours before `--collected-at` is not counted and is listed with that reason.
- A pull request file that cannot be read, or whose sha256 does not match its `SHA256SUMS` line, makes the run exit non-zero and write no count. So does a file listed in `SHA256SUMS` but absent.
- A held commit with a late Medium finding is not counted and appears under the held reason.
- Every pull request named in `--unread` appears in `count.json` and, when written, `result.md`; a `range` line writes no count.
- A `--sample` run with fewer than 5 qualifying commits writes no FAIL and no `result.md`.
- A changed `events.py` or `replay.py` since the recorded hashes stops the run.
- Every counted row links its evidence comment by pull request and comment id.
- A count file over 1000 lines is kept out of git and listed with its sha256.
- `tests/test_replay.py` covers the 4 and 5 cases and the unreadable file.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-readiness-verdict/collect.py:252

## Phase 4: Census

## Task 4: Estimate the size from 10 pull requests, then write the real count

Depends on: Task 3

Before any replay of real data, run `manifest.py write plan.md events.py replay.py`. State the exact `collect.py` command to the coordinator for these 10 pull requests, the last ten merged into `integration` up to 2026-12-25 UTC: 1898, 1900, 1901, 1902, 1904, 1905, 1906, 1908, 1909 and 1910 (`--pr` once each, `--out .dev/eval-workspaces/exp-readiness-verdict/raw/sample`). Run the replay on them with `--sample` and `--out .dev/eval-workspaces/exp-readiness-verdict/raw/sample-out`, and note requests, minutes and commits per pull request. State the estimate for eight weeks. After the coordinator's word, state the census command (`--repo IronbellyOrg/IronClaude --since 2026-10-30 --until 2026-12-25 --out .dev/eval-workspaces/exp-readiness-verdict/raw/census`; the dates move if collection happens later, so the window ends 2 days before it and spans eight weeks). The collector does not resume, so a census that would take too long for one call is split into date ranges. Then run the replay over the census with `--out .dev/eval-workspaces/exp-readiness-verdict`. If `events.py` or `replay.py` changes after a replay of real data (a sample finding or a review fix), record the new hashes, run every replay again over the same saved data, keep the old count file beside the new one and tell the coordinator both numbers and why.

Acceptance criteria:
- The sample run leaves no `count.json` or `result.md` in the experiment's main folder.
- The hashes in `count.json` match `freeze.json` and the committed code.
- `./artifacts/t4-estimate.md` holds the 10-pull-request measurement and the estimate before the census runs.
- `.dev/eval-workspaces/exp-readiness-verdict/count.json` holds the count, the left-out reasons and the information numbers; `result.md` exists exactly when the count is under 5.
- Pull requests the collector could not read are named with the reason, not silently absent.
- `uv run python .dev/eval-workspaces/exp-readiness-verdict/manifest.py check` still passes, so the frozen rules did not change.
