---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261222-080833
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Proportional plan review in /sc:workflow: scoped re-review, Simple-plan grading, after-merge list

Source: ./source.md
Goal: Plan review in `/sc:workflow` stays in proportion to the change: a re-review blocks only on the changed hunks and the prior blockers, a Simple plan's test-method findings are graded Medium and an inherited one can be regraded, a check that can run only after merge is listed in an optional `## After merge` plan section that never stops `/sc:implement`, and the owner's stop on a repeated blocker is kept and recorded as an open owner decision.

## Constraints

- Keep the owner's stop of 2026-12-14 exactly as it is: route row R0, `mark --review-fail` writing `review_verdict: FAIL`, the gate refusal and the `/sc:implement` refusal. The proposal to replace the stop with a handoff (Option 3B in `./source.md` section 5) is an open owner decision (D-1) that Task 7 records in `refs/remediation.md`; no task builds it. No task changes `route`, `_gate_package` or `gate` in `remediate.py`.
- Keep the blocking categories Decision, Missing and Safety, the cap of 3 fix cycles and `contract_version: "1.1"`. A `Blocking (Safety):` finding is never regraded or downgraded. No key is added to any `return-contract.yaml`.
- `./source.md` section "Revision 1" wins over the earlier sections of that file where they differ: it fixes the state where route row R1 decides alone (Task 6), the front-matter `slug:` line in `changed_sections` (Task 1), the final-review brief (Task 8) and the Safety lookup (Task 5).
- Edit product files only under `src/superclaude/`, `plugins/superclaude/` and `tests/`. Anything under `.claude/` is a generated mirror: never edit it by hand and never stage it. Evidence a task owns goes under `./artifacts/` of this package.
- Every task that edits a file of `src/superclaude/skills/sc-workflow-protocol/` (or `managed-workspace.md`, the shared review prompt) copies the changed file byte for byte to its twin under `plugins/superclaude/` in the same task, because byte-equality tests (`tests/skills/test_workflow_remediation.py` near lines 2974 and 3630, `tests/commands/test_workflow_command.py` near lines 84 and 93) fail on any difference. `src/superclaude/agents/reflect-reviewer.md` has no plugin twin and none is created.
- Files outside the issue's allowed paths (the workflow skill folder and the three test files `tests/skills/test_workflow_remediation.py`, `tests/skills/test_plan_gate.py`, `tests/agents/test_workflow_reviser_readonly.py`) are: the plugin twins, `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`, and everything in Phase 5 and Task 14. Decision D-3 of `./source.md` is given by the owner's approval of this plan: the approval request names D-3 and waits for the owner's own go. Without that go, stop before Task 1 and report: every skill-folder edit needs its plugin twin, and the twin tests fail without it.
- Word-for-word texts that tasks insert are in `./artifacts/required-texts.md`, sections T-R1 to T-R7. Insert them unchanged.
- Open owner decisions that stay open and are not decided by any task: D-1 replace the stop with a handoff; D-2 accept that a rule-2 finding takes a Medium pass and a final review, so "passes with notes" is not delivered as worded; D-4 the narrower after-merge definition; D-5 a separate sweep issue for the stale "cap of 2 fix cycles" line (the line is left alone; it is pinned verbatim in 14 files). Two consequences of D-2 are stated here for the owner: a `regraded` prior is not standing, so a blocker that already repeated is not stopped by row R0; and a regraded blocker whose route prints `none` (the Medium pass already used, or `--medium` 0) is only listed under `unresolved`, not repaired.
- Full test runs: run `make test` once, alone, in the background, wait on that process with a bounded wait, and keep only its summary line and its failure lines under `./artifacts/` (never the whole verbose log). Fix a red gate by fixing the environment first: `make sync-dev`, `uv sync --extra dev`, and `chmod 755` on scripts that git records as 755. A failure that remains is shown to fail identically on a clean checkout of `origin/integration` and is named in the evidence file.
- The recorded first-review runs named in `./source.md` section 7 call live models and are not run by this plan; Task 14 creates their suite files and the coordinator runs them.
- Run every Python command with `uv run`.

## Phase 1: Record which sections a repair changed

## Task 1: Add changed_sections() to remediate.py, record it in place and update the place golden

Covers: REQ-1454002, REQ-1454005

Source section: `./source.md` section 3.1 and 3.2, and Revision 1 (rows 2 and 3). File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`; tests in `tests/skills/test_workflow_remediation.py`.

Add a pure function `changed_sections(old_text, new_text) -> list[str]` directly after `_diff_w` (lines 974-987). First remove from each text the one front-matter line that matches `^slug:\s*\S+\s*$` (the front matter is the block between the first two `---` lines); nothing else of the front matter is removed, so an edit to `depth`, `version` or `schema` still counts. Then split each text into units at lines matching `^## `. The label of a unit is `Task N` for a heading `## Task N: ...` (regex `^## (Task \d+)\b`), otherwise the heading text with surrounding space stripped; text before the first `## ` heading is the unit `preamble`; a repeated label gets `#2`, `#3`. Compare units by label with all whitespace removed from every line (the `_diff_w` rule, lines 974-977). A unit is changed when its text differs or its label exists on one side only. Return the labels of the new text in its order, then labels present only in the old text. It never raises and touches no file. The removal is needed because `prepare` rewrites the `slug:` line of every private copy (`remediate.py:519-520`) and `place` refuses any other slug (`:1019-1020`): without it a prepared copy would always report `preamble`.

