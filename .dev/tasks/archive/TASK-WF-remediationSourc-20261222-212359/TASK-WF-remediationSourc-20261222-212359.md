---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261222-212359
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Add a round to the issue-pipeline adoption row (issue 1626)

Source: ./source.md
Goal: A second round of the same stage on one issue can be started after the first round is settled, through `adopt-create`, while a second start of the same round is still refused `already-started`; existing round-1 rows read as before; the coordinator contract and the claim text say how a round is opened and settled.

## Constraints

- Edit only the files named in the tasks. Do not edit `src/superclaude/cli/issue_pipeline/handoff.py`, `release.py`, `claim_status.py`, `approval_line.py`, the watcher's `src/superclaude/cli/issue_watch/record.py`, or the body of `record_create`. No revoke-on-settle, no `round` field on the `adopted` row of `discover`, no round cap, no use of `claimed_at`.
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and `make verify-sync`; stage no file from the dot-claude mirror folder. No new text inside an installed primitive may tell an agent to read a path that starts with `src/superclaude/`.
- Never run `issue-pipeline adopt-*`, `record-*`, `release-worker` or `handoff-create`/`handoff-mark` against the live records under `~/.local/state/superclaude/issue-pipeline`; every test uses a temporary folder (`tmp_path`).
- A launch guard refuses any command line that names the approval-record module file. Run pytest on whole folders only, with `-k` filters, for example `uv run pytest tests/issue_pipeline -q -k "round or settled"` and `uv run pytest tests/skills -q -k "worker_contract or issue_protocol or handoff_agreement"`.
- Write each task's new tests first, run them before the code change and save that failing output as the task's red log under `./artifacts/`; after the change save the passing output as its green log. These logs are the evidence for the runtime-entrypoint closure row.
- The troubleshoot status was partial and the hardening closure verdict is blocked (no fix had been run). The independent review of the built change (closure row HC5) is run by the executor's final review and recorded afterwards; it is not a task here.
- The pull request for this work names issue 1626 with `Refs` only.

## Phase 1: Round storage in the approval helper

## Task 1: Add the `settled` state and the round-aware row check to `approval_record.py`

Edit `src/superclaude/cli/issue_pipeline/approval_record.py`. Add `settled` to `ADOPTION_STATES` (line 44). Change the validity predicate in `_row_is_valid` (line 196) to `(state in ("started", "settled")) == (dispatch is not None) or state == "uncertain"`. Give `_read_row` and `_row_is_valid` a parameter for the file's round: the exact key check at line 184 accepts `_ADOPTION_KEYS` for round 1 (so a `round` key there, including `round: 1`, is `row-invalid`) and `_ADOPTION_KEYS | {"round"}` for a round N file, where `type(row["round"]) is int` and `row["round"] == N` (so `round: 1`, `True` and `"2"` in a `.rN` file are `row-invalid`). `record_create` (line 337) keeps reading only the round-1 path through `_adoption_path` and is not edited otherwise. Add `settled` to the module docstring's list of adoption states. Add the new tests first to `tests/issue_pipeline/test_approval_record.py`.

Acceptance criteria:
- `ADOPTION_STATES` is `("reserved", "started", "uncertain", "settled")` and a hand-written `settled` row with a valid Dispatch id is accepted by `adopt_show`, while a `settled` row with no Dispatch id is `row-invalid`.
- A legacy round-1 row with exactly the 7 existing keys still reads as before (the pinned assertions of `test_adoption_reserve_start_and_uncertain_paths`, `test_started_needs_a_valid_dispatch_id` and `test_a_structurally_damaged_adoption_row_is_a_closed_refusal` in `tests/issue_pipeline/test_approval_record.py` stay green, including the `already-started` assertion near line 164).
- New tests in `tests/issue_pipeline/test_approval_record.py` show: a round-1 file carrying a `round` key (including 1) is `row-invalid`; a `.r2` file with `round` equal to 2 is valid; `.r2` files with `round` 1, `True`, `"2"` or a missing key are `row-invalid`; `record_create` still works when the latest adoption row is `settled`.
- The red log `./artifacts/t1-red.log` shows the new tests failing before the change and `./artifacts/t1-green.log` shows `uv run pytest tests/issue_pipeline -q` passing after it.
- Callers that must keep working: `adopt_create` (line 235), `adopt_mark` (line 268), `adopt_show` (line 301) and `record_create` (line 337), all in the same file.
- Start state: none, reads no runtime id at start: src/superclaude/cli/issue_pipeline/approval_record.py:235

