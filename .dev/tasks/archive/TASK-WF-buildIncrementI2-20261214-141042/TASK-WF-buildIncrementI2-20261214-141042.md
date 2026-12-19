---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-buildIncrementI2-20261214-141042
version: "1"
priority: Medium
created_date: "2026-12-14"
---

# Build increment I-2 (board write with read-back) of the iteration planning skill

Source: ./source.md
Goal: `iterplan.py apply` (dry run and `--approved`) and `ready-check` exist and are tested against the fake `gh` only; every row of the ten kinds that I-2 owns is written once, read back, journaled, and never written over a set value; `Approved` is written only by the one guarded `set_approved()`; the five follow-ups that I-1 deferred are fixed with tests that failed first; nothing is written to GitHub while building.

## Constraints

- Short names used in every task: `<skill>` is `src/superclaude/skills/sc-iteration-plan-protocol`, `<tests>` is `tests/skills/iteration_plan`, `<design>` is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`. Section numbers are those of `<design>`; "REQ" is `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md` (section 7.8 describes `apply` row by row).
- No live GitHub write of any kind while building. Every test uses `FakeGh` from `<tests>/conftest.py` (the autouse fixture there makes a test that forgets a transport fail instead of reaching `gh`) and the recorded fixtures. The live smoke test of I-2 is built as an opt-in test that is skipped by default and is never run by this plan.
- `approved` starts agents on a watched repository. Conditions (a) to (g) of section 11.1, the writer account check, the approvals row for the current plan hash and the `without approved` drop each need a paired negative test that refuses and writes nothing, beside a passing case.
- Security rule of I-1 stands: every GitHub-supplied string (titles, logins, label names, field values, error text from `gh`) that reaches a file or prompt an agent reads goes through `render.untrusted_title`, `render.fenced` or the data fence, and `<tests>/test_untrusted_sites.py` must keep passing and cover every new file the write path produces (`apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`, the `ready-check` output). Machine columns that a later write needs (action id, repository, issue number, real field values) keep the real value.
- Build nothing of I-3 and nothing of the ClickUp skill: waves 8, 12 and R, handoff generators, `publish-prep`, messages, `--refresh`, the `move` addendum and the two blocked-by write kinds stay unbuilt, and a config that switches a blocked-by kind on stays `E-ITER-CONFIG-INVALID`.
- Standing assumptions, built as designed: the approver's `move` ruling stays and its `iteration` row is the one write that may replace a set Iteration (section 11, "Moves, messages, status"); any already-set Status other than empty, Backlog or the planned word is a `left-alone` value that blocks `Approved` (result-r3g, choice 2).
- Never touch `~/.claude`, other worktrees or any real board. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`; never stage a path under `.claude/` (the mirrors come from `make sync-dev`).
- Every Python command is `uv run ...`; lint with `uv run --no-project --with ruff==0.15.20 ruff check src/ tests/` and `... ruff format --check src/ tests/`. A test that also fails on the base commit is named in the result and not fixed; two are known: the two ruff tests in `tests/cli/eval/test_claude_process_adapter.py` and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`.
- Line caps of section 13: `SKILL.md` 127 lines, a built ref 60 lines, an unbuilt ref 25 lines, the command file 100 lines. Plain English, no em dashes.

## Phase 1: Follow-ups of pull request 1326 on the read side, each with a test that fails first

## Task 1: Make the selection rebuild read the live projection

In `<skill>/scripts/lib/selection.py`, `load_inputs` builds `board` and `state_of` from `keys.tsv` and `board.tsv` only (the first snapshot), so after `live` finds that an issue moved to another iteration or closed, a rebuild from wave 5 still selects it. Overlay `live/plan-facts.tsv` when it exists: its `board_value` column (the values `(not on the board)` and `(no iteration)`, constants `live.NOT_ON_BOARD` and `live.NO_ITERATION`, mean no iteration) replaces the board value of that key, and its `state` column replaces the issue state. Read it through `lib/tables.py` with the `plan-facts.tsv` schema of `<skill>/data/tsv-schemas.json`. `load_inputs` has other callers that must keep working: `<skill>/scripts/iterplan.py` `_select` (line 1502), `lib/assignment.py` (line 374), `lib/workmap.py` (line 594) and `lib/writeplan.py` `load_inputs` (line 530); wave 5's input list in `lib/state.py` `WAVE_INPUTS[5]` already names `live/plan-facts.tsv`, so no change is needed there.

Failing-first tests go in `<tests>/test_select.py` (the file that already calls `selection.load_inputs`, line 634): a world where `board.tsv` puts WEB-1 in the target iteration and `live/plan-facts.tsv` puts it in "Iteration 3" selects WEB-1 out with the closed reason `other-iteration`; a plan-facts row for a closed issue selects it out as `closed`; a run with no `live/plan-facts.tsv` selects exactly as before (a passing case beside each).

Acceptance criteria:
- `<tests>/test_select.py` holds the three new cases; the first two fail on the base commit and pass after the change, the third passes on both.
- `uv run pytest <tests>/test_select.py <tests>/test_assign.py <tests>/test_map.py <tests>/test_never_overwrite.py -q` passes, so the callers in `assignment.py`, `workmap.py` and `writeplan.py` still work.
- The overlay uses `render.untrusted_title` nowhere new because it writes no text; `<tests>/test_untrusted_sites.py` still passes.

## Task 2: Make the map iteration check honour an explicit include ruling

In `<skill>/scripts/lib/mapcheck.py`, `map_2` flags a story whose board value is not the plan's iteration or the ending iteration ("is on the board in another iteration"), even when an approver's `include` ruling put that story in on purpose. Skip that message for a key that has an effective `include` ruling (`rulings.read_effective` rows of kind `include`, already on `inp.sel.rulings`; a superseded ruling does not count). The `is not open` message stays for every story.

Failing-first tests in `<tests>/test_map.py` (the file with one failing fixture per MAP check): a story on the board in an older iteration with an effective `include` ruling passes MAP-2; the same story with the ruling superseded, and the same story with no ruling, still fail; a closed story with an `include` ruling still fails with "is not open".

Acceptance criteria:
- The ruled-in story passes `check map` MAP-2 and the three paired cases still fail it; the first case fails on the base commit.
- `uv run pytest <tests>/test_map.py -q` passes.
- `<skill>/refs/map.md` stays within its 60-line cap and, if it describes MAP-2, says an `include` ruling is honoured.

## Task 3: Resolve a blocker's repository from `repository_url` in the QA reads

In `<skill>/scripts/lib/qa.py`, `_blocked_by` takes the blocker repository from `(blk.get("repository") or {}).get("full_name")` and falls back to the story's own repository, so a blocker whose payload carries only `repository_url` is attributed to the wrong repository. Use `snapshot.blocker_repo(blk, default)` (in `lib/snapshot.py`, line 131, which `snapshot.py` line 300 already uses) and keep the existing formatting: a blocker in a configured repository becomes its key through `keymod.format_key`, any other becomes `<owner/name>#<number>`.

