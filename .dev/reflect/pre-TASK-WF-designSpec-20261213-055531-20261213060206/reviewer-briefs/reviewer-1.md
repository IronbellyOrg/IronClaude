## T1 card excerpt

You audit a PLAN before it is executed (UC-1, pre-execution). The plan is the first hunk under `## Grounding hunks`; the spec it must deliver is `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md` (also read it with Read). The plan is a tasklist for changing `/sc:workflow` Wave 4R routing (issue 1319). Find concrete defects of the plan: a task that contradicts itself, the spec or the code it names; an acceptance check that cannot pass where it is stated; a wrong file, line or symbol; a wrong order or missing dependency; a spec requirement the plan does not deliver. Verify every claim against the files with Read, Grep and Glob (codegraph only when the run state line says fresh); do not run commands. The Tier 1 excerpt below is another reviewer's view: treat it as a lead to confirm or refute, and report anything it missed. Report only what you verified, with file and line citations.

Grading (the rule of the reflect agent file): a finding is blocking (blocking true, severity CRITICAL or MAJOR) only when, by what changes if it is corrected, it changes a named decision, required behaviour, acceptance check or quoted number the plan rests on (Decision), a required deliverable is absent in substance (Missing), or following the text would lose data, expose a secret or act outside the declared scope (Safety). A real weakness that nothing named rests on is Medium (severity MAJOR, blocking false). Wording, formatting or a wrong label on a true statement is a Note (severity MINOR). Zero findings is a valid result if you state what you checked.

Lens: analyzer. Look for contradictions inside the plan and between plan, spec and code; impossible acceptance checks; wrong dependencies, order and line or symbol claims; behaviour the spec requires that no task delivers.

#### Gap registry (deviations of plan from spec)

- G1. Task 5 contradicts itself. plan:91 says "The revision log line gains `- route: <surgical|medium>`" for `place` in general, while plan:94 requires `place` with the default route to write package files "byte-identical to what it writes today". The spec says the same as plan:94 (source.md:24 "writes today's bytes", source.md:185 "`--route surgical` output byte-equal to today's"). Today's `place` writes the new `source.md` revision block and `artifacts/revision-log.md` with no route line (src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:739-757), so adding the line for the surgical route changes those bytes and fails the byte-equal test. The same sentence is in merged-requirements.md:184, which also says "`--route surgical` writes exactly what `place` writes today". The spec itself (source.md) never asks for a route line.
- G2. Task 12 has an acceptance check that cannot pass where it stands. plan:194 says the whole test file passes after Tasks 3 to 11. Task 12 adds `test_workflow_wording_states_the_medium_pass` (plan:191), which asserts new clauses in `src/superclaude/output-styles/pragmatic.md`, written only by Task 14 (plan:215-224, Phase 7). Task 12 depends on Tasks 8 to 11 only (plan:189), not on Task 14. An executor running Task 12 in order sees a failing test, with no stated way out other than weakening the test.
- G3. The spec's order "tests first (red), then remediate.py ..." (source.md:207) is not followed: the plan edits remediate.py in Phases 1 to 3 and puts the scenario and failure-injection tests in Phase 4 (plan:113-127). Task 7's acceptance (plan:124) needs the tests to fail on the old code, which only holds if they are written and run before Tasks 3 to 6.
- G4. The plan carries none of the spec's risks (source.md:211), none of the pull-request notes (OQ-1, OQ-2 at source.md:213-214; follow-up issue for the `gate` gap at source.md:217; issue 905 at source.md:218). Task 17 only records dispositions of wording copies in the pull request (plan:261).
- G5. Task 7 omits one failure-injection case of the spec: "an all-ids-rejected pass runs `release` with no placement and no final review" (source.md:188 versus plan:121). The spec's final verification list (source.md:207) includes `make lint` and `uv run pytest tests/skills tests/agents -q`; the plan's Task 18 runs only three test files, `make sync-dev` and `make verify-sync` (plan:272-274).
- G6 (note). Task 18 has no `Covers:` line (plan:263-274); it maps to no REQ.

#### Risk register (blast radius)