## Task 2: Add the round lookup helper `_rounds` to `approval_record.py`

Depends on: Task 1

Edit `src/superclaude/cli/issue_pipeline/approval_record.py`. Add a private helper `_rounds(directory, issue, stage)` used by `adopt_create`, `adopt_show` and `adopt_mark`, called only under the existing lock or in a read-only path. It makes one `os.scandir` of the folder and matches names with `re.fullmatch(rf"adoption-{issue}-{re.escape(stage)}\.r(?:[2-9]|[1-9][0-9]+)\.json")` with no cap on N. The matched set must be exactly the rounds 2 to max, checked by count and minimum (not by building a range); a gap, an orphan (for example r3 with no r2), a `.rN` file with no round-1 file, a symlink, a directory, a dangling symlink, a malformed file or an `OSError` from the scan or an `lstat` is `row-invalid`. Names ending `.tmp`, and the names `.r1`, `.r02` and `.bak` variants, do not match and are ignored. No row means no round-1 file and no `.rN` file. The helper returns the validated set and the rows, read through the existing `_read_row` with the file's round. Add the new tests first to `tests/issue_pipeline/test_approval_record.py`.

Acceptance criteria:
- Tests in `tests/issue_pipeline/test_approval_record.py` show `row-invalid` for each of: a gap (r2 deleted, r3 left), an orphan r3, a `.r2` file with no round-1 file, a directory named like a round file, a dangling symlink, a symlink to a real file, a damaged round file; and show that leftover `.tmp`, `.r1`, `.r02` and `.bak` names are ignored.
- A test shows that an `OSError` raised by the scan (monkeypatched) is `row-invalid` and does not escape as a traceback.
- Name-collision tests: the stage `plan.r2` is refused `bad-stage`, and round 1 of stage `plan-r2` is independent of round 2 of stage `plan`.
- A directory holding only a `.r2` file is `row-invalid`; a round-1-only directory behaves exactly as today.
- Red and green logs `./artifacts/t2-red.log` and `./artifacts/t2-green.log` exist.
- Start state: none, reads no runtime id at start: src/superclaude/cli/issue_pipeline/approval_record.py:301

## Task 3: Make `adopt_show` and `adopt_create` round-aware in `approval_record.py`

Depends on: Task 2

Edit `src/superclaude/cli/issue_pipeline/approval_record.py`. `adopt_show(directory, issue, stage)` keeps its three positional parameters (tests spy on that shape in `tests/issue_pipeline/test_discover.py` near lines 398 to 403 and 435 to 446) and returns the latest row. Change `adopt_create` to `adopt_create(directory, issue, stage, now=None, *, round=None)` with these rules. Default call: no row creates round 1; a latest row that is not `settled` refuses with today's words (`already-started` for `started`, `uncertain-launch` for `reserved` and `uncertain`); a `settled` latest row creates the next round in `adoption-<issue>-<stage>.r<N>.json` with `round` equal to N. Explicit `round=N`: `type(round) is int` else `bad-round`; if row N exists refuse by its state (`settled` and `started` give `already-started`; `reserved` and `uncertain` give `uncertain-launch`); otherwise N below 1 or above latest+1 gives `bad-round` (with no row at all, anything but 1 gives `bad-round`); otherwise a latest row that is not `settled` gives `round-unsettled`; otherwise create round N. `bad-round` and `round-unsettled` are refusal words of this module only. The result carries a top-level `round`. Pin by test the word for an explicit round beyond the latest and `row-invalid` for a round file that vanishes between the scan and the read. Add the new tests first to `tests/issue_pipeline/test_approval_record.py`.

