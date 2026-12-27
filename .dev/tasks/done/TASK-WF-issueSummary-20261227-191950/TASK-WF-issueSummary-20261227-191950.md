---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-191950
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1778, part 3 of 3: the planning skill keeps its run folder consistent

Source: ./source.md
Goal: The planning skill fixes the nine findings of part 3, so an interrupted or repeated step leaves the run less finished and never wrong.

## Constraints

- This plan is part 3 of 3 and delivers one pull request. Part 3 is C-0726, C-0823, C-0824, C-0826, C-0827, C-0828, C-0829, C-0862 and C-0863. Parts 1 and 2 merged as pull requests 2032 and 2038.
- The security finding C-0861 stays open and documented; nothing is built for it.
- No sub-issue and no follow-up issue is filed. The pull request refers to the issue with "Refs", never with a closing word.
- Edit under `src/superclaude/` only, then `make sync-dev`. Nothing under `.claude/` is staged. No new dependency; the skill scripts stay standard library only.
- No file format a later step or another skill reads changes its meaning. A run folder made today stays usable; the only step it may have to repeat is `plan-writes`.
- Exit codes keep their meaning.
- The full `make test` is not run locally; the hosted checks are the full gate.

Paths below are under `src/superclaude/skills/sc-iteration-plan-protocol/`; tests are under `tests/skills/iteration_plan/`.

## Phase 1: Interrupted and repeated steps

## Task 1: Unfinish waves before writing, and never mix two pulls

C-0726: in `_refresh` of `scripts/iterplan.py`, call `state.clear_from(ctx.run, 1)` before `snapshot.write_pull`, and end wave 1 again when both `carryover.tsv` and `ongoing.tsv` existed and were rebuilt, whether or not it was ended before (N1). In `pull`, `select`, `assign` and `plan-writes`, clear the verb's own wave and later ones after its checks pass and before its first write (`plan-writes` clears from wave 9, and only when the write plan changes, as today; N2). C-0829: in `write_pull` of `scripts/lib/snapshot.py`, render every table first (a refused row then changes nothing), then remove `snapshot/current`, write the tables, and write `current` last. A pull stopped part way then leaves no current snapshot, which `carryover`, `ongoing` and `prepare` refuse; make `_live` refuse it too (today it only looks for `keys.tsv`). `pull` without `--refresh` recovers. Correct the module text that promises the previous snapshot stays current.

Covers: REQ-1778002

Acceptance criteria:
- A test makes a live read fail inside `pull --refresh` after the snapshot is written: the run resumes at wave 1 and the approval is cleared; a refresh that succeeds, also after a failed one, resumes at wave 2 (N1). The first part fails on the unchanged code.
- A test stops the first write of `pull`, `select`, `assign` and `plan-writes`: the verb's wave is not ended, nor is wave 9 for `plan-writes` (N2).
- After an interrupted pull, `live` refuses.
- A test stops `write_pull` after some tables: `load_current` answers none; a refused row leaves the previous snapshot current and its tables unchanged. It fails on the unchanged code.
- `test_pull_and_refresh.py` and `test_never_overwrite.py` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253

## Task 2: Log the status step and keep judged pairs across a second run

C-0823: `_status` in `scripts/iterplan.py` returns the run it opened in `Result.run`, so the driver writes its line to `record.md`. C-0824: in `_pairs`, save the judgments that `links.judged_before` returns, merged with those saved before, in `plan/kept-judgments.json` (keyed by signature) before the links folder is removed, and use the merged set to fill the new stubs. Only judgments from reports that passed `check links` ever enter the file.

Covers: REQ-1778002

Acceptance criteria:
- A test runs `status` and `status --final` on a run: each adds one line to `record.md`, and the first line stays `Status: complete` after `--final`; it fails on the unchanged code.
- A test runs `pairs`, `check links`, then `pairs` twice: the second stubs still hold every kept judgment; it fails on the unchanged code.
- A changed issue still gets a worker.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253

## Task 3: Refuse glued write flags in the read check