Failing-first test in `<tests>/test_external_blockers.py` (or `<tests>/test_blocked_by_read.py`, whichever already builds a `_Reads`-style fixture; confirm with Grep): a blocker payload with only `repository_url` of another configured repository is written to `qa/live/links/issues.tsv` as that repository's key, one with a repository outside the config is written as `owner/name#N`, and one with neither field keeps the story's own repository.

Acceptance criteria:
- The three cases pass after the change and the first fails on the base commit.
- `uv run pytest <tests>/test_external_blockers.py <tests>/test_blocked_by_read.py <tests>/test_review_loop.py -q` passes.
- The blocker text written to `qa/live/` goes through `render.untrusted_title` where it already did; `<tests>/test_untrusted_sites.py` still passes.

## Task 4: Stop `run_reads` deleting the earlier round's files

Section 11 says the skill deletes nothing in the run folder. `<skill>/scripts/lib/qa.py` `run_reads` unlinks every file in `qa/live/<target>/` (lines 563 to 566) before writing a round's reads. Remove the unlink loop: each round overwrites the files it writes (same names, `Path.write_text`), the function still returns only the files this round wrote, and the pointer lists and the candidate name only those, so a file left by an earlier round is never listed to a reviewer. Callers: `iterplan.py` `_qa_round` (line 1913).

Failing-first test in `<tests>/test_review_loop.py`: after round 1 wrote `comments-WEB-1.md`, a round 2 whose live set no longer includes WEB-1 leaves that file on disk, returns a list without it, and the round's prompt does not name it; a file the second round does write is replaced with the new bytes.

Acceptance criteria:
- No `unlink` or `rmtree` remains in `<skill>/scripts/lib/qa.py`; the new test fails on the base commit and passes after.
- `uv run pytest <tests>/test_review_loop.py <tests>/test_checks_cards_buckets_links.py -q` passes.
- `<skill>/refs/review.md` is still within 60 lines and does not say the folder is cleared.

## Task 5: Make `ruling approve` refuse a stale write plan

`<skill>/scripts/iterplan.py` `_approve` (line 2238) records an approval without checking that `apply-plan.tsv` is current, although `_brief` (line 2130) already refuses with `live.stale_reason(run) or qa.plan_stale(run)`. Add the same check to `_approve` before the approvals row is written: when either returns text, raise `brief.BriefError("E-ITER-LIVE-STALE", <text>, 4)`. The refusal comes after the checks of the approver id, channel and line and before any write, so a stale plan never gets an approval row, and `ruling add` of a ruling that makes the plan stale still works.

Failing-first tests in `<tests>/test_rulings.py` (the only test file that drives `ruling approve`): with a built brief, a second `live` read (a new full read file) makes `ruling approve` exit 4 with `E-ITER-LIVE-STALE` and write no `approvals.tsv` row; a ruling added after `plan-writes` does the same; after `live` and `plan-writes` are run again the same line is recorded; `plan-writes` leaves `apply-plan.tsv` bytes unchanged so the plan code and the line stay valid.

Acceptance criteria:
- The two refusal cases fail on the base commit (the approval is recorded) and pass after; the record-after-refresh case passes on both.
- `uv run pytest <tests>/test_rulings.py <tests>/test_brief.py <tests>/test_replay_fixture.py -q` passes.
- `<skill>/refs/approve.md` says in one line that `ruling approve` refuses a plan that a later live read or ruling made stale, and stays within 60 lines.

## Phase 2: The write layer, closed and guarded

## Task 6: Add a closed set of write calls to `lib/gh.py`

