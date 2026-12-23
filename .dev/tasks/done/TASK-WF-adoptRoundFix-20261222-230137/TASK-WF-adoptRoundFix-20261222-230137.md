---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-adoptRoundFix-20261222-230137
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Add a round to the issue-pipeline adoption row (issue 1626), revised after review

Source: ./source.md
Goal: A second round of the same stage on one issue can be started after the first round is settled, through `adopt-create`, while a second start of the same round is still refused (`uncertain-launch` while the round is only `reserved`, `already-started` once it is `started`); existing round-1 rows read as before; the coordinator contract and the claim text say how a round is opened and settled.

## Constraints

- Edit only the files named in the tasks. Do not edit `src/superclaude/cli/issue_pipeline/handoff.py`, `release.py`, `claim_status.py`, `approval_line.py`, the watcher's `src/superclaude/cli/issue_watch/record.py`, or the body of `record_create`. No revoke-on-settle, no `round` field on the `adopted` row of `discover`, no round cap, no use of `claimed_at`, and no check that every earlier round is settled (that state is unreachable without a hand edit).
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and `make verify-sync`; stage no file from the dot-claude mirror folder. No new text inside an installed primitive may tell an agent to read a path that starts with `src/superclaude/`.
- Never run `issue-pipeline adopt-*`, `record-*`, `release-worker` or `handoff-create`/`handoff-mark` against the live records under `~/.local/state/superclaude/issue-pipeline`; every test uses a temporary folder (`tmp_path`).
- A launch guard refuses any command line that names the approval-record module file. Run pytest on whole folders only, with `-k` filters, for example `uv run pytest tests/issue_pipeline -q -k "round or settled"` and `uv run pytest tests/skills -q -k "worker_contract or issue_protocol or handoff_agreement"`.
- Red and green logs: tasks that add behaviour write their new tests first, run them before the code change and save that failing output as `./artifacts/t<N>-red.log`; after the change they save the passing output as `./artifacts/t<N>-green.log`. The tasks that only add guard tests for behaviour that already exists when they run (the concurrency task, the crash task, the stage-status vocabulary task, the second-round task and the pending-list task) are green-only: they save only `./artifacts/t<N>-green.log`, because their setup needs the settle transition and the round helpers, so a run on the base tree fails at setup (the move guard `approval_record.py:279-280`, the validity check `approval_record.py:192`), not at the behaviour. The red and green logs of the CLI task are the runtime-entrypoint witness for the closure row: before that task `--state settled` is not a legal choice (`cli.py:130`) and `adopt-create` takes no `--round` (`cli.py:117-123`).
- The troubleshoot status was partial and the hardening closure verdict is blocked (no fix had been run). The independent review of the built change (closure row HC5) is run by the executor's final review and recorded afterwards; it is not a task here.
- The pull request for this work names issue 1626 with `Refs` only.

## Phase 1: Round storage in the approval helper

## Task 1: Add the `settled` state and the round-aware row check to `approval_record.py`

Edit `src/superclaude/cli/issue_pipeline/approval_record.py`. Add `settled` to `ADOPTION_STATES` (line 44). Change the validity predicate in `_row_is_valid` (line 196) to `(state in ("started", "settled")) == (dispatch is not None) or state == "uncertain"`. Give `_read_row` and `_row_is_valid` a keyword-only parameter for the file's round, default none and ignored for approval rows, because approval callers pass `plan_hash` positionally (`approval_record.py:345`, `:561`, `:377-383`): the exact key check at line 184 accepts `_ADOPTION_KEYS` for round 1 (so a `round` key there, including `round: 1`, is `row-invalid`) and `_ADOPTION_KEYS | {"round"}` for a round N file, where `type(row["round"]) is int` and `row["round"] == N` (so `round: 1`, `True` and `"2"` in a `.rN` file are `row-invalid`). `record_create` (line 337) keeps reading only the round-1 path through `_adoption_path` and is not edited otherwise. Update the module docstring: add `settled` to its list of adoption states, say the row is keyed by issue, stage and round, and reword "settled by a person" for an `uncertain` row (lines 9 and 10) to "resolved by a person" so `settled` has one meaning. Add a small test helper that writes an adoption row of any state and round directly with `_write_row` (line 225), for the tasks that need a `settled` row before the public settle exists. Add the new tests first to `tests/issue_pipeline/test_approval_record.py`; they call the private helpers `_read_row` and `_row_is_valid` with a round argument directly, because no public function reads a `.rN` file yet.