C-0826: in `_validate_api` and `_need_repo_flag` of `scripts/lib/gh.py`, refuse the method, input, field and repository flags also when their value is glued on or they are grouped with another short flag (`-XDELETE`, `-iXPOST`, `-ifq=1`, `-Rother/repo`). The refusal lines that `tests/skills/test_worker_contract.py` quotes stay.

Covers: REQ-1778002

Acceptance criteria:
- A test passes each of those forms to `validate` and gets `E-ITER-REPO-REFUSED`; it fails on the unchanged code.
- Every call the skill makes still passes: `test_gh.py`, `test_approved_guard.py` and the whole iteration plan test folder pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253

## Phase 2: Speed and freshness

## Task 4: Scan each text once, and stop reading pull requests past the iteration

C-0827: in `candidate_pairs` of `scripts/lib/links.py`, collect the keys and `#n` references of each text in one scan and look them up, keeping the same matching rules. C-0828: in `read_pulls` of `scripts/lib/snapshot.py`, read the open pull requests in one paginated call and the closed ones page by page, newest update first, stopping at the first page that is short or whose last update is before the start date, and merge the two by number with the closed copy winning. Teach the fake GitHub of `snapworld.py` the `state`, `page` and `per_page` of these calls and give its pull requests `updated_at`.

Covers: REQ-1778002

Acceptance criteria:
- A test compares the reference pairs for texts with a key, a longer number, a key inside a word, `#n`, `owner/repo#n` and `##n` before and after: the same pairs.
- A test with more than one page of old closed pull requests asks for no page after the first old one, and keeps every open and every recently merged one; it fails on the unchanged code.
- A pull request returned by both calls is kept once.
- `test_checks_cards_buckets_links.py`, `test_blocked_by_read.py` and `test_pull_and_refresh.py` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253

## Task 5: Decide whether the write plan is current by content

C-0863: `plan-writes` in `scripts/iterplan.py` records beside `apply-plan.tsv`, in `apply-plan.inputs.json`, the hash of `plan/map.json`, of `rulings.tsv`, and the name of the newest live read it was built from and the hash of both its files. L4: write the record after `apply-plan.tsv` and `start-left.txt`. `plan_stale` in `scripts/lib/qa.py` compares these with the files and no longer compares change times; a run without the record is stale, so `plan-writes` is run again. Remove the time-keeping lines this makes unused.

Covers: REQ-1778002

Acceptance criteria:
- A test changes only the file times of the map, the rulings and the read: the plan stays current; it changes the content and restores the old time: the plan is stale. It fails on the unchanged code.
- A new live read, a new ruling, a rebuilt map and a missing record are each stale.
- L4: a test changes the inputs and stops `plan-writes` between `apply-plan.tsv` and the record: the plan is stale.
- `test_review_loop.py`, `test_apply.py`, `test_rulings.py` and `test_replay_fixture.py` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253

## Phase 3: One write at a time

## Task 6: Write run files whole, unfinish before rebuilding, and lock the run

Depends on: Task 5

C-0862: add one helper in `scripts/lib/state.py` that writes a file through a temporary file and a rename, and use it for every write into the run folder that replaces a file (in `iterplan.py`, `intake.py`, `live.py`, `cards.py`, `closeout.py`, `qa.py`, `qareads.py`, `apply.py`, `snapshot.py`, `gh.py`); the temporary file ends in `.tmp`, so no folder scan reads one left by a kill. K5: `read_files` in `scripts/lib/handoffs.py` skips `.tmp` files. In `build map`, call `state.clear_from(ctx.run, 7)` before the map is written. L2: in `prepare` of `scripts/lib/qa.py`, call `state.clear_from(run, 9)` after its refusals and before its first write. K1: in `_carryover` of `scripts/iterplan.py`, call `state.clear_from(ctx.run, 1)` before `carryover.tsv` is written, not after. K2: in `_ongoing`, call `state.clear_from(ctx.run, 1)` before `ongoing.tsv` is written, so a stopped write and the count failure both leave wave 1 not ended. K3: in `ruling add`, unfinish the waves the ruling feeds after `rulings.add` (`scripts/lib/rulings.py`) has passed its checks and before it appends the row: `add` takes a callback that it runs between the two, so a refused ruling still moves nothing. L1: run `tables.check_row` on the row before the callback, so a value with a line break or tab is refused before any wave is cleared. K4: in `_apply_links`, outside a dry run, call `state.clear_from(ctx.run, 4)` before `links.apply_links` writes the plan files. L5: in `_pairs`, when no candidate pair is found, call `links.apply_links(ctx.run, {}, False)` after wave 4 is unfinished and before it is ended again (N1). L3: in `approved_run` of `scripts/lib/apply.py`, call `state.clear_from(run, 11)` after the refusals and before the first run-file write; keep the approval. L6: in `_ruling_approve`, call `state.clear_from(run, 10)` after its refusals and before the row is appended to `approvals.tsv`. N2: run `tables.check_row` on the approval row before that clear. In the driver, when `--run` names a folder that holds `state.json`, take an exclusive lock on `.lock` in it inside the error handling, hold it for the whole verb (K6: until the `record.md` line is written) and print one line to the error output while waiting, so two verbs cannot give two rows one id or lose a state change. Where the standard library has no `fcntl`, run without the lock.