Today `Gh.validate` and `_validate_api` in `<skill>/scripts/lib/gh.py` refuse every write (`-X`, `--input`, field flags, GraphQL `mutation`). Keep them as they are for `Gh.read`. Add `Gh.write(call_name, args, input_text=None)`, which accepts only the named calls listed in a new `write_calls` table in `<skill>/data/release-pieces.json` and refuses with `E-ITER-REPO-REFUSED` (exit 4) anything else. The calls: Project item add (`gh project item-add <number> --owner <organization> --url <issue url>`), Project item edit for an Iteration, a single-select field (Pipeline, Status) with the field and option ids resolved live (`gh project item-edit` with `--project-id`, `--id`, `--field-id` and `--iteration-id` or `--single-select-option-id`), assignee add and remove (`gh api -X POST|DELETE repos/<owner>/<name>/issues/<number>/assignees --input <file in tmp/>`), trigger label add (`gh api -X POST repos/<owner>/<name>/issues/<number>/labels --input <file>`, never `POST repos/<owner>/<name>/labels`, so a label is never created), and the single `Approved` call `gh api -X POST repos/<owner>/<name>/issues/<number>/issue-field-values --input <file>` that only `set_approved()` (Task 12) may reach. A write is tried once and never retried by `Gh` (the caller re-reads, section 11); a token is scrubbed from the result as in `scrub`; the repository or organization must be a configured one; the issue number is an integer; a repository call whose `--repo`, path or `--owner` is not configured is refused. No Orca call, no host.

Add a read for the response header the `approved` timing rule needs: `Gh.read_with_date(args)` runs `gh api -i <path>` for the issue events path and returns the body and the `Date` header, refusing any path outside the issue events and read-only issue paths.

Tests in `<tests>/test_gh.py` (extend the existing denial cases): each write call is accepted exactly in its one form; a call with another repository, another organization, a bare `gh pr`, `gh issue edit`, `gh repo set-default`, `gh label create`, `POST repos/<owner>/<name>/labels`, a GraphQL `mutation`, an `--input` path outside `tmp/`, and the `issue-field-values` call from any caller but `set_approved` (checked in Task 12) is refused; `Gh.write` makes exactly one transport call even when it fails; a failing write's error text has the token scrubbed.

Acceptance criteria:
- `<skill>/data/release-pieces.json` holds `write_calls`; `uv run pytest <tests>/test_gh.py <tests>/test_names_match_watcher.py -q` passes.
- The existing read denials in `test_gh.py` still pass unchanged (a read still refuses `-X` and `--input`).
- The new `gh api` and `gh project` text lines in `lib/gh.py` are classified in the write-verb table of `tests/skills/test_worker_contract.py` as never-worker (the same table that holds the 7 lines of I-1); `uv run pytest tests/skills/test_worker_contract.py -q` passes.

## Task 7: Define the action journal and its schema

The design needs `apply-journal.tsv` (closed states `intent`, `verified`, `already-correct`, `skipped-closed`, `restricted`, `drift`, `failed` plus `left-alone`; one row per state change; an `intent` row before every call). In `<skill>/data/tsv-schemas.json` remove `apply-journal.tsv` from `not_built` and add its schema with the columns `seq`, `time`, `action id`, `story key`, `kind`, `state`, `observed before`, `desired`, `observed after`, `detail`, and the closed value list for `state` and `kind`; the `closeout.JOURNAL_COUNT` mapping in `<skill>/scripts/lib/closeout.py` already reads a `state` column from this file. Add `<skill>/scripts/lib/journal.py` with: `append(run, row)` (append-only through `lib/tables.py`, flush per row, sequence number from the file), `last_states(run)` (the last state per action id), `open_intents(run)` (action ids whose last row is `intent`) and `final(run, action_id)`. `detail` text that came from GitHub (an error line, a login, a title) goes through `render.untrusted_title`; `observed before`, `desired` and `observed after` keep the real value (a later settle step compares them) but are checked to hold no newline or tab.

Tests in `<tests>/test_apply.py` (a new file; later tasks extend it): appending keeps earlier rows byte-equal; `open_intents` returns an action whose last row is `intent` and not one that was settled; a value with a newline is refused; a detail with a bidi control and a backtick comes out neutral; `closeout.board_counts` counts a journal made with the new writer exactly as `tests/skills/test_iteration_plan_return_contract.py` line 430 expects (`left-alone` counts nowhere).

Acceptance criteria:
- `apply-journal.tsv` is no longer under `not_built`; `uv run pytest <tests>/test_apply.py <tests>/test_tables.py tests/skills/test_iteration_plan_return_contract.py -q` passes.
- The journal module is the only place in `<skill>/scripts` that writes `apply-journal.tsv` (one writer verb per file, section 8); a Grep of the folder shows no other writer.

## Task 8: Plan the `move` ruling's Iteration row and let a restricted row be planned

The `move` ruling takes a story out of the plan (selection reason `moved`), so today `<skill>/scripts/lib/writeplan.py` plans nothing for it. In `<skill>/scripts/lib/live.py` `planned_keys`, also return each key of an effective `move` ruling, so the live read covers it; in `writeplan.build` add one `iteration` row per effective `move` ruling: `desired` is the ruling's target iteration title (checked against the board titles read live; one the board does not list is an escalation, not a row), `observed before` is the live board value, order 2, `requires` the key's `board-add` row only when the issue is not on the board, `reason` `move-ruling`, and it is the only row of any kind planned over a set value. A `move` row never gets an `approved` row and never blocks one of another story. Its action id follows `action_id`. Do not build the addendum, the iteration folder or any message (I-3).

