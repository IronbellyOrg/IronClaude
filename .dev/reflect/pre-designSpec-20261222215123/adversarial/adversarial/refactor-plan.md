# Refactoring Plan: merge of the two reviewer cards

## Overview

- Base variant: `variant-1-original.md` (reviewer-1-card, analyzer). Selected by the level 1 tiebreaker (`base-selection.md`: debate points won 11 against 3; combined scores 0.7958 against 0.8333, margin 0.0375).
- Incorporated variant: `variant-2-original.md` (reviewer-2-card, qa).
- Planned changes: 16 (see below); rejected differences: 7; overall risk: Low (the merged artifact is a reviewer card; no code is touched).
- Output file: `/home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/reflect/pre-designSpec-20261222215123/adversarial/merged-output.md`. It keeps the base card's shape (header lines, `## Summary`, `## Findings block` with a `findings-v2` block) and adds `## Repair notes` and `## Dropped findings`.
- Invariant gate (Round 2.5): INV-010 and INV-011 (the repairs of F1 and F2 conflict with Task 9 line 158 and a "no edit to any existing test" sentence), INV-016 (sufficiency: repairing the seven blocking findings does not by itself make the next review pass). They are resolved here by the repair notes of F1 and F2, by the sentence in the Summary that the repaired plan needs a second review, and by finding F14.
- Review status: auto-approved (non-interactive).

## Planned Changes

All findings below are written out in full in the block under "Merged findings block"; the executor copies that block as the merged `findings-v2` block and writes the Summary and Repair notes from the text given here.

### Change #1: keep base F1 as merged F1 and extend it (C-004, X-001)

- Source: base F1 plus probe INV-004, INV-008, INV-011 and `tests/sweep/test_report.py:2036-2044`.
- Target: merged F1 (blocking). Integration: replace with the extended wording; add the second exact-key pin and the "48" correction in the repair notes.
- Rationale: both advocates agreed (X-001, 82 and 85 percent); reviewer-2-card declined to count it, which the debate rejected.
- Risk: Low.

### Change #2: merge base F2 and reviewer-2 F1 into merged F2 (C-001)

- Source: base F2; reviewer-2-card F1 (Task 9 forbids the fallback); probe INV-010.
- Target: merged F2 (blocking). Integration: replace; add the old-key clause and the order of shrinking in the repair notes. The "cannot pass" half is stated as conditional on the fixture entry size (about 86 bytes per entry in the live sweep file, 235 entries per worktree).
- Rationale: both cards, both advocates, agreed (85 percent).
- Risk: Low.

### Change #3: merge base F4 and reviewer-2 F2 into merged F3 (C-002)

- Source: base F4; reviewer-2-card F2; probe INV-003 (the check has to be an acceptance bullet inside Task 9 with a number; the gate bars a verification-only task and a sweep writes outside `./artifacts/`).
- Target: merged F3 (blocking). Integration: replace.
- Risk: Low.

### Change #4: narrow base F3 into merged F4 (C-005, X-002)

- Source: base F3, narrowed: the "Task 6 cannot pass alone" half is withdrawn (`_package_active` exists at `probes.py:1315-1319`); the early-return half stays. Probe INV-012.
- Target: merged F4 (blocking, borderline: the Round 2 advocates gave 55 percent each). Integration: replace.
- Risk: Low.

### Change #5: keep base F5 as merged F5 (C-006)

- Source: base F5; probe INV-007, INV-013.
- Target: merged F5 (blocking). Integration: replace with the extended wording.
- Risk: Low.

### Change #6: add reviewer-2 F5 as merged F6 (C-012)

- Source: reviewer-2-card F5; probe INV-014. Target: merged F6 (blocking). Integration: insert after F5.
- Rationale: the base missed it; both advocates confirmed it (66 and 75 percent).
- Risk: Low.

### Change #7: add reviewer-2 F6 as merged F7 (C-013)

- Source: reviewer-2-card F6. Target: merged F7 (blocking). Integration: insert after F6.
- Rationale: confirmed by both advocates (78 and 80 percent); the check cannot pass as declared.
- Risk: Low.

### Change #8: merge base F9 and reviewer-2 F4 into merged F8, regraded Medium (C-003, X-003)

- Source: base F9 (MINOR) and reviewer-2-card F4 (blocking). Target: merged F8, MAJOR non-blocking (Medium). Integration: replace; add the I/O point.
- Rationale: both advocates agreed on Medium: `jsonschema` is a runtime dependency (`pyproject.toml`), no named check fails, the plan contradicts itself.
- Risk: Low.

### Change #9: regrade base F6 to merged F9 (C-007)

- Target: merged F9, MAJOR non-blocking (Medium). Integration: replace; use the literal text `view.<name>` and `<=` in the quote.

### Change #10: regrade base F7 to merged F10 (C-008, judge ruling)

