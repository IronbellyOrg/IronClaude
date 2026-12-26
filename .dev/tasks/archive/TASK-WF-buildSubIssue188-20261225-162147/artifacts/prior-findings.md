```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.73
citations_total: 83
citations_revalidated: 83
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the review, before any code is written, of the plan for sub-issue 1886 (part 1 of 8 of the issue 1670 experiment: choosing the past cases and saving their file snapshots). Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md`. Two reviewers on different models read it, a debate merged their cards, and an independent checker re-read every cited line.
What each answer does: No answer needed. The verdict is FAIL with two blocking findings; the plan workflow repairs them on a copy of the plan and reviews the repaired plan again before anyone is asked to approve it.
Risks: the claim behind the first blocking finding (how git proves a restored snapshot) was not run by anyone; the repair must settle it with a test that fails first. The two reviewers' advocates did not agree on the grade of the second blocking finding; the stricter grade was kept. The second reviewer seat was requested as Haiku and served by GPT 6.1 Sol, so no verified independence is claimed for it.

Verdict: FAIL (2 blocking, 5 medium, 1 note). Full merged card with every evidence line: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildSubIssue188-20261225154726/adversarial/merged-output.md`.

Short names used below. Plan = the plan file above. Specification = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md`. Sub-issue = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md`. Starting list = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/issues/1670/worker-spec/snapshot-list.tsv` (42 past cases with their snapshot ids). Enrichment folder = `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/`.

## Inferred requirements (Pass 2)

The request (`source.md` line 1 of the plan package) carries no labelled requirement ids, so all ten rows were inferred. All ten quotes were re-read at the cited line and hold.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "add cases.py (selection rule, seeded draw, archive save and restore, case inputs)" | source.md:1 | Tasks 1, 3, 5 |
| INF-002 | "run.py with the commands prepare and save" | source.md:1 | Tasks 2, 4 |
| INF-003 | "frozen/cases.json" | source.md:1 | Task 2 |
| INF-004 | "frozen/snapshots.json" | source.md:1 | Tasks 4, 7 |
| INF-005 | "tests/test_cases.py" | source.md:1 | Task 1 |
| INF-006 | "exactly as .dev/issues/1670/sub-issues/01-cases-pin-draw-save.md says" | source.md:1 | Tasks 1 to 7 |
| INF-007 | "following the specification ... (sections 5.5, 5.9, FR-1 to FR-4) and the design ... (sections 3 to 5)" | source.md:1 | Constraints, Tasks 1 to 5 |
| INF-008 | "No model call." | source.md:1 | Constraints (plan line 21) |
| INF-009 | "No file under src/ changes." | source.md:1 | Constraints (plan line 20) |
| INF-010 | "Also add the specification files ... to the same change ..., leaving generated records over 1000 lines out of the commit." | source.md:1 | Task 6 |

Every row maps to a task (coverage 10 of 10). Mapped is not the same as sound: the findings below are faults inside mapped tasks.

## Findings

### M1. Blocking (Safety): the archive completeness proof cannot catch a missing file

- **Location:** plan lines 74-82 and 131
- **Spec section:** specification line 232 ("Each archive is proven complete")
- **Evidence:** plan line 74 proves an archive by loading it into a new empty repository, reading the tree into the index and writing it back ("the tree is read into the index and written back"). The tests (plan lines 79-82) only damage bytes; the final task (plan line 131) compares hash and size only. All verified by re-read.
- **Why blocking:** following the plan could leave an incomplete archive as the only copy once the protecting refs are removed at the end of the experiment (loss of data).
- **[INFERRED] notes:** [INFERRED] that reading a tree into the index and writing it back does not look up the file objects is the first reviewer's knowledge of git. Nobody ran it; this session's launch guard refuses the commands needed for a throwaway test. Both advocates agreed on the grade with the mechanism open.
- **Sources:** reviewer 1 F1; probe INV-009 and INV-010; debate point X-003.