Replace the I-1 test `test_a_recorded_move_ruling_yields_no_iteration_write_over_a_set_value` in `<tests>/test_never_overwrite.py` (line 500) with: a `move` ruling gives exactly one `iteration` row for the moved key with `observed before` equal to the old iteration and `desired` equal to the ruled one, classified `write`; a superseded `move` ruling gives none; a target iteration the board does not list gives an escalation and no row; the plan's other stories are unchanged. Update the sentence "A recorded `move` ruling moves nothing on the board in this version." in `<skill>/scripts/lib/brief.py` (line 247) and `<skill>/refs/select.md` (line 20) to say the ruling writes the Iteration of that one issue at `apply`.

Acceptance criteria:
- The new cases in `<tests>/test_never_overwrite.py` pass and the first fails on the base commit; `uv run pytest <tests>/test_never_overwrite.py <tests>/test_ongoing_live.py <tests>/test_brief.py -q` passes.
- `apply-plan.tsv` still has exactly the 14 columns, and a run with no `move` ruling produces byte-equal plans to the base commit (checked by the existing byte-equal test `test_the_verb_writes_exactly_the_fourteen_columns_and_a_second_run_leaves_the_file_byte_equal`).
- `<skill>/refs/select.md` stays within 60 lines.

## Phase 3: `apply`, its dry run and its row executors

## Task 9: Add the `apply` verb with its preconditions and the dry run

Create `<skill>/scripts/lib/apply.py` and register the verb in `<skill>/scripts/iterplan.py` with `register("apply", _apply, 11, _apply_args, writes=("apply-dry.md", "apply-journal.tsv", "apply-log.md", "restricted-writes.md"))`; remove `apply` and `ready-check` from `NOT_BUILT_WAVE` (line 108) there. The existing `apply links` verb is a different registered name and must keep working. Flags: `--approved <approval id>` (without it the verb is a dry run) and nothing else.

Dry run: reads `apply-plan.tsv` and, for every row, the current value from GitHub with read calls only, and writes `apply-dry.md` with one `would` line per row (`would write`, `would leave: already correct`, `would leave: left alone`, `would skip: restricted`, `would skip: closed`) and the counts; it writes nothing to GitHub, journals nothing and never rewrites `apply-plan.tsv`.

`--approved <id>` preconditions, each a refusal with its code and exit 4 and nothing written: the id names a row of `approvals.tsv` (else `E-ITER-NOT-APPROVED`); that row's `plan_hash` equals `state.plan_hash(run)` (else `E-ITER-APPROVAL-STALE`); `live.stale_reason(run)` and `qa.plan_stale(run)` are empty (else `E-ITER-LIVE-STALE`, which is the wave 11 check that `apply-plan.tsv` is unchanged since the last live read, because `qa.plan_stale` compares the file with `plan-writes`' receipt hash and its inputs with the newest read); the newest live read is later than the approval row's `time`, so the live check runs again before the first write (G11), else `E-ITER-LIVE-STALE`; `review.refuse_while_blocking(run)` (`E-ITER-REVIEW-CAP`, exit 5); the authenticated account (`Gh.login()`) equals the config's writer login (`E-ITER-WRITER`, exit 4). Kinds the approval line dropped (`without <kind>`, column `without`) and kinds the config's `writes` object switches off are filtered out before any call: `skipped` is not a journal state, so each filtered row is listed in `apply-log.md` with its reason instead and is never journaled; a blocked-by kind in the plan is refused with `E-ITER-KIND-NOT-APPROVED`. `apply-log.md` is append-only with a header holding the UTC time, the approval id and the approver's exact line; the line and every GitHub-supplied name written there go through `render.untrusted_title`.

Tests in `<tests>/test_apply.py`: the dry run makes only read calls (`FakeGh.write_calls()` is empty) and leaves `apply-plan.tsv` byte-equal; each precondition refuses beside a passing case (no approval row, a stale plan hash, a ruling added after the approval, a newer live read, a live read older than the approval, a blocking review row, a gh account that is not the writer, a dropped kind, a switched-off kind).

Acceptance criteria:
- `uv run pytest <tests>/test_apply.py <tests>/test_driver.py <tests>/test_state.py -q` passes; `apply` and `ready-check` no longer print the not-built line.
- The refusal cases write no row to `apply-journal.tsv` and make no write call.
- `tests/skills/test_iteration_plan_protocol.py` still passes (the verb table of `SKILL.md` and the verb list agree; adjust in Task 20 if it names `apply` as unbuilt).

Depends on: Task 5, Task 6, Task 7

## Task 10: Execute the board and issue rows with a read first and a read-back after