Covers: REQ-1778002

Acceptance criteria:
- A test stops a write between the temporary file and the rename: the old file is whole and no temporary file is left behind.
- A test holds the lock and starts a second `ruling add` on the same run: it waits, and the two rows get different ids; it fails on the unchanged code.
- A test makes the map write fail in `build map`: wave 7 is not ended.
- L2: a test runs `prepare qa` after `PLAN.md` changed on a run with a passing review: wave 9 and later are not ended.
- K1: a test stops the write of `carryover.tsv` in `carryover` on a run with later waves ended: wave 1 and every later wave are not ended.
- K2: a test stops the write of `ongoing.tsv` on a run with wave 1 ended, and another makes the row count differ: in both, wave 1 and later are not ended.
- K3: a test stops the append in `ruling add`: the waves the ruling feeds, and later ones, are not ended; a refused ruling appends no row and leaves every wave as it was.
- L1: a test adds a ruling whose value holds a line break on a run with the fed waves ended: it is refused and every wave stays as it was.
- K4: a test stops a plan-file write in `apply links` on a run with wave 4 ended: wave 4 and later are not ended.
- L3: a test repeats `apply --approved` on a run with wave 11 ended and makes it fail: wave 11 is not ended and the approval is kept.
- L5: a test runs `pairs` with no candidate pairs on a run whose link plan files hold rows: `link-dependencies.tsv`, `overlaps.tsv`, `same-owner.tsv` and `connected.tsv` hold no rows, and `questions.tsv` holds the current cards' questions (N1).
- L6: a test stops the append in `ruling approve` on a run with wave 11 ended: wave 10 and later are not ended.
- N2: a test runs `ruling approve` with a `--relayed-by` value that holds a line break on a run with wave 10 ended: it is refused, no row is appended and wave 10 stays ended.
- Files are still created readable by the owner only, and the whole iteration plan test folder passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253

## Phase 4: Record the outcomes

## Task 7: Write the finding outcome list for the pull request

Depends on: Task 6

Write `./artifacts/t7-findings.md`: one line for each of the 24 findings, with the outcomes of parts 1 and 2 as their merged pull requests state them (the pull request body takes these lines and adds the commit id to each line fixed here), C-0861 as "limit documented, stronger tie not built, open", and "fixed" with what changed and the test name for the nine of this part.

Covers: REQ-1778001, REQ-1778003, REQ-1778004, REQ-1778005

Acceptance criteria:
- The file holds exactly one line per C-number for all 24 findings, and no line says a finding moved to a follow-up issue.
- It records that no file was removed, moved or merged.
- `uv run pytest tests/skills -q -k iteration`, `uv run pytest tests/commands -q -k iteration`, `make sync-dev && make verify-sync` and `make lint` all pass, and it records their results.
- It records the `git diff --cached --name-only` check, with a one-line reason for each file outside the allowed files of `./source.md`.
- It states that the pull request is opened with `/sc:pr-submit --monitor 3` against `integration` of `IronbellyOrg/IronClaude` and refers to issue 1778 with "Refs".