Acceptance criteria:
- `ADOPTION_STATES` is `("reserved", "started", "uncertain", "settled")` and a hand-written `settled` row with a valid Dispatch id is accepted by `adopt_show`, while a `settled` row with no Dispatch id is `row-invalid`.
- A legacy round-1 row with exactly the 7 existing keys still reads as before (the pinned assertions of `test_adoption_reserve_start_and_uncertain_paths`, `test_started_needs_a_valid_dispatch_id` and `test_a_structurally_damaged_adoption_row_is_a_closed_refusal` in `tests/issue_pipeline/test_approval_record.py` stay green, including the `already-started` assertion near line 164).
- New tests in `tests/issue_pipeline/test_approval_record.py` call `_read_row` and `_row_is_valid` with a round argument and show: a round-1 file carrying a `round` key (including 1) is `row-invalid`; a `.r2` file with `round` equal to 2 is valid; `.r2` files with `round` 1, `True`, `"2"` or a missing key are `row-invalid`; the approval-row tests that pass `plan_hash` positionally stay green; `record_create` still works when the latest adoption row is `settled`.
- The test helper that writes an adoption row of any state and round exists, is named in the task's body and is used by Tasks 2, 3 and 10.
- The red log `./artifacts/t1-red.log` shows the new tests failing before the change and `./artifacts/t1-green.log` shows `uv run pytest tests/issue_pipeline -q` passing after it.
- Callers that must keep working: `adopt_create` (line 235), `adopt_mark` (line 268), `adopt_show` (line 301) and `record_create` (line 337), all in the same file.

## Task 2: Add the round lookup helper `_rounds` to `approval_record.py`

Depends on: Task 1

Edit `src/superclaude/cli/issue_pipeline/approval_record.py`. Add a private helper `_rounds(directory, issue, stage)` used by `adopt_create`, `adopt_show` and `adopt_mark`, called only under the existing lock or in a read-only path. It makes one `os.scandir` of the folder and matches names with `re.fullmatch(rf"adoption-{issue}-{re.escape(stage)}\.r(?:[2-9]|[1-9][0-9]+)\.json")` with no cap on N. The matched set must be exactly the rounds 2 to max, checked by count and minimum (not by building a range); a gap, an orphan (for example r3 with no r2), a `.rN` file with no round-1 file, a symlink, a directory, a dangling symlink, a malformed file, a round file that vanishes between the scan and the read (`_read_row` returns `None` for a missing file, `approval_record.py:211-213`, so the helper maps `None` to `row-invalid`) or an `OSError` from the scan or an `lstat` is `row-invalid`, except that a missing approvals folder still gives `no-row` as today (`approval_record.py:305-306`, `tests/issue_pipeline/test_approval_record.py:67-71`). Names ending `.tmp`, and the names `.r1`, `.r02` and `.bak` variants, do not match and are ignored. No row means no round-1 file and no `.rN` file. The helper returns the validated set and the rows, read through the existing `_read_row` with the file's round, and is wired into `adopt_show` in this task so the public reader exercises it. Add the new tests first to `tests/issue_pipeline/test_approval_record.py`; they build their folders with the test helper of Task 1.

Acceptance criteria:
- Tests show `row-invalid` through `adopt_show` for each of: a gap (r2 deleted, r3 left), an orphan r3, a `.r2` file with no round-1 file, a directory named like a round file, a dangling symlink, a symlink to a real file, a damaged round file; and show that leftover `.tmp`, `.r1`, `.r02` and `.bak` names are ignored.
- Every damaged-history case also asserts that the folder listing (`sorted(os.listdir(d))`) is the same before and after the call, so no next-round file and no stray file was written.
- A test shows that an `OSError` raised by the scan (monkeypatched) is `row-invalid` and does not escape as a traceback, and a test monkeypatches `_read_row` to return `None` for a name the scan found and sees `row-invalid`.
- A test shows that a missing approvals folder still gives `no-row`.
- Name-collision tests: the stage `plan.r2` is refused `bad-stage` (it already passes today because `_STAGE` at `approval_record.py:39` rejects a dot, so it is a pin and not a red case), and round 1 of stage `plan-r2` is independent of round 2 of stage `plan`.
- A directory holding only a `.r2` file is `row-invalid`; a round-1-only directory behaves exactly as today.
- A test with rounds 2 to 10 present shows the latest round is 10, by number and not by string order (P2-2).
- A test with `.r10` present but no `.r9` shows `row-invalid` through `adopt_show`, with the folder listing unchanged (P2-2).
- Red and green logs `./artifacts/t2-red.log` and `./artifacts/t2-green.log` exist.