In `<skill>/scripts/lib/apply.py` add the row executor for the kinds `board-add`, `iteration`, `assignee-remove`, `assignee-add`, `trigger-label`, `pipeline` and `status`, in the per-story order of section 11.1 (use `writeplan.ORDER` and `SEQUENCE`; stories one after another, a story's rows by order, a `requires` entry that is not `verified`, `already-correct` or `left-alone` makes the row `failed` with the reason `requires <action id>` and never attempted). For each row: read the current value; the desired value is journaled `already-correct` with no call; a `left-alone` row is journaled `left-alone` with the piece, the current value, the planned value and `blocks approved`; a re-read row whose value changed since planning is `drift`; the plan-time value gets an `intent` journal row, then one `Gh.write` call, then a read-back, then `verified` when the read-back shows the desired value (for an assignee, when the login is in the set afterwards, whatever else is there; for a removal, when the login is gone and the others are untouched); any third value is `drift`, never overwritten; a closed issue is `skipped-closed` with no call; a write the account may not make (an HTTP 403 or 404 on a repository the writer can read, or `restricted` set in the row) is `restricted` with the permission needed and the refusal seen, never a token; a write that fails is `failed`. After a timeout or a transport error the row is re-read and decided by the same cases, never retried blindly. Independent rows continue after a failure and nothing is reversed. Ids for Project calls (project id, field id, option and iteration ids) are resolved live by name at the start of `apply`, never stored.

Tests in `<tests>/test_apply.py` with `FakeGh` rules that answer reads and writes: a write that succeeds and reads back is `verified` and the fake saw exactly one write call; a timeout after a successful add is re-read and journaled `verified` without a second write call; a third observed value is `drift` and no write follows; a closed issue is `skipped-closed`; a read-only repository is `restricted`; a row whose `requires` failed is `failed` with the reason and no call; the second `apply --approved` run writes nothing and journals every row `already-correct`; the Project item edit is never made for an issue that is not on the board.

Acceptance criteria:
- Each of the cases above passes beside a clean case, and the journal of each case holds an `intent` row before every write call and a final state per action.
- No kind outside the seven is written by this task; `approved` is still never reached from `apply.py` (Task 12 adds the call through `set_approved()`).
- `uv run pytest <tests>/test_apply.py <tests>/test_gh.py -q` passes.

Depends on: Task 6, Task 7, Task 8, Task 9

## Task 11: Resume an interrupted journal and write `restricted-writes.md`

In `<skill>/scripts/lib/apply.py`: when `apply --approved` starts and `journal.open_intents(run)` lists actions whose last row is `intent`, settle each one first by reading the current value and deciding with the same three cases (desired: `verified`; plan-time value: the write did not happen, so the row is attempted again in its order; a third value: `drift`), and journal the settle. A resumed run never writes a row whose final state is already `verified` or `already-correct`. Write `restricted-writes.md` in the run folder at the end of every `--approved` run from the journal's `restricted` rows: one line per row with the story, the piece, the permission needed, the refusal seen and who can make the write; GitHub-supplied text through `render.untrusted_title`, never a token. (The planned `handoff/restricted-writes.md` is I-3; until then the brief lists planned restricted rows.) The file is written only by `apply`.

Tests in `<tests>/test_apply.py`: a journal that ends after an `intent` row whose write did succeed is settled `verified` with no second write; one whose write did not happen is attempted once; a journal with a settled third value is `drift`; the restricted file lists a read-only repository's rows and holds no token and no raw bidi control.

Acceptance criteria:
- The interrupted-journal-resumed case of the design passes in both directions; `restricted-writes.md` is written by `apply` only (Grep of `<skill>/scripts` shows no other writer).
- `uv run pytest <tests>/test_apply.py <tests>/test_untrusted_sites.py -q` passes.

Depends on: Task 10

## Phase 4: The `Approved` write and the read-back count rule

## Task 12: Add `set_approved()` and conditions (a) to (g)

Add to `<skill>/scripts/lib/gh.py` the one function `set_approved(g, ctx)` and the pure function `approved_refusals(ctx)` it calls first, where `ctx` is a plain dataclass built by `lib/apply.py` from the reads made just before the write: the authenticated login and the config writer's login; the approvals row and the plan hash; the dropped kinds; the story's journal states; the issue payload, its `issue_field_values`, its Project item, its events and the `Date` header of a fresh events read; its open blockers, the state of its `hard` prerequisites and the blocker read status; the repository's approver rule; the story's owner. The function refuses (no write, the row journaled `failed` with `E-ITER-WRITE-FAILED` and the named reason) unless all hold: the account is the writer (`E-ITER-WRITER`) and the writer's person has role approver; an approvals row for the current plan hash exists and does not drop `approved` (`E-ITER-NOT-APPROVED`, `E-ITER-KIND-NOT-APPROVED`); (a) every other row of the story is `verified`, `already-correct` or a `left-alone` row whose `blocks approved` is `no`, read back in this run (a re-read row journaled `drift` fails it); (b) at least one whole second has passed since the trigger label's latest `labeled` event on GitHub's clock, measured by the `Date` header of a fresh events read through `Gh.read_with_date` (the apply waits for the next whole second, bounded, and refuses on timeout); (c) the issue is not already approved, read just before the write, and an unreadable approval counts as approved; (d) the repository's approver rule is `yes` and the story's owner is not the writer; (e) the kind is on in the config and not dropped by the approval line; (f) no open blocker, no open `hard` prerequisite and a blocker read that did not fail; (g) the assignee set read back just before the write is exactly the owner's login. On success it makes the one call `Gh.write("approved", ...)` and the caller reads the value back from `issue_field_values`. The row `requires` all other rows of its story, so a failed earlier row holds it back.

`lib/apply.py` calls `set_approved()` for each `approved` row after the story's other rows; nowhere else in `<skill>` may a text build or run an issue-field write.

Create `<tests>/test_approved_guard.py` (design section 14): a static scan of every file under `<skill>/scripts` and `<skill>/templates`: only `set_approved()` (checked by AST function name in `lib/gh.py`) contains the `issue-field-values` path with a write method, and every other argument list that names the field `Approved` is a read (as `tests/skills/test_issue_prepare.py` lines 257 to 260 scan); paired negatives each beside the passing story, each must refuse and make no write call: an authenticated account other than the writer, a writer whose person is not the approver, no approvals row, an approval line that drops `approved`, a stale plan hash, a story with a `left-alone` row that blocks `Approved`, and each of (a) to (g) unmet one at a time (including a Date header in the same second as the label event, and an unreadable approval).

Acceptance criteria:
- `uv run pytest <tests>/test_approved_guard.py -q` passes with every negative refusing and `FakeGh.write_calls()` empty for it; the passing case makes exactly one write call and reads back `Yes`.
- A scan test copy of the skill folder with a second `issue-field-values` write added outside `set_approved()` fails the scan.
- No new GitHub-supplied string reaches a file without a fence helper (`<tests>/test_untrusted_sites.py` passes).

Depends on: Task 10

## Task 13: Plan and write the `approved` rows in `apply`, with the count rule

In `<skill>/scripts/lib/apply.py`, after the other rows of a story are final, build the `ctx` of Task 12 and call `set_approved()`; a story with no `approved` row in the plan is listed as "start left to a person" (from `plan.start_left` of `plan-writes`, already in its receipt) and is not a failure. After all rows, apply the read-back count rule (REQ 7.8, M32): per iteration, the number of approved keys whose board value read back is the target iteration must equal the approved-key count minus the `skipped-closed` rows minus the `restricted` iteration rows, each subtraction listed by key in `apply-log.md`; any other difference exits 1 with `E-ITER-WRITE-FAILED`. Exit codes: 0 when every row is `verified`, `already-correct` or `left-alone` and the counts add up; 1 with `E-ITER-WRITE-FAILED` or `E-ITER-WRITE-DRIFT` when a row is `failed` or `drift` (outcome `partial`); a mismatch of a read-back is never exit 0. Print the five counts (`written`, `unchanged`, `closed`, `restricted`, `mismatches`) in the `ITERPLAN apply` line and record the receipt inputs and outputs so `state` can hash them.

Tests in `<tests>/test_apply.py`: a full replay of one story to `approved` (all eight kinds) exits 0 with counts that add up; one `drift` makes exit 1 and no `approved` write for that story; the count rule fails when the fake reports a board value other than the target; a story held back by condition (f) is listed and the exit is 0.

Acceptance criteria:
- The four cases pass; the second `apply --approved` run on the same fake world writes nothing (`write_calls()` empty) and exits 0.
- `uv run pytest <tests>/test_apply.py <tests>/test_approved_guard.py <tests>/test_never_overwrite.py -q` passes.

Depends on: Task 11, Task 12

## Phase 5: `ready-check`, the end of wave 11 and the close

## Task 14: Build the `ready-check` verb

Create `<skill>/scripts/lib/readycheck.py` and register `ready-check` (wave 11, read only, no write call possible: it receives a `Gh` and uses only read methods). For each story whose `approved` row this run journaled `verified`, read the issue, its events and its Project item live and apply the nine watcher checks of section 11.1's table in the order of the table, and the one extra check (an open blocker on the issue): report each failing story with the watcher's skip word from `<skill>/data/release-pieces.json` `watcher_skip_words` (`unassigned`, `assigned_other`, `not_approved`, `events_incomplete`, `approval_before_trigger`, `project_mismatch`, `ready_level_none`, `revalidation_failed`, `edited_after_approval`) or the skill's own word `blocked` (`own_skip_word`). A story with no `approved` row (held back by (f), (g), a left-alone value, `without approved`, an approver rule that is not `yes`, or the writer's own story) is listed as "start left to a person" with its reason and is never a failure. Output: `ready-check.md` in the run folder (one writer, this verb; every GitHub-supplied name through `render.untrusted_title`) and the `ITERPLAN ready-check` line; exit 1 with `E-ITER-WATCH-NOT-READY` when any story is listed, 0 otherwise. For `events_incomplete` and `approval_before_trigger` the file gives the person the repair of the watcher's setup guide (clear `Approved` or set it to another value, wait a few seconds, set it to `Yes` again) as text only.