In `place` (lines 990-1073), directly after the `- finding_counts:` line of `artifacts/revision-log.md` (lines 1052-1056, before the route line), append `- changed sections: <label>, <label>` or `- changed sections: none`, and add `"changed_sections": [...]` to the returned dict (line 1073). `PLACE_FILES` (lines 57-65) is not changed because no file is added. Callers of `place` are `main` (line 2045) and the tests; none reads the new key. Copy the changed `remediate.py` to `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`.

Update the golden `test_place_surgical_output_is_byte_equal_to_today` (`tests/skills/test_workflow_remediation.py:1944-1981`): its expected `artifacts/revision-log.md` text gains the line `- changed sections: preamble` directly after the `- finding_counts:` line (its fixture plan has no `## ` heading, so the body edit of `repaired_copy` sits in `preamble`).

Add five tests, each with `changed_sections` in its name so that `-k changed_sections` selects them: `test_changed_sections_names_only_units_with_a_changed_line` (three-task plan: Task 2 criterion reworded and Task 3 whitespace only give `["Task 2"]`; equal texts give `[]`), `test_changed_sections_lists_a_removed_task_and_a_global_heading` (old plan with Task 3 and new plan without it give `["Task 3"]`; an edit only under `## Constraints` gives `["Constraints"]`), `test_changed_sections_ignores_only_the_front_matter_slug_line` (a changed `slug:` alone gives `[]`; a changed `depth:` key gives `["preamble"]`), `test_place_records_changed_sections` (reuse the reserve, prepare, archive and place sequence of `test_revision_number_increments`, near line 1133, with a body edit in one task: the log line names that task) and `test_place_after_prepare_records_no_changed_sections` (reserve, prepare with no edit, archive, place: the log line is `- changed sections: none`; use `rm.prepare` directly, not `repaired_copy`, which edits the body).

Acceptance criteria:
- `uv run pytest tests/skills/test_workflow_remediation.py -k changed_sections -v` passes with the five new tests, and each of them fails on the unchanged file (the function does not exist).
- `test_place_surgical_output_is_byte_equal_to_today` passes with its edited expected text; it fails on the unedited golden once `place` writes the new line.
- After `place`, `artifacts/revision-log.md` holds one `- changed sections:` line (`Task 2` for the changed task, `none` for a prepared copy that was not edited) and the returned dict has `changed_sections`.
- `place` still writes exactly the files of `PLACE_FILES`; every other existing place test and `test_remediate_script_plugin_twin_is_byte_equal` pass.
- Only the changed hunks decide blocking: the function and the log line carry no blocking power (no route row reads them).
- Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:990

## Phase 2: Read the Simple label from the plan source

## Task 2: Add the complexity parse and the complexity subcommand

Covers: REQ-1454001, REQ-1454005

Source section: `./source.md` section 4.1 and 4.2 (Placement), and Revision 1 (row 11). File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`; tests in `tests/skills/test_workflow_remediation.py`.

Add `_complexity(source_text) -> bool`: it takes the text, never a path. Count the lines matching `^- Complexity:\s*([A-Za-z]+)`; exactly one such line whose captured word, lower-cased, equals `simple` gives `True`; zero lines, two or more lines, or any other word gives `False` (`simple,` and `simple (rubric: ...)` both parse as `simple`). Add `_read_source_text(pkg) -> str`: it reads `<pkg>/source.md` only when it is a regular, non-symlink file, decodes it with `errors="replace"` (as `_cmd_route` reads reviews, lines 219-221) and returns `""` for a missing, non-regular or unreadable file; `main` catches only `RemediateError` and `OSError` (lines 2184-2192), so no decoding error may escape. Add `_cmd_complexity(a)` and a subcommand `complexity` in `main` beside `medium-ids` (lines 2153-2164), with the single argument `--package <dir>` (no `--root`, like `route`): validate the path with `_validate_package` (the call `route` makes at line 181), print `{"simple": true}` or `{"simple": false}` from `_complexity(_read_source_text(pkg))` and exit 0. It writes nothing. Copy `remediate.py` to its plugin twin.

`place` needs no change for the label: it never reads the private copy's `source.md` content (lines 1013-1017), reads the archived source (line 1022) and writes it plus the revision section (line 1047), so a placed package always inherits the archived label. Pin that fact with a test.

Add five tests with `complexity` in their names so that `-k complexity` selects them: `test_complexity_parse_accepts_rubric_suffix` (`- Complexity: simple (rubric: x)`, `- Complexity: Simple`, `- Complexity: simple,` give true), `test_complexity_parse_two_lines_is_not_simple` (two lines, no line, and `medium` give false), `test_complexity_reads_source_not_front_matter` (a plan front-matter key `complexity: simple` with a `source.md` labelled complex gives false), `test_complexity_cli_survives_non_utf8_source` (a `source.md` of junk bytes such as `b"\xff\xfe\x80"`: the CLI prints `{"simple": false}`, exits 0 and prints no traceback) and `test_place_keeps_complexity_label_from_archived_source` (archived source labelled complex, private copy's source labelled simple: the placed package parses as false). Call the CLI in the test process with `rm.main(["complexity", "--package", str(pkg)])` and `capsys`; add a helper `_set_label(pkg, "simple")` that rewrites `pkg/source.md`.

Acceptance criteria:
- `uv run pytest tests/skills/test_workflow_remediation.py -k complexity -v` passes with the five new tests, and each of them fails on the unchanged file (neither `_complexity` nor the subcommand exists).
- `uv run --no-project python src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py complexity --package <package dir>` prints `{"simple": ...}` and changes no file.
- The plugin twin of `remediate.py` is byte-equal to the source file.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:2045

## Task 3: Refuse a regeneration that raises the label to Simple

Depends on: Task 2

Covers: REQ-1454001, REQ-1454005

Source section: `./source.md` section 4.2 (Regeneration). File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`; test in `tests/skills/test_workflow_remediation.py`.