- Source: base F7 (non-blocking MAJOR) against base advocate's argument for blocking and reviewer-2 advocate's argument for Medium.
- Ruling: Medium. The check "fails when one pattern drifts" is passable by an implementation that reads only the marker text, as the spec's own pin test does (`source.md:104` has the pin test read "the `ledger-grammar-block` fenced text"; the evidence validator dropped the earlier claim that this line names only the retry and halt forms, so that wording is not relied on), so it is not a check that cannot pass; the finding is an overclaim in Task 2's wording ("every pattern", "six compiled patterns" followed by seven names, header and ARCHIVE forms absent). The base advocate's blocking grade is recorded as a dissent.
- Target: merged F10, MAJOR non-blocking (Medium).

### Change #11: regrade base F8 to merged F11 (C-009)

- Target: merged F11, MAJOR non-blocking (Medium): the AC's reason is unsupported (Check 11 cannot see `progress.py`), and the operative lint run still passes. Both advocates agreed on Medium.

### Change #12: add reviewer-2 F7 as merged F12, regraded Medium (C-014)

- Source: reviewer-2-card F7 (blocking). Ruling: Medium, because the two rules exist only in `merged-requirements.md:211` and `source.md` is silent on them (an inherited spec gap; no acceptance item REQ-1099001 to 006 names them). Both advocates agreed on Medium (58 percent each).
- Target: merged F12, MAJOR non-blocking.

### Change #13: keep base F10 as merged F13, a Note (C-010)

- Target: merged F13, MINOR. Both advocates agreed on Note.

### Change #14: add the probe observations as merged F14, a Note

- Source: `invariant-probe.md` "plan defects both cards missed": no source named for `projectKey`, `worktreeKey`, `discovered`, `unreadable`; no home for the 1.75 MiB budget; `revision` not recomputed after `fit_budget`; Task 13 "same document unchanged" against a sanitized band; zero-evidence and finished spec-run worktrees fit no activity bucket.
- Target: merged F14, MINOR, with the statement that no advocate confirmed it. It stays a Note so that an unconfirmed observation does not drive a repair pass.

### Change #15: the Summary of the merged card