### M2. Blocking (Decision): the selection function adds eligibility conditions the specification does not have

- **Location:** plan line 40
- **Spec section:** specification lines 175-181 (selection rule); sub-issue lines 22-24
- **Evidence:** plan line 40 makes a second review file and an acceptance-criteria block conditions of eligibility; the specification's rule has neither. The completion-record condition on the same line adds no restriction (`case-census.py` lines 58-62 in the enrichment folder).
- **Why blocking:** correcting plan line 40 changes the required behaviour of the selection function, and a case that meets the specification's rule could be removed before the draw without being named.
- **The dispute:** the first reviewer's advocate grades this Medium, because the starting list was built with the same conditions (`snapshot-list.py` line 11 in the enrichment folder) and the saved census gives 26 eligible cases either way. A disputed blocking grade is not lowered here.
- **Sources:** reviewer 2 F2; debate point X-002 (unresolved).

### M3. Medium: the starting list is never compared with the drawn cases

- **Location:** plan lines 38-42, 55-63 and 130
- **Spec section:** sub-issue lines 22-26; specification line 116
- **Evidence:** no task reads the starting list or compares the drawn ids with it. A case found only by the live reading of the task records would have no protecting ref. Comparing with the list would also catch a porting fault that picks a wrong snapshot id.
- **Grade:** Medium. The second reviewer's advocate withdrew its blocking grade: the sub-issue names the list but does not order a comparison.
- **Sources:** reviewer 1 F2; reviewer 2 F1; probe INV-011; debate points X-001 and A-001.

### M4. Medium: the test of the case reading is too weak

- **Location:** plan lines 45-46
- **Evidence:** the test asks for one third-attempt row and one non-row. A reader that never sets the halt or ruling fields, or picks the wrong accepted id, can pass, because the eligibility tests use hand-made rows.
- **Sources:** reviewer 1 F3.

### M5. Medium: the ruling text match also catches other tasks and "no ruling" lines