Regeneration builds a new package without calling `place` (`refs/remediation.md` lines 109-112), so the label can change there. In `mark` (lines 900-970), in the regenerate branch that runs when `--supersedes`, `--route regenerate` and `--finding-counts` are given (lines 932-953), after `tasks_dir` is known (line 944): read the new package's `source.md` and the superseded package's `source.md` (found in `archive/` and then `to-do/`, as the `regenerations` lookup does at lines 946-952) with `_read_source_text` of Task 2 and parse each with `_complexity`, and refuse with `E-REMEDIATE-SOURCE` when the new value is true and the old value is false. A missing source file counts as false. A lowered or dropped label is accepted. Copy `remediate.py` to its plugin twin. `mark` has one caller, `main` (line 2045); the other keys `mark` writes are unchanged.

Test `test_mark_regenerate_refuses_label_raised_to_simple`: old package labelled complex and new package labelled simple gives `E-REMEDIATE-SOURCE` and writes nothing; the reverse (old simple, new complex) and equal labels are accepted.

Acceptance criteria:
- The new test passes and fails on the unchanged file (no check exists), and the existing `mark` tests still pass.
- A refused call leaves the new package's `return-contract.yaml` byte-identical to its state before the call.
- The plugin twin of `remediate.py` is byte-equal to the source file.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:900

## Phase 3: The regraded prior status and the route flow

## Task 4: Accept the regraded status without making it a standing blocker

Covers: REQ-1454001, REQ-1454005

Source section: `./source.md` section 4.3 and 4.4 (rule 4). File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`; tests in `tests/skills/test_workflow_remediation.py`.

Change `_PRIOR_STATUSES` (line 1320) to `("resolved", "open", "regressed", "regraded")`. Extract the prior-line check V10 from `repeat_count` (lines 1383-1393) into a function `_check_prior_lines(priors, review_label)` that refuses with `E-REMEDIATE-REPEAT` when a prior line lacks a prior id or has a status outside the four, with a message that keeps the prefix `prior line needs a prior id and status` (pinned by `tests/skills/test_workflow_remediation.py:3296`) and ends `resolved, open, regressed or regraded`; `repeat_count` calls it. In `repeat_count` the `standing` loop (lines 1400-1408) counts only `open` and `regressed` as standing, so a `regraded` prior needs no `repeat_of` link; the coverage and "names nothing" checks (lines 1413-1436) still apply to a `regraded` id. The signature of `repeat_count` does not change; its only caller is `_cmd_route` (line 180). `_PRIOR_STATUSES` reaches `repeat_count` and `_cmd_route` only. Leave `src/superclaude/cli/review/findings.py` untouched (its `PRIOR_STATUSES` stays three). Copy `remediate.py` to its plugin twin.

Tests: `test_repeat_count_accepts_regraded_prior_and_does_not_make_it_standing` (a card with prior `{"prior": "F1", "status": "regraded"}` and no `repeat_of` link gives `(0, [])` and no refusal) and `test_prior_status_lists_differ_only_by_regraded` (asserts `rm._PRIOR_STATUSES == findings.PRIOR_STATUSES + ("regraded",)` with `findings` imported from `superclaude.cli.review.findings`). Existing repeat tests (`test_cli_route_same_blocker_escalates_with_review`, `test_cli_route_repeat_*`) stay green.

Acceptance criteria:
- Both new tests pass; the first fails on the unchanged file because V10 refuses the status.
- A prior line with a status outside the four still raises `E-REMEDIATE-REPEAT`, and `findings.py` is byte-identical to its state before the task.
- Every existing `repeat_count` and `_cmd_route` test passes; the twin test for `remediate.py` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1320

## Task 5: Add regraded_check with the Simple, grade and pair rules

Depends on: Task 2, Task 4

Covers: REQ-1454001, REQ-1454005

Source section: `./source.md` section 4.4 and DV-3 of section 1, and Revision 1 (rows 6, 7 and 12). File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`; tests in `tests/skills/test_workflow_remediation.py`.

