---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-foldDiffgate-20261201-215521
version: "1"
priority: Medium
created_date: 2026-12-01
---

# Fold the Diffgate variant into the /sc:spec-panel Review Loop

Source: ./source.md
Goal: Review Loop bullets 5 and 6 of `src/superclaude/commands/spec-panel.md` and `plugins/superclaude/commands/spec-panel.md` state three contracts that today's text states only partly (a disclosed count of held-back critical or major findings, a fix map that names the changed hunk per finding, and a re-review surface limited to changed hunks plus prior blockers), with a static test that pins them and a second one that proves nothing else in the two commands moved.

## Constraints

- Files that may change: the two command files above, one new test file `tests/skills/test_spec_panel_diffgate_fold.py`, and expectation lines in existing tests only where one fails because of the new wording (the wording below keeps every phrase those tests pin, so no such edit is expected). The files of this package (its `artifacts/` folder and progress ledger) change as well.
- Edit only Review Loop bullets 5 and 6 in each command copy. Bullets 1 to 4 and 7, the `## Review-loop prompts (hard gate)` section and the `## Unattended mode` section stay byte-identical. No new section, flag, ledger or helper program. Nothing from the Diffgate archive is copied.
- The plugin copy is already out of step with the source copy (it has no `## Unattended mode` section and `--unattended` appears on 1 line there against 4 in the source copy). Record that difference in the test; do not bring the rest of the plugin copy in step.
- `src/superclaude/rules/prompts/document_review_loop_prompts.md` and its `fixmap-v1` block are not edited.
- Cases that exist only for the archived Diffgate program (stale baseline, duplicated finding id, out-of-order review) are not written: a prose fold has nothing to run them against.
- The tests are static text checks of both command copies. They do not claim that a model obeys the prose.
- Never stage anything under `.claude/` (the output of `make sync-dev`). The pull request goes to `IronbellyOrg/IronClaude`, base `integration`. Pull request 1035 (branch `clayphi/issue-877-promote`) is separate and is not touched.
- A check that fails also on the base commit is reported as pre-existing, not marked invalid. `tests/commands/test_closeout_command.py::test_closeout_plugin_mirror_is_a_byte_copy_of_src` fails on `integration` today and is another agent's fix.

## Phase 1: Source command carries the three contracts

## Task 1: Tighten Review Loop bullets 5 and 6 in the source command

Edit `src/superclaude/commands/spec-panel.md` (bullet 5 is line 262, bullet 6 is line 263 at the base commit; each stays one single line). Covers R-001 to R-005. Read the archive bullets at `.dev/experiments/346-validation/phase5/final-bundle/builds/diffgate/source/spec-panel-diffgate.md` lines 260 and 261 for intent only; copy none of their program-specific text.

Bullet 5, change A (changed-surface review). Replace this fragment:

- `then findings on lines changed against the baseline, ignoring whitespace-only changes, each with `origin=changed|unchanged`; an `origin=unchanged` finding is a minor note unless it quotes the changed line that depends on it;`

with:

- `then findings on the review surface, which is the hunks changed against the baseline (ignoring whitespace-only changes) plus the prior blocking findings, each with `origin=changed|unchanged`; the rest of the specification is read-only context that cannot widen that surface, so an unchanged line is reviewed only when a changed hunk breaks it, and an `origin=unchanged` finding is a minor note unless it quotes the changed line that depends on it; a finding outside the surface is never blocking;`

Bullet 5, change B (held-count disclosure). Replace this fragment:

- `with the coverage line `scoped PASS: changed lines + prior blockers`, and whole-document assurance`

with:

- `with the coverage line `scoped PASS: changed lines + prior blockers`, extended by `; <N> critical or major finding(s) deferred, demoted or withdrawn` where <N> counts the critical or major findings deferred, demoted or withdrawn in this review (zero is written as 0), and whole-document assurance`

Bullet 6 (fix map per hunk). Replace the final fragment `and reports the byte size before and after, with the bytes added and deleted per finding id.` with:

- `and reports the byte size before and after, with the bytes added and deleted per finding id; the reviser also ends its output with a fix map that names, for each blocking finding id it applied, the changed hunk it edited (inside the one-sentence reason of that id's line in the `fixmap-v1` block), and `declined <id>` with a reason for each it did not apply (the `rejected` line of that block), so a re-review can see which changed hunk answers which finding.`