Acceptance criteria:
- Tests show: round 2 is created after round 1 is `started` then `settled` (file `adoption-5-plan.r2.json`, `row["round"] == 2`, result `round` equal to 2); the same round twice gives `already-started` for `started` and `uncertain-launch` for `reserved`; an explicit `round=2` while round 1 is `reserved`, `uncertain` or `started` gives `round-unsettled`; `bad-round` for 0, -1, `True`, `"2"`, a gap, and 2 with no row.
- A sequential repeated default `adopt_create` on a `settled` pair opens the next round (documented behaviour, one test pins it).
- `adopt_show` returns the latest round's row and a round-1-only directory behaves as today; the spy tests in `tests/issue_pipeline/test_discover.py` stay green.
- Red and green logs `./artifacts/t3-red.log` and `./artifacts/t3-green.log` exist.
- Dependents kept working: the two callers `adopt_create_command` (`src/superclaude/cli/issue_pipeline/cli.py` line 123) and `_row_facts` (cli.py line 714) and `_classify` (`src/superclaude/cli/issue_pipeline/discover.py` line 169) still pass their existing arguments.
- Start state: none, reads no runtime id at start: src/superclaude/cli/issue_pipeline/approval_record.py:235

## Task 4: Add the settle transition and the round argument to `adopt_mark` in `approval_record.py`

Depends on: Task 3

Edit `src/superclaude/cli/issue_pipeline/approval_record.py`. Change `adopt_mark` to `adopt_mark(directory, issue, stage, state, dispatch_id=None, now=None, *, round=None)`; it targets the latest round unless `round` is given (so the existing `adopt-mark --state started --dispatch-id <id>` after a round-2 reserve lands on round 2). Add `("started", "settled")` to the legal-move table (lines 287 to 292). The settle move needs a `dispatch_id` matching `_ID`: `started` with the same id moves to `settled` (result `marked`); `settled` with the same id returns `{"result": "already", "row": row}` and writes nothing (this branch runs before the legal-move check); `settled` or `started` with a different id gives `bad-dispatch-id`; `reserved` and `uncertain` give `bad-move`; no row gives `no-row`. The result carries a top-level `round`. Add the new tests first to `tests/issue_pipeline/test_approval_record.py`.

Acceptance criteria:
- Tests show: a wrong id gives `bad-dispatch-id`; `reserved` and `uncertain` give `bad-move`; no row gives `no-row`; a settle repeat gives `already` and leaves the file bytes and `updated_at` unchanged; a level-none settle path (reserve, start, settle, with no handoff) works.
- A test shows `adopt_mark` `started` after the round-2 reserve targets round 2, and an explicit `round=1` targets the settled round 1.
- `record_create` still works against a `settled` latest row (pins the open behaviour).
- The existing `test_record_mark_allows_only_forward_moves_and_revoke` and the other approval-row tests stay green.
- Red and green logs `./artifacts/t4-red.log` and `./artifacts/t4-green.log` exist.
- Start state: none, reads no runtime id at start: src/superclaude/cli/issue_pipeline/approval_record.py:268

## Phase 2: Command line

## Task 5: Add `--round` and the `settled` choice to the `adopt-create` and `adopt-mark` verbs in `cli.py`

Depends on: Task 4

Edit `src/superclaude/cli/issue_pipeline/cli.py`. Add an optional `--round` option (`click.IntRange(min=1)`, default none) to `adopt-create` (`adopt_create_command`, line 121) and to `adopt-mark` (`adopt_mark_command`, line 132), pass it to `approval_record.adopt_create` and `approval_record.adopt_mark` as the keyword `round`, and add `settled` to the `--state` choice of `adopt-mark` (line 130). There is no `adopt-show` verb. `_row_facts` (line 707) is not changed. Add the new tests first, as CLI-runner cases in `tests/issue_pipeline/test_approval_record.py` that use a temporary approvals folder.

Acceptance criteria:
- A CLI-runner test shows `adopt-create` prints `round` 1 on the first call, `adopt-mark --state started --dispatch-id <id>` then `adopt-mark --state settled --dispatch-id <id>` succeed, and a second `adopt-create` prints `round` 2 with result `created`.
- A CLI-runner test shows `--round 0` is a usage error and `--round 3` with only round 1 settled exits with the closed word `bad-round`.
- Existing CLI tests in `tests/issue_pipeline/test_approval_record.py`, `tests/issue_pipeline/test_publish_ok.py` (`test_existing_verbs_are_untouched`) and `tests/issue_pipeline/test_stage_status.py` stay green.
- Red and green logs `./artifacts/t5-red.log` and `./artifacts/t5-green.log` exist.
- Start state: none, reads no runtime id at start: src/superclaude/cli/issue_pipeline/cli.py:121

## Task 6: Add `settled` to the stage-status vocabulary test in `test_stage_status.py`