## Task 3: Add the settle transition and the round argument to `adopt_mark` in `approval_record.py`

Depends on: Task 2

Edit `src/superclaude/cli/issue_pipeline/approval_record.py`. Change `adopt_mark` to `adopt_mark(directory, issue, stage, state, dispatch_id=None, now=None, *, round=None)`; it targets the latest round unless `round` is given. Three places change, not one: the early state check that today rejects any state outside `("started", "uncertain")` with `bad-move` before it reads a row (`approval_record.py:279-280`) must accept `settled`; the Dispatch id shape check that today runs only `if state == "started"` (`:281-282`) must also run for `settled`; and the legal-move table (lines 287 to 292) gains `("started", "settled")`. Check order for a call: state value, then the Dispatch id shape (a settle with no or a malformed id gives `bad-dispatch-id` before any row is read), then an explicit `round` that is not an int or is below 1 gives `bad-round`, then no row gives `no-row` as today, then an explicit round above the latest gives `bad-round`, then the row's own rules. The settle move: `started` with the same id moves to `settled` (result `marked`); `settled` with the same id returns `{"result": "already", "row": row}` and writes nothing (this branch runs before the legal-move check); `settled` or `started` with a different id gives `bad-dispatch-id`; `reserved` and `uncertain` give `bad-move`. The result carries a top-level `round`. Add the new tests first to `tests/issue_pipeline/test_approval_record.py`; tests that need round files beyond round 1 write them with the helper of Task 1.

Acceptance criteria:
- Tests show: a wrong id gives `bad-dispatch-id`; a settle with no id on a `reserved` row gives `bad-dispatch-id` (the id check runs first) and with a valid id gives `bad-move`; `reserved` and `uncertain` give `bad-move`; no row gives `no-row`; a level-none settle path (reserve, start, settle, with no handoff) works.
- Tests show `adopt_mark` with an explicit `round` of 0, -1, `True`, `"2"` gives `bad-round`, an explicit `round` of 3 with only round 1 present gives `bad-round`, and an explicit round on an empty folder gives `bad-round` for a bad type and `no-row` for a valid round of 1 (the order stated in the body).
- A settle repeat gives `already` and writes nothing: the repeat call passes a later `now` than the first settle and the test asserts that the file's inode, `st_mtime_ns` and bytes are unchanged (the clock is second-resolution, `approval_record.py:57-58`, and writes go through a temp file plus `os.replace`, `src/superclaude/cli/swarm/atomic.py:22-32`, so a rewrite always makes a new inode).
- Tests show (V2-2) that the `marked` result of `adopt_mark` carries a top-level `round` equal to the round it changed (1 when round 1 is settled with no other file, 2 when round 2 is started and then settled by default, 1 for an explicit `round=1` while round 2 exists), and that the `already` result of the settle repeat carries the same `round`.
- An explicit `round=1` targets the settled round 1 and the default targets the latest round, using hand-written round files.
- `record_create` still works against a `settled` latest row (pins the open behaviour); the existing `test_record_mark_allows_only_forward_moves_and_revoke` and the other approval-row tests stay green.
- Red and green logs `./artifacts/t3-red.log` and `./artifacts/t3-green.log` exist.

## Task 4: Make `adopt_show` and `adopt_create` round-aware in `approval_record.py`

Depends on: Task 3

Edit `src/superclaude/cli/issue_pipeline/approval_record.py`. `adopt_show(directory, issue, stage)` keeps its three positional parameters (tests spy on that shape in `tests/issue_pipeline/test_discover.py` near lines 398 to 403 and 435 to 446) and returns the latest row. Change `adopt_create` to `adopt_create(directory, issue, stage, now=None, *, round=None)` with these rules. Default call: no row creates round 1; a latest row that is not `settled` refuses with today's words (`already-started` for `started`, `uncertain-launch` for `reserved` and `uncertain`); a `settled` latest row creates the next round in `adoption-<issue>-<stage>.r<N>.json` with `round` equal to N. Explicit `round=N`: `type(round) is int` else `bad-round`; if row N exists refuse by its state (`settled` and `started` give `already-started`; `reserved` and `uncertain` give `uncertain-launch`); otherwise N below 1 or above latest+1 gives `bad-round` (with no row at all, anything but 1 gives `bad-round`); otherwise a latest row that is not `settled` gives `round-unsettled`; otherwise create round N. `bad-round` and `round-unsettled` are refusal words of this module only. The result carries a top-level `round`. Update the docstring of `adopt_create` (lines 238 to 243) to say the reservation is per issue, stage and round. Pin by test the word for an explicit round beyond the latest. Add the new tests first to `tests/issue_pipeline/test_approval_record.py`; they settle round 1 through the public `adopt_mark` of Task 3.