Keep unchanged every phrase the existing tests pin: `each keeps its id from the prior report`, `deferred or withdrew`, `cannot match to a prior id with certainty, counts as open`, `` `resolved|open|regressed` ``, `` `scoped PASS: changed lines + prior blockers` `` (with both backticks), `whole-document assurance needs a separate, labelled first review`, `never start a fourth review`, `listing only blocking finding ids`, `prefers deleting or narrowing to adding`, `byte size before and after`, `bytes added and deleted per finding id`. The words parser, script, state machine, transcript and asynchronous must not appear anywhere in the section, and bullet 6 must hold no `<number> bytes` or `<number> words` budget.

Acceptance criteria:
- In `src/superclaude/commands/spec-panel.md` the line starting `5. **Re-review output**` contains both new fragments and the line starting `6. **Reviser contract**` contains the fix map sentence; `git diff` of the file shows changes on exactly those two lines.
- Bullets 1 to 4 and 7, the hard-gate section and the `## Unattended mode` section are byte-identical to `origin/integration`; `grep -c -- '--unattended' src/superclaude/commands/spec-panel.md` still prints 4.
- `uv run pytest tests/skills/test_spec_panel_review_loop.py tests/skills/test_review_loop_extension.py tests/skills/test_review_severity_mapping.py tests/skills/test_review_severity_rule.py -q` passes for the source copy cases without any edit to those test files (the plugin cases still pass because the plugin copy is not yet changed and these tests do not compare the two copies).

## Phase 2: Plugin copy carries the same prose

## Task 2: Apply the same two-bullet edit to the plugin command

Depends on: Task 1