Depends on: Task 5

Edit `tests/issue_pipeline/test_stage_status.py`. Add `"settled"` to `VOCAB` (lines 70 to 98, asserted near line 371) and add a test that a `settled` latest adoption row prints through `stage-status` as `adoption_state: settled` (the verb reads through `adopt_show` in `_row_facts`, `src/superclaude/cli/issue_pipeline/cli.py` line 714, which needs no source change). Write the test first.

Acceptance criteria:
- `tests/issue_pipeline/test_stage_status.py` holds the `settled` entry in `VOCAB` and a test that creates a round, starts it, settles it, runs `stage-status` through the CLI runner and sees `settled`.
- `test_label_and_comment_make_one_key_and_one_row` in the same file stays green.
- Red and green logs `./artifacts/t6-red.log` and `./artifacts/t6-green.log` exist.

## Phase 3: Race and crash tests

## Task 7: Add concurrency tests for round 2 in `test_approval_concurrency.py`

Depends on: Task 4

Edit `tests/issue_pipeline/test_approval_concurrency.py`. Add tests: six forked default `adopt_create` calls after round 1 is `settled` give exactly one `created` and five refusals; two concurrent round-2 creators give one `created` and one `lock-held` (reuse the `_adopt_worker` pattern at line 38). Keep the existing exact-count assertion near line 77 (`len(list(d.glob("adoption-*.json"))) == 1`) valid for round-1 cases; the glob also matches `.r2.json`, so the round-2 cases assert a count of 2.

Acceptance criteria:
- The new tests pass and the existing `test_concurrent_adopt_create_has_one_reserved_winner` and `test_concurrent_record_create_makes_one_row_and_one_winner` stay green.
- The round-2 cases assert exactly two adoption files after one winner.
- Green log `./artifacts/t7-green.log` exists (these tests need no red run: the product code exists after Task 4).

## Task 8: Add the crash test for round 2 in `test_approval_crash.py`

Depends on: Task 4

Edit `tests/issue_pipeline/test_approval_crash.py`. Add a test that kills the creating process after the round-2 reserve and shows the retry gives `uncertain-launch` and never creates a round 3. Keep the exact-count assertion near line 86 valid for round-1 cases.

Acceptance criteria:
- The new crash test passes, `test_a_kill_between_worker_start_and_adopt_mark_blocks_a_second_start` and `test_a_killed_record_create_is_on_disk_as_recorded` stay green.
- After the retry the folder holds the round-1 file and the `.r2` file only.
- Green log `./artifacts/t8-green.log` exists.

## Task 9: Add the second-round and criterion-3 tests in `test_start_fault.py`

Depends on: Task 5

Edit `tests/issue_pipeline/test_start_fault.py`. Add a test that settles the first handoff and the adoption row, creates a second handoff record with `handoff.create` (allowed once every older record is `settled`, `src/superclaude/cli/issue_pipeline/handoff.py` line 434), and shows `adopt_create` returns `created` for round 2 and the folder lists the round-1 file, the `.r2` file and `lock`. Add a CLI-runner test of the same path through the real `adopt-create` verb: round 2 `created` after a settled first round (this is the runtime-entrypoint replay of the closure row). All tests use temporary folders.

Acceptance criteria:
- Both new tests pass; `test_a_lost_worker_start_reply_blocks_a_second_start` and `test_recovery_after_a_lost_reply_finds_the_dispatch_and_starts_nothing` stay green.
- The CLI-runner test starts from a settled round 1 and ends with a `created` round 2 and a second `adopt-create` of the same round refused `already-started`.
- The red log `./artifacts/t9-red.log` holds the failing run of the new tests (they fail with `already-started`, the refusal this issue reports, whenever the second round is not created) and the green log `./artifacts/t9-green.log` holds the passing run; if Task 3 has already landed when this task runs, the red log may instead hold the new CLI-runner test run once with the second `adopt-create` expected to be refused, which fails, and the log says so.

## Phase 4: Discover rule

## Task 10: Add rule D1 to `_classify` in `discover.py` with tests in `test_discover.py`

Depends on: Task 3