Add `regraded_check(finds, priors, prior_text, *, simple, cycles, review_label, prior_label)` after `repeat_count`. Every refusal is `E-REMEDIATE-REPEAT` and its message starts with the text given here, so that a test asserts the message and not only the code (`V10` also names `regraded` after Task 4). For each prior line with status `regraded` and id `P`:
- `regraded prior P: the package is not Simple` when `simple` is false.
- The grade of the target, from two sources. Line source: the target's findings-v1 line in the card of the review before (`_structured`, lines 1323-1341), its `blocking` flag and its `category`. Row source: the report row that names the id (finding 1: a table line of the review before, outside its findings block, whose first cell is exactly `P`; a line that only holds `P` as a whole token, as "at cycle 3" does for id `3`, is not a row), graded by the first of `Blocking (Safety)`, `Blocking (Decision)`, `Blocking (Missing)`, `Medium:` or `Note:` found on that line. When either source says Safety (the line's category is `safety` or `data-loss`, or the grade of any qualifying row is `Blocking (Safety)`) refuse with `regraded prior P: its target is Safety or data-loss`; this holds even when the other source says otherwise, because the shared prompt lets a reviewer pick any category for a finding graded `Blocking (Safety):` (`document_review_loop_prompts.md:61`).
- `regraded prior P: the grade of its target is unreadable` when no table row names `P`, when two table rows do and neither says Safety, or when the row shows no blocking grade; a blocking line alone, whatever its category, never accepts (finding 1; "unknown is not no"). A first-review report in the legacy reflect format has no finding ids and no findings block, so the row lookup finds nothing there and the prior is refused: the rule is reachable only after a report with a table row whose first cell is the id.
- `regraded prior P: its target is not a blocker of the review before` when the line shows `blocking` false (finding 1: the line is read first).
- `regraded prior P: the sources disagree on whether its target is blocking` when one source says blocking and the other says `Medium:` or `Note:`.
- Accept the target only when exactly one table row names `P` and shows `Blocking (Decision)` or `Blocking (Missing)`, and the line, when there is one, is blocking and not `safety` or `data-loss` (finding 1). Use `_structured`, `_kind_in` and `_whole_token` (lines 1323-1350, 1192).
- Pair rule: for each `regraded` prior `P` exactly one finding line carries `"regraded_of": "<cycles>:<P>"` (the same `n` rule as `repeat_of`, lines 1287-1298) with `severity` `MAJOR`, `blocking` false and a non-empty `anchor` (so `_medium_rows` reads it, lines 1152-1170). Messages: `regraded prior P: needs exactly one finding line with regraded_of` (none, or two for one prior); `<id>: regraded_of <value> has no regraded prior line` (orphan); `<id>: regraded_of <value> names review cycle <n>; expected <cycles>` (wrong round); `<id>: the regraded_of line must be MAJOR, not blocking, with an anchor`; `<id>: a regraded_of line carries repeat_of`.

Copy `remediate.py` to its plugin twin. `_fl` of the test file already takes extra keys, so pass `regraded_of=` through `**extra`; no change to `_fl`. Add a helper `_refused_regraded(...)` that calls `rm.regraded_check` and asserts the code and that the message starts with the given text.

Tests, each building cards with the existing helpers `_card`, `_fl` and `_pl`: `test_regraded_check_refuses_non_simple`, `test_regraded_check_refuses_safety_and_data_loss_target` (card categories `safety` and `data-loss`), `test_regraded_check_refuses_safety_row_with_other_category_line` (a card line with `category: other` whose report row, a table row whose first cell is the id, holds `Blocking (Safety):`), `test_regraded_check_refuses_unreadable_grade` (also, finding 1: a blocking `category: other` line that no table row names, and two table rows for one id), `test_regraded_check_reads_row_prefix_when_no_block` (a `Blocking (Decision)` row is accepted, a `Blocking (Safety)` row refused), `test_regraded_check_refuses_pair_errors` (missing, orphan, duplicate, wrong-round, wrong-grade pairs, one assertion per message above) and `test_regraded_check_accepts_a_paired_simple_regrade`. The review before of every accept fixture needs a table row outside the findings block, whose first cell is the id and whose text holds `Blocking (Decision):`, for example `| F1 | Blocking (Decision): claim of F1 |`. `_card` writes no table row, so append that line to its text; without it the accept rule finds no row and refuses the grade as unreadable.

Acceptance criteria:
- All seven tests pass and fail on the unchanged file (the function does not exist).
- A `regraded` prior on a Safety, data-loss or unreadable target (a blocking line that no table row names is unreadable; finding 1), on a target where either source says Safety, on a non-Simple package, or without exactly one valid Medium pair is refused with `E-REMEDIATE-REPEAT` and the message text above; a valid pair on a Simple package is accepted.
- `_medium_rows` still counts the pair line (a MAJOR line with `blocking` false and an anchor), so a regraded blocker reaches the one Medium pass when the route prints `medium`; when the route prints `none` (the Medium pass already used, or `--medium` 0) the regraded blocker is listed under `unresolved` and is not repaired, as the Constraints say for D-2.
- The plugin twin of `remediate.py` is byte-equal to the source file.

## Task 6: Run the regraded guard on every re-review that carries a card, except where row R1 decides

Depends on: Task 5

Covers: REQ-1454001, REQ-1454005