- **Location:** plan line 38; `case-census.py` line 63 in the enrichment folder
- **Spec section:** specification line 178 (only a person's ruling excludes a case)
- **Evidence:** the ported match takes any line holding the word "Ruling" and the text `T<id>`, so a ruling on T10 also removes T1, and a line saying no ruling was recorded removes its task. No effect on today's cases was found.
- **Sources:** reviewer 1 F4 (raised from minor); probe INV-004.

### M6. Medium: the record of archive hashes is rewritten on each run

- **Location:** plan lines 74 and 89
- **Evidence:** `save` writes `snapshots.json` from the current run only. A later plain run drops a reserve case added with `--case`, and a run after the source objects are gone drops entries for archives that are still good.
- **Sources:** probe INV-002.

### M7. Medium: the second copy of the archives is never compared

- **Location:** plan lines 127 and 133
- **Spec section:** specification lines 231-233; sub-issue line 35
- **Evidence:** the plan asks only for a confirmation that the coordinator's second copy exists. No step compares its hashes with `snapshots.json`.
- **Sources:** probe INV-012.

### M8. Note: no step checks that the specification files are added to the change

- **Location:** plan lines 114-121; `source.md` line 1
- **Evidence:** plan line 116 says the folder is committed with this change, but no step or acceptance check adds the files or confirms it.
- **Sources:** reviewer 1 F5.

### Further notes (not graded as findings)

- `prepare` overwrites `cases.json` from the live task records with no check against the existing file or `snapshots.json` (plan lines 38, 55, 61; probe INV-003).
- The reading of past cases covers `.dev/implement/` records, the input reader does not; none such is eligible today (plan lines 38, 40, 103; probe INV-007).
- A proof by checking files out writes about 75,460 files (about 1.1 GiB) per real snapshot (probe INV-008).
- Two cases sharing one archive file is not a defect (plan line 89).
- Rejected first-pass points stay rejected: the pack file as archive format, replacements (they belong to part 6 of the experiment), the dependence on the coordinator, and the cap of two per package applied in draw order.

## What the citation check changed

An independent checker (claude-sonnet-5-6) re-read all 83 citations: 82 held, 1 pointed at the wrong lines, none was unfounded, no finding was dropped. Its record: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildSubIssue188-20261225154726/artifacts/evidence-validation.md`. Corrections made to the merged card:

- M2: the citation for "the starting list was built with the same conditions" moved from `case-census.py` lines 114-115 to `snapshot-list.py` line 11.
- M2: the recommended change no longer relies on the input reader, which returns nothing for a missing second review instead of raising.
- M3: the sentence that the starting list is the only independent record of the ids was false (the saved census holds them too) and was narrowed.
- M8: "the plan lists only the files left out" was inexact and was corrected.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 83` = 0.01

The one inferred claim is the git behaviour under M1.

## Recommendations

### Recommendation R-001: Prove archive completeness by walking the restored tree

- **File:** the plan, Task 3 (archive save and restore) and Task 7 (the real save)
- **Change:** the proof walks the whole tree inside the new repository (or checks the files out) and fails on any missing object; it does not rely on looking up ids taken from the same listing that built the pack. The test tree holds a submodule link and a symbolic link. One test uses an archive that lacks one file and must fail before the proof is written. The final task restores at least one real archive.
- **Verifier:** the new test fails first and then passes under `uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py`; the Task 7 log shows one real restore with a matching tree id.
- **Linked deviation(s):** M1
- **Priority:** P0

### Recommendation R-002: Keep only the specification's conditions in the selection function and make the list check visible

- **File:** the plan, Task 1 (`eligible`) and Task 2 (`prepare`)
- **Change:** `eligible` uses only the four conditions of specification lines 175-181. `prepare` reads the starting list, compares the three snapshot ids of every eligible case with it, reports any difference, and names and leaves out, with the reason recorded, any eligible case that is not on the list. `prepare` stops with a clear error when the list file is absent.
- **Verifier:** tests: a hand-made eligible case without a second review stays eligible; an eligible case missing from the list is named in the output and not drawn; a differing id is reported. The printed counts still read 26 eligible and 22 after the cap on today's data.
- **Linked deviation(s):** M2, M3
- **Priority:** P0

### Recommendation R-003: Strengthen the test of the case reading

- **File:** the plan, Task 1 tests
- **Change:** the built example includes a halted task, a task with a person's ruling and a task with two candidate accepted ids, and the test checks each field.
- **Verifier:** a reader that leaves the halt or ruling field unset fails the test.
- **Linked deviation(s):** M4
- **Priority:** P1

### Recommendation R-004: Match the ruling on the exact task number

- **File:** the plan, Task 1 (`census`)
- **Change:** match the task number as a whole word on a ruling line, and do not treat a line that says no ruling was recorded as a ruling.
- **Verifier:** a test with rulings on T10 only leaves T1 eligible.
- **Linked deviation(s):** M5
- **Priority:** P1

### Recommendation R-005: Keep good entries in the hash record

- **File:** the plan, Task 4 (`save`)
- **Change:** `save` keeps existing entries of `snapshots.json` whose archive is on disk and matches the recorded hash.
- **Verifier:** a test: save one case with `--case`, then run a plain `save`; both entries remain.
- **Linked deviation(s):** M6
- **Priority:** P1

### Recommendation R-006: Compare the second copy by hash

- **File:** the plan, Task 7
- **Change:** the request to the coordinator asks for the hashes of the second copy, and the task compares them with `snapshots.json`.
- **Verifier:** the Task 7 log lists every archive with two equal hashes.
- **Linked deviation(s):** M7
- **Priority:** P1

### Recommendation R-007: Check that the specification files are in the change

- **File:** the plan, Task 6
- **Change:** add an acceptance check that every file of the specification folder at or under 1,000 lines is listed as added to the change.
- **Verifier:** the saved file listing of Task 6.
- **Linked deviation(s):** M8
- **Priority:** P2

## How this review was made

- Tier 2, panel engine. Reviewer 1: analyzer seat, claude-sonnet-5-6. Reviewer 2: quality seat, requested as haiku, served by gpt-6.1-sol (identity mismatch recorded). Both cards were re-graded blind by claude-opus-5-6 (card confidence 0.75 and 0.70; the header value 0.73 is their mean).
- Debate: 8 points, 7 agreed (0.875; the bar is 0.75), fault probe with no high-severity open item. Records: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildSubIssue188-20261225154726/adversarial/adversarial/`.
- The three input files had the same hashes at the end as at the start (no drift).
- Not done: no command of the plan was run, no archive was made, no live recount of the cases was done.

## Findings block

Copied unchanged from the merged card (`adversarial/merged-output.md`), for the plan repair step to read.

```findings-v2
{"id":"M1","severity":"MAJOR","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"The archive proof (read-tree, then write-tree) does not look up file objects, so a pack missing files passes save; no test removes an object and no later step catches it.","refs":["INF-001","INF-007","FR-1"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":74,"line_end":82,"quote":"the tree is read into the index and written back"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":131,"line_end":131},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":232,"line_end":232,"quote":"Each archive is proven complete"}]}
{"id":"M2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"The selection function (plan line 40) requires a second review file and a criteria block, which the specification's selection rule does not have. A case meeting that rule but lacking its second review is removed before the draw, changing the eligible count and selected cases.","refs":["FR-2","INF-003","INF-006"],"citations":[{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":175,"line_end":181},{"role":"spec","path":".dev/issues/1670/sub-issues/01-cases-pin-draw-save.md","line_start":22,"line_end":24},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":40,"line_end":40},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":55,"line_end":55},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":103,"line_end":103},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.py","line_start":58,"line_end":62},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/snapshot-list.py","line_start":11,"line_end":11}]}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"No task compares the drawn snapshot ids with the starting list the sub-issue names; a case found only by the live census would have no protecting ref, and a port fault that picks a wrong id can pass.","refs":["INF-003","INF-006","INF-007","FR-1","FR-2"],"citations":[{"role":"spec","path":".dev/issues/1670/sub-issues/01-cases-pin-draw-save.md","line_start":22,"line_end":26},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":116,"line_end":116},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":38,"line_end":42},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":45,"line_end":45},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":55,"line_end":63},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":130,"line_end":130},{"role":"spec","path":".dev/issues/1670/worker-spec/snapshot-list.tsv","line_start":1,"line_end":43}]}
{"id":"M4","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The census test asks only for one third-attempt row and one non-row; a reader that never sets halts or ruling, or picks the wrong accepted id, can pass, since the eligible tests use hand-made rows.","refs":["INF-001","FR-2"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":45,"line_end":46},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":175,"line_end":179}]}
{"id":"M5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The ported ruling test matches the text T<id> anywhere on a line with the word Ruling, so a ruling on T10 also excludes T1, and a line saying no ruling was recorded removes its task. No effect on today's cases was found.","refs":["INF-007"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":38,"line_end":38},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.py","line_start":63,"line_end":63},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":178,"line_end":178},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261126-143726/progress.md","line_start":9,"line_end":9}]}
{"id":"M6","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"save writes snapshots.json from the current run only, so a later plain run drops a reserve added with --case, and a run after the source objects are gone drops entries for archives that are still good.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":74,"line_end":74},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":89,"line_end":89}]}
{"id":"M7","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The plan asks only for a confirmation that the coordinator's second copy exists; no step compares its hashes with snapshots.json.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":127,"line_end":127},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":133,"line_end":133},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":231,"line_end":233},{"role":"spec","path":".dev/issues/1670/sub-issues/01-cases-pin-draw-save.md","line_start":35,"line_end":35}]}
{"id":"M8","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The request asks for the specification files to be in the same change; the plan says the folder is committed with this change but has no step or check that adds the files or confirms it.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/source.md","line_start":1,"line_end":1},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":114,"line_end":121}]}
```
