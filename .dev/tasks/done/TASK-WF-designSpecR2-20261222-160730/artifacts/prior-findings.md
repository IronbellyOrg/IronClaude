review: 2 of 4

Review 2 of 4 of the revised plan against its baseline and the prior report. I could not compute sha256 values, so I rely on the hashes you supplied. My Reads came from the paths you gave.

## Step 1: evidence block

Roles: CANDIDATE is `TASK-WF-designSpecR2-20261222-155330.md`. BASELINE is `TASK-WF-designSpecR2-20261222-145506.md`. PRIOR is `reflect-pre/REPORT.md`. The diff is the supplied `/tmp/rereview-diff.txt`.

Five of the changed lines are very long. For those I quote the changed fragment verbatim and give the diff-file line numbers; the whole line is in the diff file.

Hunk at line 24 (F1, Constraints rule):

```
BEFORE (baseline)
< - Every template and text edit is located by its quoted whole-line text; ... No existing assertion is deleted or loosened. All Python commands use `uv run`.
AFTER (candidate)
> - Every template and text edit is located by its quoted whole-line text; ... No existing assertion is deleted or loosened; the only change to an existing test is the insertion-only edit of expected output lists that Task 17 names (F1). All Python commands use `uv run`.
```

Hunk at line 243 (F1, Task 16 acceptance):

```
BEFORE
< - `uv run python -I -c "import ast,sys; ast.parse(open('src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py').read())"` exits 0, `uv run ruff check src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` exits 0, and `uv run pytest tests/skills/test_issue_prepare.py -q` still passes before the new tests of Task 17 (the existing drift tests `test_the_mutation_text_equals_the_one_project_writer` and `test_the_items_query_reads_status_and_pipeline_as_the_watcher_does` pass unchanged).
AFTER
> - `uv run python -I -c "import ast,sys; ast.parse(open('src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py').read())"` exits 0, `uv run ruff check src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` exits 0. The tests of `tests/skills/test_issue_prepare.py` are not a gate of this task, because the new rows change the expected output of five of them; they pass after Task 17 (F1).
```

Hunk at line 253 (F1, Task 17; changed fragment only):

```
BEFORE
< Edit `tests/skills/test_issue_prepare.py`, extending its scripted `World` fake and adding tests; change or remove no existing test. In `World.node` add ...
AFTER
> Edit `tests/skills/test_issue_prepare.py`, extending its scripted `World` fake and adding tests. After the `World` extension, the only edit allowed to an existing test is the insertion of the new rows into the expected output of these five tests, with no assertion deleted or loosened (F1): `test_both_fields_go_in_one_post_and_are_read_back_by_option_name`, `test_a_second_run_finds_the_values_in_place_and_posts_nothing` and `test_a_field_the_organization_lacks_is_reported_and_the_other_is_still_set` (each list gains its own `Project Priority` row and `Priority check` row), `test_a_closed_issue_gets_no_field_read_or_write` (its list gains only the `Project Priority` row) and `test_a_run_with_every_item_stays_inside_the_call_budget` (it gains the checks for the two new rows). In `World.node` add ...
```

Hunk at line 256 (F1, Task 17 acceptance):

```
BEFORE
< - `uv run pytest tests/skills/test_issue_prepare.py -q` passes in full and the number of tests only grows.
AFTER
> - `uv run pytest tests/skills/test_issue_prepare.py -q` passes in full after this task, the number of tests only grows, and the existing drift tests `test_the_mutation_text_equals_the_one_project_writer` and `test_the_items_query_reads_status_and_pipeline_as_the_watcher_does` pass unchanged (F1).
```