Source section: `./source.md` section 4.3 and DV-2 of section 1, and Revision 1 (rows 1, 7 and 11). File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`; tests in `tests/skills/test_workflow_remediation.py`.

Change `_cmd_route` (lines 180-243). Keep the first steps as they are (`_validate_package`, `first_review`, `used`, `cycles`, the `--fix-cycles` equality, lines 181-190). Compute `decided = args.blocking >= 1 and cycles >= MAX_FIX_CYCLES`: the one state that route row R1 decides alone (`remediate.py:136-137`), where `route` prints `escalate` from the counts whatever a card says. Compute `head_open = _surgical_open(pkg)` and, when `head_open`, `simple = _complexity(_read_source_text(pkg))` (Task 2; the file is read once with `errors="replace"`). Keep the refusal of `--review` on a head that is not an open surgical package and the V1 regular-file check (lines 192-199).

New, only when `not decided`: when `head_open and simple and review is None`, refuse with `E-REMEDIATE-ARGS` "--review is required for the re-review of a Simple surgical package"; when `review` is given and `head_open` (Simple or not), read `pkg/artifacts/prior-findings.md` (V2, as lines 209-214), run `_check_current_card` (lines 1247-1317) to get `finds, priors`, then `_check_prior_lines`, then `regraded_check`. When `decided`, none of these new steps runs: `--review` is neither required nor read, as today. Then the existing flow: `_narrow_state` and, only when it returns a parent, `repeat_count`, then `route`. The new checks run at cycles 1, 2 and 3 and at `--blocking 0` (the states `_narrow_state` excludes, lines 890-896), before `repeat_count` and before any route is printed. A non-Simple open surgical package without `--review` routes exactly as today, so no existing fixture changes outcome (they carry a `source.md` of "the source", `_mkpkg` near line 592), and the existing test `test_cli_route_repeat_at_the_cap_skips_link_checks` (`tests/skills/test_workflow_remediation.py:3605-3609`: open surgical head, three cycles, a review file that is not a card, `--blocking 1`, expects `escalate`) stays unmodified and green because its call is the `decided` state. Copy `remediate.py` to its plugin twin.

Tests, nine, using `rm.main([...])` with `capsys` for the CLI tests; every refusal test names its cycle and `--blocking` and asserts the message text of Task 5 (stderr holds it), not only the code:
- `test_route_accepts_regraded_at_cycles_1_to_3_and_b0` (Simple package, prior `regraded` with its Medium pair: cycles 1 and 2 with `--blocking 1`, cycle 3 with `--blocking 0`, and cycle 1 with `--blocking 0`: a route is printed, never a refusal; cycle 1 uses `_chain(root, ["surgical"])` plus `_with_reviews`, cycles 2 and 3 use `_two_surgical` and a three-link `_chain`). The review before in each of these fixtures needs the table row of Task 5 appended where it holds none, or the accept is refused as unreadable.
- `test_route_refuses_regraded_safety_at_cycle_1`, `test_route_refuses_regraded_when_grade_unreadable_at_cycle_1` and `test_route_refuses_regraded_on_non_simple_at_cycle_1` (cycle 1, `--blocking 1`).
- `test_route_cycle_3_blocking_0_refuses_regraded_on_non_simple` (cycle 3, `--blocking 0`: the guard still runs at the cap when R1 does not decide).
- `test_route_requires_review_for_simple_open_surgical_package` (cycle 1 with `--blocking 1` and cycle 3 with `--blocking 0`, no `--review`: `E-REMEDIATE-ARGS`).
- `test_route_non_simple_without_review_routes_as_today`, `test_medium_ids_counts_regraded_pair` (`medium-ids` lists the paired line once) and `test_route_at_the_cap_with_blockers_needs_no_review_on_a_simple_package` (Simple head, cycle 3, `--blocking 1`, no `--review`: prints `escalate`).

Acceptance criteria:
- The nine new tests pass. The first six fail on the unchanged file (at cycle 1 and at cycle 3 with `--blocking 0` the unchanged code never reads the card, so no refusal is printed; at cycle 2 the unchanged V10 refuses the status); the last three are guards that pass before and after.
- A Simple open surgical package routed without `--review` outside the `decided` state is refused; a non-Simple one routes unchanged; every existing `_route_cli` test passes unmodified, `test_cli_route_repeat_at_the_cap_skips_link_checks` and `test_cli_route_same_blocker_escalates_with_review` included.
- `route` writes nothing in any case.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:180
- The plugin twin of `remediate.py` is byte-equal to the source file.

## Phase 4: Skill-folder text, the rule-3 record and the after-merge text

## Task 7: Record rule 3 as an open owner decision and pin the unchanged stop

Covers: REQ-1454003, REQ-1454005

Source section: `./source.md` section 5, and Revision 1 (row 4). Files: `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, its plugin twin, tests in `tests/skills/test_workflow_remediation.py`. Text: `./artifacts/required-texts.md` section T-R6.

In `refs/remediation.md` section 2, insert the paragraph of T-R6 directly after the paragraph that holds the owner's quoted stop (the "Fix cycles:" paragraph, near line 67), unchanged; the sentence quoting the owner stays. Nothing else in sections 1, 2 and 6 changes, and `commands/workflow.md` line 95 and `managed-workspace.md` line 10 are not edited. Copy the file to the plugin twin.

Tests, five: `test_remediation_ref_records_rule_3_as_an_open_owner_decision` (section 2 holds the paragraph, including "review 3" and "The ten remediation fields are additive", and still holds "keep the stop in place if it runs into the same block or twice"); `test_route_r0_and_mark_fail_unchanged_after_issue_1454` (guard: `route(1, 0, 0, first_review=False, fix_cycles=2, repeats=1)` equals `("escalate", False)`, `"handoff" not in rm.PRINTED_ROUTES`, and `mark(..., review_fail=True, open_blockers="F1")` writes `review_verdict: FAIL`); `test_issue_1454_keeps_blocking_categories_and_cap` (guard: `rm.MAX_FIX_CYCLES == 3`, `reflect-reviewer.md` still holds `**Decision.**`, `**Missing.**`, `**Safety.**` and "This is never downgraded", `remediation.md` still holds "At most 3 fix cycles"); `test_repeat_handoff_preconditions_hold`, not marked xfail: build the chain with `_two_surgical(croot)` (near line 3495), call `rm.main(["route", ...])` in the test process (not the child-process helper `_route_cli`, whose interpreter would not see a patch; helper `_run` near lines 545-548) with the unpatched module and assert that `main` returned 0, the printed JSON parses, the printed route is `escalate` and `REPEAT_OUTCOME` is absent from the module; and `test_repeat_handoff_option_is_recorded_not_built` marked `pytest.mark.xfail(strict=True, reason="issue 1454 rule 3: owner decision D-1 open; the stop of 2026-12-14 stays")`, built on the same chain, which sets `monkeypatch.setattr(rm, "REPEAT_OUTCOME", "handoff", raising=False)` and holds only the assertion that the printed route is `handoff`. A strict expected failure without `raises=` turns every assertion of its test into an expected failure, which is why the setup assertions live in the sibling test.