Acceptance criteria:
- Tests show: round 2 is created after round 1 is `started` then `settled` through `adopt_mark` (file `adoption-5-plan.r2.json`, `row["round"] == 2`, result `round` equal to 2); the same round twice gives `already-started` for a `started` row and `uncertain-launch` for a `reserved` row; an explicit `round=2` while round 1 is `reserved`, `uncertain` or `started` gives `round-unsettled`; `bad-round` for 0, -1, `True`, `"2"`, a gap, and 2 with no row.
- A test shows (V2-1) that an explicit `round=1` on a pair whose round 1 is `settled` and round 2 is absent is refused `already-started` and `sorted(os.listdir(d))` is unchanged (no round-2 file), while the default call on the same pair creates round 2; that with round 2 present and `settled`, an explicit `round=2` is refused `already-started` and no round-3 file appears; and that an explicit `round=2` on a pair whose round 1 is `settled` and round 2 is absent creates round 2.
- A test shows that after the round-2 reserve a second default `adopt_create` is refused `uncertain-launch`, and that after `adopt_mark` `started` with a Dispatch id (which targets round 2 by default) a further `adopt_create` is refused `already-started`.
- A sequential repeated default `adopt_create` on a `settled` pair opens the next round (documented behaviour, one test pins it).
- `adopt_show` returns the latest round's row and a round-1-only directory behaves as today; the spy tests in `tests/issue_pipeline/test_discover.py` stay green.
- Damaged-history cases that call `adopt_create` assert the folder listing is unchanged (no round-3 file).
- Red and green logs `./artifacts/t4-red.log` and `./artifacts/t4-green.log` exist.
- Dependents kept working: the callers `adopt_create_command` (`src/superclaude/cli/issue_pipeline/cli.py` line 123), `_row_facts` (cli.py line 714) and `_classify` (`src/superclaude/cli/issue_pipeline/discover.py` line 169) still pass their existing arguments.

## Phase 2: Command line

## Task 5: Add `--round` and the `settled` choice to the `adopt-create` and `adopt-mark` verbs in `cli.py`

Depends on: Task 4

Edit `src/superclaude/cli/issue_pipeline/cli.py`. Add an optional `--round` option (`click.IntRange(min=1)`, default none) to `adopt-create` (`adopt_create_command`, line 121) and to `adopt-mark` (`adopt_mark_command`, line 132), pass it to `approval_record.adopt_create` and `approval_record.adopt_mark` as the keyword `round`, and add `settled` to the `--state` choice of `adopt-mark` (line 130). Update the `--dispatch-id` help text ("Required for `started`", line 131) and the command docstring (line 135) to include `settled`. There is no `adopt-show` verb. `_row_facts` (line 707) is not changed. Add the new tests first, as CLI-runner cases in `tests/issue_pipeline/test_approval_record.py` that use a temporary approvals folder. This task is the runtime-entrypoint replay of the closure row: after the green run, copy `./artifacts/t5-red.log` and `./artifacts/t5-green.log` to `.dev/issues/1626/t5-red.log` and `.dev/issues/1626/t5-green.log`.