Hunks at lines 40 and 61 (F2; Task 61's changed fragment only):

```
BEFORE
< ... except `Priority value line lacks the level phrase` and `Acceptance Criteria is not before the closing headings`, which are each shown once by an in-memory call outside the 28 items.
AFTER
> ... except `Priority value line lacks the level phrase`, `Acceptance Criteria is not before the closing headings` and `Acceptance Criteria is not after Priority`, which are each shown once by an in-memory call outside the 28 items; Task 3 defines the call (F2).
```

The Task 3 end added this (line 61):

```
> ... save only its summary line and its `FAILED` lines to `./artifacts/t3-red-run.txt`. Outside the 28 items (F2), a short in-memory check, a plain script run once and not a test item, shows the three messages that none of the eight mutations produces: `Priority value line lacks the level phrase`, `Acceptance Criteria is not before the closing headings` and `Acceptance Criteria is not after Priority` (for the last one, a body whose `## Acceptance Criteria` sits above `## Priority`); its result is written as one line to `./artifacts/t3-red-run.txt`.
```

Hunks at lines 22, 278, 284 and 304 (F3):

```
AFTER (line 22, added to the Scope list)
> ... `tests/commands/test_issue_command.py`; `tests/skills/test_worker_contract.py` (the classification keys of its write-verb audit only, no assertion deleted or loosened; F3); `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`; ...
> ... `tests/skills/test_worker_contract.py` lies outside it too, and the coordinator's approval of this plan is the yes for it (F3).
AFTER (end of Task 19 body, line 278)
> ... After the text edits of Tasks 7, 18 and 19, run `test_every_write_verb_hit_is_classified` and `test_classification_table_has_no_stale_entries` in `tests/skills/test_worker_contract.py`; for every changed or new write-verb line of `SKILL.md`, `refs/create.md`, `refs/labels.md` or `refs/prepare.md`, update or add the `WRITE_VERB_CLASSIFICATION` key (path, verb, stripped line text) with the same category and a reason of the same kind as the line it replaces (the entries at `tests/skills/test_worker_contract.py:4628-4724` show the shape) (F3).
AFTER (new Task 19 acceptance bullet, line 284)
> - `uv run pytest tests/skills/test_worker_contract.py -q` passes, and `git diff origin/integration -- tests/skills/test_worker_contract.py` shows only classification entries (F3).
AFTER (Task 21, line 304, changed fragments)
> ... (the four extra files and the helper, refs, `SKILL.md`, `commands/issue.md` and test files of the Priority write path, among them `tests/skills/test_worker_contract.py` (F3)) and the owner's words ...
> ... `tests/skills/test_issue_prepare.py tests/skills/test_issue_worker_agents.py tests/skills/test_worker_contract.py tests/cli/test_issue_body_templates.py ...`
```

Also changed: line 6, the slug.

Self-check (I cannot run commands, so I re-Read instead): I re-Read the candidate at lines 22, 24, 40, 61, 243, 253, 256, 278, 284 and 304. Every AFTER quote above is present there. The BEFORE quotes come from the supplied diff.

## Status of each prior blocking finding

### F1: resolved

- **Gate removed.** Task 16 no longer requires `tests/skills/test_issue_prepare.py` to pass. Line 243 now says the tests "are not a gate of this task" and "pass after Task 17". The order is Task 16 (no test gate), then Task 17 (full pass at line 256). That is executable.
- **Existing tests change only by row insertion.** Task 17 allows only insertion of new rows into five named tests, with "no assertion deleted or loosened". The Task 17 acceptance bullet "shows no removed assertion line" is unchanged and still consistent.
- **The five named tests exist.** I confirmed them in `tests/skills/test_issue_prepare.py` at lines 1025, 1052, 1079, 1152 and 1180. The two drift tests exist at lines 1338 and 1342.
- **The right five break.** The first three assert whole output lists ending `prepare: complete` or `prepare: partial` (lines 1029-1033, 1058-1062, 1085-1089). The closed-issue test (line 1155) is also a whole list. The call-budget test (line 1180) uses `*BOTH[2:]`.
- **No other existing test needs a change.** I checked every other test that reaches `--priority`:
  - `test_only_the_value_that_differs_is_posted` compares only `lines[:2]`. `ITEM_ORDER` (`issue_prepare.py:86-94`) puts `Complexity` and `Priority` first, and the plan inserts the new rows after `Priority`, so it still passes.
  - `test_a_failed_organization_lookup_writes_nothing` and `test_a_write_that_reads_back_different_is_not_applied` use `in lines`, a last-line check, or a post count, so they still pass.
  - `test_a_bad_field_word_is_a_usage_error_with_no_gh_call` stops before any call.
  - Other `--priority` hits in `tests/` belong to different tools, such as `test_release_testing_file_tests.py` and `tests/engine/test_zero_invocation.py`.
- **Closed-issue list gains only `Project Priority`.** `prepare` returns right after `mark_closed` (`issue_prepare.py:1236-1238`), so no check row appears there. That matches the plan's claim, assuming `priority_check` is called from `prepare`. See note N4.
- **Other tests I checked are unaffected.** Without `--priority`, the new code adds no calls and no rows. `tests/skills/iteration_plan/test_names_match_watcher.py` reads only constants, not `ITEM_ORDER`.
- **One side effect, graded Medium (N1).** The new sentence in Constraints (line 24) is wider than it should be.

### F2: resolved

- **The missing message now has a defined check.** Line 61 shows `Acceptance Criteria is not after Priority` by an in-memory call on a body whose `## Acceptance Criteria` sits above `## Priority`. It sits outside the 28 items and is written to `t3-red-run.txt`.
- **The line 40 exception list is consistent with Task 3.** It names the same three messages and points at Task 3 ("Task 3 defines the call (F2)").
- **The message text is the one Task 1 defines (line 34).** The message does not need a new count.
- **The counts did not change.** Task 2 still says 19 items (8+1+8+2). Task 3 still says 28 items in six groups and 9 failed (8 T-real plus T6) / 19 passed. The new check is a script, not a test item, so no count site needs to change.
- **Residual defect, graded Medium (N2).** The new line conflicts with the "only" wording of acceptance bullet 3.

### F3: resolved

- **In Scope.** `tests/skills/test_worker_contract.py` is in the Scope list (line 22), limited to classification keys with no assertion deleted or loosened. The same line says it lies outside the issue's own list and that the coordinator's approval is the yes. Line 304 repeats that for the notes, and nothing in the candidate calls the file out of scope.
- **Both test names exist.** `test_every_write_verb_hit_is_classified` is at line 5244 of `tests/skills/test_worker_contract.py`, and `test_classification_table_has_no_stale_entries` is at line 5248. `WRITE_VERB_CLASSIFICATION` is at line 3386.
- **The key shape matches.** The key is a (path, verb, stripped line) tuple (`_scan_write_verbs`, lines 3278-3299; `_check_all_classified`, lines 3302-3309). The `sc-issue-protocol` entries at lines 4620-4727 cover `SKILL.md`, `refs/create.md` and `refs/labels.md`.
- **Runs after the edits.** Task 19 runs both tests "after the text edits of Tasks 7, 18 and 19" and updates keys for every changed or new write-verb line. Task 19 depends on Task 18 and Task 7, so the order holds.
- **Task 7 and Task 18 edits are covered.**
  - The Task 7 line-86 sentence and the four rows of `SKILL.md` do not mention the audited verbs (`git add`, `commit`, `push`, `merge`, `stash`, `gh pr`, `gh api`), so they add no hits.
  - The Task 18 edits to `create.md` and `labels.md` do touch write-verb lines. The classification file already holds entries for those lines (`create.md`: 6 lines, `labels.md`: 1 line).
  - The `SKILL.md` edit in Task 19 hits entries at lines 4620-4655.
- **`commands/issue.md` is not a problem.** It has no write-verb hits, so it needs no key.
- **Gates cover it.** Task 19 acceptance (line 284) and the Task 21 focused run (line 304) both include the file.
- **The helper script is not a problem.** `issue_prepare.py` is scanned (all files under `skills`) but has no verb hits today. Task 16's docstring edit is unlikely to add one, and Task 21 would catch it.
- **No other test in that file pins the rewritten sentences.** `other than Complexity` appears only in `tests/skills/test_issue_protocol.py` and `tests/commands/test_issue_command.py`, which Task 19 already names.

## New findings

### N1. Medium (origin=changed): the new Constraints sentence says the only change to an existing test is Task 17's

Line 24 now reads: "the only change to an existing test is the insertion-only edit of expected output lists that Task 17 names (F1)". The candidate also tells the implementer to change existing tests in other tasks:
- Task 19 turns the pinned strings of `test_write_any_issue_field_other_than_complexity_stays_in_both_files` and two others into new text.
- Task 7 changes `BUG_SIMPLE`, `plan_section_problems` and the emptied-body slice.
- Task 13 renames a test and changes `_COMMON`.

An implementer who read the Constraints literally could not pass Task 19's "passes in full" bullet. I graded it Medium, not blocking. Each of those tasks states its own change explicitly and says "no assertion deleted or loosened", so the specific task text is the natural reading. That reading is a guess on the implementer's side, so it fits Medium and not a hard contradiction. The fix is to say the rule covers the helper tests of Task 17 only, or to add "and the pin changes that Tasks 7, 13 and 19 name".

### N2. Medium (origin=changed): the new line conflicts with acceptance bullet 3 of Task 3 ("only the summary line and the FAILED lines")

This is the reviser's open question. Bullet 3 (line 68) says `t3-red-run.txt` "holds only the summary line and the `FAILED` lines". The revision adds one more line to the same file (the in-memory result at line 61). The size-estimate line of bullet 4 already conflicted with bullet 3 in the baseline, so the conflict was not new. The exit-status line that bullet 2 asks for conflicts too. The purpose is clear: no verbose log. I do not call it blocking, because the intent is plain and no implementer builds something wrong from it. A reviewer who applies "only" literally could fail the file on a pass. The fix is one phrase: "the summary line, the `FAILED` lines, the in-memory check line and the size line, never the full output".

### N3. Note (origin=changed): "a plain script run once" can be read as bare `python`

Line 61 says "a plain script run once". The Constraints (line 24) say "All Python commands use `uv run`", and the user's rules forbid bare `python`. No script is saved, so nobody can rerun it. This is wording only. Say `uv run python -I -c ...` in Task 3.

### N4. Note (origin=changed): Task 16 does not say where `priority_check` is called

Line 240 says `priority_check(ctx, report, issue)` runs "after both ran", but it does not say it is called from `prepare` after the open-issue sync. The closed-issue claim in Task 17 (only a `Project Priority` row) holds only if the call sits after the `mark_closed` return. Today `prepare` returns at `issue_prepare.py:1236-1238`, and `issue` exists only there, so the natural place is right. This is a form gap.

## Follow-up candidates

These are Medium and minor findings; none blocks.

- N1 (Medium).
- N2 (Medium).
- N3 (minor).
- N4 (minor).
- Carried from the prior report and unchanged here (not rechecked this round): F4 (Task 12 and 13 dependencies), F5 (case-insensitive Project option match), F6 (call count recorded before the fake exists), F9.

## Coverage

I covered:
- every hunk of the supplied diff (lines 6, 22, 24, 40, 61, 243, 253, 256, 278, 283a284 and 304);
- the three prior blockers against the candidate;
- the test files `tests/skills/test_issue_prepare.py`, `tests/skills/test_worker_contract.py` and `tests/skills/iteration_plan/test_names_match_watcher.py`, and the helper `issue_prepare.py` (`ITEM_ORDER`, `prepare`, `mark_closed`);
- Tasks 1 to 21 of the candidate, read in full for context.

I did not run anything, so the sha256 values and test outcomes rest on static reading.

scoped PASS: changed lines + prior blockers; 2 critical or major finding(s) deferred, demoted or withdrawn (the two Medium findings N1 and N2, labelled MAJOR and left for the Medium pass).

verdict: PASS

## Findings block

```findings-v1
{"id": "N1", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "the only change to an existing test is the insertion-only edit of expected output lists that Task 17 names", "anchor2": "the two asserts of `test_command_and_skill_agree_on_the_new_create_boundaries` become the new line", "refs": ["F1", "Task 7", "Task 13", "Task 17", "Task 19"], "claim": "Medium: the Constraints sentence says Task 17's list edits are the only change to any existing test, but Tasks 7, 13 and 19 also change existing tests, so a literal reading makes Task 19's 'passes in full' bullet unpassable; the task-level text wins on the natural reading, so it is not blocking."}
{"id": "N2", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "holds only the summary line and the `FAILED` lines, never the full output", "anchor2": "its result is written as one line to `./artifacts/t3-red-run.txt`", "refs": ["F2", "Task 3"], "claim": "Medium: the revision adds the in-memory result line to t3-red-run.txt, which a literal reading of 'only the summary line and the FAILED lines' forbids (the size line and exit status line already strained it); the intent of no verbose log is clear, so it is not blocking."}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "a short in-memory check, a plain script run once and not a test item", "refs": ["F2", "Task 3"], "claim": "Note: 'a plain script' can be read as bare python, which the all-Python-uses-uv-run rule forbids, and no script is saved to rerun."}
{"id": "N4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "after both ran, a new function `priority_check(ctx, report, issue)` collects the issue's labels", "refs": ["F1", "Task 16", "Task 17"], "claim": "Note: Task 16 does not say priority_check is called from prepare after the open-issue sync, which Task 17's closed-issue list (only a Project Priority row) relies on."}
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
```