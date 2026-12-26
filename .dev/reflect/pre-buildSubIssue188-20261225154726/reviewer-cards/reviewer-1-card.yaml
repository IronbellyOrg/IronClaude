persona: analyzer
model_class: sonnet
model: claude-sonnet-5-6

Reviewer 1 (analyzer) card: one blocking finding, which is that the plan's check that a saved snapshot is complete cannot catch a missing file. My attempt to send this card with `SendMessage` was blocked by the launch-level guard hook, so it is returned here as the final message, as your instructions asked.

**What I checked.** The plan, `source.md`, the sub-issue, specification sections 4, 5.1 to 5.9, FR-1 to FR-4 and 11, and the design's tables and interfaces. I also checked the census script, the start of its saved output, the snapshot list and its generator, the reused functions, `.gitignore`, line counts in the specification folder, sample third-attempt briefs and retry folders, and ruling and halt lines in the task ledgers. I ran nothing.

**Coverage slice**
- INF-001 (`cases.py`): covered by Tasks 1, 3 and 5. The completeness check in Task 3 is flawed (F1).
- INF-002 (`run.py` with `prepare` and `save`): covered by Tasks 2 and 4.
- INF-007 (follows the specification and design): covered except for F1. See also F2.
- INF-008 (no model call): covered. No task calls a model.
- INF-009 (nothing changes under `src/`): covered.

**The first-pass (T1) card, point by point**
- T1-F1 (snapshot list never read): confirmed, not blocking (my F2). The list holds 42 cases, not the drawn 22, and the sub-issue calls it the "starting" list.
- T1-F2 (pack file as the archive): rejected as a defect. The wording allows it, plan line 25 gives the reason, and the Task 7 request tells the coordinator the size.
- T1-F3 (nothing writes replacements): rejected. Replacements come from the validity check in part 6 of the experiment (specification lines 166 and 462).
- T1-F4 (three extra eligibility conditions): rejected. Later parts need those inputs. I did not recount the "counts unchanged" figure.
- T1-F5 (depends on the coordinator): rejected. Specification 5.9 and the sub-issue allow it, and a worker may not hide the command in a script.
- T1-F6 (two-per-package cap applied in draw order): rejected. It is repeatable, and the specification leaves it open.
- T1-F7 (restore check and missing objects): confirmed and raised to blocking (my F1).

**F1, blocking (Decision: the acceptance check that protects the archives)**
- **What the plan does:** line 74 proves an archive by loading it, reading the folder snapshot (tree) into git's staging area and writing it back out.
- **Why that fails:** `git read-tree` of one tree pre-fills the cached folder ids. `git write-tree` then returns them after checking only that the folder objects exist, never the file contents. An archive missing files still returns the right id. This comes from my knowledge of git's source. I did not run it, and git's source was not searchable here.
- **What else misses it:** the tests (lines 79 to 82) only damage bytes, and Task 7 (line 131) compares only hash and size.
- **Consequence:** the protecting refs are removed when the experiment ends, so an incomplete archive would be the only copy left.
- **Fix:** after loading, check that every listed object id exists in the new repository (`git cat-file --batch-check`). Add a test with an archive that lacks one file.
- **To confirm:** in a throwaway repository, pack everything except one file object, then run `read-tree` and `write-tree`.

**Checked and found sound**
- Only `case-census.json` and `scoring-record.json` exceed 1,000 lines.
- `private/` is ignored at `.gitignore:171`.
- The four reused functions are at the cited lines.
- One package with rulings also has listed cases (tasks 4 and 22). No ruling line in its ledger names either.

All paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1670`.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"The archive proof (read-tree, then write-tree) does not look up file objects, so a pack missing files passes save; no test removes an object and no later step catches it.","refs":["INF-001","INF-007","FR-1"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":74,"line_end":82,"quote":"the tree is read into the index and written back"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":131,"line_end":131},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":232,"line_end":232,"quote":"Each archive is proven complete"}]}
{"id":"F2","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"No task compares the drawn snapshot ids with the starting list the sub-issue names; a case found only by the live census would have no protecting ref, and nothing would report it.","refs":["INF-007","FR-1","FR-2"],"citations":[{"role":"spec","path":".dev/issues/1670/sub-issues/01-cases-pin-draw-save.md","line_start":26,"line_end":26},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":116,"line_end":116},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":55,"line_end":57}]}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The census test asks only for one third-attempt row and one non-row; a reader that never sets halts or ruling, or picks the wrong accepted id, can pass, since the eligible tests use hand-made rows.","refs":["INF-001","FR-2"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":45,"line_end":46},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":175,"line_end":179}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The ported ruling test matches the text T<id> anywhere in a Ruling line, so a ruling on T10 also excludes T1. I found no effect on the listed cases today.","refs":["INF-007"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":38,"line_end":38},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.py","line_start":63,"line_end":63}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The request asks for the specification files to be in the same change; the plan lists only the files left out and has no step or check that the others are added.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/source.md","line_start":1,"line_end":1},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":114,"line_end":121}]}
```

reviewer_model_self_report: claude-gw-tier1b[1m] (the gateway name given in my environment; my system prompt also calls me Claude Fable 5.2)

## Blind calibration (confidence-calibrator, opus)

```yaml
calibration:
  card_confidence: 0.75
  per_finding:
    F1: 0.85
    F2: 0.68
    F3: 0.66
    F4: 0.75
    F5: 0.55
```
