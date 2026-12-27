---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-175755
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1778, part 2 of 3: the planning skill refuses bad input instead of crashing

Source: ./source.md
Goal: The planning skill refuses the seven kinds of bad input of part 2 with one `ITERPLAN` line or a key path, instead of a traceback or a wrong result.

## Constraints

- This plan is part 2 of 3 and delivers one pull request. Part 2 is C-0725, C-0727, C-0728, C-0729, C-0730, C-0731 and C-0825. Part 1 (the ClickUp skill) merged as pull request 2032.
- Part 3 (C-0726, C-0823, C-0824, C-0826, C-0827, C-0828, C-0829, C-0862, C-0863) stays inside issue 1778; no sub-issue and no follow-up issue is filed.
- The pull request refers to the issue with "Refs", never with a closing word.
- Edit under `src/superclaude/` only, then `make sync-dev`. Nothing under `.claude/` is staged. No new dependency; the skill scripts stay standard library only.
- Every error code is in both `data/error-codes.json` and the `SKILL.md` errors table, and every exit code keeps its meaning in the driver header.
- A team file and run files that are valid today stay valid: only values that already make a later step fail or misbehave are refused.
- The full `make test` is not run locally; the hosted checks are the full gate.

Paths below are under `src/superclaude/skills/sc-iteration-plan-protocol/`; tests are under `tests/skills/iteration_plan/`.

## Phase 1: No verb ends in a traceback

## Task 1: Turn an unexpected error into one error line

In `scripts/iterplan.py` `_main`, only usage errors and `KNOWN_ERRORS` are caught (C-0725), so a missing file or a damaged run file ends in a traceback with exit 1, which reads as a failed check. Add a last `except Exception` that prints the `ITERPLAN <verb> error` line with a new code `E-ITER-INTERNAL` and the exception class name (no exception text, so no file content or token is printed), logs the call to `record.md` and returns 2. In `scripts/lib/gh.py`, output of GitHub that is not JSON (`api_json`, `api_json_optional` and the other `json.loads` of an answer) raises `GhError` `E-ITER-GH-READ` with exit 3. Add the code to `data/error-codes.json` and the `SKILL.md` errors table. Update the texts this changes (F6): exit 2 and 3 in the header of `scripts/iterplan.py`, and `E-ITER-GH-READ` in `data/error-codes.json` and its `SKILL.md` row, to cover an unexpected error (exit 2) and a GitHub answer that is not JSON (exit 3).

Covers: REQ-1778002

Acceptance criteria:
- A test makes a verb raise `FileNotFoundError` and `KeyError`: exit 2, one `ITERPLAN` line with `E-ITER-INTERNAL` and the class name, one line in `record.md`, no traceback; it fails on the unchanged code.
- A test with a GitHub answer that is not JSON gets `E-ITER-GH-READ` and exit 3; it fails on the unchanged code.
- Usage errors keep exit 2 and their line: `tests/skills/iteration_plan/test_shared_code_import.py`, `test_driver.py` and `tests/skills/test_iteration_plan_protocol.py` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253

## Phase 2: Refuse bad values where they enter

## Task 2: Require a time zone on an approval time and write the notes heading

C-0727: `_approve` in `scripts/iterplan.py` accepts an `--at` with no time zone or a bare date, and `apply --approved` in `scripts/lib/apply.py` then raises `TypeError` when it compares it with the live read time. Refuse such a value in `_approve` with `E-ITER-APPROVAL-REFUSED`, and have `check_approved` in `apply.py` refuse a stored zone-less time with the same code, writing nothing (F1). C-0825: `notes` in `apply.py` asks whether the file exists after opening it, so the heading is never written; ask before. Keep the `refs/approve.md` sentence and the `error-codes.json` wording of the approval refusal true.

Covers: REQ-1778002

Acceptance criteria:
- A test records an approval with `--at 2026-12-25T10:00:00` and with `--at 2026-12-25`: both are refused with `E-ITER-APPROVAL-REFUSED` and no row is added; it fails on the unchanged code.
- A test runs `check_approved` over a stored zone-less approval time: `E-ITER-APPROVAL-REFUSED`, no `TypeError`, nothing written (F1).
- The first `apply-notes.md` starts with `# Apply notes` and a second note adds no second heading; the existing tests of `test_apply.py` and `test_untrusted_sites.py` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253

## Task 3: Check the values of the team file