Acceptance criteria:
- A CLI-runner test shows `adopt-create` prints `round` 1 on the first call, `adopt-mark --state started --dispatch-id <id>` then `adopt-mark --state settled --dispatch-id <id>` succeed, and a second `adopt-create` prints `round` 2 with result `created`. The test also parses the JSON printed by `adopt-mark --state started` and `adopt-mark --state settled` and asserts `round` is 1 for round 1 and 2 for round 2 (and for the repeat settle's `already` output), not only the exit status (V2-2).
- A CLI-runner test shows `--round 0` is a usage error, `--round 3` with only round 1 settled exits with the closed word `refused:bad-round` for `adopt-create`, and `adopt-mark --round 3` with only round 1 present exits `refused:bad-round`.
- The `--dispatch-id` help text and the command docstring name `settled`.
- Existing CLI tests in `tests/issue_pipeline/test_approval_record.py`, `tests/issue_pipeline/test_publish_ok.py` (`test_existing_verbs_are_untouched`) and `tests/issue_pipeline/test_stage_status.py` stay green.
- Red and green logs `./artifacts/t5-red.log` and `./artifacts/t5-green.log` exist, and both are copied to `.dev/issues/1626/`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/issue_pipeline/cli.py:121

## Task 6: Add `settled` to the stage-status vocabulary test in `test_stage_status.py`

Depends on: Task 5

Edit `tests/issue_pipeline/test_stage_status.py`. Add `"settled"` to `VOCAB` (lines 70 to 98, asserted near line 371) and add a test that a `settled` latest adoption row prints through `stage-status` as `adoption_state: settled` (the verb reads through `adopt_show` in `_row_facts`, `src/superclaude/cli/issue_pipeline/cli.py` line 714, which needs no source change). This task is green-only (see the constraints): the product code already exists when it runs.

Acceptance criteria:
- `tests/issue_pipeline/test_stage_status.py` holds the `settled` entry in `VOCAB` and a test that creates a round, starts it, settles it, runs `stage-status` through the CLI runner and sees `settled`.
- `test_label_and_comment_make_one_key_and_one_row` in the same file stays green.
- Green log `./artifacts/t6-green.log` exists (green-only, no red run).

## Phase 3: Race and crash tests

## Task 7: Add concurrency tests for round 2 in `test_approval_concurrency.py`

Depends on: Task 4

Edit `tests/issue_pipeline/test_approval_concurrency.py`. Add tests: six forked default `adopt_create` calls after round 1 is `settled` give exactly one `created` and five closed refusals of any word (the loser can get `uncertain-launch` or `lock-held`, so the assertion does not name one word; reuse the `_adopt_worker` pattern at line 38). For the two-creator case, hold the `FileStore` lock in the test process while one creator runs so that `lock-held` is certain, or accept `lock-held` or `uncertain-launch` for the loser; `_run` always forks 6 processes (`:49`), so this case does not reuse it as written. Keep the existing exact-count assertion near line 77 (`len(list(d.glob("adoption-*.json"))) == 1`) valid for round-1 cases; the glob also matches `.r2.json`, so the round-2 cases assert a count of 2. This task is green-only.

Acceptance criteria:
- The new tests pass and the existing `test_concurrent_adopt_create_has_one_reserved_winner` and `test_concurrent_record_create_makes_one_row_and_one_winner` stay green.
- The round-2 cases assert exactly two adoption files after one winner.
- Green log `./artifacts/t7-green.log` exists (green-only, no red run).

## Task 8: Add the crash test for round 2 in `test_approval_crash.py`

Depends on: Task 4

Edit `tests/issue_pipeline/test_approval_crash.py`. Add a test that kills the creating process after the round-2 reserve and shows the retry gives `uncertain-launch` and never creates a round 3. Keep the exact-count assertion near line 86 valid for round-1 cases. This task is green-only.

Acceptance criteria:
- The new crash test passes, `test_a_kill_between_worker_start_and_adopt_mark_blocks_a_second_start` and `test_a_killed_record_create_is_on_disk_as_recorded` stay green.
- After the retry the folder holds the round-1 file and the `.r2` file only.
- Green log `./artifacts/t8-green.log` exists (green-only, no red run).

## Task 9: Add the second-round and criterion-3 tests in `test_start_fault.py`

Depends on: Task 5

Edit `tests/issue_pipeline/test_start_fault.py`. Add a test that walks the first handoff record the whole chain to `settled` (`start-reserved`, `coordinator-agent-started`, `cleaned-up`, `settled`, `src/superclaude/cli/issue_pipeline/handoff.py` lines 449 to 454 and 487 to 488; the fixture outcome `ready` cannot settle directly, `handoff.py:483-484`, and the existing helper `_reach_lost_reply` stops at `start-reserved`, `tests/issue_pipeline/test_start_fault.py:66-90`), settles the adoption row, creates a second handoff record with `handoff.create` using a different `claim.started_at` (the handoff id hashes it, `handoff.py:113-118` and `:208`, and a second `create` with the same fields returns `already`, `:432-433`; it is refused `handoff-open` while an older record is open, `:434-435`), and shows `adopt_create` returns `created` for round 2 and the folder lists the round-1 file, the `.r2` file and `lock`. Add a CLI-runner test of the same path through the real `adopt-create` verb. This task is green-only (the CLI task is the runtime-entrypoint witness). All tests use temporary folders.

Acceptance criteria:
- Both new tests pass; `test_a_lost_worker_start_reply_blocks_a_second_start` and `test_recovery_after_a_lost_reply_finds_the_dispatch_and_starts_nothing` stay green.
- The CLI-runner test starts from a settled round 1 and ends with a `created` round 2; an immediate second `adopt-create` of round 2 is refused `uncertain-launch`; after `adopt-mark --state started` with a Dispatch id, a further `adopt-create` is refused `already-started`.
- The first handoff walks the whole chain to `settled` and the second record has a different `claim.started_at`.
- Green log `./artifacts/t9-green.log` exists (green-only, no red run).

## Phase 4: Discover rule

## Task 10: Add rule D1 to `_classify` in `discover.py` with tests in `test_discover.py`

Depends on: Task 4

Edit `src/superclaude/cli/issue_pipeline/discover.py`. In `_classify` (line 150), after `adopt_show` returns a row at line 169: when `row["state"] == "settled"` and both `issue-summary.md` and `next-steps.md` come back `ok` from `claim_file` (lines 65 to 88) with `os.lstat(path).st_mtime_ns` strictly greater than `(calendar.timegm(time.strptime(row["created_at"], "%Y-%m-%dT%H:%M:%SZ")) + 1) * 10**9`, return `unadopted` with the existing field set and `ready: true`; otherwise return the existing `adopted` row. An `OSError` on the second `lstat`, or a `created_at` that does not parse, leaves the claim `adopted`. Put the comparison in a small private helper taking the working folder, the issue and `created_at`. Do not use `claimed_at`, `datetime.replace` (a forbidden call name, `tests/issue_pipeline/test_discover.py` lines 622 to 641, which also forbids `str.replace` and other call names there) or any lock or write; add `lstat` mtimes to the module docstring's list of what is read, and state the one-clock limit in the module docstring: the rule compares claim file times with the coordinator's `created_at` stamp, so a coordinator clock behind the filesystem clock makes original claim files read as a later claim (the plan has no Risks section, so the docstring is the home of this limit). Write the tests first in `tests/issue_pipeline/test_discover.py`, with `os.utime` on the claim files; tests build settled rows through the public `adopt_mark` of Task 3.

Acceptance criteria:
- Tests show: both files newer than `created_at` plus one second gives `unadopted` with `ready: true` (the `os.utime` case); one new and one old file stays `adopted`; both older stays `adopted`; a file exactly at `created_at` plus one second stays `adopted` (strict); a re-claim made while round 1 still ran (settle later than the re-claim) gives `unadopted`; a second `lstat` `OSError` stays `adopted`; an unparseable `created_at` stays `adopted`.
- A test pins the one-clock behaviour: with a `created_at` ahead of the claim files' times by more than one second the claim stays `adopted`, and with the coordinator clock behind (claim files newer than a `created_at` that predates them by more than a second) it reads `unadopted`, and the module docstring states this limit.
- The pinned `adopted` row in `test_each_adoption_state_is_adopted_and_not_listed` (test_discover.py near lines 207 to 216) is unchanged for the other states, and the AST read-only test (lines 622 to 662) stays green.
- `_classify` still has the callers `claims` (line 201) and the `pending-list` verb (`pending_list_command` in `src/superclaude/cli/issue_pipeline/cli.py` line 1058) unchanged.
- Red and green logs `./artifacts/t10-red.log` and `./artifacts/t10-green.log` exist.
- Start state: none, reads no runtime id at start: src/superclaude/cli/issue_pipeline/discover.py:169

## Task 11: Pin the `pending-list` output with a settled pair in `test_pending_list_cli.py`

Depends on: Task 10

Edit `tests/issue_pipeline/test_pending_list_cli.py`. Add a test that a level-none claim with a `settled` row and both claim files newer is listed `unadopted` with `ready` true through the real `pending-list` verb, that the `adopted` row key set pinned near lines 47 to 55 is unchanged, and that the verb stays read-only (extend the check of `test_the_verb_is_read_only_through_the_real_cli`). The test of the older-files case passes the verb's `--all` flag, because adopted rows are only listed with it (`src/superclaude/cli/issue_pipeline/discover.py:419-421`, `cli.py:1053-1054`). Uses temporary folders and `os.utime`. This task is green-only.

Acceptance criteria:
- The new test passes and all existing tests of `tests/issue_pipeline/test_pending_list_cli.py` stay green.
- The output of a settled pair with older claim files, read with `--all`, still lists the claim under `adopted` with `state` `settled`.
- Green log `./artifacts/t11-green.log` exists (green-only, no red run).

## Phase 5: Contract text and claim pointers

## Task 12: Rewrite H4, H6 and H9 in `WORKER-CONTRACT.md` with tests

Depends on: Task 4

Edit `src/superclaude/core/WORKER-CONTRACT.md` after re-reading lines 449 to 495. H4 (line 460): "or an adoption row for it exists" becomes "or a not-yet-`settled` adoption row for it exists"; the H4 sentence that restates the settlement ("that is `handoff-mark --to settled` when `complete` ran or the worktree is gone") becomes "`adopt-mark --state settled`, then `handoff-mark --to settled`", kept under the conditions of H10 (V1-1); H4 gets no `adopt-create` text (pinned by `tests/skills/test_issue_handoff_agreement.py` near lines 105 to 108, which forbids `adopt-create` in H1, H2, H4 and H5 and `full-submit` in H6). H6 (line 462): replace "The adoption row is keyed by issue and stage only and nothing retires it ... (this feature does not change that key)" with the round rule: the key is issue, stage and round; a new attempt after a `settled` round opens the next round; `round-unsettled` and `bad-round` (reachable only by hand with `--round`; H6 passes none) are reported to a person, start nothing and leave the handoff unchanged; when `adopt-create` returns `already-started` for a new handoff whose earlier handoff is `settled` and `worker-list` shows the row's Dispatch finished, settle the row (H10 command, with the Dispatch id from the source Task 13 names, P2-1) and retry `adopt-create` once; and say what the coordinator does when H4 diverts that retry, in two cases (V1-1). Case 1: the earlier round's row is still `started` and its old worker terminal is still open with `worker-list` showing the row's Dispatch; H4 sends the new handoff to H9, which has no start intent to compare with and binds nothing (a handoff cannot skip from `handed-off` to `coordinator-agent-started`), so a person decides and is told once, nothing is started and no terminal is closed, and the settle-and-retry-once runs only at a later wake, after Terminal settlement has released that terminal. Case 2: the earlier round's row is already `settled` and the old terminal is still open; H4 counts that terminal as foreign and the handoff ends `blocked:foreign-agent`, reported to a person, with nothing started or force-closed and `adopt-create` not reached; state the precondition sentence (`adopt-create` runs only for a claim `pending-list` lists as `unadopted` with `ready` true in this wake, or for a handoff that is not `settled`). H9 (line 465): add "or `settled`" beside `started` where a repeated mark gives `bad-move`, and optionally the sentence that the coordinator passes the round from the run note as `--round` to `adopt-mark --state started`. No `full-submit` text in H6. Write the pin tests first in `tests/skills/test_worker_contract.py` and `tests/skills/test_issue_handoff_agreement.py`.

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` no longer contains "nothing retires it" or "this feature does not change that key" and contains the round rule, `round-unsettled`, `bad-round`, the retry-once sentence and the H4 diversion sentence in both cases (V1-1); H4 and H9 read as described and the H4 restatement names `adopt-mark` first.
- New text pins in `tests/skills/test_worker_contract.py` and `tests/skills/test_issue_handoff_agreement.py` check each of those sentences (including the precondition sentence and, for the H4 diversion, the phrases "sends the new handoff to H9" and "ends `blocked:foreign-agent`" (V1-1), plus an absence pin that "is a foreign agent under H4, so the retry is reported as blocked" is not in H6 (V1-1), with `full-submit` still out of H6 as the pin at `tests/skills/test_issue_handoff_agreement.py` line 108 requires); the existing pins at `tests/skills/test_worker_contract.py` lines 791 to 792, 5836 to 5848, 6088 to 6101, 6625 to 6650, 6653 to 6656 and 6687 to 6694, the H4 pin, and the H1 to H10 step splitter (`tests/skills/test_issue_handoff_agreement.py` lines 44 to 56) stay green.
- The contract text names no path that starts with `src/superclaude/`.
- Red and green logs `./artifacts/t12-red.log` and `./artifacts/t12-green.log` exist.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:462

## Task 13: Rewrite Reserve, H10, Completion, Closeout and Terminal settlement in `WORKER-CONTRACT.md` with tests

Depends on: Task 12

Edit `src/superclaude/core/WORKER-CONTRACT.md` after re-reading the lines. Reserve before starting (line 453): one sentence naming the round and pointing to the settle step, and the precondition sentence of Task 12 also placed in the level-`none` adopt duty (line 451) or in this Reserve edit; a new round at level `none` needs no live agent in the issue's worktree, and when the old agent is still alive the existing continuation path (line 452) is used; reword "settle it by reading `worker-list`" for an `uncertain` row (line 453) to "resolve it", keeping the pinned claim sentence at `tests/skills/test_issue_protocol.py` line 1478 ("a worker in that worktree settles the row as `started`") unchanged. H10 (line 466): when `complete` ran or the worktree is gone, after a `worker-list` read shows the Dispatch finished, run `adopt-mark --state settled --dispatch-id <the row's Dispatch id> [--round <n>]` first and `handoff-mark --to settled` second; `marked` or `already` is done; `bad-move` or `bad-dispatch-id` is reported to a person; settle with the id the row holds; a handoff whose Dispatch Orca no longer lists stays unsettled until a person decides, except when the worktree is gone and `worker-list` no longer lists the Dispatch: then settle the handoff as today, because settling must not wait (H2) and an unsettled handoff blocks `handoff-create`; report the adoption row as left `started`; a later attempt then stops at H6 with `already-started` and a person decides (M2-1); say where the coordinator reads the Dispatch id after a restart: the run note, else, at levels `worktree`, `full` and `full-submit`, the earlier handoff record's `execution.dispatch_id`, read with `handoff-show <the issue folder> --issue <N>`; at level `none` no handoff record and no `by-dispatch` pointer exist, no verb prints the row's Dispatch id and the run note's storage is not defined in code, so say plainly that no code source exists there and that a person is told, when the id cannot be recovered, that the adoption row is still `started`, that rule D1 (Task 10) will not fire for it, and that a later claim will stop at H6 with `already-started` (P2-1); and say what the `no-row` result means. Completion (line 478): inside the one-line bullet that starts `- **Completion.**`, add that after the completion read and a `worker-list` read showing the Dispatch finished, for every outcome and without a grant row, the coordinator runs the same settle command; the settle never runs from the `worker-list` state alone; the next bullet stays `- **Post-merge finish.**`; use plain words. Closeout (line 473) and Terminal settlement (line 484): after round 2 starts, round 1 uses the Dispatch id from the run note, and the phrase "The Dispatch ids are those of the adoption row and its `by-dispatch` pointer, never the wake loop over open handoffs" stays. Write the pin tests first in `tests/skills/test_worker_contract.py`.

Acceptance criteria:
- The contract holds the settle step in H10 (adoption row first, handoff second) and in the Completion bullet, the round sentence and the precondition sentence at the level-`none` duty or in Reserve, the Dispatch id source sentence (run note, else `execution.dispatch_id` read with `handoff-show` at the handoff levels, and at level `none` the plain no-source statement with what a person is told, P2-1), and the run-note Dispatch id sentence in Closeout and Terminal settlement.
- New pins in `tests/skills/test_worker_contract.py` check each of those sentences, including the worktree-gone settle sentence (M2-1); the pinned phrase of Terminal settlement, the `_PL_FILES` parenthetical appearing exactly twice, the `replan_failed` text, the Closeout one-line check with `--handback-clear` and the `- **Post-merge finish.**` bullet position stay green.
- The contract text names no path that starts with `src/superclaude/`.
- `uv run pytest tests/skills -q` (the whole folder) passes at the end of this task, so a break in a contract reader is found here and not at the last task.
- Red and green logs `./artifacts/t13-red.log` and `./artifacts/t13-green.log` exist.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:466

## Task 14: Add the pointer sentence to the three copies of the coordinator-handoff paragraph and sync

Depends on: Task 13

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md` (paragraph at line 150), `src/superclaude/skills/sc-issue-protocol/SKILL.md` (line 161) and `src/superclaude/commands/issue.md` (line 100). The three copies of the paragraph that starts `Coordinator handoff for `--pipeline none`` are identical today and must stay identical: append the same one sentence at the end of each, after the pinned sentence in `claim.md` (kept as is, `tests/skills/test_issue_protocol.py` near line 1477): a later claim of the same issue and stage, after the earlier round is settled, writes new claim files (level `none`) or a new handoff record, and the coordinator's `adopt-create` opens the next round; the claim itself runs no `adopt-create`. Add a pin test first in `tests/skills/test_issue_protocol.py` (the test `test_the_coordinator_handoff_is_the_same_paragraph_in_all_three_files` near lines 1462 to 1464 must stay green). Then run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- The new sentence appears once in each of the three files, in the same words.
- `tests/skills/test_issue_protocol.py` has a pin for the sentence and `uv run pytest tests/issue_pipeline tests/skills -q` (whole folders, no filter) passes, including the exact-copy test, and its output is saved as `./artifacts/t14-full-green.log` (V1-2).
- `make verify-sync` exits 0 and `make lint` reports no new error.
- `grep -rn 'src/superclaude' src/superclaude/commands src/superclaude/skills src/superclaude/agents src/superclaude/core src/superclaude/hooks` shows no new hit inside the edited paragraphs or the contract.
- Red and green logs `./artifacts/t14-red.log` and `./artifacts/t14-green.log` exist.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/SKILL.md:110