- Verdict: FAIL, seven blocking findings (F1 to F7), five Medium (F8 to F12), two Notes (F13, F14).
- Must say: the plan needs the seven repairs and a second review (probe INV-016: the repairs of F1 and F2 touch Task 9's sentence "only the new progress key differs" and Constraints, and a second exact-key pin sits at `tests/sweep/test_report.py:2044`); and what was not checked (no test, sweep or live screen was run; the sweep byte figures come from live sweep files read by the advocates, 1.2 MB at 30 worktrees).
- Must not use the "Drift 8" taxonomy line.

### Change #16: the Repair notes section

One bullet per finding F1 to F12 with the concrete change and a way to check it; the text is in "Repair notes" below and is copied as written.

## Changes NOT Being Made

| Diff point | Non-base approach | Why the base approach stands |
|------------|-------------------|------------------------------|
| S-001 | reviewer-2's "Adherence summary: Drift 8" line | Drift, Regression and the other categories belong to post-execution review; both advocates called it misplaced |
| S-002 | all eight findings blocking | The grade is per finding; two of the eight were invalid and two over-graded |
| C-011 | final verification task (`make test`, `make lint`, live look) | `quality-gates.md:22` bars a verification-only task; the template's exception needs a Launch contexts block that `source.md` lacks |
| C-015 | acceptance block carried verbatim in the plan | `quality-gates.md:30`: no block id on any other plan line than `Covers:`; the block is already in `source.md` |
| C-008 | blocking grade (base advocate) | See change #10 |
| C-003 | blocking grade (reviewer-2) | See change #8 |
| C-005 | "Task 6 cannot pass alone" (base F3, first half) | `_package_active` already exists, so Task 6 can bind by changed path |

## Risk Summary

| Change | Risk | Impact | Rollback |
|--------|------|--------|----------|
| #1 to #7 | Low | A finding wrongly blocking would send a valid plan to repair | The base and non-base evidence were re-read by both advocates; revert to the card text |
| #8 to #13 | Low | A regrade moves a finding between repair passes | Each ruling and its dissent are written above |
| #14 | Low | An unconfirmed observation | It is a Note and says so |

## Merged findings block

The executor copies this block unchanged as the `findings-v2` block of the merged card (one JSON object per line).

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 9 says existing `to_json` callers pass unchanged, but `tests/sweep/test_cli_contract.py` pins exactly 15 top-level keys and an exact-key GOLDEN_V1, and `tests/sweep/test_report.py:2044` pins the key set too. A new `progress` key fails them; no task names or edits these tests.","refs":["REQ-1099003","REQ-1099006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":153,"line_end":158},{"role":"plan","path":"tests/sweep/test_cli_contract.py","line_start":1110,"line_end":1132,"quote":"assert len(payload) == 15"},{"role":"plan","path":"tests/sweep/test_report.py","line_start":2036,"line_end":2044,"quote":"assert set(payload) == set(PRE_706_TOP) | {\"ask_coverage\"}"},{"role":"plan","path":"src/superclaude/cli/sweep/report.py","line_start":1070,"line_end":1142}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Spec 4.6 step 2 (shrink `worktrees[].packages` when still over budget) is built by no task, and Task 9's \"only the new `progress` key differs\" forbids it. Task 5's `fit_budget` sees only the progress document; at 100 worktrees the package lists alone are about 2.0 MB of the 2 MiB cap.","refs":["REQ-1099006"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md","line_start":203,"line_end":205},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":90,"line_end":95},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":158,"line_end":159}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Spec WP2 requires one measured sweep on this checkout inside the 90 s budget, recorded. Task 9 times only `read_progress_inputs` on a synthetic fixture \"as a design check, not a guarantee\", with no pass line; no task measures a whole real sweep.","refs":["REQ-1099003"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md","line_start":306,"line_end":306},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":153,"line_end":161}]}
{"id":"F4","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 6 hooks `read_progress_inputs` right after `_worktree_state` has the status (probes.py:1429), but four early exits through `_failed_worktree` (1411, 1416, 1421, 1427) skip it, so `progress` stays None. No task says such a worktree becomes an unknown row, so it can vanish from the counts.","refs":["REQ-1099001","REQ-1099003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":106,"line_end":114},{"role":"plan","path":"src/superclaude/cli/sweep/probes.py","line_start":1402,"line_end":1443}]}
{"id":"F5","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Spec 4.1 step 5 makes a worktree active when it has a bound spec run whose four milestones are not all present. Task 7's rule covers bound packages only and Task 10 never adds the clause, so a brainstorm-only worktree (REQ-1099002, stage 1 of 3) is not active.","refs":["REQ-1099001","REQ-1099002"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md","line_start":166,"line_end":169,"quote":"or a bound spec run whose four milestones are not all present"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":121,"line_end":121},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":170,"line_end":176}]}
{"id":"F6","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 7's locator must read `source.md` and `return-contract.yaml` of candidate to-do packages (spec 3.3 item 4) to bind a worktree, but Task 8's allow-list and wrapped-`open` test permit those reads only for a bound package, so correct locator code fails the planned test.","refs":["REQ-1099001"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md","line_start":138,"line_end":140},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":121,"line_end":121},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":137,"line_end":143}]}
{"id":"F7","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 2's parser takes only ledger text, but its check expects four tasks (two complete, one blocked, one untouched) to give \"open 2\". An untouched task has no ledger record; totals and task ids come from plan headings, added only in Task 3. The check cannot pass as declared.","refs":["REQ-1099002"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md","line_start":185,"line_end":187},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":45,"line_end":50},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":60,"line_end":60}]}
{"id":"F8","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 2 says `progress.py` imports only the standard library and spec 3.1 calls the producer pure with no I/O, but Task 5 puts `validate_document` there and applies a schema file with the third-party `jsonschema` package, which reads a file. No named check fails; the plan contradicts itself.","refs":["REQ-1099006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":45,"line_end":45},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":90,"line_end":90},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md","line_start":76,"line_end":76}]}
{"id":"F9","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 15 says `tests/observe/test_render.py:2421` registers `_framed_ledger`; it is a guard that checks the `view.<name>` fields read inside it against a 15-name allow-list. Reading `view.progress` there fails it, and Task 13 promises no edit to an existing assertion.","refs":["REQ-1099001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":243,"line_end":243},{"role":"plan","path":"tests/observe/test_render.py","line_start":2421,"line_end":2447,"quote":"assert used <= {"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":222,"line_end":222}]}
{"id":"F10","severity":"MAJOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 2's pin test reads blocks after `ledger-grammar-block` markers; ledger.md has two markers, so only the retry and halt regexes are pinned and \"fails when one pattern drifts\" holds for 2 of 9 forms. Task 2 says six patterns, lists seven, and omits the header and ARCHIVE forms.","refs":["REQ-1099002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":45,"line_end":53},{"role":"plan","path":"src/superclaude/skills/sc-implement-protocol/refs/ledger.md","line_start":92,"line_end":104},{"role":"plan","path":"src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py","line_start":44,"line_end":67}]}
{"id":"F11","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 5 says `make lint-architecture` passes because the schema version and byte bounds are defined once, but Check 11 only scans `src/superclaude/cli/` for names owned by `contracts/__init__.py` and cannot see a second definition of those constants in another module.","refs":["REQ-1099006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":97,"line_end":97},{"role":"plan","path":"Makefile","line_start":519,"line_end":523}]}
{"id":"F12","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Two reader rules of `merged-requirements.md:211` (an older observedAt than the last accepted one is not shown as newer; a clock more than 30 s ahead is an error) appear in no task and not in `source.md`. Inherited spec gap: define them upstream or add checks to Tasks 11 and 13.","refs":["REQ-1099003"],"citations":[{"role":"spec","path":".dev/brainstorms/20261222-issue-1099-progress-bars-kpis/merged-requirements.md","line_start":211,"line_end":211},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":186,"line_end":193},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":214,"line_end":222}]}
{"id":"F13","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 7 wants a per-collect memo shared across worktrees with no module-level state, but `_read_worktree(path, budget)` has no memo parameter and no task adds one (an optional parameter or a `Budget` field would do).","refs":["REQ-1099001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":121,"line_end":121},{"role":"plan","path":"src/superclaude/cli/sweep/probes.py","line_start":1402,"line_end":1436}]}
{"id":"F14","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Probe notes, no advocate confirmed them: Task 9 names no source for `projectKey`, `worktreeKey`, `discovered`, `unreadable`; the 1.75 MiB budget has no home in the spec constants; `revision` is not recomputed after `fit_budget`; Task 13 says \"same document unchanged\" for a sanitized band.","refs":["REQ-1099006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":153,"line_end":153},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md","line_start":214,"line_end":214},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/source.md","line_start":200,"line_end":205}]}
```

## Repair notes

- F1: In Task 9 add `tests/sweep/test_cli_contract.py` (top-level key set 15 to 16, rename the test, add a `progress` entry to `GOLDEN_V1`) and `tests/sweep/test_report.py:2036-2044` to the edited files; state that the `progress` key is present only when at least one worktree carries facts, so a result with no worktrees stays byte-equal; reword "pass unchanged" and the Constraints sentence about existing tests accordingly; name the real sweep callers instead of "48" (the count is the files that contain any `to_json(`: 48 files, 195 lines, most of them other classes). Check: `uv run pytest tests/sweep -q` passes.
- F2: In Task 9 (and Task 5 for the split) add step 2 inside `to_json`: after the progress rows are dropped, shrink `worktrees[].packages` with a stated rule that keeps the session rows and marks the cut; say where the byte budget constant lives; reword "only the new `progress` key differs" to allow the shrink. Check: a fixture with the real entry size (about 86 bytes, 235 per worktree, 100 worktrees) is under `SWEEP_FILE_MAX_BYTES` with progress rows still present for the first worktrees.
- F3: In Task 9 add an acceptance bullet: one real sweep collect on this checkout after the change, wall time and `Budget.spent()` recorded in `./artifacts/t9-timing.md`, pass line under 90 s and no worktree marked unscanned by the budget. It is a bullet of Task 9, not a new task.
- F4: In Task 6 say `_failed_worktree` attaches a `WorktreeFacts` with `active` null and a reason, or in Task 4 say `build_document` turns `progress` None into an unknown worktree; the budget-spent exit must not start the new reads. Check: a worktree built by `_failed_worktree` appears as unknown and in `unknownWorktrees`.
- F5: In Task 7 add the clause "or a bound spec run whose four milestones are not all present" and in Task 10 reference it; define the worktree with no evidence and the one with a finished spec run. Check: a brainstorm-only worktree is active and shows stage 1 of 3.
- F6: In Task 8 list the locator's reads (first five lines of `source.md`, the contract status of every to-do package, regular file, no follow, bounded) in the allow-list. Check: the wrapped-`open` test passes with correct locator code.
- F7: In Task 2 take the untouched task out of the parser check (or add the plan text as an input) and keep "open 2" in Task 3, which has the plan headings.
- F8: Make Task 2's import sentence say what `progress.py` may import, or move `validate_document` to a module that may read the schema file.
- F9: In Task 15 either pass the band lines into `_framed_ledger` as an argument built in `_compose`, or allow one explicit edit of the allow-list at `tests/observe/test_render.py:2428-2444` and say so in the acceptance bullet; keep the words `owner`, `requester`, `mapped`, `SIGNALS` and `affected` out of the function.
- F10: Task 2: list all nine forms (header, start, verdict, Ruling, retry, halt, PLAN, FINAL, ARCHIVE), say which the pin test reaches, and fix "six patterns".
- F11: Task 5: keep the lint run and add a test that the schema version and bounds are assigned in one module only.
- F12: Define the two reader rules in the spec or add a check for each to Task 11 and Task 13.

## Dropped findings

- reviewer-2-card F3 (C-011): final verification task. Dropped; barred by `quality-gates.md:22`.
- reviewer-2-card F8 (C-015): acceptance block in the plan. Dropped; barred by `quality-gates.md:30`.

## Review Status

Auto-approved. Timestamp: 2026-12-22T22:55:00Z.