- `route()` has one production caller, `_cmd_route` (remediate.py:125), and the tests load it through `importlib` (tests/skills/test_workflow_remediation.py:15-17); the plan rewrites both and the 22-row test oracle (Task 3, 4).
- Eleven verbatim copies of rule S2 are pinned by `tests/skills/test_review_severity_rule.py:181-204`; a miss in any copy fails that test (Task 15 lists the eleven files).
- Rule O8 and its pin (`tests/skills/test_worker_contract.py:4592-4601`, `:4632-4642`) change together in Task 16.
- Plugin twins exist only for four edited files plus the skill refs; `rf-qa.md`, `pragmatic.md` and the other S2 copies have no twin under `plugins/superclaude/` (checked by listing), so Task 18's six pairs are the complete set.
- `medium-ids` parses review reports (spec's own highest risk, source.md:211); Task 6 has acceptance cases for missing blocks and stale anchors.


End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-13T06:02:14Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1319 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1319

### .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md:1-274

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261213-055531
version: "1"
priority: Medium
created_date: "2026-12-13"
---

# Change /sc:workflow Wave 4R: regeneration only after the first review, one Medium pass, one final review

Source: ./source.md
Goal: A reviewed workflow plan regenerates only after its first review; every later review with blockers is repaired surgically whatever the counts; once no blocker is open a plan with Medium findings gets exactly one Medium-only surgical pass and exactly one final review outside the cap of 2 fix cycles; the shared wording that says a Medium finding never triggers a fix pass says so only outside the workflow plan review; the blocker process and the `/sc:implement` severity model stay as they are.

## Constraints

- The design in `./source.md` is final and its owner decisions are not reopened. Its section numbers are cited below as "source section N". `.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md` is the normative companion that holds the long replacement prose: it is cited below as "MR section N" and must be applied word for word where a task names it. If that file is missing, stop and report; do not rewrite its text from memory.
- Edit only under `src/superclaude/`, `tests/`, `docs/` and the byte-copy twins under `plugins/superclaude/`. Never edit or stage anything under `.claude/` (it is generated by `make sync-dev` from `src/`). Never stage anything under `.dev/issues/`.
- Do not change `gate`, `mark`, `reserve`, `prepare`, `archive`, `restore`, `release` in `remediate.py`, `src/superclaude/rules/prompts/document_review_loop_prompts.md`, `src/superclaude/output-styles/pragmatic-helper.md`, `tests/skills/test_plan_gate.py`, `tests/skills/test_implement_severity_static.py`, `tests/skills/test_review_severity_rule.py` or `tests/skills/test_review_severity_mapping.py`. The last four must pass unedited.
- `remediate.py` stays standard-library only; contract files are edited as text lines, never re-written as YAML; `mark` stays the one writer of verdict keys.
- Several files below are outside the allowed list of the issue (source section 10 marks them "no"): the owner's scope clearance in chat is a precondition for running this plan; do not start an implementation task without it.
- New prose must avoid the scan patterns of `tests/skills/test_review_severity_rule.py` (no "after 3 fix cycles"; no "if findings remain" or "if findings exist" on a line without the word "blocking").
- The plan lines and the files this plan writes use plain bullets: no checkboxes and no numbered steps.

## Phase 1: Strict contract reading and package validation

## Task 1: Generalise the strict contract-key reader in remediate.py

Covers: REQ-1319006

File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`. Today `_read_regenerations(contract)` (def line 587) reads one integer key and is called by `mark` (line 659) and `place` (line 736). Replace it with one strict reader that takes a contract path, a key and a fixed value rule and returns the value or `None` when the contract or the key is absent: a symlink or non-regular contract refuses `E-REMEDIATE-CONTRACT` (as now); the key may appear at most once; `regenerations` stays a non-negative integer of at most 6 digits; `medium_pass` accepts only `used`; `remediation_route` accepts only `surgical`, `regenerate` or `medium`; an empty value, `true`, `null`, a second occurrence or any other value refuses `E-REMEDIATE-CONTRACT` before anything is written. Keep `_read_regenerations` as a one-line wrapper so its callers and tests stay valid. Test file: `tests/skills/test_workflow_remediation.py` (existing tests of the counter at lines 637-700 must keep passing).

Acceptance criteria:
- A contract with `medium_pass: used` reads as used; a missing key reads as `None` (unused); `medium_pass: true`, an empty `medium_pass:` and two `medium_pass: used` lines each refuse `E-REMEDIATE-CONTRACT`.
- `remediation_route:` with an empty value or the value `null`, and any value outside `surgical`, `regenerate`, `medium`, refuse `E-REMEDIATE-CONTRACT`; the three valid values read back unchanged.
- The existing counter tests of `mark` and `place` (malformed, duplicated and missing `regenerations`) pass unedited, so the blocker process still reads and carries the counter exactly as before.
- New tests in `tests/skills/test_workflow_remediation.py` cover each refusal above and the valid values.

## Task 2: Add the package-validation and chain-count helpers to remediate.py

Covers: REQ-1319002, REQ-1319008

Depends on: Task 1

File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`; follow source sections 4.4 and 4.5 and MR sections 1.3 and 1.4. Add two internal helpers used by `route` and `medium-ids`. The package validator derives the checkout root from the package path the way `mark` derives its tasks directory (line 656: `pkg.resolve().parent.parent`, so `tasks = pkg.parent.parent` and `root = tasks.parent.parent`) and runs the existing `_tasks(root)` and `_check_tree(root, tasks)` checks (lines 150-168). It refuses `E-REMEDIATE-SOURCE` unless the package is a real non-symlink directory, its name matches `ID_RE` (line 38), its parent is `.dev/tasks/to-do`, it holds a regular non-symlink `<name>.md`, and, only when the contract has a `slug` key, the slug equals the name (`place` writes a contract with no `slug`, lines 758-763). A package under `archive/` or with `superseded_by` also refuses `E-REMEDIATE-SOURCE`; a contract that would read as a first review while some `archive/*/return-contract.yaml` names this id in `superseded_by` refuses `E-REMEDIATE-CONTRACT`. The chain counter starts at the package, follows `supersedes` (each ancestor looked up in the sibling `archive/` and then `to-do/`, the lookup of lines 656-664), adds 1 per package whose `remediation_route` is `surgical` or `regenerate` and 0 for `medium`, and stops at the loop start (a package with no `remediation_route`, or one carrying `reviewed_plan_sha256`, which adds nothing); a missing ancestor, a cycle or a count above 2 refuses `E-REMEDIATE-STATE`. The first-review fact is "the contract has no `remediation_route` key" (true also when no contract exists yet).

Acceptance criteria:
- A mistyped path, a symlink, a name that does not match `ID_RE`, a parent other than `to-do`, an empty reserved leaf with no `<id>.md`, and a contract `slug` naming another id each refuse `E-REMEDIATE-SOURCE`; a contract-free fresh package and a `place`-written slug-free contract are accepted.
- An archived or superseded package refuses `E-REMEDIATE-SOURCE`; an unlinked replacement refuses `E-REMEDIATE-CONTRACT`.
- The chain count of a regenerate link plus a surgical link is 2, a `medium` link adds 0, a finished package (digest present) starts a new loop at 0, and a missing ancestor, a cycle or a count above 2 refuses `E-REMEDIATE-STATE` and never defaults to zero.
- Tests in `tests/skills/test_workflow_remediation.py` cover every case above using temporary checkouts, and the old-package case (a finished package with `regenerations: 3` and `remediation_route: regenerate`) counts 0 and reads as not first.

## Phase 2: The routing function and its command line

## Task 3: Rewrite route() with rows R1 to R9 and remove REGEN_CAP

Covers: REQ-1319001, REQ-1319003, REQ-1319004, REQ-1319007, REQ-1319008

File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (constants at lines 36 and 68, `route` at lines 71-112); apply source section 4.1 and the truth table of MR section 1.2. Define `FORCED_ROUTES = ("none", "surgical", "regenerate")`, `ROUTES = FORCED_ROUTES + ("medium",)`, `PRINTED_ROUTES = ROUTES + ("escalate",)` and `MAX_FIX_CYCLES = 2`; delete `REGEN_CAP`. The new signature is `route(blocking, label_high, medium, *, first_review, fix_cycles=0, medium_pass_used=False, forced=None, owner_order=False)` returning `(route, forced)`. Validation raises `ValueError`: counts and `fix_cycles` non-negative integers (a bool is refused), the three flags are bools, `fix_cycles` at most 2, `forced` in `FORCED_ROUTES` or `None`, and `first_review` together with `fix_cycles > 0` or `medium_pass_used`. Rows, first match wins: R1 blockers and `fix_cycles >= 2` give `("escalate", False)`; R2 a forced `regenerate` when not `first_review` is dropped; R3 a forced route with `owner_order` returns `(forced, True)` unless it is a forced `surgical` with zero blockers; R4 a forced `surgical` with zero blockers gives `medium` (when `medium >= 1` and the pass is unused) or `none`, forced false; R5 first review and more than six blockers give `regenerate`; R6 any other forced value returns `(forced, True)`; R7 zero blockers give `none` for zero Medium, `regenerate` for a first review with `medium >= 10`, `medium` when `medium >= 1` and the pass is unused, otherwise `none`; R8 a first review with `blocking >= 4`, `label_high >= 6` or `medium >= 10` gives `regenerate`; R9 otherwise `surgical`. The module docstring and the comment above `route` are rewritten to match (the old clamp text about the counter is removed).

Acceptance criteria:
- Zero blockers with one or more Medium findings and the pass unused routes to `medium` instead of `none`; zero blockers with zero Medium findings still routes to `none`; a first review with zero blockers and ten Medium findings routes to `regenerate`; the pass used routes to `none`.
- After a regeneration or a surgical cycle (`first_review=False`) seven blockers, any HIGH count and thirty Medium findings all route to `surgical`, never `regenerate`; blockers with `fix_cycles=2` route to `escalate`, forced false, even under an owner order.
- A forced `regenerate` at a later review is dropped and printed forced false; a forced `surgical` with zero blockers never yields an empty blocker route.
- `REGEN_CAP` no longer exists and `test_the_regeneration_cap_is_three` (lines 116-117 of `tests/skills/test_workflow_remediation.py`) is deleted; the route tests of that file (lines 20-185) are rewritten to the new signature and cover all 22 rows of MR section 1.2 (test ids R1 to R9), the issue cases, and the inconsistent-state refusals (`first_review` with `fix_cycles` 1, `first_review` with the pass used, `fix_cycles` 3, a bool count, `forced="medium"`).

## Task 4: Rewire _cmd_route and the route subparser to --package and --fix-cycles

Covers: REQ-1319002, REQ-1319008

Depends on: Task 1, Task 2, Task 3

File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (`_cmd_route` lines 125-136, route subparser lines 1318-1334); follow source section 4.2. The `route` subcommand keeps `root=False` and gains required `--package <dir>` and required `--fix-cycles <n>` (type `_count`, 0 to 2); it loses `--regenerated-already` and `--regenerations`; `--forced` takes `choices=FORCED_ROUTES`, so `--forced medium` is an argparse error (exit 2); `--owner-order` and the count flags stay. `_cmd_route` validates the package (Task 2), reads `first_review` (no `remediation_route` key) and `medium_pass_used` (`medium_pass: used`) with the strict reader, derives the chain count and refuses `E-REMEDIATE-ARGS` when `--fix-cycles` differs from it, calls `route`, and prints the unchanged JSON `{"route": ..., "forced": ...}` with no write to disk. Refusals exit 1 with the `E-REMEDIATE-*` code on stderr.

Acceptance criteria:
- `route --blocking 7 --label-high 0 --medium 0 --package <placed package> --fix-cycles 1` prints `surgical` for a package whose contract has `remediation_route: regenerate`, and the same counts for a package with no contract print `regenerate`.
- A missing `--package` or `--fix-cycles`, and `--forced medium`, exit 2; a mistyped package path, a wrong `--fix-cycles`, and a malformed `medium_pass` exit 1 with the matching `E-REMEDIATE-*` code.
- The command writes no file (a before and after listing of the package directory is equal).
- The CLI tests of `tests/skills/test_workflow_remediation.py` (lines 132-185) are rewritten for the new flags, and a CLI test shows that a finished package with `regenerations: 3` and `remediation_route: regenerate` routes `surgical` for seven blockers.

## Phase 3: place route and the Medium id helper

## Task 5: Add place --route surgical|medium and carry the medium_pass marker

Covers: REQ-1319003, REQ-1319006

Depends on: Task 1

File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (`place` lines 702-764, `main` place subparser lines 1347-1359); follow source sections 4.2 and 4.3 and MR section 2.2. `place` gains a `route` parameter (`surgical` by default, or `medium`) and the CLI gains `--route surgical|medium` with default `surgical`. The one `_write_new` of the new contract (lines 758-763) writes `remediation_route: <route>` instead of the literal `surgical` and, when the route is `medium` or the archived contract already carries it, `medium_pass: used`. A `LINEAGE_KEYS = ("regenerations", "medium_pass")` loop reads both keys from the archived contract with the strict reader before anything is written (a malformed value refuses before any file) and carries them forward. `place --route medium` refuses when the archived contract already has `medium_pass: used`. The revision log line gains `- route: <surgical|medium>`. `mark` is not touched.

Acceptance criteria:
- `place` with the default route writes a new contract and package files byte-identical to what it writes today for the same inputs (the blocker process is unchanged); the existing place and end-to-end surgical tests pass unedited.
- `place --route medium` writes `remediation_route: medium` and `medium_pass: used`, copies `regenerations` forward, and a later `place --route surgical` carries `medium_pass: used`.
- A malformed `medium_pass` in the archived contract refuses with `E-REMEDIATE-CONTRACT` and leaves the reserved leaf empty.
- New tests cover the three behaviours above in `tests/skills/test_workflow_remediation.py`.

## Task 6: Add the read-only medium-ids subcommand to remediate.py

Covers: REQ-1319003, REQ-1319004

Depends on: Task 1, Task 2

File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (new function and a new `medium-ids` subparser in `main`); follow source section 4.5 and MR section 1.5. Usage: `medium-ids --package <dir> --review <REPORT.md> [--review <REPORT.md> ...]`, no `--root`, no write; it validates the package with Task 2, then prints `{"medium": n, "ids": [...], "stale": [...], "unreadable": k}`. Sources are every `--review` report plus `artifacts/prior-findings.md` of the package and of each archived ancestor reached through `supersedes` (the report `place` saves at line 748); the walk stops at a package with no `remediation_route`, one carrying `reviewed_plan_sha256`, or a `regenerate` link. A Medium row is a line of the report's `findings-v1` block (format at `src/superclaude/rules/prompts/document_review_loop_prompts.md` lines 57-67) graded `Medium:` or, on the panel path, severity MAJOR with `blocking` false. Ids print as `R<k>:<id>` with k the report order. A repeated source row counts once; two lines with the same `anchor` and the same `category` keep the latest report's id. Each report's stated Medium count is reconciled with its parsed rows; a gap, a missing findings block or a placed ancestor without `prior-findings.md` adds to `unreadable` (never zero); an empty block is zero. `n` is unique readable ids plus `unreadable`. `stale` lists ids whose `anchor` text is no longer in the live `<id>.md`; they stay in `ids`.

Acceptance criteria:
- A loop whose first review had two blockers and five Medium findings and whose scoped re-review shows zero of both yields `medium: 5` with five ids, so the Medium findings of the first review are not lost.
- An id whose anchor a blocker repair rewrote appears in `stale` and still in `ids`; two lines with the same anchor and category collapse to one id; two lines with the same anchor and different categories stay two ids.
- A missing findings block or a missing `prior-findings.md` raises `unreadable` and never reads as zero Medium; a `regenerate` link stops the walk.
- The subcommand writes nothing and refuses an invalid package with `E-REMEDIATE-SOURCE`; tests for each case are added to `tests/skills/test_workflow_remediation.py` (names `test_medium_ids_*`).

## Phase 4: Whole-sequence tests

## Task 7: Add the review-sequence scenario test and the failure-injection tests

Covers: REQ-1319001, REQ-1319005

Depends on: Task 4, Task 5, Task 6

File: `tests/skills/test_workflow_remediation.py`; follow source sections 5 and 9. Add `test_route_scenarios`: a small driver applies each printed route to carried state (regenerate: first review off and cycles plus one; surgical: first review off and cycles plus one; medium: first review off and the pass used on) and walks these sequences with expected routes: blockers 5 first review then 7 then zero blockers and 2 Medium then zero and 1 gives regenerate, surgical, medium, none; zero blockers and 3 Medium then a final review with 1 blocker then a re-review with zero blockers and 4 Medium gives medium, surgical, none; blockers 2, 2, 1 gives surgical, surgical, escalate; zero blockers and 10 Medium three times gives regenerate, medium, none; blockers 1, 1, then zero and 3 Medium, then a final review with 1 blocker gives surgical, surgical, medium, escalate. Invariants asserted on every walk: `regenerate` occurs only at the first step of a loop and `medium` at most once. Add failure-injection tests with temporary checkouts: an interruption after `reserve`, after `archive` and after `place` leaves the state `release` and `restore` expect; a repeated `place` on a filled leaf refuses with nothing changed; legacy contracts without the new keys route as unused and first review where no `remediation_route` exists; a malformed key refuses before any write.

Acceptance criteria:
- The scenario test fails on the code before Tasks 3 to 6 and passes after; each listed sequence produces exactly the listed routes.
- The invariants hold on every walk, so a regeneration after the first review or a second Medium route fails the test.
- Failure injection shows that no half-filled replacement package remains after each interruption point, and that an interrupted Medium pass leaves the archived original restorable.
- No existing test is weakened: the surgical end-to-end test (around line 260) still passes unedited.

## Phase 5: Protocol text and public documents

## Task 8: Rewrite sections 1 to 3 of refs/remediation.md for the new routing, Medium route and briefs

Covers: REQ-1319002, REQ-1319003, REQ-1319004

Depends on: Task 4, Task 5, Task 6

File: `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` (today: intro line 3, routing rule lines 7-37, surgical route lines 39-57, reviser brief lines 59-67); apply MR section 6 word for word. Intro line 3 becomes "How workflow repairs a reviewed plan. Blocking findings are repaired first; once no blocking finding is open, Medium findings get one Medium-only pass; Note findings are never repaired; a plan is never edited in place." The routing table (lines 15-23) becomes rows R1 to R9 of source section 4.1 with the same ids (a regenerate happens only on a first review, a forced `regenerate` at a later review is dropped even under an owner order); the usage line at 28 becomes the `route` and `medium-ids` lines of source section 4.2; line 31 says every `route` call passes `--package <dir>` and `--fix-cycles <n>`; the clamp sentence keeps its exact current wording and is followed by the sentence "That rule applies only at a first review (R5); at a later review a forced `surgical` or `none` is printed as forced (R6)." Line 57 states "At most 2 fix cycles (3 reviews in all, counting the first review); a regeneration counts as one cycle. The Medium pass and its final review sit outside this cap." Add a new section 2a "The Medium route" with the steps 6 to 8 of source section 5 (medium-ids call, skip and `unresolved` rules, reviser with the Medium brief, fix-map check, Wave 3 gate on the copy, archive, `place --route medium`, all-rejected `release`). Section 3 gains the pass split: the blocking brief starts with `pass_kind: blocking` then today's REVISE prompt; the Medium brief starts with `pass_kind: medium` and uses the text of MR section 4.2 word for word plus the stale sentence; and the new fix-map check (fix-map ids equal brief ids before `archive`).

Acceptance criteria:
- The table, usage line and sentences match the `route` rows and flags built by Tasks 3 and 4 (the ids R1 to R9 appear in the table once each).
- Section 2a states that the Medium pass starts only with zero blockers after the blocker re-review, runs once, and sits outside the cap; the old statement that no fix pass touches a Medium finding is gone from line 3 and line 19.
- The Medium brief and the blocking brief are given word for word and name `pass_kind`; the shared prompt file is not edited.
- `rg "regenerations <n>|regenerated-already" src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` finds no old flag in the routing text.

## Task 9: Rewrite sections 4 to 6 of refs/remediation.md: final review, regenerate route, mark and stop

Covers: REQ-1319005, REQ-1319006

Depends on: Task 8

File: `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` (re-review brief lines 69-74, regenerate route lines 76-84, cap and mark lines 86-93); apply MR sections 4.3 and 6. Section 4 gains the final-review brief: candidate the placed plan, baseline the archived pre-pass plan, coordinator-supplied `diff -w`, surface the changed hunks and the dependencies they touch, no prior blocking list, the repaired Medium ids and the fix map as "context only; do not mark them resolved or open", first report line `review: final, outside the 3-review cap`, and a later blocker re-review takes N from the chain cycle count plus 1; an `incomplete` final review is retried once with identical inputs, and a second `incomplete` or an ambiguous interruption stops the run `partial` with one `unresolved` line, no digest, no handoff and the `medium_pass` marker kept (never mark FAIL with invented blocker ids, never a second Medium repair). Section 5 line 84 is replaced by "Wave 4 reviews the new package; its contract now carries `remediation_route: regenerate`, so `route` never regenerates it again and every later review is surgical, whatever the counts. When `route` prints `escalate` (blocking findings still open after 2 fix cycles; the regeneration counts as one), stop, report the open blocker ids to the user (a worker with no user applies the stop definition of section 6) and mark the package FAIL (section 6). The old plan is never edited." Section 6 says `place` also carries `medium_pass`, the counter sentence says `route` does not read `regenerations` (kept for audit), the link flags `--supersedes <old-id> --route regenerate --finding-counts '<json>'` are repeated in the final `mark` only when the final package is the regenerated package itself, and the stop definition trigger reads "When the plan gate (`REM gate --root .`) refuses, or `route` prints `escalate` (blocking findings still open after 2 fix cycles), ..." with the rest unchanged and the phrase "a worker with no user applies the stop definition" still appearing exactly twice in the file.

Acceptance criteria:
- The final-review brief, the retry rule and the `partial` stop are present and match source section 5 steps 7 and 8.
- Section 5 no longer mentions the cap of 3 or `REGEN_CAP`; section 6 no longer says the caller passes the counter so the cap can be reached.
- The stop definition keeps its pinned structure (the phrase count is 2) and names `escalate` as a trigger.
- The blocker steps in section 2 (reserve, prepare, reviser, Wave 3 gate, archive, place, re-review, mark once) are unchanged apart from the cap sentence, so the blocker process reads as before.

## Task 10: Update SKILL.md Wave 4R and refs/return-contract.md for the new routing and keys

Covers: REQ-1319002, REQ-1319008

Depends on: Task 8, Task 9

Files: `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (lines 95, 101, 109, 115, 117) and `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md` (lines 20, 24, 27, 33, 47); apply MR sections 2.2 and 6. SKILL line 95 says only blocking findings, or Medium findings in the one Medium pass, are changed, and only on a copy. Line 101: the route list gains `medium`; the pinned phrase "more than six blocking findings override a forced route unless" stays, preceded by "at a first review,"; add that a forced `regenerate` after the first review is dropped; "once per run, except that more than six blockers ... cap of 3" becomes "only on the first review"; "Only blocking findings are repaired, at most 2 fix cycles" becomes "Blocking findings are repaired first, at most 2 fix cycles (a regeneration counts as one); then one Medium pass and one final review, outside that cap"; the counter-flag sentence becomes "Every `route` call passes `--package <dir>` and `--fix-cycles <n>`; when no blocker is open the Medium count comes from `remediate.py medium-ids`". Line 109: the keep-list gains `medium_pass`. Line 115: "repair blocking findings, then Medium findings in one Medium pass, on a copy". Line 117: "change a plan for a Note finding, or for a Medium finding outside the one Medium pass". The return-contract file: line 20 reads `remediation_route: surgical | regenerate | medium`; a new line documents `medium_pass: used`; line 24 says fix cycles run (0 to 2), a regeneration counts as one and the Medium pass none; the line 27 comment ends "audit only; `route` does not read it"; line 33 "nine remediation fields" becomes ten; the keep-list line 47 gains `medium_pass`.

Acceptance criteria:
- SKILL.md states regeneration only on a first review, the `medium` route, the cap of 2 fix cycles with a regeneration counting as one, and that the Medium pass and its final review sit outside the cap; it no longer says "once per run" or "cap of 3".
- The Wave 5 keep-list in SKILL.md and in return-contract.md both name `medium_pass`; the contract file documents both new meanings.
- No sentence of either file contradicts `refs/remediation.md` as changed by Tasks 8 and 9.

## Task 11: Update commands/workflow.md and the user guide for the new rule

Covers: REQ-1319001

Depends on: Task 8

Files: `src/superclaude/commands/workflow.md` (lines 54 and 102) and `docs/user-guide/commands.md` (line 829); apply MR section 6. Workflow command line 54 becomes: "After that review, Wave 4R routes the findings (`none`, `surgical`, `medium`, `regenerate` or `escalate`): blocking findings are repaired first, for at most 2 fix cycles, and a plan is regenerated only after its first review; once no blocking finding is open, Medium findings get one Medium-only pass and one final review, and Note findings are never repaired." Line 102 (Will Not) becomes: "edit a plan for a Note finding, or for a Medium finding outside the one Medium pass; edit a plan outside the surgical and Medium routes or beyond 2 fix cycles; regenerate after a plan's first review." The user guide line 829 states the same facts in the guide's sentence form.

Acceptance criteria:
- Neither file still says Medium findings are "counted and never repaired" or that a plan may regenerate "more than once per run".
- The command file and the guide agree with `refs/remediation.md` on the route names and on regeneration only after the first review.
- The Unattended mode section of the command file is unchanged.

## Task 12: Update the prose pins and add the ref-agreement and wording tests

Covers: REQ-1319002

Depends on: Task 8, Task 9, Task 10, Task 11

File: `tests/skills/test_workflow_remediation.py` (prose pins at lines 1091-1200). Update, do not delete: the usage-line pin and the counter sentence pin (lines 1091-1097) to the new `route` and `medium-ids` lines and `--package` and `--fix-cycles`; the clamp pin (lines 1100-1106) to assert both the unchanged sentence and the new first-review sentence; the regenerate and cap pins (lines 1113-1124) to the new regeneration-only-after-first-review text and the `escalate` stop trigger; the SKILL pins (lines 1127-1134) to the new Wave 4R wording and still the status rule; the stop-definition count pin (line 1137-1152) still counting the phrase exactly twice; the chain test `test_the_link_calls_of_a_regenerate_chain_reach_the_cap` (lines 1172-1200) so the route assertion on `route(7, 0, 0, regenerations=3)` becomes a `surgical` route for a later review and the recorded `fix_cycles` counts the regeneration. Add `test_remediation_ref_rows_match_route` (the set of `R<n>` ids in the ref table equals the set of row comments in the `route` source), `test_remediation_ref_final_review_retry_then_partial` (section 2a and the final-review brief state the one retry, the `partial` stop, the kept marker and no second Medium repair), and `test_workflow_wording_states_the_medium_pass` (the new clauses appear in `src/superclaude/output-styles/pragmatic.md` S2 and the Medium bullet, `src/superclaude/commands/workflow.md` and `docs/user-guide/commands.md`, and the phrase "counted and never repaired" is absent).

Acceptance criteria:
- `uv run pytest tests/skills/test_workflow_remediation.py -q` passes after Tasks 3 to 11 and the new wording tests fail on the wording before Tasks 11, 14 and 15.
- No pin is deleted without a replacement assertion for the same fact; the stop-definition phrase count of 2 is still asserted.
- The three new tests exist and each fails when its protected text is removed.

## Phase 6: Reviser agent

## Task 13: Teach workflow-reviser.md the two pass kinds and pin it

Covers: REQ-1319003

Depends on: Task 8

Files: `src/superclaude/agents/workflow-reviser.md` (frontmatter `tools: Read, Edit, Grep, Glob` at line 5 stays untouched) and `tests/agents/test_workflow_reviser_readonly.py`; apply MR section 4.1. Line 3 description: "Restricted reviser for sc:workflow Wave 4R surgical remediation. Repairs only the finding ids its brief names (the blocking findings of a `pass_kind: blocking` brief, or the Medium findings of the one `pass_kind: medium` brief) on a private copy of a plan, one finding per Edit call, and returns a fixmap-v1 block. Carries a Read/Edit/Grep/Glob allowlist (no Bash/Write/Task/MCP) so an instruction hidden in the untrusted review report cannot run commands." Line 15 Triggers names `pass_kind`; line 19 Role: a `pass_kind: blocking` brief names blocking ids only and a `pass_kind: medium` brief names Medium ids only and is given only when no blocking finding is open; line 30 Method 2 leaves every finding the brief does not name alone (Note findings always, Medium findings in a blocking pass) and says that a brief naming both grades makes the agent edit nothing and reject every id with the reason `mixed brief`; line 35 Output is "one line per id in the brief". Add `test_agent_names_both_passes_and_rejects_a_mixed_brief` to the test file asserting the strings `pass_kind`, `mixed brief` and `one line per id in the brief` and that the tools line is still exactly the four tools; the existing four tests stay unedited.

Acceptance criteria:
- The agent text names both pass kinds, keeps the Safety Constraint section word for word, and its `tools:` line is exactly `Read, Edit, Grep, Glob`.
- The new test passes and fails if `mixed brief` or `pass_kind` is removed; the existing reviser tests pass unedited.
- The agent no longer says it repairs only blocking findings without naming the Medium pass.

## Phase 7: Shared severity wording and the standing order

## Task 14: Change S2 and the Medium bullet in pragmatic.md

Covers: REQ-1319009

File: `src/superclaude/output-styles/pragmatic.md` (S2 at line 319, the Medium bullet at line 323); apply source section 7 and MR sections 5.1 and 5.2 word for word. In S2 only one sentence changes. Old: "Everything else is recorded and never blocks, never starts a fix pass and never appears in a reviser brief." New: "Everything else is recorded and never blocks, never starts a fix pass and never appears in a reviser brief, except that the `/sc:workflow` plan review repairs its Medium findings in one separate Medium pass after no blocking finding is open, and then runs one final review outside the cap of 2 fix cycles." The Medium bullet keeps its opening, "is Medium", "never fails a review" and its whole consent and reporting tail; only the repair-prohibition clause changes to "it never fails a review and, outside the `/sc:workflow` plan review, never triggers a fix pass and never appears in a reviser brief; that plan review repairs Medium findings once, in a separate Medium pass after no blocking finding is open, and reports, without repairing, any Medium finding its single final review finds". S3 (line 320), S4 and the other bullets are not touched.

Acceptance criteria:
- The workflow plan review's Medium pass is named in both bullets, and the text says a Medium finding is repaired in the separate Medium pass after the blockers are gone.
- `uv run pytest tests/skills/test_implement_severity_static.py tests/skills/test_review_severity_mapping.py -q` passes unedited (S2 keeps "never starts a fix pass", "Medium and Note findings are not rechecked in later rounds" and "Only blocking findings produce FAIL."; the Medium bullet keeps "no issue is created without the user's answer" and "only records the list").
- `tests/skills/test_review_severity_rule.py` fails only on the eleven copies until Task 15 is done, and passes after it.

## Task 15: Copy the new S2 sentence into the eleven verbatim copies

Covers: REQ-1319010

Depends on: Task 14

Files, all under `src/superclaude/` (each holds S2 verbatim and is pinned by `tests/skills/test_review_severity_rule.py` lines 181-204): `agents/rf-qa.md`, `agents/rf-qa-qualitative.md`, `agents/reflect-reviewer.md`, `templates/documents/agent_template_qa.md`, `templates/documents/skill_template.md`, `templates/workflow/01_mdtm_template_generic_task.md`, `templates/workflow/02_mdtm_template_complex_task.md`, `rules/prompts/automated_qa_workflow_qa_prompt.md`, `rules/prompts/doc_code_analyst_qa_prompt.md`, `rules/prompts/documentation_expert_qa_prompt.md`, `rules/prompts/recruiting_expert_qa_prompt.md`. In each file replace only the S2 line (located by its opening "Minor findings never fail a review:"; known near lines 109, 109, 120, 162, 830, 645, 656, 12, 28, 29, 28 respectively, to be re-read before editing) with the new S2 text of Task 14, keeping that file's own bullet indentation. Read each file before editing and leave every other line alone.

Acceptance criteria:
- `uv run pytest tests/skills/test_review_severity_rule.py -q` passes with no edit to that test file or its fixtures.
- Each of the eleven files contains the new sentence naming the `/sc:workflow` plan review and its Medium pass, and its S1, S3 and S5 text is unchanged.
- No file outside the eleven is touched by this task, and the sweep fixture `tests/skills/fixtures/review_severity_sweep_edits.yaml` is not edited.

## Task 16: Rewrite standing rule O8 in WORKER-CONTRACT.md and its pin

Covers: REQ-1319002

File: `src/superclaude/core/WORKER-CONTRACT.md` (rule O8 at line 325) and `tests/skills/test_worker_contract.py` (the O8 row at lines 4592-4601; the order check at lines 4632-4642); apply MR section 6 word for word. The new bullet is: "- 2026-12-03 (O8): no plan is pushed with any open blocker; a full regenerate is chosen only after the first review of a plan (four or more blockers, six or more HIGH labels, ten or more Medium findings, or more than six blockers), and every later review is repaired surgically, whatever the counts (changed 2026-12-12, issue 1319); a regeneration consumes one of the 2 fix cycles; once no blocker is open, a plan with Medium findings gets one Medium-only pass and one final review, both outside the 2-cycle cap." The prefix `- 2026-12-03 (O8):` and the key phrase "no plan is pushed with any open blocker" stay exactly as pinned. In the test, the limits tuple of the O8 row becomes: "a full regenerate is chosen only after the first review of a plan", "every later review is repaired surgically, whatever the counts", "gets one Medium-only pass and one final review".

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes with the checker `_check_standing_orders` unchanged.
- The O8 bullet no longer mentions the cap of three regenerations; it states regeneration only after the first review and the Medium pass outside the cap.
- Only the O8 bullet and the O8 row of the test change.

## Task 17: Add the dated notes to the design record and the severity-rule guide

Covers: REQ-1319010

Depends on: Task 14

Files: `docs/designs/surgical-remediation.md` and `docs/developer-guide/review-severity-rule.md`; apply MR section 5.3. In the design record add one dated note under the routing table that starts near line 45: "Changed by issue 1319 (owner decision 2026-12-12): regeneration only after the first review, then surgical; a Medium-only pass and one final review; current rule in `refs/remediation.md` section 1." Leave its table and history as they are (it is a proposal dated 2026-11-17). In the severity-rule guide leave the row at line 25 and the v6.0.0 snapshot table unchanged, add one sentence after the table naming the workflow Medium-pass exception (the `/sc:workflow` plan review repairs Medium findings in one separate pass after the blockers are gone and runs one final review; other review loops and `/sc:implement` keep their own rules), and add one paragraph after the section "The `/sc:implement` exception" (heading near line 71) that says the same and points to the section "Changing the rule" (near line 104) for the recipe.

Acceptance criteria:
- Both files carry the new note or paragraph and no existing row, table or dated statement is rewritten.
- The notes name the owner decision date 2026-12-12 and point to `refs/remediation.md` section 1 as the live rule.
- Every other copy of the old wording named in source section 5 and MR section 5.3 has a recorded disposition in the pull request description: changed (Tasks 8 to 11, 14, 15) or left alone with its reason (`document_review_loop_prompts.md` line 54, `pragmatic-helper.md`, the sweep fixture).

## Phase 8: Plugin twins

## Task 18: Refresh the plugin twins by byte copy and pin the remediate.py twin

Depends on: Task 4, Task 5, Task 6, Task 9, Task 10, Task 11, Task 13

Files under `plugins/superclaude/`, each a byte copy of its `src/superclaude/` source after Tasks 4 to 13 (no Makefile target writes `plugins/`, so copy by hand and compare with `cmp`): `skills/sc-workflow-protocol/SKILL.md`, `skills/sc-workflow-protocol/refs/remediation.md`, `skills/sc-workflow-protocol/refs/return-contract.md`, `skills/sc-workflow-protocol/scripts/remediate.py`, `agents/workflow-reviser.md`, `commands/workflow.md`. Add `test_remediate_script_plugin_twin_is_byte_equal` to `tests/skills/test_workflow_remediation.py` asserting that the `remediate.py` twin equals its source (no test pins it today); the other twins are already pinned by `tests/commands/test_workflow_command.py` (lines 93-103) and `tests/agents/test_workflow_reviser_readonly.py` (lines 52-55). Then run `make sync-dev` and `make verify-sync` so the generated dev copies agree, and do not stage anything under `.claude/`.

Acceptance criteria:
- `cmp` reports the six twin pairs equal, and `uv run pytest tests/commands/test_workflow_command.py tests/agents/test_workflow_reviser_readonly.py tests/skills/test_workflow_remediation.py -q` passes.
- `make verify-sync` passes and `git status --short` shows no path under `.claude/` staged.
- `git diff --stat origin/integration -- tests/skills/test_implement_severity_static.py tests/skills/test_plan_gate.py tests/skills/test_review_severity_mapping.py` is empty.
```

### .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:44-138

````markdown
### 4.1 `route()`

```python
FORCED_ROUTES = ("none", "surgical", "regenerate")   # argparse choices of --forced and its validation
ROUTES = FORCED_ROUTES + ("medium",)                 # every route a package can take
PRINTED_ROUTES = ROUTES + ("escalate",)              # every value route can print
MAX_FIX_CYCLES = 2                                   # replaces REGEN_CAP (3)

def route(blocking, label_high, medium, *, first_review, fix_cycles=0,
          medium_pass_used=False, forced=None, owner_order=False):
    """Return (route, forced). Rows R1-R9, first match wins."""
    # validation: counts and fix_cycles non-negative ints (bool refused); first_review,
    # medium_pass_used, owner_order bools; fix_cycles <= MAX_FIX_CYCLES; forced in FORCED_ROUTES
    # or None; first_review together with fix_cycles > 0 or medium_pass_used -> ValueError
    if blocking and fix_cycles >= MAX_FIX_CYCLES: return "escalate", False          # R1
    if forced == "regenerate" and not first_review: forced = None                   # R2
    if forced is not None and owner_order and not (forced == "surgical" and blocking == 0):
        return forced, True                                                         # R3
    if forced == "surgical" and blocking == 0:                                      # R4
        return ("medium" if medium >= 1 and not medium_pass_used else "none"), False
    if first_review and blocking > 6: return "regenerate", False                    # R5
    if forced is not None: return forced, True                                      # R6
    if blocking == 0:                                                               # R7
        if medium == 0: return "none", False
        if first_review and medium >= 10: return "regenerate", False
        return ("none" if medium_pass_used else "medium"), False
    if first_review and (blocking >= 4 or label_high >= 6 or medium >= 10):
        return "regenerate", False                                                  # R8
    return "surgical", False                                                        # R9
```

Today's signature `route(blocking, label_high, medium, regenerated_already=False, forced=None, regenerations=0, owner_order=False)` is at `remediate.py:71-79`; `first_review` is required and keyword-only so an old positional call fails loudly. Whenever a row changes a forced route the printed `forced` is false (the existing clamp rule, `refs/remediation.md:31`). Truth table of 22 rows: MR 1.2; it is the oracle for the row test.

### 4.2 CLI

```text
remediate.py route --blocking <B> --label-high <H> --medium <M> --package <dir> --fix-cycles <n> [--owner-order] [--forced none|surgical|regenerate]
remediate.py medium-ids --package <dir> --review <REPORT.md> [--review <REPORT.md> ...]
remediate.py place ... --route surgical|medium      # default surgical
```

- `route` prints `{"route": <PRINTED_ROUTES value>, "forced": <bool>}` (the shape at `:135`) and writes nothing. `--regenerated-already` and `--regenerations` are removed (`:1322`, `:1324-1329`). `--forced medium` is an argparse error (exit 2).
- `route` has `root=False` (`:1318`), so it has no `--root`. The checkout root is derived from the package path the way `mark` derives `tasks_dir` (`pkg.resolve().parent.parent`, `:656`): `tasks = pkg.parent.parent`, `root = tasks.parent.parent`, then the existing `_tasks(root)` and `_check_tree(root, tasks)` checks (`:150-168`) run on that.
- `--medium`: the review card's own Medium count at a first review with blockers; the `medium` printed by `medium-ids` whenever B == 0.
- `medium-ids` prints `{"medium": n, "ids": [...], "stale": [...], "unreadable": k}`.
- `place --route medium`: only valid when the old package's contract has no `medium_pass: used`; it writes the contract with the same single `_write_new` as today (`:758-763`).
- Exit codes: 0 ok; 1 refusal with `E-REMEDIATE-*` on stderr; 2 argparse error.

### 4.3 Contract keys

| Key | Values | Written by | Read by | Change |
|---|---|---|---|---|
| `remediation_route` | `surgical`, `regenerate`, `medium` | `place` (`surgical`, `medium`); link `mark` (`regenerate`) | `route` (first review = key absent), chain walk | adds `medium` |
| `medium_pass` | `used` | `place --route medium`; carried by later `place` calls through `LINEAGE_KEYS = ("regenerations", "medium_pass")` | `route`, `medium-ids` | new, additive |
| `regenerations` | integer | link `mark`; carried by `place` | nobody in `route` (audit only) | `route` stops reading it |
| `fix_cycles` | 0 to 2 | final `mark --fix-cycles` | `gate` consumers, reports | meaning documented: a regeneration counts as one; the Medium pass counts none |
| `superseded_by`, `supersedes`, `reviewed_plan_sha256`, `review_verdict`, `open_blockers`, `finding_counts` | unchanged | unchanged | unchanged | none |

`refs/return-contract.md:20,24,27,33,47` and the Wave 5 keep-list (`SKILL.md:109`, seven keys today) gain the new key and meaning (MR 2.2). One strict reader replaces `_read_regenerations`: a key at most once, `medium_pass` only `used`, `remediation_route` only a `ROUTES` value, `regenerations` an integer; anything else refuses `E-REMEDIATE-CONTRACT` before anything is written.

### 4.4 Package validation (`route` and `medium-ids`)

Refuse `E-REMEDIATE-SOURCE` unless: `--package` is a real non-symlink directory; its name matches `ID_RE` (`:38`); its parent is `.dev/tasks/to-do` of this checkout; it holds a regular non-symlink `<name>.md` (a fresh package has its plan from Wave 3 before Wave 4 routes it, so no contract is required: `SKILL.md:109`); and, only when a `slug` key exists, the slug equals the name (`place` writes a contract with no `slug`, `:758-763`). A package under `archive/` or with `superseded_by` also refuses `E-REMEDIATE-SOURCE`. A contract that would read as a first review while some `archive/*/return-contract.yaml` names this id in `superseded_by` refuses `E-REMEDIATE-CONTRACT` (an `archive` that was never linked). `first_review` together with `fix_cycles > 0` refuses (in `route()` as `ValueError`, in the CLI as exit 1). Residual risk accepted: a well-formed path to a different live package passes, the same trust `mark --package` already needs.

### 4.5 Derived state: cycles and Medium ids

Cycle count (CLI, `E-REMEDIATE-ARGS` when `--fix-cycles` differs): start at the package under review and follow `supersedes`, looking each ancestor up in the sibling `archive/` and then `to-do/` (the lookup `mark` already uses, `:656-664`); add 1 for each package whose `remediation_route` is `surgical` or `regenerate`, 0 for `medium`; stop at the loop start, the first package with no `remediation_route` or one carrying `reviewed_plan_sha256` (it adds nothing). A missing ancestor, a cycle, or a count above 2 refuses `E-REMEDIATE-STATE`; it never defaults to zero. A new `--revise` of a finished package therefore starts at 0.

`medium-ids`: sources are every `--review` report plus `artifacts/prior-findings.md` of the package and of each archived ancestor (`place` saves the repaired report there, `:748`); the walk stops at a package with no `remediation_route`, one with `reviewed_plan_sha256`, or a `regenerate` link (the regenerate source already lists those findings as text the new plan must not repeat, `refs/remediation.md:80`). A Medium row is a findings-block line (`document_review_loop_prompts.md:57-67`) graded `Medium:` or, on the panel path, MAJOR with `blocking` false. Ids print as `R<k>:<id>`. A repeated source row counts once; two lines with the same `anchor` and the same `category` keep the latest report's id. Each report's stated Medium count is reconciled with its parsed rows; a gap, a missing findings block, or a placed ancestor without `prior-findings.md` adds to `unreadable` (never zero); an empty block is zero. `stale` lists ids whose `anchor` is no longer in the live `<id>.md`; they stay in `ids` and in the brief.

### 4.6 Briefs (all local to `refs/remediation.md`)

- Blocking brief: first line `pass_kind: blocking`, then today's REVISE prompt; `{{IDS}}` = blocking ids only.
- Medium brief: first line `pass_kind: medium`, then the text of MR 4.2 word for word (it must not use the REVISE prompt, which says to leave Medium findings alone, `document_review_loop_prompts.md:54`), plus the `stale` sentence when `medium-ids` printed stale ids.
- After the reviser returns and before `archive`: the `fixmap-v1` ids must equal the brief's ids (no extra, missing or duplicate); otherwise `release` and escalate.
- Final-review brief (exactly one review): candidate = the placed plan, baseline = the archived pre-pass plan, coordinator-supplied `diff -w`; surface = the changed hunks and the dependencies they touch; no prior blocking list; the repaired Medium ids and the fix map are "context only; do not mark them resolved or open"; first report line `review: final, outside the 3-review cap`; a later blocker re-review takes N from the chain cycle count plus 1.
- Reviser agent: one agent, tools `Read, Edit, Grep, Glob` unchanged (`workflow-reviser.md:5`); description, Triggers, Role, Method 2 and Output change to `pass_kind` (MR 4.1); a brief naming both grades makes it edit nothing and reject every id with the reason `mixed brief`; plugin twin byte copy (pinned by `tests/agents/test_workflow_reviser_readonly.py:52-55`).

## 5. Behavior: Wave 4R as a state machine

State carried: `F` (first review: package has no `remediation_route`), `C` (cycles, 0 to 2), `U` (`medium_pass: used`). Every `route` call is `route ... --package <pkg> --fix-cycles C`.

| Step | State and event | Action | Next |
|---|---|---|---|
| 1 | first review (Wave 4 or the given report under `--revise`) | route it | by the printed route |
| 2 | `none` | `mark --package <pkg> --review-digest` (with `--fix-cycles C` after any repair) | end |
| 3 | `regenerate` (only F) | `refs/remediation.md` section 5 as today, link `mark`; C += 1; review the new package | route it (F is now false) |
| 4 | `surgical` | `reserve`, `prepare`, reviser with the blocking brief, fix-map check, Wave 3 gate on the copy, `archive`, `place --route surgical`; C += 1; re-review (header `review: N of 3`, N = C + 1) | route the re-review; repeat while `surgical` |
| 5 | `escalate` (blockers open at C = 2) | `mark --review-fail --open-blockers <ids> --fix-cycles 2 --review-digest`; a session with a user reports; a worker applies the stop definition | end |
| 6 | `medium` (B == 0, U false) | `medium-ids`; no readable id: skip, one `unresolved` line, `medium_pass` unset; else `reserve`, `prepare`, reviser with the Medium brief, fix-map check, Wave 3 gate on the copy, `archive`, `place --route medium`; C unchanged; every id rejected: `release`, no placement, no final review | step 7, or step 9 when skipped |
| 7 | final review (exactly one) | read-only `reflect-reviewer` with the final-review brief; `incomplete`: retry once with identical inputs; a second `incomplete` or an ambiguous interruption: stop `partial`, one `unresolved` line, no digest, no handoff, marker kept, never mark FAIL with invented ids, never a second Medium repair | route the complete report |
| 8 | final-review route: `none`, or `surgical` (new blocker, C < 2), or `escalate` | `surgical` goes to step 4 with the remaining budget and can never print `medium` again (U carries); Medium findings of any later review are reported, not repaired | step 9 or 5 |
| 9 | mark once | `mark --package <final pkg> --fix-cycles C --review-digest`; the link flags `--supersedes --route regenerate --finding-counts` repeat only when the final package is the regenerated package itself (they would overwrite `remediation_route` and `supersedes` of a placed package, `:644-652`) | end |

Reviews counted against the cap: first review, then at most two re-reviews (a regeneration is one cycle); the final review is outside it, so the longest chain is four reviews. Example sequences (the scenario test walks these): `[B5 first, B7, B0M2, final B0M1]` gives regenerate, surgical, medium, none; `[B0M3, final B1, re-review B0M4]` gives medium, surgical, none (no second Medium pass); `[B2, B2, B1]` gives surgical, surgical, escalate; `[B0M10, B0M10, B0M10]` gives regenerate, medium, none; `[B1, B1, B0M3, final B1]` gives surgical, surgical, medium, escalate.
````

### .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:152-159

```markdown
## 7. Shared wording (exact text)

Pins to keep green: S2 opening and the substrings "never starts a fix pass", "Medium and Note findings are not rechecked in later rounds", "Only blocking findings produce FAIL." (`tests/skills/test_implement_severity_static.py:508-511`); S2 verbatim in 11 files (`tests/skills/test_review_severity_rule.py:181-204`); the Medium bullet strings (`tests/skills/test_review_severity_mapping.py:123-133`); S3 and S4 untouched.

- S2 (`output-styles/pragmatic.md:319`), the changed sentence: "Everything else is recorded and never blocks, never starts a fix pass and never appears in a reviser brief, except that the `/sc:workflow` plan review repairs its Medium findings in one separate Medium pass after no blocking finding is open, and then runs one final review outside the cap of 2 fix cycles." The same sentence in the 11 copies listed at MR 5.3.
- Medium bullet (`:323`): MR 5.2 word for word (only the repair-prohibition clause changes; the consent tail stays).
- O8 (`core/WORKER-CONTRACT.md:325`): MR 6 word for word; prefix `- 2026-12-03 (O8):` and key phrase "no plan is pushed with any open blocker" stay (`tests/skills/test_worker_contract.py:4632-4642`); the limits tuple at `:4592-4601` is replaced by the three new phrases.
- Other prose (REF, SKILL, `commands/workflow.md:54,102`, `docs/user-guide/commands.md:829`, `docs/designs/surgical-remediation.md` dated note, `docs/developer-guide/review-severity-rule.md` sentence): MR 5.3 and 6. Scan hazards: no "after 3 fix cycles"; no "if findings remain" without "blocking" on the line (`test_review_severity_rule.py:310-315`, `:409-416`).
```

### .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:193-207

```markdown
## 10. Files, sync and verification

Edit only under `src/`, `tests/`, `docs/` and the plugin twins; never stage `.claude/` or `.dev/issues/`. Files marked "no" are outside the issue's allowed list (`.dev/issues/1319/issue-body.md:51`) and need the owner's clearance (section 11, OQ-4).

| File | Rough lines | In the issue's list |
|---|---|---|
| `remediate.py` | +110 / -30 | yes |
| `refs/remediation.md`, `SKILL.md`, `commands/workflow.md`, `core/WORKER-CONTRACT.md` | 50, 6, 2, 1 | yes |
| `tests/skills/test_workflow_remediation.py`, `test_worker_contract.py` | +260 / -80, 4 | yes |
| `agents/workflow-reviser.md`, `tests/agents/test_workflow_reviser_readonly.py` | 5, +12 | no (named in the issue's added Step B) |
| `output-styles/pragmatic.md` + the 11 copies | 2 + 11 | no (REQ-1319009, 010) |
| `refs/return-contract.md`, `docs/designs/surgical-remediation.md`, `docs/developer-guide/review-severity-rule.md`, `docs/user-guide/commands.md` | 6, 2, 4, 1 | no |
| plugin twins (skill files, `remediate.py`, reviser agent, `workflow.md`) | byte copies | no |

Order: tests first (red), then `remediate.py`, REF/SKILL/return-contract/command, the reviser, O8, S2 and the Medium bullet with the 11 copies, docs, plugin twins. No Makefile target writes `plugins/` (grep of the Makefile), so twins are refreshed by byte copy and checked with `cmp`. Verification: `uv run pytest tests/skills/test_workflow_remediation.py tests/agents/test_workflow_reviser_readonly.py tests/skills/test_worker_contract.py tests/skills/test_review_severity_rule.py tests/skills/test_review_severity_mapping.py tests/skills/test_implement_severity_static.py tests/skills/test_plan_gate.py tests/commands/test_workflow_command.py -q`, then `uv run pytest tests/skills tests/agents -q`, `make lint`, `make sync-dev`, `make verify-sync`, and an empty `git diff --stat origin/integration -- tests/skills/test_implement_severity_static.py tests/skills/test_plan_gate.py`.
```

### src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:36-39

```python
ROUTES = ("none", "surgical", "regenerate")

ID_RE = re.compile(r"^TASK-WF-([a-z][A-Za-z0-9]{0,15})-(\d{8}-\d{6})(?:-[2-9])?$")
COUNT_KEYS = ("blocking", "label_high", "medium", "note")
```

### src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:65-112

```python
# --------------------------------------------------------------------- route
# More than six blocking findings always route to a full regenerate, at most this many
# times in a row; at the cap the run ends blocked and publishes nothing (owner decision 6a).
REGEN_CAP = 3


def route(
    blocking,
    label_high,
    medium,
    regenerated_already=False,
    forced=None,
    regenerations=0,
    owner_order=False,
):
    """Return (route, forced). Rows in order, first match wins.

    More than six blocking findings are decided first: ``regenerate`` while the
    ``regenerations`` counter is below ``REGEN_CAP``, ``escalate`` at the cap, whatever
    ``forced`` or ``regenerated_already`` say, and the printed ``forced`` is then false.
    The one exception is an explicit owner order (``owner_order`` with ``forced``): the
    forced route wins and ``forced`` stays true. The script cannot verify an order.
    """
    for name, v in (
        ("blocking", blocking),
        ("label_high", label_high),
        ("medium", medium),
        ("regenerations", regenerations),
    ):
        if isinstance(v, bool) or not isinstance(v, int) or v < 0:
            raise ValueError(f"{name} must be a non-negative integer, got {v!r}")
    if not isinstance(owner_order, bool):
        raise ValueError(f"owner_order must be a bool, got {owner_order!r}")
    if forced is not None and forced not in ROUTES:
        raise ValueError(f"forced must be one of {ROUTES}, got {forced!r}")
    if blocking > 6 and not (forced is not None and owner_order):
        return ("regenerate" if regenerations < REGEN_CAP else "escalate"), False
    if forced is not None:
        result = forced
    elif blocking == 0:
        result = "none"
    elif blocking <= 3 and label_high <= 5 and medium <= 9:
        result = "surgical"
    else:
        result = "regenerate"
    if result == "regenerate" and regenerated_already:
        result = "escalate"
    return result, forced is not None
```

### src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:125-136

```python
def _cmd_route(args):
    r, forced = route(
        args.blocking,
        args.label_high,
        args.medium,
        args.regenerated_already,
        args.forced,
        args.regenerations,
        args.owner_order,
    )
    print(json.dumps({"route": r, "forced": forced}))
    return 0
```

### src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:587-608

```python
def _read_regenerations(contract):
    """The ``regenerations`` counter of a package contract; ``None`` when the contract or the key is absent."""
    contract = Path(contract)
    if not os.path.lexists(contract):
        return None
    if os.path.islink(contract) or not contract.is_file():
        _fail("E-REMEDIATE-CONTRACT", f"{contract} must be a regular file")
    lines = contract.read_text(encoding="utf-8").split("\n")
    hits = _key_idx(lines, "regenerations")
    if not hits:
        return None
    if len(hits) > 1:
        _fail(
            "E-REMEDIATE-CONTRACT", f"{contract}: regenerations appears more than once"
        )
    raw = lines[hits[0]].split(":", 1)[1].strip()
    if not re.fullmatch(r"[0-9]{1,6}", raw):
        _fail(
            "E-REMEDIATE-CONTRACT",
            f"{contract}: regenerations is not a non-negative integer: {raw!r}",
        )
    return int(raw)
```

### src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:644-665

```python
    if supersedes is not None or route_name is not None or finding_counts is not None:
        if supersedes is None or route_name != "regenerate" or finding_counts is None:
            _fail(
                "E-REMEDIATE-ARGS",
                "--supersedes, --route regenerate and --finding-counts go together",
            )
        kvs.append(("supersedes", _check_id(supersedes, "--supersedes")))
        kvs.append(("remediation_route", route_name))
        kvs.append(("finding_counts", _parse_counts(finding_counts)))
        # a regenerate is one more regeneration than the package it supersedes: the old
        # counter is looked up in the sibling archive/ and then to-do/ (a missing package
        # or key counts as 0; a malformed counter refuses)
        tasks_dir = pkg.resolve().parent.parent
        previous = 0
        for state in ("archive", "to-do"):
            found = _read_regenerations(
                tasks_dir / state / supersedes / "return-contract.yaml"
            )
            if found is not None:
                previous = found
                break
        kvs.append(("regenerations", str(previous + 1)))
```

### src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:702-764

```python
def place(root, old_id, new_id, copy_dir, finding_counts, review):
    _check_id(old_id, "--old-id")
    _check_id(new_id, "--new-id")
    counts = _parse_counts(finding_counts)
    root, tasks = _tasks(root)
    leaf, old = tasks / "to-do" / new_id, tasks / "archive" / old_id
    if not _real_dir(leaf):
        _fail("E-REMEDIATE-LEAF", f"reserved leaf missing: {leaf}")
    if os.listdir(leaf):
        _fail("E-REMEDIATE-LEAF", f"reserved leaf is not empty: {leaf}")
    if os.path.lexists(tasks / "to-do" / old_id) or not _real_dir(old):
        _fail("E-REMEDIATE-SOURCE", f"{old_id} must be archived before place")
    copy, rev = Path(copy_dir), Path(review)
    if not os.path.lexists(rev):
        # a report inside the old package was moved by archive: use its archived path
        base = (tasks / "to-do" / old_id).parts
        parts = Path(os.path.realpath(rev)).parts
        if len(parts) > len(base) and parts[: len(base)] == base:
            rev = old.joinpath(*parts[len(base) :])
    new_plan, new_source = copy / f"{new_id}.md", copy / "source.md"
    old_plan, old_source = old / f"{old_id}.md", old / "source.md"
    for f in (new_plan, new_source, old_plan, old_source, rev):
        if os.path.islink(f) or not f.is_file():
            _fail("E-REMEDIATE-SOURCE", f"{f} must be a regular file")
    new_text = new_plan.read_text(encoding="utf-8")
    if not re.search(rf"^slug: {re.escape(new_id)}\s*$", new_text, re.M):
        _fail("E-REMEDIATE-SOURCE", f"{new_plan} slug is not {new_id}")
    old_text = old_plan.read_text(encoding="utf-8")
    src_text = old_source.read_text(encoding="utf-8")
    n = len(re.findall(r"^## Revision \d+", src_text, re.M)) + 1
    fixmap = copy / "fixmap.md"
    fix_text = fixmap.read_text(encoding="utf-8") if fixmap.is_file() else ""
    # the regeneration counter of the superseded package is carried forward unchanged, so a
    # surgical step never resets it; a malformed old contract refuses before anything is written
    carried = _read_regenerations(old / "return-contract.yaml")

    _write_new(leaf / f"{new_id}.md", new_text)
    revision = (
        ("" if src_text.endswith("\n") else "\n") + f"\n## Revision {n}\n\n"
        f"- Replaces package: {old_id} (archived under .dev/tasks/archive/{old_id}/)\n"
        f"- Review report: {rev}\n"
        "- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)\n"
    )
    _write_new(leaf / "source.md", src_text + revision)
    (leaf / "artifacts").mkdir()
    _write_new(leaf / "artifacts" / "plan.diff", _diff_w(old_text, new_text))
    _write_new(leaf / "artifacts" / "prior-findings.md", rev.read_bytes())
    _write_new(leaf / "artifacts" / "old-plan.md", old_plan.read_bytes())
    log = (
        f"# Revision {n} log\n\n- old package: {old_id}\n- new package: {new_id}\n"
        f"- old plan sha256: {_sha(old_plan)}\n- review report: {rev}\n"
        f"- finding_counts: {counts}\n"
    )
    if fix_text:
        log += "\n## Fix map\n\n" + fix_text + ("" if fix_text.endswith("\n") else "\n")
    _write_new(leaf / "artifacts" / "revision-log.md", log)
    _write_new(
        leaf / "return-contract.yaml",
        'contract_version: "1.1"\n'
        f"supersedes: {old_id}\nremediation_route: surgical\nfinding_counts: {counts}\n"
        + (f"regenerations: {carried}\n" if carried is not None else ""),
    )
    return {"status": "placed", "path": str(leaf)}
```

### .dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md:184-184

```markdown
- `place`: `--route surgical|medium` (new, default `surgical`). It writes `remediation_route: <route>` (today a literal at `REM:761`) and, when the route is `medium` or the archived contract already carries it, `medium_pass: used`, in the one contract write that also writes `supersedes` (`REM:758-763`). `regenerations` and `medium_pass` are carried from the archived contract through one `LINEAGE_KEYS = ("regenerations", "medium_pass")` loop, read with the strict reader before anything is written (as `carried` is today, `REM:734-736`). The revision log gains a `- route: <surgical|medium>` line. `--route surgical` writes exactly what `place` writes today.
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| REQ-1319001 (parsed, exact) | Task 3,Task 7,Task 11 | covered | source.md:222-231 |
| REQ-1319003 (parsed, exact) | Task 3,Task 5,Task 6,Task 8,Task 13 | covered | source.md:222-231 |
| REQ-1319006 (parsed, exact) | Task 1,Task 5,Task 9 | covered | source.md:222-231 |
| REQ-1319009 (parsed, exact) | Task 14 | covered | source.md:222-231 |
| REQ-1319002 (parsed, exact) | Task 2,Task 4,Task 8,Task 10,Task 12,Task 16 | covered | source.md:222-231 |
| REQ-1319004 (parsed, exact) | Task 3,Task 6,Task 8 | covered | source.md:222-231 |
| REQ-1319005 (parsed, exact) | Task 7,Task 9 | covered | source.md:222-231 |
| REQ-1319007 (parsed, exact) | Task 3 | covered | source.md:222-231 |
| REQ-1319008 (parsed, exact) | Task 2,Task 3,Task 4,Task 10 | covered | source.md:222-231 |
| REQ-1319010 (parsed, exact) | Task 15,Task 17 | covered | source.md:222-231 |
| INF-007 (inferred, none 0.53) | none | UNMATCHED | source.md:16 The pre-existing gap that `gate` passes a placed package that was never re-reviewed goes t |
| INF-008 (inferred, none 0.41) | none | UNMATCHED | source.md:5 This document is the component design; MR holds the long replacement prose for the protoco |
| INF-012 (inferred, none 0.27) | none | UNMATCHED | source.md:36 verdict writer; publish gate / none / `/sc:implement`, `/sc:pr-submit`, the launch guard / |
| INF-015 (inferred, none 0.55) | none | UNMATCHED | source.md:39 shared severity rule / one exception clause / every reviewer; pinned by three test files / |
| INF-016 (inferred, none 0.40) | none | UNMATCHED | source.md:40 new text, same prefix / governed workers / |
| INF-038 (inferred, none 0.44) | none | UNMATCHED | source.md:75 `first_review` is required and keyword-only so an old positional call fails loudly. |
| INF-044 (inferred, none 0.55) | none | UNMATCHED | source.md:85 `route` prints `{"route": <PRINTED_ROUTES value>, "forced": <bool>}` (the shape at `:135`) |
| INF-045 (inferred, none 0.43) | none | UNMATCHED | source.md:85 `--regenerated-already` and `--regenerations` are removed (`:1322`, `:1324-1329`). |
| INF-062 (inferred, none 0.56) | none | UNMATCHED | source.md:106 A package under `archive/` or with `superseded_by` also refuses `E-REMEDIATE-SOURCE`. A co |
| INF-077 (inferred, none 0.47) | none | UNMATCHED | source.md:118 After the reviser returns and before `archive`: the `fixmap-v1` ids must equal the brief's |
| INF-089 (inferred, none 0.59) | none | UNMATCHED | source.md:135 `surgical` goes to step 4 with the remaining budget and can never print `medium` again (U  |
| INF-102 (inferred, none 0.56) | none | UNMATCHED | source.md:149 `release`; `medium_pass` unset; the run report lists the declined ids / |
| INF-110 (inferred, none 0.58) | none | UNMATCHED | source.md:159 Scan hazards: no "after 3 fix cycles"; no "if findings remain" without "blocking" on the l |
| INF-111 (inferred, none 0.37) | none | UNMATCHED | source.md:177 No consumer breaks that the plan does not already list: the stale pins in `test_workflow_r |
| INF-120 (inferred, none 0.59) | none | UNMATCHED | source.md:189 `test_remediation_ref_rows_match_route`, `test_remediation_ref_final_review_retry_then_par |
| INF-124 (inferred, none 0.35) | none | UNMATCHED | source.md:195 Files marked "no" are outside the issue's allowed list (`.dev/issues/1319/issue-body.md:51 |
| INF-125 (inferred, none 0.57) | none | UNMATCHED | source.md:207 Order: tests first (red), then `remediate.py`, REF/SKILL/return-contract/command, the revi |
| INF-129 (inferred, none 0.33) | none | UNMATCHED | source.md:211 Risks that the plan must carry: `medium-ids` parses review reports (highest risk; rollback |
| INF-130 (inferred, none 0.50) | none | UNMATCHED | source.md:213 B == 0 with H >= 6 at a first review: no new trigger (row 4 gives `none`), because today's |
| INF-133 (inferred, none 0.50) | none | UNMATCHED | source.md:216 Scope clearance in chat before `/sc:implement`: every file marked "no" in section 10, the  |
| INF-134 (inferred, none 0.53) | none | UNMATCHED | source.md:217 Follow-up issue, filed from `~/.claude/ISSUE-BACKLOG.md`, draft title "A placed repair pac |
| INF-135 (inferred, none 0.30) | none | UNMATCHED | source.md:218 Issue 905 (opt-in Medium repair) overlaps; the coordinator closes or narrows it after this |
