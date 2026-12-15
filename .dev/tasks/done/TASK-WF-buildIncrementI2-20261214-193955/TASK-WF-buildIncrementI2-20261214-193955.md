---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-buildIncrementI2-20261214-193955
version: "1"
priority: Medium
created_date: "2026-12-14"
---

# Build increment I-2 (board write with read-back) of the iteration planning skill

Source: ./source.md
Goal: `iterplan.py apply` (dry run and `--approved`) and `ready-check` exist and are tested against the fake `gh` only; every row of the kinds I-2 owns is written once, read back, journaled and never written over a set value (except a `move` ruling's Iteration); `Approved` is written only by the one guarded `set_approved()`; the follow-ups that I-1 deferred are fixed with tests that failed first; nothing is written to GitHub while building.

## Constraints

- Short names used in every task: `<skill>` is `src/superclaude/skills/sc-iteration-plan-protocol`, `<tests>` is `tests/skills/iteration_plan`, `<design>` is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, `<nolive>` is `env -u ITERPLAN_LIVE_CONFIG -u ITERPLAN_LIVE_WRITE_ITEM -u ITERPLAN_LIVE_WRITE_APPROVED_OK`. Section numbers are those of `<design>`; "REQ" is `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md` (its section 7.8 describes `apply` row by row).
- Every test command in this plan is run as `<nolive> uv run pytest ...`, so no inherited setting can turn the opt-in live smoke test on. No live GitHub write of any kind while building. Every test uses `FakeGh` from `<tests>/conftest.py` (its autouse fixture makes a test that forgets a transport fail instead of reaching `gh`) and the recorded fixtures. The live smoke test of I-2 is built as an opt-in test that is skipped by default and is never run by this plan.
- `approved` starts agents on a watched repository. Conditions (a) to (g) of section 11.1, the writer account check, the approvals row for the current plan hash and the `without approved` drop each need a paired negative test that refuses and writes nothing, beside a passing case.
- Security rule of I-1 stands: every GitHub-supplied string (titles, logins, label names, field values, error text from `gh`) that reaches a file or prompt an agent reads goes through `render.untrusted_title`, `render.fenced` or the data fence, and `<tests>/test_untrusted_sites.py` must keep passing and cover every new file the write path produces (`apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`, `ready-check.md`). Machine columns that a later write needs (action id, repository, issue number, real field values) keep the real value.
- Build nothing of I-3 and nothing of the ClickUp skill: waves 8, 12 and R, handoff generators, `publish-prep`, messages, `--refresh`, the `move` addendum and the two blocked-by write kinds stay unbuilt, and a config that switches a blocked-by kind on stays `E-ITER-CONFIG-INVALID`.
- Standing assumptions, built as designed: the approver's `move` ruling stays and its `iteration` row is the one write that may replace a set Iteration (section 11, "Moves, messages, status"); any already-set Status other than empty, Backlog or the planned word is a `left-alone` value that blocks `Approved` (result-r3g, choice 2).
- Departure recorded in `<skill>/refs/apply.md` (Task 23): `apply` does not run `live` itself (REQ 7.8 says it does). The session runs `live`, then `plan-writes`, then `apply`; `apply` refuses (`E-ITER-LIVE-STALE`) unless the newest live read is later than the approval and the write plan is current, and each row is read again right before its write, so an issue that closed or changed since the live read is `skipped-closed` or `drift`. A repeat of `apply --approved` runs without a new `live` (a new `live` shows the approved issue and changes the plan).
- Never touch `~/.claude`, other worktrees or any real board. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`; never stage a path under `.claude/` (the mirrors come from `make sync-dev`).
- Every Python command is `uv run ...`; lint with `uv run --no-project --with ruff==0.15.20 ruff check src/ tests/` and `... ruff format --check src/ tests/`. A test that also fails on the base commit is named in the result and not fixed; two are known: the two ruff tests in `tests/cli/eval/test_claude_process_adapter.py` and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`.
- Line caps of section 13: `SKILL.md` 127 lines, a built ref 60 lines, an unbuilt ref 25 lines, the command file 100 lines. Plain English, no em dashes.

## Phase 1: Follow-ups of pull request 1326 on the read side, each with a test that fails first

## Task 1: Make the selection rebuild read the live projection

In `<skill>/scripts/lib/selection.py`, `load_inputs` builds `board`, `state_of` and the `rows` list from `keys.tsv` and `board.tsv` only (the first snapshot), so after `live` finds that an issue moved to another iteration or closed, a rebuild from wave 5 still selects it. The `closed` reason is read from `row["state"]` of `rows` (line 143), so overlay both `rows` and `state_of`. When `live/plan-facts.tsv` exists, its `board_value` column replaces the board value of that key (`live.NOT_ON_BOARD` and `live.NO_ITERATION` mean no iteration) and its `state` column replaces the issue state. A key that `live` stopped reading because it left the plan keeps its last plan-facts row: `lib/live.py` `write` rewrites the file from the planned keys only, so change the `write` merge so rows of keys selected out stay (a rebuild must not select a moved story in again). Read through `lib/tables.py` with the `plan-facts.tsv` schema of `<skill>/data/tsv-schemas.json`. `load_inputs` has other callers that must keep working: `<skill>/scripts/iterplan.py` `_select` (line 1502), `lib/assignment.py` (line 374), `lib/workmap.py` (line 594) and `lib/writeplan.py` `load_inputs` (line 530); `lib/state.py` `WAVE_INPUTS[5]` already names `live/plan-facts.tsv`.

Failing-first tests in `<tests>/test_select.py` (it already calls `selection.load_inputs`, line 634): `board.tsv` puts WEB-1 in the target iteration and `live/plan-facts.tsv` puts it in "Iteration 3": WEB-1 is selected out with the closed reason `other-iteration`; a plan-facts row of a closed issue selects it out as `closed`; a second `live` after WEB-1 left the map keeps its plan-facts row, so a rebuild still selects it out; a run with no `live/plan-facts.tsv` selects exactly as before.

Acceptance criteria:
- The four cases are in `<tests>/test_select.py`; the first three fail on the base commit and pass after the change.
- `<nolive> uv run pytest <tests>/test_select.py <tests>/test_assign.py <tests>/test_map.py <tests>/test_never_overwrite.py <tests>/test_ongoing_live.py -q` passes, so the callers in `assignment.py`, `workmap.py` and `writeplan.py` still work.
- `<tests>/test_untrusted_sites.py` still passes.

## Task 2: Make the map iteration check honour an explicit include ruling

In `<skill>/scripts/lib/mapcheck.py`, `map_2` (line 55) flags a story whose board value is not the plan's iteration or the ending iteration ("is on the board in another iteration") even when an approver's `include` ruling put the story in on purpose. Skip that message for a key whose effective ruling of the kinds exclude, move and include is `include` (selection's latest-of-three rule at `lib/selection.py` lines 145 to 151; a superseded ruling does not count; the rulings are on `inp.sel.rulings`). The `is not open` message stays for every story.

Failing-first tests in `<tests>/test_map.py` (one failing fixture per MAP check): a story on the board in an older iteration with an effective `include` ruling passes MAP-2; the same story with the ruling superseded, with no ruling, and with a later `exclude` ruling still fails it; a closed story with an `include` ruling still fails with "is not open".

Acceptance criteria:
- The ruled-in story passes `check map` MAP-2 and the three paired cases still fail it; the first case fails on the base commit.
- `<nolive> uv run pytest <tests>/test_map.py -q` passes.
- `<skill>/refs/map.md` stays within 60 lines and says in one line that an `include` ruling is honoured by MAP-2.

## Task 3: Resolve a blocker's repository from `repository_url` in the QA reads

In `<skill>/scripts/lib/qa.py`, `_blocked_by` (line 431) takes the blocker repository from `(blk.get("repository") or {}).get("full_name")` and falls back to the story's own repository, so a blocker whose payload carries only `repository_url` is attributed to the wrong repository. Use `snapshot.blocker_repo(blk, default)` (`lib/snapshot.py` line 131; `snapshot.py` line 300 already uses it) and keep the formatting: a blocker in a configured repository becomes its key through `keymod.format_key`, any other becomes `<owner/name>#<number>` (through `render.untrusted_title` as before).

Failing-first test in `<tests>/test_review_loop.py` (its qa live fixture is at lines 378 to 387; `test_external_blockers.py` and `test_blocked_by_read.py` have no such fixture): a blocker payload with only `repository_url` of another configured repository is written to `qa/live/links/issues.tsv` as that repository's key; one with a repository outside the config is written as `owner/name#N`; one with neither field keeps the story's own repository.

Acceptance criteria:
- The three cases pass after the change and the first fails on the base commit.
- `<nolive> uv run pytest <tests>/test_review_loop.py <tests>/test_external_blockers.py <tests>/test_blocked_by_read.py -q` passes and `<tests>/test_untrusted_sites.py` still passes.

## Task 4: Stop `run_reads` deleting the earlier round's files

Section 11 says the skill deletes nothing in the run folder. `<skill>/scripts/lib/qa.py` `run_reads` (line 560) unlinks every file in `qa/live/<target>/` (lines 563 to 566) before writing a round's reads. Remove the unlink loop: each round overwrites the files it writes (same names), returns only the files this round wrote, and the pointer lists and the candidate name only those, so a file left by an earlier round is never listed to a reviewer. Caller: `iterplan.py` `_qa_round` (line 1913).

Failing-first test in `<tests>/test_review_loop.py`: after round 1 wrote `comments-WEB-1.md`, a round 2 whose live set no longer includes WEB-1 leaves that file on disk, returns a list without it, and the round's prompt does not name it; a file the second round does write holds the new bytes.

Acceptance criteria:
- No `unlink` or `rmtree` remains in `<skill>/scripts/lib/qa.py`; the new test fails on the base commit and passes after.
- `<nolive> uv run pytest <tests>/test_review_loop.py <tests>/test_checks_cards_buckets_links.py -q` passes.
- `<skill>/refs/review.md` is within 60 lines and does not say the folder is cleared.

## Task 5: Make `ruling approve` refuse a stale write plan

`<skill>/scripts/iterplan.py` `_approve` (line 2238) records an approval without checking that `apply-plan.tsv` is current, although `_brief` (line 2130) refuses with `live.stale_reason(run) or qa.plan_stale(run)`. Add the same check to `_approve` before the brief-file check at line 2299 (so the refusal is `E-ITER-LIVE-STALE`, not `E-ITER-APPROVAL-STALE`), after the checks of approver, channel and line: when either returns text, raise `brief.BriefError("E-ITER-LIVE-STALE", <text>, 4)`. A stale plan never gets an approval row; `ruling add` still works.

Failing-first tests in `<tests>/test_rulings.py` (the only test file that drives `ruling approve`): with a built brief, a second `live` read makes `ruling approve` exit 4 with `E-ITER-LIVE-STALE` and write no `approvals.tsv` row; a ruling added after `plan-writes` does the same; after `live` and `plan-writes` are run again, the same line is recorded.

Acceptance criteria:
- The two refusal cases fail on the base commit (the approval is recorded) and pass after; the record-after-refresh case passes on both.
- `<nolive> uv run pytest <tests>/test_rulings.py <tests>/test_brief.py <tests>/test_replay_fixture.py -q` passes.
- `<skill>/refs/approve.md` says in one line that `ruling approve` refuses a plan that a later live read or ruling made stale, and stays within 60 lines.

## Phase 2: The write layer, closed and guarded

## Task 6: Make the fake `gh` count every kind of write

`FakeGh.write_calls()` in `<tests>/conftest.py` (lines 52 to 68) counts a call only when it has `-X`, `--method`, `--input`, a `mutation` text, or field flags on `gh api`. The four Project kinds (`board-add`, `iteration`, `pipeline`, `status`) are written with `gh project item-add` and `gh project item-edit`, which none of these tests see, so every "no write call" and "exactly N write calls" assertion of the later tasks would pass vacuously. Count also any `gh project` call whose subcommand is not `view`, `field-list` or `item-list`, and any `gh issue` or `gh pr` call whose subcommand is not `list` or `view`.

Test in `<tests>/test_gh.py`: `write_calls()` returns the call for `project item-add`, `project item-edit`, `api -X POST`, `api --input`, a `mutation` and `issue edit`, and returns nothing for `project item-list`, `api repos/o/r/issues/1`, `issue view` and `auth status`.

Acceptance criteria:
- The test fails on the base commit for `project item-add` and `project item-edit` and passes after.
- `<nolive> uv run pytest <tests>/test_gh.py -q` passes and no existing test changes behaviour (`<nolive> uv run pytest <tests> -q` passes).

## Task 7: Add a closed set of write calls to `lib/gh.py`

Today `Gh.validate` and `_validate_api` in `<skill>/scripts/lib/gh.py` refuse every write; keep them for `Gh.read`. Add `Gh.write(call_name, args, input_text=None, tmp_dir=None)`, a separate validator that accepts only the named calls of a new `write_calls` table in `<skill>/data/release-pieces.json` and refuses anything else with `E-ITER-REPO-REFUSED` (exit 4). The calls: Project item add (`gh project item-add <number> --owner <organization> --url <issue url>`; the issue url must be `https://github.com/<configured repository>/issues/<n>`, so the existing refusal of `://` does not apply to this call alone), Project item edit for an Iteration or a single-select field (`gh project item-edit --id <item> --project-id <project> --field-id <field> --iteration-id <id>` or `--single-select-option-id <id>`), assignee add and remove (`gh api -X POST|DELETE repos/<owner>/<name>/issues/<number>/assignees --input <file>`), trigger label add (`gh api -X POST repos/<owner>/<name>/issues/<number>/labels --input <file>`; the caller reads `repos/<owner>/<name>/labels/<name>` first and refuses when the label does not exist, because GitHub's add-labels call may create a missing label, and the validator refuses `repos/<owner>/<name>/labels`) and the single `Approved` call `gh api -X POST repos/<owner>/<name>/issues/<number>/issue-field-values --input <file>`, which only `set_approved()` (Task 14) may reach. An `item-edit` is refused unless its `--project-id` equals the Project id that `apply` resolved live from the configured organization and Project number and handed to `Gh.set_project_id`; `apply` also compares that id with the one in `facts.json` and refuses on a difference, so the check never compares a value with itself; the organization and number are checked on every `item-add`. The `--input` file must sit directly in `tmp_dir`, the run's `tmp/` folder, which the caller passes in. A write is tried once and never retried by `Gh` (the caller re-reads, section 11); a token is scrubbed from the result as in `scrub`; the repository must be configured; the issue number is an integer; no Orca call.

Add `Gh.read_with_date(args)`: `gh api -i <path>` for an issue events path (or a read-only issue path) that returns the body and the `Date` header and refuses any other path; `_validate_api` already ignores `-i`, so only this method's path refusal is new.

Rewrite the text scan in `<tests>/test_gh.py` (lines 182 to 189), which today fails when `lib/gh.py` contains `POST`, `PATCH`, `PUT`, `DELETE` or `set_approved`: it must say that only `Gh.write` (and, after Task 14, `set_approved`) hold write text and that `Gh.read` and `Gh.validate` still hold none (checked by AST function name).

Tests in `<tests>/test_gh.py` (extend the existing denial cases): each write call is accepted exactly in its one form; a call with another repository, another organization, another `--project-id`, a bare `gh pr`, `gh issue edit`, `gh repo set-default`, `gh label create`, `POST repos/<owner>/<name>/labels`, a GraphQL `mutation`, an `--input` path outside `tmp_dir` and an `--input` path that is a symlink is refused; `Gh.write` makes exactly one transport call even when it fails; a failing write's error text has the token scrubbed; the existing read denials still pass unchanged (a read still refuses `-X` and `--input`).

Acceptance criteria:
- `<skill>/data/release-pieces.json` holds `write_calls`; `<nolive> uv run pytest <tests>/test_gh.py <tests>/test_names_match_watcher.py -q` passes with the rewritten scan.
- Every new `gh api` or `gh project` text line in `lib/gh.py` and in `release-pieces.json` has a row in the write-verb table of `tests/skills/test_worker_contract.py` (never-worker, as the 7 lines of I-1); `<nolive> uv run pytest tests/skills/test_worker_contract.py -q` passes.

Depends on: Task 6

## Task 8: Define the action journal and its schema

The design needs `apply-journal.tsv` (closed states `intent`, `verified`, `already-correct`, `skipped-closed`, `restricted`, `drift`, `failed` plus `left-alone`; one row per state change; an `intent` journal row before every call). In `<skill>/data/tsv-schemas.json` remove `apply-journal.tsv` from `not_built` and add its schema with the columns `seq`, `time`, `action id`, `story key`, `kind`, `state`, `observed before`, `desired`, `observed after`, `detail`, and the closed lists for `state` and `kind`; `closeout.JOURNAL_COUNT` in `<skill>/scripts/lib/closeout.py` already reads a `state` column from this file. Add `<skill>/scripts/lib/journal.py`: `append(run, row)` (append-only through `lib/tables.py`, one row at a time), `last_states(run)` (the last state per action id), `open_intents(run)` (action ids whose last row is `intent`) and `final(run, action_id)`. `detail` text that came from GitHub (an error line, a login, a title) goes through `render.untrusted_title`; `observed before`, `desired` and `observed after` keep the real value but may hold no newline or tab.

Tests in `<tests>/test_apply.py` (a new file; later tasks extend it): appending keeps earlier rows byte-equal; `open_intents` returns an action whose last row is `intent` and not one that was settled; a value with a newline is refused; a detail with a bidi control and a backtick comes out neutral; `closeout.board_counts` counts a journal made by the new writer as `tests/skills/test_iteration_plan_return_contract.py` line 430 expects.

Acceptance criteria:
- `apply-journal.tsv` is no longer under `not_built`; `<nolive> uv run pytest <tests>/test_apply.py <tests>/test_tables.py tests/skills/test_iteration_plan_return_contract.py -q` passes.
- A Grep of `<skill>/scripts` shows `lib/journal.py` as the only writer of `apply-journal.tsv`.

## Task 9: Plan the `move` ruling's Iteration row

The `move` ruling takes a story out of the plan (selection reason `moved`), so `<skill>/scripts/lib/writeplan.py` plans nothing for it and `live` does not read its key. In `<skill>/scripts/lib/live.py` `planned_keys` (line 39) also return each key of an effective `move` ruling (selection's latest-of-exclude-move-include rule, `lib/selection.py` lines 145 to 151) whose value is an iteration title; a `move` whose value is a person id (`lib/rulings.py` lines 194 to 196) is not an iteration move and gets no row. In `writeplan.build` add one `iteration` row per such key: `desired` is the ruling's iteration title, `observed before` is the live board value, order 2, reason `move-ruling`, `launch` `manual`; when the issue is not on the board the plan also gets that key's `board-add` row and the `iteration` row `requires` it (design 11.1: every action a `requires` names is a row of the plan). The board's iteration titles are not in `facts.json` (`lib/intake.py` lines 562 to 566 keep only the target and the ending iteration), so the plan does not check the title; `apply` resolves the iteration id live by name (Task 11) and journals the row `failed` with the reason "iteration not on the board" when none matches. It is the only row of any kind planned over a set value, it never gets an `approved` row and never blocks one of another story. Do not build the addendum, the iteration folder or any message (I-3).

Replace the I-1 test `test_a_recorded_move_ruling_yields_no_iteration_write_over_a_set_value` in `<tests>/test_never_overwrite.py` (line 500) with: a `move` ruling gives exactly one `iteration` row for the moved key with `observed before` the old iteration, `desired` the ruled one and `launch` `manual`, classified `write`; a moved key not on the board also gets a `board-add` row that the `iteration` row requires; a superseded `move`, one overruled by a later `include`, and one naming a person give no row; the other stories' rows are unchanged. Update the sentence "A recorded `move` ruling moves nothing on the board in this version." in `<skill>/scripts/lib/brief.py` (line 247), the assertion of the old sentence in `<tests>/test_brief.py` (lines 128 to 130) and the `move` sentence of `<skill>/refs/select.md` to say the ruling writes the Iteration of that one issue at `apply`.

Acceptance criteria:
- The new cases pass and the first fails on the base commit; `<nolive> uv run pytest <tests>/test_never_overwrite.py <tests>/test_ongoing_live.py <tests>/test_brief.py <tests>/test_select.py <tests>/test_intake.py -q` passes.
- `apply-plan.tsv` still has exactly the 14 columns, and a run with no `move` ruling produces a plan byte-equal to the base commit's (the existing test `test_the_verb_writes_exactly_the_fourteen_columns_and_a_second_run_leaves_the_file_byte_equal`).
- `<skill>/refs/select.md` stays within 60 lines.

## Phase 3: `apply`, its dry run and its row executors

## Task 10: Add the `apply` verb with its preconditions and the dry run

Create `<skill>/scripts/lib/apply.py` and register the verb in `<skill>/scripts/iterplan.py`: `register("apply", _apply, 11, _apply_args, writes=("apply-dry.md", "apply-journal.tsv", "apply-log.md", "restricted-writes.md"))`; remove `apply` from `NOT_BUILT_WAVE` (line 108) there (`ready-check` stays until Task 16). The `apply links` verb is a different registered name and keeps working. The flag of the verb is `--approved <approval id>` (without it, a dry run); the standard `--rebuild` flag that `writes=` gives it stays. The receipt of a run with `--approved` records the approval id.

Rewrite `<tests>/test_driver.py::test_a_verb_outside_the_i1_set_exits_2_saying_it_is_not_built_in_this_version` (line 76): it asserts that `apply` exits 2 with "not built"; use `build handoffs` and `publish-prep` (wave 8 and 12, which stay unbuilt) and drop the `apply` and wave 11 assertions; the line 95 area keeps `has_unbuilt_line` for 8 and 12 only.

Dry run: reads `apply-plan.tsv` and, for every row, the current value from GitHub with read calls only, and writes `apply-dry.md` with one `would` line per row (`would write`, `would leave: already correct`, `would leave: left alone`, `would skip: restricted`, `would skip: closed`) and the counts; it writes nothing to GitHub, journals nothing and never rewrites `apply-plan.tsv`.

`--approved <id>` preconditions, each a refusal with its code and exit 4 and nothing written: the id names a row of `approvals.tsv` (else `E-ITER-NOT-APPROVED`); that row's `plan_hash` equals `state.plan_hash(run)` (else `E-ITER-APPROVAL-STALE`); `live.stale_reason(run)` and `qa.plan_stale(run)` are empty (else `E-ITER-LIVE-STALE`: this is the wave 11 check that `apply-plan.tsv` is unchanged since the last live read, because `qa.plan_stale` compares the file with `plan-writes`' receipt hash and its inputs with the newest read); the newest live read is later than the approval row's `time` (else `E-ITER-LIVE-STALE`, G11); `review.refuse_while_blocking(run)` (`E-ITER-REVIEW-CAP`, exit 5); the authenticated account (`Gh.login()`) equals the config's writer login (`E-ITER-WRITER`, exit 4). Kinds the approval line dropped (`without <kind>`, column `without`) and kinds the config's `writes` object switches off are filtered out before any call; `skipped` is not a journal state, so each filtered row is listed in `apply-log.md` with its reason and is never journaled. A blocked-by kind in the plan is refused with `E-ITER-KIND-NOT-APPROVED`. `apply-log.md` is append-only with a header holding the UTC time, the approval id and the approver's exact line; the line and every GitHub-supplied name written there go through `render.untrusted_title`.

Tests in `<tests>/test_apply.py`: the dry run makes no write call (`FakeGh.write_calls()` empty, now counting Project calls) and leaves `apply-plan.tsv` byte-equal; each precondition refuses beside a passing case (no approval row, a stale plan hash, a ruling added after the approval, a newer live read, a live read older than the approval, a blocking review row, a `gh` account that is not the writer, a dropped kind, a switched-off kind). The passing order is approve, `live`, `plan-writes` (bytes unchanged), `apply`.

Acceptance criteria:
- `<nolive> uv run pytest <tests>/test_apply.py <tests>/test_driver.py <tests>/test_state.py -q` passes; `apply` no longer prints the not-built line or writes a wave 11 line (`ready-check` still prints its own not-built line until Task 16).
- The refusal cases write no row to `apply-journal.tsv` and make no write call.
- `tests/skills/test_iteration_plan_protocol.py` still passes except for the cases Task 23 updates (state which, in the notes of the run).

Depends on: Task 5, Task 6, Task 7, Task 8

## Task 11: Execute the board rows (`board-add`, `iteration`) with a read first and a read-back after

In `<skill>/scripts/lib/apply.py` add the row executor and its use for the Project kinds `board-add` and `iteration`. At the start of `apply --approved` resolve live, by name, the Project id from the configured organization and Project number (hand it to `Gh.set_project_id` and refuse with `E-ITER-REPO-REFUSED` when it differs from `facts.json`), the field ids and the iteration ids; none is stored. Stories go one after another, a story's rows by `writeplan.ORDER` and `SEQUENCE`. For each row, in this order: read the issue; a closed issue is `skipped-closed` with no call (this check comes before the `requires` check); then the `requires` check: an entry that is `verified`, `already-correct` or `left-alone` lets the row go on; an entry that is `restricted` or `skipped-closed` gives this row the same state with the reason `requires <action id>` and no call; an entry that is `failed` or `drift` makes this row `failed` with that reason and no call. Then read the current value: the desired value is journaled `already-correct` with no call; a `left-alone` row is journaled `left-alone` with the piece, the current value, the planned value and `blocks approved`; a re-read row whose value changed since planning is `drift`; the plan-time value gets an `intent` journal row, then one `Gh.write` call, then a read-back, then `verified` when the read-back shows the desired value; any third value is `drift`, never overwritten, listed; a write the account may not make (HTTP 403 or 404 on a repository the writer can read, or `restricted` set in the row) is `restricted` with the permission needed and the refusal seen, never a token; any other failed write is `failed`. After a timeout or a transport error the row is re-read and decided by the same cases, never retried blindly. Independent rows continue after a failure and nothing is reversed. A `move` ruling's `iteration` row (Task 9) is the one row written over a set value: its `observed before` is the plan-time value and the same three cases apply; an iteration title the board does not list is `failed` with the reason "iteration not on the board".

Tests in `<tests>/test_apply.py` with `FakeGh` rules for reads and writes: a write that succeeds and reads back is `verified` and the fake saw exactly one write call; a timeout after a successful add is re-read and journaled `verified` without a second write call; a third observed value is `drift` and no write follows; a closed issue is `skipped-closed` and its later rows take `skipped-closed` (reason `requires`), not `failed`; a read-only repository is `restricted` and its dependent rows are `restricted`; a row whose requirement `failed` is `failed` with the reason and no call; the second `apply --approved` run (no new `live`) writes nothing and journals every row `already-correct`; the item edit is never made for an issue not on the board; a `move` row writes over the set Iteration and reads back, and one naming an unknown title is `failed`; a Project id that differs from `facts.json` refuses before any write.

Acceptance criteria:
- Each case above passes beside a clean case; the journal of each holds an `intent` row before every write call and a final state per action.
- `<nolive> uv run pytest <tests>/test_apply.py <tests>/test_gh.py -q` passes; `tests/skills/test_worker_contract.py` passes for any new `gh` text line.

Depends on: Task 9, Task 10

## Task 12: Execute the issue and watcher rows, with the approved-since-planning check

In `<skill>/scripts/lib/apply.py` extend the executor of Task 11 to the kinds `assignee-remove`, `assignee-add`, `trigger-label`, `pipeline` and `status`, with the same closed-issue, `requires`, read-first, journal, read-back and `drift` rules. For assignees the set semantics of REQ 7.8 apply: `assignee-add` is `verified` when the login is in the set afterwards whatever else is there, `assignee-remove` when the login is gone and the others are untouched; an assignee counts only when the login is in the response and in the read-back. The trigger label is read first (`repos/<owner>/<name>/labels/<name>`): a label the repository lacks is a `failed` row with the reason "label missing" and no write call. Before the first watcher piece of a story (`trigger-label`, `pipeline`, `status`, `approved`) read the issue's `Approved` value (the `issue_field_values` shape of `lib/live.py` `approved_value`): when it is approved, or cannot be read, journal the story's watcher rows `drift` with the reason and write none (a trigger label added after an approval voids it, design 11.1 "An issue already approved"); the exception is a story whose journal already holds this run's `verified` `approved` action, where the watcher rows are read and journaled `already-correct` (a repeat run).

Tests in `<tests>/test_apply.py`: assignee add and remove read back by the set rule, a removal that leaves the others; the trigger label is added once and a missing label is a `failed` row with no write call; a story approved after planning gets `drift` on every watcher row and no write call; the same story on a repeat run with this run's verified `approved` action in the journal is `already-correct`; an unreadable approval is `drift`; Pipeline and Status are written only from empty (or `Backlog` for Status) and `None` is never written.

Acceptance criteria:
- The cases pass beside clean ones; `FakeGh.write_calls()` is exact for each.
- `<nolive> uv run pytest <tests>/test_apply.py <tests>/test_release_order.py <tests>/test_never_overwrite.py -q` passes.

Depends on: Task 11

## Task 13: Resume an interrupted journal and write `restricted-writes.md`

In `<skill>/scripts/lib/apply.py`: when `apply --approved` starts and `journal.open_intents(run)` lists actions whose last row is `intent`, settle each first by reading the current value and deciding with the same three cases (desired: `verified`; plan-time value: the write did not happen, so the row is attempted again in its order; a third value: `drift`), and journal the settle. A resumed run never writes a row whose final state is already `verified` or `already-correct`. Write `restricted-writes.md` in the run folder at the end of every `--approved` run from the journal's last `restricted` rows: one line per row with the story, the piece, the permission needed, the refusal seen and who can make the write; GitHub-supplied text through `render.untrusted_title`, never a token. (The planned `handoff/restricted-writes.md` is I-3; until then the brief lists planned restricted rows.) Only `apply` writes the file.

Tests in `<tests>/test_apply.py`: a journal that ends after an `intent` row whose write did succeed is settled `verified` with no second write; one whose write did not happen is attempted once; a settled third value is `drift`; the file lists a read-only repository's rows and holds no token and no raw bidi control.

Acceptance criteria:
- The interrupted-journal-resumed case passes in both directions; a Grep of `<skill>/scripts` shows no other writer of `restricted-writes.md`.
- `<nolive> uv run pytest <tests>/test_apply.py <tests>/test_untrusted_sites.py -q` passes.

Depends on: Task 12

## Phase 4: The `Approved` write and the read-back count rule

## Task 14: Add `set_approved()` and conditions (a) to (g)

Add to `<skill>/scripts/lib/gh.py` the one function `set_approved(g, ctx)` and the pure function `approved_refusals(ctx)` it calls first. `ctx` is a plain dataclass that `lib/apply.py` builds from reads made just before the write: the authenticated login and the config writer's login and role; the approvals row and the plan hash; the dropped kinds; the story's journal states; the issue payload and its `issue_field_values`; the Project item; the issue's events and the `Date` header of a fresh events read (`Gh.read_with_date`); the open blockers, the state of each `hard` prerequisite and the blocker read status; the repository's approver rule; the story's owner; the `Approved` field and option ids (resolved at wave 0, `lib/intake.py` lines 268 to 280). The function refuses (no write; the row journaled `failed` with `E-ITER-WRITE-FAILED` and the named reason) unless all hold: the account is the writer (`E-ITER-WRITER`) and the writer's person is the approver; an approvals row for the current plan hash exists and does not drop `approved` (`E-ITER-NOT-APPROVED`, `E-ITER-KIND-NOT-APPROVED`); (a) every other row of the story is `verified`, `already-correct` or a `left-alone` row whose `blocks approved` is `no`, read back in this run (a re-read row journaled `drift` fails it); (b) at least one whole second has passed since the trigger label's latest `labeled` event on GitHub's clock, measured by the `Date` header of a fresh events read (`apply` waits for the next whole second, bounded, and refuses on timeout); (c) the issue is not already approved, read just before the write, and an unreadable approval counts as approved; (d) the repository's approver rule is `yes` and the story's owner is not the writer; (e) the kind is on in the config and not dropped by the approval line; (f) no open blocker, no open `hard` prerequisite and a blocker read that did not fail; (g) the assignee set read back just before the write is exactly the owner's login. On success it makes the one call `Gh.write("approved", ...)` and the caller reads the value back from `issue_field_values`. The row `requires` every other row of its story.

Create `<tests>/test_approved_guard.py` (design section 14). Static scan of every file under `<skill>` (scripts, templates, refs, data, SKILL.md): the text of an `issue-field-values` write may appear only at three named sites: the `approved` entry of the `write_calls` table in `data/release-pieces.json` (found by its JSON key path), the validator lookup of that entry in `Gh.write`, and `set_approved()` (found by AST function name in `lib/gh.py`); a permit-table row or a validator pattern is told from a write by those exact sites, so a second entry in the table, a second function with the text, or the text in a ref, a template or `SKILL.md` fails; and every other argument list that names the field `Approved` is a read (as `tests/skills/test_issue_prepare.py` lines 257 to 260 scan). Planted negatives, each its own case: a second `issue-field-values` write added to a copy of a script, of a template, of a ref and of `data/release-pieces.json` (under another key) each fails the scan. `Gh.write("approved", ...)` called from any function other than `set_approved` raises.

Paired negatives, each beside the passing story and each refusing with `FakeGh.write_calls()` empty: an authenticated account other than the writer, a writer whose person is not the approver, no approvals row, an approval line that drops `approved`, a stale plan hash, a story with a `left-alone` row that blocks `Approved`; condition (a) with a failed earlier row and with a `drift` re-read row; (b) with a `Date` header in the same second as the label event; (c) with an approved issue and with an unreadable approval; (d) with an approver rule `no`, with `unknown`, and with the owner equal to the writer; (e) with the kind switched off in the config and with the kind dropped by the approval line; (f) with an open blocker, with an open `hard` prerequisite and with a failed blocker read; (g) with a co-assignee and with nobody assigned.

Acceptance criteria:
- `<nolive> uv run pytest <tests>/test_approved_guard.py <tests>/test_gh.py -q` passes with every negative refusing and no write call for it; the passing case makes exactly one write call and reads back `Yes`.
- The four planted-negative scan cases fail the scan as intended.
- `<nolive> uv run pytest <tests>/test_untrusted_sites.py tests/skills/test_worker_contract.py -q` passes.

Depends on: Task 12

## Task 15: Write the `approved` rows in `apply`, with the count rule and the exit codes

In `<skill>/scripts/lib/apply.py`, after the other rows of a story are final, build the `ctx` of Task 14 and call `set_approved()` for each `approved` row. An `approved` row whose action id already has a `verified` journal state (a repeat run) is read again, not trusted: `Yes` read back is journaled `already-correct` with no call, anything else is `drift`. A story with no `approved` row in the plan is listed as "start left to a person" (from `plan.start_left` of `plan-writes`) and is not a failure. After all rows, apply the read-back count rule (REQ 7.8, M32), per target iteration: the planned stories whose board Iteration read back equals the target must equal the planned stories minus the stories with a `skipped-closed` row, minus those whose `iteration` row is `restricted`, minus those whose `iteration` row is `left-alone` (a carried-over story keeps its old Iteration), minus those whose `iteration` kind the approval line dropped or the config switched off; each subtraction is listed by key in `apply-log.md`; any other difference exits 1 with `E-ITER-WRITE-FAILED`. Exit codes: 0 when every action's last journal state is `verified`, `already-correct`, `left-alone`, `skipped-closed` or `restricted` and the counts add up (restricted and held-back stories are escalations, outcome `partial`, still exit 0); 1 with `E-ITER-WRITE-FAILED` or `E-ITER-WRITE-DRIFT` when a last state is `failed` or `drift`, an `intent` is unsettled, or the count rule fails. Print the five counts (`written`, `unchanged`, `closed`, `restricted`, `mismatches`) in the `ITERPLAN apply` line, counted from the last journal state per action, and record the receipt inputs and outputs and the approval id.

Tests in `<tests>/test_apply.py`: a full replay of one story to `approved` (all eight kinds) exits 0 with counts that add up; one `drift` makes exit 1 and no `approved` write for that story; a carried-over story whose Iteration stays another value is listed in the subtraction and the counts still add up; the count rule fails when the fake reports a board value other than the target (exit 1 with every row `verified`); a story held back at planning by condition (f) (no `approved` row) is listed and the exit is 0; a closed issue and a read-only repository with a watcher story exit 0 with both escalated and no `failed` row; a repeat `apply --approved` on the same fake world writes nothing and exits 0; an approval removed between runs is `drift` on the repeat run.

Acceptance criteria:
- The cases pass; the exit code of each state combination is asserted.
- `<nolive> uv run pytest <tests>/test_apply.py <tests>/test_approved_guard.py <tests>/test_never_overwrite.py -q` passes.

Depends on: Task 13, Task 14

## Phase 5: `ready-check`, the end of wave 11 and the close

## Task 16: Build the `ready-check` verb

Create `<skill>/scripts/lib/readycheck.py` and register `ready-check` (wave 11, read only); remove it from `NOT_BUILT_WAVE` in `<skill>/scripts/iterplan.py`. It receives a read-only wrapper around `Gh` that exposes only the read methods (`readycheck.py` never names `write`; a static test asserts it). For each story whose `approved` row this run journaled `verified`, read the issue, its events, its comments (created and edited times), its timeline `renamed` events, the body's last-edit time and its Project item live, and apply the eight watcher checks of section 11.1's table (`cli/issue_watch/predicates.py` lines 282 to 432 for the check order) and the claim's one extra check (an open blocker). Report each failing story with the watcher's skip word from `<skill>/data/release-pieces.json` `watcher_skip_words` (`unassigned`, `assigned_other`, `not_approved`, `events_incomplete`, `approval_before_trigger`, `project_mismatch`, `ready_level_none`, `revalidation_failed`, `edited_after_approval`) or the skill's own word `blocked` (`own_skip_word`), which is also reported for an open blocker and for a blocker read that failed. A story with no `approved` row (held back by (f), (g), a left-alone value, `without approved`, an approver rule that is not `yes`, or the writer's own story) is listed as "start left to a person" with its reason and is never a failure. `ready-check.md` has exactly two sections: "Would be skipped by the watcher" (each story this run approved that is listed with a skip word or `blocked`) and "Start left to a person" (every story with no `approved` row, the writer's own stories included); the exit code and the result block read only the first section (R4-F2). Output: `ready-check.md` in the run folder (one writer, this verb; GitHub-supplied names through `render.untrusted_title`) and the `ITERPLAN ready-check` line; exit 1 with `E-ITER-WATCH-NOT-READY` only when a story this run approved is listed with a skip word or `blocked`, exit 0 otherwise. For `events_incomplete` and `approval_before_trigger` the file gives the person the repair of the watcher's setup guide (clear `Approved` or set it to another value, wait a few seconds, set it to `Yes` again) as text only.

Create `<tests>/test_ready_check.py`: one paired negative per skip word (`unassigned`, `assigned_other`, `approval_before_trigger`, `not_approved` with an approval set by a bot account and with one removed later, `project_mismatch`, `ready_level_none`, `edited_after_approval` for a body edit, a comment and a rename, `events_incomplete`, `revalidation_failed`) and for `blocked` (an approved story whose issue gained an open blocker after `live`, and one whose blocker read failed), each beside a ready story; a story left unapproved on purpose is listed and the exit is 0; the verb makes no write call in any case; the skip words of the file equal `release-pieces.json`.

Acceptance criteria:
- `<nolive> uv run pytest <tests>/test_ready_check.py <tests>/test_names_match_watcher.py <tests>/test_driver.py -q` passes.
- `FakeGh.write_calls()` is empty for every `ready-check` case.
- `<tests>/test_untrusted_sites.py` passes with the new module (allowlist entries only for compared-not-shown uses, each with its reason).

Depends on: Task 14

## Task 17: End check of wave 11, board counts in the escalations, and the lock order of `status --final`

In `<skill>/data/vocabulary.json` remove 11 from `unbuilt_waves` (so `lib/intake.py` lines 604 and 644 stop writing and checking the line `wave 11 not built in this version`, and `closeout.unbuilt_waves` stops reporting it); a run made by I-1 that still holds that line is harmless. In `<skill>/scripts/lib/state.py` replace `ends_11` (line 857): approval row for the current plan hash exists (`ends_10`); the newest `apply` receipt that records an approval id is ok (exit 0, so the count rule held: design G13); `journal.last_states(run)` holds an entry for every row of `apply-plan.tsv` that is not filtered out and none is `intent`, `failed` or `drift`; the newest `ready-check` receipt is ok and `ready-check.md` exists and is later than the journal's last row; and `qa.plan_stale(run)` is empty. A run with no approval is not at the end of wave 11. Set `WAVE_INPUTS[11]` to hash `@plan`, `approvals.tsv` and `apply-plan.tsv`.

In `<skill>/scripts/lib/closeout.py`: `board_counts` and `escalations` read `journal.last_states` (the last state per action), not every row, so a repeated run does not double the counts and a failure fixed later stops escalating; make `last_states` tolerant of a journal with fewer columns than the schema (read only `action id` and `state`). Add to `escalations` one item per last state that waits on a person: `failed` (story and reason), `drift` (the piece and the value now), `restricted` (who can make the write) and each story that `ready-check.md` lists in its section "Would be skipped by the watcher" (never its section "Start left to a person": design 11.1 says those stories are not failures, so they are not escalations), each with its one next step (R4-F2), and one item that states the board counts (`written`, `unchanged`, `closed`, `restricted`, `mismatches`) only when `closed`, `restricted` or `mismatches` is non-zero (R3-F1: a clean run that wrote rows adds no counts item and has only the two not-built escalations, "wave 8 is not built" and "wave 12 is not built"). Fix `status --final` in `<skill>/scripts/iterplan.py` `_status` (lines 2410 to 2415): check that this session holds the lock before `result.md` is written (`state.lock_holder` and the session; refuse with `E-ITER-RUN-LOCKED` as `closeout.close` does for another session's lock), so a refused `--final` leaves no `result.md`.

Update every test and fixture the removal breaks, in this task: `tests/skills/test_iteration_plan_return_contract.py` (lines 117 to 123 and 231 to 261, the "wave 11 is not built" escalation, and lines 441 to 445, a 3-column journal fixture), `tests/skills/fixtures/iteration_plan_return/partial.md` ("three waves are not built"), `<tests>/test_intake.py` (lines 289 to 291), `<tests>/test_replay_fixture.py` (lines 299 to 301, the `ENDS[11]` assertion), `<tests>/test_state.py` (lines 403 to 407) and `<tests>/test_render_status.py` (lines 164 to 166, "wave 11 is not built"); `<tests>/test_driver.py` was reduced by Task 10.

Failing-first tests: after an apply with one `failed`, one `drift` and one `restricted` row the result block's `escalations` names each, states the counts (assert their values) and `outcome` is `partial`; the result block of a clean run is asserted at three points against what `closeout.escalations` produces (it adds one "wave N has not ended (<reason>)" item for the wave `state.next_wave` returns unless that wave is unbuilt, then the review-rows item, then one "wave N is not built" item per unbuilt wave that has its record line): right after `apply --approved` the block holds the item "wave 11 has not ended" plus the two not-built items; after `ready-check` and before `status --final` it holds "wave 13 has not ended" plus the two; the block that `status --final` writes (after `closeout.close`, so `next_wave` returns none) has `outcome: partial`, `wave: 13` (`closeout.last_wave`), `escalations` exactly "wave 8 is not built" and "wave 12 is not built" as `closeout.escalations` words them, `next` "install a later increment of the skill, then resume this run", the journal's counts in `board`, and no failed, drift, restricted or board-count item, whatever stories the writer owns (R4-F1, R4-F2; waves 8 and 12 stay unbuilt until I-3); a repeat apply does not double the counts; `status --final` while another session holds the lock exits 4 and leaves no `result.md`; `ends_11` holds only after a clean apply and ready-check, fails with one `drift` row, fails when every row is `verified` but the count rule made `apply` exit 1, and an `apply-plan.tsv` edit afterwards makes it stale; a fresh run that stops after wave 10 reports `outcome: partial` with the approval or wave 11 escalation, not "wave 11 is not built".

Acceptance criteria:
- The lock-order test and the escalation cases fail on the base commit and pass after.
- `<nolive> uv run pytest <tests>/test_state.py <tests>/test_driver.py <tests>/test_render_status.py <tests>/test_intake.py <tests>/test_replay_fixture.py tests/skills/test_iteration_plan_return_contract.py -q` passes.

Depends on: Task 15, Task 16

## Phase 6: The paired negative suites, the replay and the opt-in smoke test

## Task 18: Add the write cases to `test_release_order.py` and `test_never_overwrite.py`

I-1 holds the planning cases of these files. Add the cases that run the writes (each beside a passing case), using the same world builders (`<tests>/snapworld.py` `World`, `make_run`; the `inputs` and `plan_of` helpers in each file) and the order approve, `live`, `plan-writes`, `apply`: in `<tests>/test_release_order.py` the per-story order of section 11.1 as the journal shows it (`board-add`, `iteration`, ruled removals, owner add, label, `pipeline`, `status`, then `approved` last); `approved` written only after every other row is `verified`, `already-correct` or a non-blocking `left-alone` row and read back; never on an issue already approved, which also gets no label, Pipeline or Status; never on one whose approval cannot be read; a failed earlier row holds `approved` back; a Pipeline or Status that was `already-correct` at planning and changed before `apply` is journaled `drift` on its re-read row and holds `approved` back; a repository whose approver rule is `no` or `unknown` and a story the writer owns get no `approved` call (no row at planning); an open blocker, an open `hard` prerequisite and a failed blocker read get no `approved` row at planning, and the same conditions appearing after planning make the guard refuse (the guard cases of Task 14 run through `apply` here); an assignee set that is not exactly the owner gets none; the 81st trigger-labelled story of one owner is not labelled; a `Date` header in the label's second makes `apply` wait and then write once; `None` is never written. In `<tests>/test_never_overwrite.py`: for each piece, not set is written, at the planned value is `already-correct` with no write call, another value is `left-alone` with no write call and the brief's "Left alone" section lists it; a leaving person's story with an `assignee-remove` ruling ends with exactly the owner assigned and gets `approved`, and the same story with no ruling keeps the old login and gets none; a value that changes after planning is `drift`, never overwritten; a `move` ruling's `iteration` row is the only Iteration write over a set value.

Acceptance criteria:
- `<nolive> uv run pytest <tests>/test_release_order.py <tests>/test_never_overwrite.py -q` passes and each new negative asserts both the journal state and that `FakeGh.write_calls()` holds no call for the refused piece.
- The existing planning cases of both files are unchanged and pass.

Depends on: Task 15

## Task 19: Extend the offline replay with the write waves and the five negative cases

In `<tests>/test_replay_fixture.py` (the offline Iteration-4-shaped run through waves 0 to 9, built from `<tests>/replay_data.py`) extend the replay through waves 10 and 11 with the fake `gh`, in the working order: `live`, `plan-writes`, `brief`, `ruling approve`, then a second `live`, `plan-writes` (bytes unchanged, plan code unchanged), `apply` (dry run, then `--approved`), `ready-check`, `status --final`; the block that the final `status --final` writes has `outcome: partial`, `wave: 13`, exactly the two not-built escalations ("wave 8 is not built" and "wave 12 is not built") and the board counts of the journal in its `board` key, no other escalation; the writer's own stories (60 of the 129 in this replay) appear in `ready-check.md` under "Start left to a person" and not in the block (R4-F1, R4-F2). Add the paired negative cases of the design as separate tests on the same replay world, each with its expected journal and exit code and the exact number of write calls the fake saw: a timeout after a successful add; a third observed value; a closed issue (rows `skipped-closed`, later rows `skipped-closed`, exit 0, escalated); a read-only repository with at least one watcher story (rows `restricted` including that story's dependent rows, listed in `restricted-writes.md`, exit 0 with escalations); an interrupted journal resumed.

Acceptance criteria:
- `<nolive> uv run pytest <tests>/test_replay_fixture.py -q` passes; each of the five negative cases asserts its journal states, its exit code and its write-call count.
- The sequence in the test is the working order; a variant that runs `apply` right after `ruling approve` with no second `live` refuses with `E-ITER-LIVE-STALE`.

Depends on: Task 17

## Task 20: Extend the untrusted-string scan to the write path

In `<tests>/test_untrusted_sites.py` add the new files to both scans (the string-building scan and the worker-text scan): `lib/apply.py`, `lib/journal.py`, `lib/readycheck.py` and the write helpers of `lib/gh.py`. Add a behaviour test that plants an injected phrase, a backtick, a bidi control and a Markdown link in an issue title, a login, a label name, an error line from `gh` and a Project option name, runs the replay world's `apply` and `ready-check`, and asserts that `apply-dry.md`, `apply-log.md`, the `detail` column of `apply-journal.tsv`, `restricted-writes.md` and `ready-check.md` hold none of them raw (the real value appears only in the machine columns that need it). A paired negative inside the file: a copy of `lib/apply.py` that writes one name into `apply-log.md` without `untrusted_title` fails the scan.

Acceptance criteria:
- `<nolive> uv run pytest <tests>/test_untrusted_sites.py <tests>/test_untrusted_names.py -q` passes and the paired negative fails the scan as intended.

Depends on: Task 17

## Task 21: Add the opt-in live smoke test for the board write

In `<tests>/test_live_smoke.py` (today it runs the read verbs when `ITERPLAN_LIVE_CONFIG` is set) add `test_apply_live_smoke_on_a_throwaway_item`: skipped unless both `ITERPLAN_LIVE_CONFIG` and a new variable `ITERPLAN_LIVE_WRITE_ITEM` (the throwaway issue key the team names) are set; it refuses to run when the item's repository has the issue watcher enabled; it runs `apply --approved` on a plan that holds only that item, with `without approved` in the approval line unless the new variable `ITERPLAN_LIVE_WRITE_APPROVED_OK` is also set by the owner for a repository whose watcher is not enabled. By default the test is collected and skipped with a reason that names the variables and says it needs the owner's yes and a throwaway item the owner names. Nothing runs it in this plan.

Acceptance criteria:
- `<nolive> uv run pytest <tests>/test_live_smoke.py -q` reports the new test as skipped, not failed, and no `gh` process starts.
- The skip reason text names both variables and the owner's yes.

Depends on: Task 17

## Phase 7: Registration for what I-2 changes

## Task 22: Update the approval brief for a build that writes

In `<skill>/scripts/lib/brief.py` replace the `OPENING` sentence (line 33, "Approval records your go; nothing is written to GitHub until increment I-2.") and the checker that requires it (around line 406) with a sentence that says in plain words what a yes does: it lets `apply --approved` write the rows listed below to GitHub, in the order shown, with `approved` last for each story the watcher may start and only from the writer account. Update `<skill>/templates/build/approval-brief.md` to match, and the text of `<skill>/refs/approve.md` (lines 3 and 13). The watcher paragraph and the "Left alone" section stay. Update `<tests>/test_brief.py` for the new opening (the checker refuses a brief with the old sentence and one that has none, beside a brief with the new one).

Acceptance criteria:
- `<nolive> uv run pytest <tests>/test_brief.py <tests>/test_replay_fixture.py -q` passes; a Grep for `until increment I-2` in `<skill>` finds nothing.
- The brief still holds the watcher paragraph and the `Left alone` section.

Depends on: Task 15

## Task 23: Register the built wave in the skill text, the command, the docs and the mirrors

Update, each within its line cap: `<skill>/SKILL.md` (wave table row 11 loses "not built in this version"; line 26, line 52 and line 91 ("Write to GitHub ... in this version") drop wave 11; `apply` and `ready-check` are described), `<skill>/refs/apply.md` (rewritten as the built ref, at most 60 lines: preconditions and the departure from REQ 7.8 stated in the Constraints, the order approve, `live`, `plan-writes`, `apply`, the journal states, `left-alone`, the count rule and exit codes, `restricted-writes.md`, `ready-check`, what stays unbuilt), `<skill>/refs/files.md` (`apply.md` no longer scaffolding; list `apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`, `ready-check.md` with their one writer verb), `<skill>/refs/errors.md` and `<skill>/data/error-codes.json` (the codes already exist; make the wave and when texts match the built behaviour and keep the 37 in the three places equal), `<skill>/refs/return-contract.md` (line 7: wave 11 now ends by its end check), `src/superclaude/commands/iteration-plan.md` (line 16: waves 8 and 12 and the refresh are not built; the board write is), `CHANGELOG.md`, `docs/user-guide/commands.md` and `docs/designs/sc-iteration-plan.md` (the mechanical copy of `<design>`, unchanged except where I-2 changed a statement of what is built; no absolute worktree path and no personal names). In `tests/skills/test_iteration_plan_protocol.py` move `apply` from `UNBUILT_REFS` (line 32) to the built refs, so the Scaffolding rule and the 25-line cap (lines 146 to 154) no longer apply to it and the built-ref cap of 60 does, and fix the `apply.md` edit at lines 609 to 612. Do not change `src/superclaude/core/HOW-WE-WORK.md`. Then run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- `<nolive> uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py tests/skills/test_iteration_plan_return_contract.py tests/skills/test_worker_contract.py <tests> -q` passes (the whole `<tests>` folder, with the one skipped live smoke test).
- `make verify-sync` reports everything in sync, `git status --short` shows no path under `.claude/` staged, and `grep -rn 'src/superclaude' <skill> src/superclaude/commands/iteration-plan.md` has no new hit.
- `uv run --no-project --with ruff==0.15.20 ruff check src/ tests/` and `ruff format --check src/ tests/` pass.

Depends on: Task 17, Task 19, Task 20, Task 21, Task 22