In `scripts/lib/config.py` `validate` (C-0728), refuse with the key path: an `access` value outside `none`, `read`, `write` (the three the selection ranks); a `share` of an active person, or a `project_number`, that is not a positive whole number (F4); a `release.status_word` outside the status words of the release data file that `intake.py` loads; a `status` outside `person_status` and a `launch` outside `launch_routes` of `data/vocabulary.json`; a `load` other than `normal` or `light`; an empty or non-text `role`; a repeated person id or repository key; and a repository that is not `owner/name`. Refusing an unknown `load` or `launch` is on purpose (F4): both run today, but read as not `light` and not `watcher`. Update `templates/team.example.json` or the skill text only if it names another value.

Covers: REQ-1778002

Acceptance criteria:
- One test per rule above refuses with `E-ITER-CONFIG-INVALID` and the key path of the value, and fails on the unchanged code.
- `tests/skills/iteration_plan/fixtures/team-sample.json` and every team file the other tests build stay valid: `uv run pytest tests/skills/iteration_plan -q` passes.
- `intake`, `selection.effective_access`, `assignment.ratio` and `writeplan` read the same values as before.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253

## Task 4: Fill a template in one pass

In `scripts/lib/planrecord.py`, `fill` replaces one field after another over the whole text, so a value that holds `{{NAME}}` text is replaced too, or makes `build map`, `build handoffs` or `brief` fail (C-0729). Replace all fields in one regular-expression pass over the template, and report only fields of the template that had no value. Callers are in `planrecord.py`, `handoffs.py` and `brief.py`.

Covers: REQ-1778002

Acceptance criteria:
- A test fills a template where one value holds another field's name and an unknown upper-case name in double braces: both stay as written and nothing raises; it fails on the unchanged code.
- A template field with no value still raises `MapError` naming it.
- The tests of `test_map.py`, `test_handoffs.py`, `test_external_blockers.py` and `test_replay_fixture.py` pass unchanged.

## Task 5: Report a prerequisite that does not exist instead of stopping

In `scripts/lib/qareads.py`, a card's prerequisite that GitHub does not hold is read with `Gh.issue`, which treats 404 as a failed read and stops the whole plan review (C-0730). Read it with `api_json_optional`, have this read alone treat 410 (a deleted issue) like 404 (F2), and print `not-found`.

Covers: REQ-1778002

Acceptance criteria:
- A test with a made-up prerequisite number beside a real one writes `reads.md` with `not-found` for the first and the state of the second; it fails on the unchanged code.
- A test with a prerequisite that answers 410 also writes `not-found` (F2).
- A failed read other than 404 or 410 (F2) still raises `E-ITER-GH-READ`.

## Task 6: Check a card ruling when it is recorded

In `scripts/lib/rulings.py`, a ruling of kind `card` checks only the field name (C-0731), so a mistyped `iteration-fit` value crashes `select` later. Refuse a key whose story part is not a story key of a configured repository, and, for the fields with a closed word list (`review-check`, `kind`, `still-relevant`, `size`, `architecture-change`, `priority-proposal`, `priority-change`, `iteration-fit`, and the word of `gate` before the colon; F5), a value outside it. The word lists that `check_card` in `scripts/lib/cards.py` uses move to one place both read.

Covers: REQ-1778002

Acceptance criteria:
- A test records `card` rulings with a bad story key, with a bad field and with a bad value for `iteration-fit`, `size` and `gate` (F5): each is refused with `E-ITER-RULING-INVALID` and no row is added; it fails on the unchanged code.
- A valid card ruling and a free-text field are still accepted, and `test_rulings.py` and `test_checks_cards_buckets_links.py` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253

## Phase 3: Record the outcomes

## Task 7: Write the finding outcome list for the pull request

Depends on: Task 6

Write `./artifacts/t7-findings.md`: one line for each of the 24 findings of the issue, saying for C-0725, C-0727 to C-0731 and C-0825 "fixed" with what changed and the test name, for the eight part 1 findings the outcome stated in pull request 2032 (C-0861 stays "limit documented, stronger tie not built, open"), and "part 3" for the other nine. The pull request body takes these lines and adds the commit id to each line fixed here.

Covers: REQ-1778001, REQ-1778003, REQ-1778004, REQ-1778005

Acceptance criteria:
- The file holds exactly one line per C-number for all 24 findings, and no line says a finding moved to a follow-up issue.
- It records that no file was removed, moved or merged; if one was, it holds the reference search made before the change.
- `uv run pytest tests/skills -q -k iteration`, `uv run pytest tests/commands -q -k iteration`, `make sync-dev && make verify-sync` and `make lint` all pass (F3), and it records their results.
- It records the `git diff --cached --name-only` check, with a one-line reason for each file outside the allowed files of `./source.md` (F3).
- It states that the pull request is opened with `/sc:pr-submit --monitor 3` against `integration` of `IronbellyOrg/IronClaude` and refers to issue 1778 with "Refs".