Edit `src/superclaude/cli/issue_pipeline/discover.py`. In `_classify` (line 150), after `adopt_show` returns a row at line 169: when `row["state"] == "settled"` and both `issue-summary.md` and `next-steps.md` come back `ok` from `claim_file` (lines 65 to 88) with `os.lstat(path).st_mtime_ns` strictly greater than `(calendar.timegm(time.strptime(row["created_at"], "%Y-%m-%dT%H:%M:%SZ")) + 1) * 10**9`, return `unadopted` with the existing field set and `ready: true`; otherwise return the existing `adopted` row. An `OSError` on the second `lstat`, or a `created_at` that does not parse, leaves the claim `adopted`. Put the comparison in a small private helper taking the working folder, the issue and `created_at`. Do not use `claimed_at`, `datetime.replace` (a forbidden call name, `tests/issue_pipeline/test_discover.py` lines 622 to 641) or any lock or write; add `lstat` mtimes to the module docstring's list of what is read. Write the tests first in `tests/issue_pipeline/test_discover.py`, with `os.utime` on the claim files.

Acceptance criteria:
- Tests show: both files newer than `created_at` plus one second gives `unadopted` with `ready: true`; one new and one old file stays `adopted`; both older stays `adopted`; a file exactly at `created_at` plus one second stays `adopted` (strict); a re-claim made while round 1 still ran (settle later than the re-claim) gives `unadopted`; a second `lstat` `OSError` stays `adopted`; an unparseable `created_at` stays `adopted`.
- The pinned `adopted` row in `test_each_adoption_state_is_adopted_and_not_listed` (test_discover.py near lines 207 to 216) is unchanged for the other states, and the AST read-only test (lines 622 to 662) stays green.
- `_classify` still has the callers `claims` (line 201) and the `pending-list` verb (`pending_list_command` in `src/superclaude/cli/issue_pipeline/cli.py` line 1058) unchanged.
- Red and green logs `./artifacts/t10-red.log` and `./artifacts/t10-green.log` exist.

## Task 11: Pin the `pending-list` output with a settled pair in `test_pending_list_cli.py`

Depends on: Task 10

Edit `tests/issue_pipeline/test_pending_list_cli.py`. Add a test that a level-none claim with a `settled` row and both claim files newer is listed `unadopted` with `ready` true through the real `pending-list` verb, that the `adopted` row key set pinned near lines 47 to 55 is unchanged, and that the verb stays read-only (extend the check of `test_the_verb_is_read_only_through_the_real_cli`). Uses temporary folders and `os.utime`.

Acceptance criteria:
- The new test passes and all existing tests of `tests/issue_pipeline/test_pending_list_cli.py` stay green.
- The output of a settled pair with older claim files still lists the claim under `adopted` with `state` `settled`.
- Green log `./artifacts/t11-green.log` exists.

## Phase 5: Contract text and claim pointers

## Task 12: Rewrite H4, H6 and H9 in `WORKER-CONTRACT.md` with tests

Depends on: Task 4