Create `<tests>/test_ready_check.py`: one paired negative per skip word (`unassigned`, `assigned_other`, `approval_before_trigger`, `not_approved` with an approval set by a bot account and with one removed later, `project_mismatch`, `ready_level_none`, `edited_after_approval`, `events_incomplete`, `revalidation_failed`) and for `blocked` (an approved story whose issue gained an open blocker after `live`), each beside a ready story; a story left unapproved on purpose is listed and not failed; the verb makes no write call in any case; the skip words of the file equal `release-pieces.json`.

Acceptance criteria:
- `uv run pytest <tests>/test_ready_check.py <tests>/test_names_match_watcher.py -q` passes.
- `FakeGh.write_calls()` is empty for every `ready-check` case.
- `<tests>/test_untrusted_sites.py` passes with the new module (add its allowlist entries only for compared-not-shown uses, each with its reason).

Depends on: Task 12

## Task 15: End check of wave 11, wave 13 escalations from the journal, and the lock order of `status --final`

In `<skill>/data/vocabulary.json` remove 11 from `unbuilt_waves` (so `lib/intake.py` stops writing the line `wave 11 not built in this version` and `closeout.unbuilt_waves` stops reporting it); a run made by I-1 that still holds that line in `record.md` is harmless because the end check no longer reads it. In `<skill>/scripts/lib/state.py` replace `ends_11` (line 857) with a real check: the newest `apply` receipt with `--approved` has status ok, `apply-journal.tsv` has no `intent`, `failed` or `drift` last state, the newest `ready-check` receipt is ok and later than that apply, and `apply-plan.tsv` is unchanged since (`qa.plan_stale`). A run with no approval is not at the end of wave 11. Set `WAVE_INPUTS[11]` to hash `@plan`, `approvals.tsv` and `apply-plan.tsv`, so a change after the write marks wave 11 and later stale.