Edit `plugins/superclaude/commands/spec-panel.md` (bullets 5 and 6 are lines 260 and 261 at the base commit; their text is identical to the source copy's before Task 1). Apply the same three replacements as Task 1, character for character, so both copies' bullets 5 and 6 are identical. Do not copy the rest of the source file and do not add an `## Unattended mode` section (R-006).

Acceptance criteria:
- Bullets 5 and 6 of `plugins/superclaude/commands/spec-panel.md` are byte-identical to the same bullets of `src/superclaude/commands/spec-panel.md` (compare the two lines with `diff <(sed -n '/^5\. \*\*Re-review output/p;/^6\. \*\*Reviser contract/p' src/superclaude/commands/spec-panel.md) <(sed -n '/^5\. \*\*Re-review output/p;/^6\. \*\*Reviser contract/p' plugins/superclaude/commands/spec-panel.md)`, which prints nothing).
- `git diff` of the plugin file touches only those two lines; `grep -c -- '--unattended' plugins/superclaude/commands/spec-panel.md` still prints 1 and the file still has no `## Unattended mode` heading.
- `uv run pytest tests/skills/test_spec_panel_review_loop.py tests/skills/test_review_loop_extension.py tests/skills/test_review_severity_mapping.py -q` passes for both copies.

## Phase 3: Static tests pin the fold

## Task 3: Add the fold test file

Depends on: Task 2

Create `tests/skills/test_spec_panel_diffgate_fold.py`, parametrized over both command copies (`src/superclaude/commands/spec-panel.md` and `plugins/superclaude/commands/spec-panel.md`) the way `tests/skills/test_review_loop_extension.py` does (same `_flat` and `_bullet` helpers, written locally; do not import from another test module). Its module docstring says these are static text checks and that three Diffgate cases (stale baseline, duplicated finding id, out-of-order review) are not written because they exist only for the archived program. Cases:

- Held-count disclosure: bullet 5 holds `` `scoped PASS: changed lines + prior blockers` `` and, after it, `; <N> critical or major finding(s) deferred, demoted or withdrawn` and `zero is written as 0`.
- Fix map per hunk: bullet 6 holds `fix map`, `the changed hunk it edited`, `declined <id>` and `which changed hunk answers which finding`.
- Changed-surface review: bullet 5 holds `the hunks changed against the baseline`, `plus the prior blocking findings`, `read-only context that cannot widen that surface`, `an unchanged line is reviewed only when a changed hunk breaks it`, `quotes the changed line that depends on it`, `a finding outside the surface is never blocking` and `an empty diff leaves every prior blocking finding open`.
- Fold survival: compute, from `git show origin/integration:<path>` once while writing the test (not at test run time), the sha256 of each of bullets 1 to 4 and 7 (the same in both copies) and of the raw `## Review-loop prompts (hard gate)` section lines in each copy; the test pins those constants with a comment saying they are the base values. The test also pins `--unattended` line counts of 4 (source copy) and 1 (plugin copy), the `## Unattended mode` heading present in the source copy only, and a comment that the plugin copy lacking that section is an existing difference, not something this test forces.
- Review Loop shape: each copy still has exactly seven single-line bullets in order (a one-line reuse of the same check as `test_t3_seven_single_line_bullets_in_order`, not an import).

The file starts with the project's usual `from __future__ import annotations` only if neighbouring tests do; keep to the style of `tests/skills/test_review_loop_extension.py` and format it with `uv run ruff format`.

Acceptance criteria:
- `uv run pytest tests/skills/test_spec_panel_diffgate_fold.py -q` passes for both copies.
- Reverting the Task 1 and Task 2 edits makes the held-count, fix map and changed-surface cases fail and leaves the survival cases passing. Probe: copy both command files into `T=$(mktemp -d)`, overwrite each with `git show origin/integration:<path> > <path>`, run the new test file, copy both files back from `T`, run `rm -rf -- "${T:?}"` and confirm `git diff --stat` shows the two edited command files again; save the probe's output to `./artifacts/t3-revert-probe.log`. Do not use the git stash.
- `uv run ruff check tests/skills/test_spec_panel_diffgate_fold.py` and `uv run ruff format --check tests/skills/test_spec_panel_diffgate_fold.py` exit 0.
- No existing test file is edited, or, if one of the four pinned-bullet test files fails because of the new wording, only the expectation line it pins is edited and the edit is listed in `./artifacts/t3-revert-probe.log`.

## Phase 4: Record and check

## Task 4: Write the retirement record for Ledger, Ponytail and Armb

Write `./artifacts/retirements.md` (package-relative) recording the three retire outcomes so the pull request body can quote them. Source: `.dev/research/spec-panel-variants-877/findings.md` summary table (lines 12 to 15), the Ledger, Ponytail and Armb decision records ("Promotion manifests" line 560 says a retire record has no manifest and no row is copied, the archive under `.dev/` being the record, P-2), and the Approval record (outcome approved 2026-11-29). For each variant state: the outcome (retire), the one-sentence reason from the findings table in plain words, that no file is created or copied and no manifest row exists, and the archive location under `.dev/` that remains the record. Copy no archive file.

Acceptance criteria:
- `./artifacts/retirements.md` has exactly three variant sections (Ledger, Ponytail, Armb), each with outcome `retire`, a reason matching the findings table row, and the sentence that no file is promoted.
- `git diff --stat origin/integration...HEAD` after the commit shows no file named for Ledger, Ponytail or Armb outside `.dev/tasks/` and `.dev/issues/`.

## Task 5: Run the repository checks and record the evidence

Depends on: Task 3, Task 4

Run, from the worktree root, and save the combined output to `./artifacts/t5-checks.log`: `uv run pytest tests/skills/test_spec_panel_diffgate_fold.py tests/skills/test_spec_panel_review_loop.py tests/skills/test_review_severity_mapping.py tests/skills/test_review_loop_extension.py tests/skills/test_review_severity_rule.py tests/review tests/commands tests/recommend tests/core -q`, `make lint`, `make sync-dev` then `make verify-sync`, and the front-matter check of #878 on `src/superclaude/commands/spec-panel.md` (the first line is `---` and a second `---` line closes the block before any heading). For any failing test, extract `origin/integration` with `git archive` into `T=$(mktemp -d)`, run the same test there, and record whether it also fails on the base (clean up with `rm -rf -- "${T:?}"`). `make sync-dev` writes under `.claude/`, which is never staged.

Acceptance criteria:
- `./artifacts/t5-checks.log` shows `make lint`, `make verify-sync` and the front-matter check passing, and every `uv run pytest` failure, if any, labelled either "also fails on origin/integration" (pre-existing) or fixed.
- The only failure the log may list as pre-existing is `tests/commands/test_closeout_command.py::test_closeout_plugin_mirror_is_a_byte_copy_of_src`; any other failure that is present only on this branch is fixed inside the allowed files or written to `.dev/issues/877/blocker.md`.
- `git status --short` lists no path under `.claude/` as staged, and `git add .dev/tasks` leaves this package staged.