Edit `src/superclaude/core/WORKER-CONTRACT.md` after re-reading lines 449 to 495. H4 (line 460): "or an adoption row for it exists" becomes "or a not-yet-`settled` adoption row for it exists"; H4 gets no `adopt-create` text (pinned by `tests/skills/test_issue_handoff_agreement.py` near lines 105 to 108). H6 (line 462): replace "The adoption row is keyed by issue and stage only and nothing retires it ... (this feature does not change that key)" with the round rule: the key is issue, stage and round; a new attempt after a `settled` round opens the next round; `round-unsettled` and `bad-round` (reachable only by hand with `--round`; H6 passes none) are reported to a person, start nothing and leave the handoff unchanged; when `adopt-create` returns `already-started` for a new handoff whose earlier handoff is `settled` and `worker-list` shows the row's Dispatch finished, settle the row (H10 command) and retry `adopt-create` once; say what the coordinator does when H4 diverts that retry so the wake does not stall; state the precondition sentence (`adopt-create` runs only for a claim `pending-list` lists as `unadopted` with `ready` true in this wake, or for a handoff that is not `settled`). H9 (line 465): add "or `settled`" beside `started` where a repeated mark gives `bad-move`. No `full-submit` text in H6. Write the pin tests first in `tests/skills/test_worker_contract.py` and `tests/skills/test_issue_handoff_agreement.py`.

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` no longer contains "nothing retires it" or "this feature does not change that key" and contains the round rule, `round-unsettled`, `bad-round` and the retry-once sentence; H4 and H9 read as described.
- New text pins in `tests/skills/test_worker_contract.py` and `tests/skills/test_issue_handoff_agreement.py` check those sentences; the existing pins at `tests/skills/test_worker_contract.py` lines 5836 to 5848, 6088 to 6101, 6653 to 6656 and 6687 to 6694 and the H4 pin stay green.
- The contract text names no path that starts with `src/superclaude/`.
- Red and green logs `./artifacts/t12-red.log` and `./artifacts/t12-green.log` exist.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:462

## Task 13: Rewrite Reserve, H10, Completion, Closeout and Terminal settlement in `WORKER-CONTRACT.md` with tests

Depends on: Task 12

Edit `src/superclaude/core/WORKER-CONTRACT.md` after re-reading the lines. Reserve before starting (line 453): one sentence naming the round and pointing to the settle step; a new round at level `none` needs no live agent in the issue's worktree, and when the old agent is still alive the existing continuation path (line 452) is used. H10 (line 466): when `complete` ran or the worktree is gone, after a `worker-list` read shows the Dispatch finished, run `adopt-mark --state settled --dispatch-id <the row's Dispatch id> [--round <n>]` first and `handoff-mark --to settled` second; `marked` or `already` is done; `bad-move` or `bad-dispatch-id` is reported to a person; settle with the id the row holds; a handoff whose Dispatch Orca no longer lists stays unsettled until a person decides; say where the coordinator reads the Dispatch id after a restart (the run note, else the `by-dispatch` pointer) and what the `no-row` result means. Completion (line 478): inside the one-line bullet that starts `- **Completion.**`, add that after the completion read and a `worker-list` read showing the Dispatch finished, for every outcome and without a grant row, the coordinator runs the same settle command; the settle never runs from the `worker-list` state alone; the next bullet stays `- **Post-merge finish.**`; use plain words. Closeout (line 473) and Terminal settlement (line 484): after round 2 starts, round 1 uses the Dispatch id from the run note, and the phrase "The Dispatch ids are those of the adoption row and its `by-dispatch` pointer, never the wake loop over open handoffs" stays. Write the pin tests first in `tests/skills/test_worker_contract.py`.

Acceptance criteria:
- The contract holds the settle step in H10 (adoption row first, handoff second) and in the Completion bullet, the round sentence in Reserve, and the run-note Dispatch id sentence in Closeout and Terminal settlement.
- New pins in `tests/skills/test_worker_contract.py` check each of those sentences; the pinned phrase of Terminal settlement, the `_PL_FILES` parenthetical appearing exactly twice, the `replan_failed` text and the `- **Post-merge finish.**` bullet position stay green.
- The contract text names no path that starts with `src/superclaude/`.
- Red and green logs `./artifacts/t13-red.log` and `./artifacts/t13-green.log` exist.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:466

## Task 14: Add the pointer sentence to the three copies of the coordinator-handoff paragraph and sync

Depends on: Task 13

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md` (paragraph at line 150), `src/superclaude/skills/sc-issue-protocol/SKILL.md` (line 161) and `src/superclaude/commands/issue.md` (line 100). The three copies of the paragraph that starts `Coordinator handoff for `--pipeline none`` are identical today and must stay identical: append the same one sentence at the end of each, after the pinned sentence in `claim.md` (kept as is, `tests/skills/test_issue_protocol.py` near line 1477): a later claim of the same issue and stage, after the earlier round is settled, writes new claim files (level `none`) or a new handoff record, and the coordinator's `adopt-create` opens the next round; the claim itself runs no `adopt-create`. Add a pin test first in `tests/skills/test_issue_protocol.py` (the test `test_the_coordinator_handoff_is_the_same_paragraph_in_all_three_files` near lines 1462 to 1464 must stay green). Then run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- The new sentence appears once in each of the three files, in the same words.
- `tests/skills/test_issue_protocol.py` has a pin for the sentence and `uv run pytest tests/skills -q` passes, including the exact-copy test.
- `make verify-sync` exits 0 and `make lint` reports no new error.
- `grep -rn 'src/superclaude' src/superclaude/commands src/superclaude/skills src/superclaude/agents src/superclaude/core src/superclaude/hooks` shows no new hit inside the edited paragraphs or the contract.
- Red and green logs `./artifacts/t14-red.log` and `./artifacts/t14-green.log` exist.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/SKILL.md:110