In `<skill>/scripts/lib/closeout.py` `escalations`, add one item per journal state that waits on a person: `failed` (one sentence with the story and the reason), `drift` (the piece and the value now), `restricted` (who can make the write) and each story that `ready-check` listed, each with its one next step; and `board_counts` stays as is. Fix `status --final` in `<skill>/scripts/iterplan.py` `_status` (lines 2410 to 2415): check the lock holder before `result.md` is written (call `state.lock_holder` and refuse with `E-ITER-RUN-LOCKED` first, as `closeout.close` does), so a refused `--final` leaves no `result.md`.

Failing-first tests: in `tests/skills/test_iteration_plan_return_contract.py` and `<tests>/test_render_status.py`: after an apply with one `failed`, one `drift` and one `restricted` row the result block's `escalations` names each and `outcome` is `partial`; `status --final` without the lock exits 4 and leaves no `result.md`; in `<tests>/test_state.py`: `ends_11` holds only after a clean apply and ready-check, fails with one `drift` row, and an `apply-plan.tsv` edit afterwards makes it stale; `intake` no longer writes the wave 11 line (update the cases that expected it, `<tests>/test_state.py` line 404 and `<tests>/test_driver.py` line 95 area).

Acceptance criteria:
- The lock-order test and the three escalation cases fail on the base commit and pass after.
- `uv run pytest <tests>/test_state.py <tests>/test_driver.py <tests>/test_render_status.py tests/skills/test_iteration_plan_return_contract.py <tests>/test_replay_fixture.py -q` passes.
- A fresh run that stops after wave 10 now reports `outcome: partial` with the escalation for the approval or for wave 11, not "wave 11 is not built".

Depends on: Task 13, Task 14

## Phase 6: The paired negative suites and the replay

## Task 16: Add the write cases to `test_release_order.py` and `test_never_overwrite.py`

I-1 holds the planning cases of these files. Add the cases that run the writes (each beside a passing case), using the same world builders as the existing tests (`<tests>/snapworld.py` `World`, `make_run`; the `inputs` and `plan_of` helpers in each file): in `<tests>/test_release_order.py` the per-story order of section 11.1 as the journal shows it (`board-add`, `iteration`, ruled removals, owner add, label, `pipeline`, `status`, then `approved` last); `approved` written only after every other row is `verified`, `already-correct` or a non-blocking `left-alone` row and read back; never on an issue already approved, which also gets no label, Pipeline or Status; never on one whose approval cannot be read; a failed earlier row holds `approved` back; a Pipeline or Status that was `already-correct` at planning and changed before `apply` is journaled `drift` on its re-read row and holds `approved` back; a repository whose approver rule is `no` or `unknown` and a story the writer owns get no `approved` call; open blocker, open `hard` prerequisite and failed blocker read each get no `approved` call; an assignee set that is not exactly the owner gets none; the 81st trigger-labelled story of one owner is not labelled; a Date header in the label's second makes `apply` wait and then write once; `None` is never written. In `<tests>/test_never_overwrite.py`: for each piece, not set is written, at the planned value is `already-correct` with no write call, another value is `left-alone` with no write call and the brief's "Left alone" section lists it; a leaving person's story with an `assignee-remove` ruling ends with exactly the owner assigned and gets `approved`, and the same story with no ruling keeps the old login and gets none; a value that changes after planning is `drift`, never overwritten; a `move` ruling's `iteration` row is the only Iteration write over a set value.

Acceptance criteria:
- `uv run pytest <tests>/test_release_order.py <tests>/test_never_overwrite.py -q` passes and each new negative asserts both the journal state and that `FakeGh.write_calls()` holds no call for the refused piece.
- The existing planning cases of both files are unchanged and pass.

Depends on: Task 13

## Task 17: Extend the offline replay and the untrusted-string scan to the write path

In `<tests>/test_replay_fixture.py` (the offline Iteration-4-shaped run through waves 0 to 9, built from `<tests>/replay_data.py`) extend the replay through waves 10 and 11 with the fake `gh`: `live`, `plan-writes`, `brief`, `ruling approve`, `apply` (dry run, then `--approved`), `ready-check`, `status --final`; the run ends `complete` for the wave 11 part with the board counts of the journal in the result block. Add the paired negative cases of the design as separate tests on the same replay world, each with its own expected journal and exit code: a timeout after a successful add; a third observed value; a closed issue; a read-only repository (rows `restricted`, listed in `restricted-writes.md`); an interrupted journal resumed.