Acceptance criteria:
- The two guard tests, the paragraph test and the precondition test pass; the expected-failure test is reported as xfailed (not passed, not failed), and would turn red if a handoff route were ever built; a broken chain makes the precondition test fail.
- `refs/remediation.md` still states the owner's stop word for word and the existing stop pins (`test_remediation_ref_carries_the_issue_1350_cap_and_the_same_blocker_stop` and the issue 1414 pins) pass.
- No `remediate.py` function, no `refs/return-contract.md` line other than the one Task 8 changes, and no command file is changed by this task.
- The plugin twin of `remediation.md` is byte-equal.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:67

## Task 8: State the hunk surface and the Simple brief line in remediation.md

Depends on: Task 1, Task 2, Task 5

Covers: REQ-1454001, REQ-1454002, REQ-1454005

Source section: `./source.md` section 3.3 and 4.5, and Revision 1 (row 5). Files: `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md`, their plugin twins, tests in `tests/skills/test_workflow_remediation.py`. Texts: `./artifacts/required-texts.md` sections T-R1 and T-R5.

In `refs/remediation.md` section 4 apply T-R1: the Inputs bullet (line 97), the Scope bullet (line 99) and the final-review bullet (line 102), each with its sentence, and apply T-R5: the appended sentence on the Repeat links bullet (line 101), the one brief line "Simple plan: yes" or "Simple plan: no" in the bullet of section 4 that starts "The reviewer is read-only and runs no commands" (line 98, the bullet that describes the reviewer's brief; finding 2), and the same line in the final-review bullet (line 102), written only from `REM complexity`. In `refs/return-contract.md` change line 36 as T-R1 says. The shared review prompt is not edited here. Keep untouched and passing: the intro (`test_workflow_remediation.py` lines 2677-2682), the owner quote and R0 sentence (lines 2815-2821), the stop definition (lines 2826-2846), the issue 1414 pins (lines 3628-3659) and "The ten remediation fields are additive" (line 2804). Copy both files to their plugin twins.

Tests: `test_remediation_ref_re_review_scope_keeps_the_hunk_surface` (in both skill copies section 4 holds "a new finding outside that surface is never blocking, so it cannot start a fix cycle" and the Inputs line names `changed sections` as input only; both copies of `src/superclaude/rules/prompts/document_review_loop_prompts.md` still hold "a finding outside the surface is never blocking"), `test_rereview_and_final_review_keep_safety_blocking_outside_surface` (the Scope bullet and the final-review bullet both hold "a `Blocking (Safety):` finding blocks wherever it sits"), `test_remediation_ref_has_simple_plan_brief_line_and_regraded_sentence` (the Repeat links bullet holds the regraded sentence; that line-98 bullet, taken as that one bullet, holds "Simple plan: no" and "written by the coordinator only from the output of `REM complexity --package <dir>`", which the regraded sentence does not hold; finding 2) and `test_remediation_ref_final_review_bullet_has_the_simple_plan_line` (the bullet that starts "**The final review**", taken as that one bullet and not section 4 as a whole, holds "Simple plan: yes" and `REM complexity`).

Acceptance criteria:
- The four new tests pass and fail on the unchanged files (the sentences are absent at lines 99 and 102); the brief-line test also fails when only the regraded sentence is present (finding 2).
- A reader of section 4 alone learns that a re-review blocks only on changed hunks, direct effects and prior blockers, that every other outside finding is listed under `unresolved`, that a `Blocking (Safety):` finding blocks on both surfaces, and that both the re-review brief and the final-review brief carry the "Simple plan:" line.
- All existing remediation, contract and reviser-read-only tests (`tests/agents/test_workflow_reviser_readonly.py`) pass; both plugin twins are byte-equal.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:99

## Task 9: Add the Wave 4 call-site sentence to SKILL.md

Depends on: Task 2

Covers: REQ-1454001, REQ-1454004

Source section: `./source.md` section 4.5 (third bullet), and Revision 1 (row 9). Files: `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, its plugin twin, a test in `tests/skills/test_workflow_remediation.py`. Text: `./artifacts/required-texts.md` section T-R2.

In the Wave 4 section of `SKILL.md`, inside the existing review paragraph that invokes `/sc:reflect --mode pre` (near line 91), add the sentence of T-R2 and the plain statements that follow it there: before the reflect call the coordinator runs `REM complexity --package <pkg>` and states "Simple plan: yes" or "Simple plan: no", and states the same line in every re-review brief and in the final-review brief; a quick first review runs reflect Tier 1 at orchestrator level and does not read `reflect-reviewer.md`; the effect of the sentence on that review is UNVERIFIED and is shown by a recorded quick first-review run; `regraded` bounds a miss to one fix round; `sc-reflect-protocol` is not edited. Do not change the flags of the reflect call. Copy the file to the plugin twin.

Test `test_skill_wave_4_names_the_two_exceptions`: the Wave 4 paragraph holds "Simple plan: yes", "REM complexity" with the step that runs it before the reflect call, and the After-merge criteria rule, and still holds `--mode pre`, `--spec <pkg>/source.md` and `--tasklist <pkg>/<id>.md`.

Acceptance criteria:
- The new test passes and fails on the unchanged file; the existing Wave 4 and Wave 4R pins (for example `test_skill_wave_4r_names_regeneration_only_after_the_first_review_and_the_medium_route`) pass.
- The paragraph says in plain words that the effect on a quick first review is unverified and how it will be shown.
- The plugin twin of `SKILL.md` is byte-equal.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/SKILL.md:91

## Task 10: Allow an optional After merge plan section in the template and the gate text

Covers: REQ-1454004, REQ-1454005

Source section: `./source.md` section 6. Files: `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` (line 32), `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` (line 18), their plugin twins, the byte copy `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` (equality test `tests/commands/test_workflow_command.py` near line 84; it is outside the allowed paths and is part of decision D-3), and tests in `tests/skills/test_workflow_remediation.py` and `tests/skills/test_plan_gate.py`. Text: `./artifacts/required-texts.md` section T-R7.

Apply the T-R7 content for the template comment (line 32) and for `quality-gates.md` (line 18). No gate rule changes (lines 28, 30 and 33 stay). Copy the template to `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` (byte-equal) and both changed skill files to their plugin twins. No script changes: the publish gate reads three contract keys (`remediate.py` lines 1757-1760) and `/sc:implement` enumerates tasks from checkbox items, numbered items and `## Task N` headings (`src/superclaude/skills/sc-implement-protocol/SKILL.md` lines 92-98), so the section is invisible to both.

Tests: in `tests/skills/test_workflow_remediation.py`, `test_quality_gates_and_template_define_the_after_merge_section` (`quality-gates.md` body shape, the template comment and its two skill copies name the optional last `## After merge` and forbid requirement ids and launch-context ids there); in `tests/skills/test_plan_gate.py`, `test_gate_passes_a_reviewed_plan_with_an_after_merge_section` (guard: a package whose plan has `## Task 1:` and an `## After merge` bullet, a `"1.1"` contract and the matching digest passes `remediate.py gate`, using the helpers `write_pkg`, `gate`, `assert_pass` near lines 69-102) and `test_after_merge_heading_is_not_an_implement_task` (guard: `archive_workspace._TASK_HEADING` finds only task 1 in that plan).

Acceptance criteria:
- The pin test passes and fails on the unchanged files (line 32 forbids plan-wide verification sections); both guards pass before and after.
- `tests/commands/test_workflow_command.py` template equality and mirror tests pass; the three template copies and the two skill twins are byte-equal.
- The template comment says what belongs in the section (needs the merged default branch, a state a deployed or remote service gets only from this merge, or time after merge; a missing credential is not a reason), that each task keeps a local acceptance bullet, and that `/sc:implement` never runs the section.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:32

## Phase 5: Grading text and review-protocol files outside the allowed paths

## Task 11: Add the Simple-plan and After-merge grading bullets to reflect-reviewer.md

Depends on: Task 9, Task 10

Covers: REQ-1454001, REQ-1454004, REQ-1454005

Source section: `./source.md` section 4.5 (first bullet) and section 6. File: `src/superclaude/agents/reflect-reviewer.md` (outside the allowed paths, decision D-3; no plugin twin exists); tests in `tests/skills/test_workflow_remediation.py`. Text: `./artifacts/required-texts.md` section T-R3.

Insert the Simple-plan bullet and the After-merge bullet of T-R3 as new bullets after line 124 (the Broken plan check bullet), in that order, and append the one precedence sentence of T-R3 to the end of the Broken plan check bullet. Lines 119-121 (verbatim copies of the canonical S1 to S3 bullets, pinned by `tests/skills/test_review_severity_rule.py` lines 197-204) and the stale "cap of 2 fix cycles" in line 120 are not touched. The needles of the Broken plan check bullet (lines 229-230 of that test file) survive the appended sentence.

Tests: `test_reflect_reviewer_states_the_simple_plan_test_method_exception` (flattened `reflect-reviewer.md` holds both texts word for word, including "fails loudly" and "A `Blocking (Safety):` finding is never regraded by this exception", and "This is never downgraded" is still present), `test_after_merge_definition_has_no_credential_clause` (the After-merge bullet holds no "credential") and `test_misplaced_after_merge_item_graded_missing_on_task`.

Acceptance criteria:
- The three new tests pass and fail on the unchanged file; `test_c_s1_s3_copied_verbatim`, `test_c_reflect_reviewer_grade_bullets_pinned` and `test_reflect_reviewer_*` read-only tool tests pass unmodified.
- The Simple-plan bullet keeps wrong product changes, wrong expected values, loss or exposure of data and every `Blocking (Safety):` finding graded by the rules above; without "Simple plan: yes" it does not apply.
- The After-merge bullet grades an item that could be checked before merge `Blocking (Missing):` on its originating task, so a misplaced check is a finding against its task and the item itself never stops `/sc:implement`.
- Start state: none, launch path unchanged: src/superclaude/agents/reflect-reviewer.md:124

## Task 12: Scope the regraded status in the shared review prompt and its twin

Depends on: Task 4, Task 5

Covers: REQ-1454001, REQ-1454005

Source section: `./source.md` section 4.5 (second bullet) and DV-4 of section 1. Files: `src/superclaude/rules/prompts/document_review_loop_prompts.md` and its twin `plugins/superclaude/rules/prompts/document_review_loop_prompts.md` (both outside the allowed paths, decision D-3); tests in `tests/skills/test_workflow_remediation.py`. Text: `./artifacts/required-texts.md` section T-R4.

Add one new bullet after line 63 (the `repeat_of` bullet) with the content of T-R4, and the same bytes in the plugin twin. Do not edit line 49 or line 62: the pin `tests/skills/test_review_prompt_overrides.py` line 123 requires "resolved, open or regressed against the revised candidate" in the brief, and the spec-panel callers of this prompt (`src/superclaude/commands/spec-panel.md`, `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`) never offer the new status.

Test `test_shared_prompt_scopes_regraded_to_simple_workflow_rereviews`: both prompt copies hold the new bullet with "`/sc:workflow` plan re-reviews of a Simple plan only", the two copies are byte-equal, and `rm._PRIOR_STATUSES` equals `findings.PRIOR_STATUSES + ("regraded",)` (the same assertion style as Task 4, kept here for the prompt).

Acceptance criteria:
- The new test passes and fails on the unchanged prompt; `tests/skills/test_review_prompt_overrides.py` and the review tests that call `findings.parse_block` pass unmodified.
- `src/superclaude/cli/review/findings.py` is byte-identical to its state before the task.
- Start state: none, launch path unchanged: src/superclaude/rules/prompts/document_review_loop_prompts.md:63

## Task 13: Tell the final archive reviewer to skip the After merge section

Depends on: Task 10

Covers: REQ-1454004

Source section: `./source.md` section 6 (second bullet). Files: `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` and its twin `plugins/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` (outside the allowed paths, decision D-3; the two are byte-equal today); a test in `tests/skills/test_workflow_remediation.py`. Text: `./artifacts/required-texts.md` section T-R7 (third content paragraph).

Near line 55 (the final archive review, which "verifies every task's AC against the real files") add one sentence for the full-plan final reviewer: a `## After merge` section of the plan is skipped, because its bullets are checks that cannot run before merge and are not task acceptance criteria. Line 10 (the `E-MANAGED-REVIEW-FAIL` refusal) and every other line stay unchanged. Copy the file to the plugin twin.

Test `test_managed_workspace_final_review_skips_the_after_merge_section`: the sentence is present in both copies and line 10's refusal wording is unchanged.

Acceptance criteria:
- The test passes and fails on the unchanged file; the existing managed-workspace and archive tests (`tests/skills/test_workflow_archive.py`, `tests/skills/test_task_workspace_lifecycle.py`) pass.
- The two copies of `managed-workspace.md` are byte-equal.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:55

## Phase 6: Eval suites and the full gate

## Task 14: Add the eval suites for the recorded runs and run the full gate

Depends on: Task 3, Task 6, Task 7, Task 8, Task 9, Task 11, Task 12, Task 13

Covers: REQ-1454001, REQ-1454004, REQ-1454005

Source section: `./source.md` section 7 (Recorded runs). Files: new suite files under `src/superclaude/cli/eval/suites/` (outside the allowed paths, decision D-3), following `src/superclaude/cli/eval/suites/eval_smoke.yaml` and `suite.schema.json`.

Read the eval documentation first with `uv run superclaude eval describe --suite eval_smoke` and the suite README (`src/superclaude/cli/eval/suites/README.md`) to learn the real suite fields; the format is UNVERIFIED until then. Create one suite for the first-review grading of a Simple plan (stem `workflow_simple_plan_grading`, run at quick depth as a first review) and one for the after-merge rule (stem `workflow_after_merge_rule`), each with fixture plans beside it that cover these cases: a Simple method-only finding gives `Medium:` and no blocker; a wrong-product case, a missing-behaviour case and a Safety case stay blocking; an inherited method blocker becomes Medium through `regraded` and is not lost; a non-Simple plan with a deferred-only `## After merge` section starts and finishes local work with no live call; a failing local criterion still blocks. Do not run the suites against live models: they are paid runs that the coordinator performs and records (cards, briefs and outcomes saved).

Then run the repository gate in this order: `make sync-dev`, `make verify-sync`, `make lint`, and one full `make test` (alone, in the background, bounded wait, per the Constraints). Stage only `src/`, `plugins/`, `tests/` and `.dev/tasks` (and nothing from the mirror that `make sync-dev` writes).

Acceptance criteria:
- `uv run superclaude eval describe --suite workflow_simple_plan_grading` and `uv run superclaude eval describe --suite workflow_after_merge_rule` each validate their suite without any model call.
- `make sync-dev`, `make verify-sync` and `make lint` pass, and `make test` passes with the new tests of Tasks 1 to 13 (47 are listed there) and no failure; the evidence file `./artifacts/t14-gate.log` holds only the summary lines and failure lines of the full run. A failure that remains is shown to fail identically on a clean checkout of `origin/integration` and is named there.
- `git status --short` lists changes only under `src/`, `plugins/`, `tests/`, `.dev/` and `docs/memory/reflect/` (the reflect memory file, untracked before any task runs; finding 3); the byte-equality checks of every plugin twin and of the three template copies pass.
- Start state: none, reads no runtime id at start: src/superclaude/cli/eval/suites/eval_smoke.yaml:1