In `<tests>/test_untrusted_sites.py` add the new files to both scans (the string-building scan and the worker-text scan): `lib/apply.py`, `lib/journal.py`, `lib/readycheck.py` and the write helpers of `lib/gh.py`; a test that plants an injected phrase, a backtick, a bidi control and a Markdown link in an issue title, a login, a label name, an error line from `gh` and a Project option name, then asserts that `apply-dry.md`, `apply-log.md`, `apply-journal.tsv` (detail column), `restricted-writes.md` and `ready-check.md` hold none of them raw (the real value appears only in the machine columns that need it).

Acceptance criteria:
- `uv run pytest <tests>/test_replay_fixture.py <tests>/test_untrusted_sites.py <tests>/test_untrusted_names.py -q` passes; a copy of `lib/apply.py` with one name written into `apply-log.md` without `untrusted_title` makes the scan fail (a paired negative inside the test file).
- Every replay case asserts the exact number of write calls the fake saw.

Depends on: Task 15, Task 16

## Task 18: Add the opt-in live smoke test for the board write

In `<tests>/test_live_smoke.py` (today it runs the read verbs when `ITERPLAN_LIVE_CONFIG` is set) add `test_apply_live_smoke_on_a_throwaway_item`: skipped unless both `ITERPLAN_LIVE_CONFIG` and a new variable `ITERPLAN_LIVE_WRITE_ITEM` (the throwaway issue key the team names) are set, and it refuses to run when the item's repository has the issue watcher enabled or when the key is in more than one place of the run; it runs `apply --approved` on a plan that holds only that item, with `without approved` in the approval line unless the new variable `ITERPLAN_LIVE_WRITE_APPROVED_OK` is also set by the owner for a repository whose watcher is not enabled. By default the test is collected and skipped with a reason that names both variables. Nothing runs it in this plan.

Acceptance criteria:
- `uv run pytest <tests>/test_live_smoke.py -q` reports the new test as skipped, not failed, and no `gh` process starts.
- The skip reason text names that the smoke test needs the owner's yes and a throwaway item the owner names.

Depends on: Task 15

## Phase 7: Registration for what I-2 changes

## Task 19: Update the approval brief for a build that writes

In `<skill>/scripts/lib/brief.py` replace the `OPENING` sentence (line 33, "Approval records your go; nothing is written to GitHub until increment I-2.") and the checker that requires it (around line 406) with a sentence that says what a yes now does in plain words: it lets `apply --approved` write the rows listed below to GitHub, in the order shown, and `approved` last for each story the watcher may start, only from the writer account; the brief's "what yes writes" counts use `writes`, `re-read` and `left-alone` rows as before. Update `<skill>/templates/build/approval-brief.md` to match, and the text in `<skill>/refs/approve.md` (line 3 and line 13) and `<skill>/refs/apply.md`. The watcher paragraph and the "Left alone" section stay.

Update `<tests>/test_brief.py` for the new opening (the checker refuses a brief with the old sentence and one that has none, beside a brief with the new one).

Acceptance criteria:
- `uv run pytest <tests>/test_brief.py <tests>/test_replay_fixture.py -q` passes; a Grep for `until increment I-2` in `<skill>` finds nothing.
- The brief still holds the watcher paragraph and the `Left alone` section.

Depends on: Task 13

## Task 20: Register the built wave in the skill text, the command, the docs and the mirrors

Update, each within its line cap: `<skill>/SKILL.md` (the wave table row 11 loses "not built in this version"; line 26 and the unbuilt-wave sentence drop wave 11; verbs `apply` and `ready-check` are described), `<skill>/refs/apply.md` (rewritten as the built ref, at most 60 lines: preconditions, the order, the journal states, `left-alone`, the count rule, `restricted-writes.md`, `ready-check`, what stays unbuilt), `<skill>/refs/files.md` (apply.md no longer scaffolding; list `apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`, `ready-check.md` with their one writer verb), `<skill>/refs/errors.md` and `<skill>/data/error-codes.json` (the codes already exist; make the wave and when texts match the built behaviour and keep the 37 in three places equal), `<skill>/refs/return-contract.md` (line 7: wave 11 now ends by the end check), `src/superclaude/commands/iteration-plan.md` (line 16: waves 8 and 12 and the refresh are not built; the board write is), `CHANGELOG.md`, `docs/user-guide/commands.md` and `docs/designs/sc-iteration-plan.md` (the mechanical copy of `<design>`, unchanged except where I-2 changed a statement of what is built; keep its rule of no absolute worktree path and no personal names). Do not change `src/superclaude/core/HOW-WE-WORK.md`. Then run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py tests/skills/test_iteration_plan_return_contract.py <tests> -q` passes (the whole `<tests>` folder, including the one skipped live smoke test).
- `make verify-sync` reports everything in sync and `git status --short` shows no path under `.claude/` staged; `grep -rn 'src/superclaude' <skill> src/superclaude/commands/iteration-plan.md` has no new hit.
- `uv run --no-project --with ruff==0.15.20 ruff check src/ tests/` and `ruff format --check src/ tests/` pass.

Depends on: Task 15, Task 17, Task 18, Task 19
