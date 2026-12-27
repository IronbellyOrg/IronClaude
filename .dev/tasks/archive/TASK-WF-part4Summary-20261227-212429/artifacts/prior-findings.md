review: 1 of 4

# Plan review: part 4 of issue 1777

## In plain words

Background: an independent check of the plan for the five cross-script findings, before any code is written.
What each answer does: No answer needed.
Risks: without the repair, an existing test would fail, the eval would no longer watch one of its own files, and the pull request would give a wrong reason for keeping the eval script.

verdict: FAIL

Scripts are under `src/superclaude/skills/sc-issue-protocol/scripts/`. The review was made by a read-only reviewer that did not write the plan; its line numbers were not re-read by a second validator.

### F1: Blocking (Decision)
Task 2 has `definitions_hash` require an object value. It does not today (`estimate_lookup.py:810-832`), and `tests/skills/test_issue_estimate_apply.py:578-587` compares it with the table builder on blocks whose value is `1` (lines 582-583) and on an indented fence (line 582), so that test fails.
Repair direction: the shared function pairs fence lines as `_fenced_blocks` does (indented fences included) and returns their positions. Only the registry-path readers and `load_constants` require an object value; the hash does not.

### F2: Blocking (Decision)
`eval_allowed_files.py` records a hash of each script it depends on (`SKILL_FILES`, lines 99-103). Task 1 makes it import `atomic_file.py`, which writes its gold list and results, without adding it to that list, so it could change unnoticed.
Repair direction: add `scripts/atomic_file.py` to `SKILL_FILES`.

### F3: Blocking (Decision)
Task 5 gives "frozen beside `issue_allowed_files.py`" as why the eval script is not changed. Tasks 1 and 4 change that file. The eval is over: its chosen model is pinned in `src/superclaude/agents/issue-allowed-files.md:6`.
Repair direction: the pull request line says the eval is finished, that the script is still not removed (removal is left to an owner decision because its tests and documents go with it), and that this change breaks the recorded freeze.

### F4: Medium
The pattern (`issue_prepare.py:119`) also refuses names starting with `-`, owners with `_` or `.`, owners over 39 and names over 100 characters. The Constraints and Task 3 sentence should say so, and so should the pull request text (a `.github` repository is the realistic case).

### F5: Medium
`estimate_filter.py:525-526` deletes `input.md` on any write error, so a failed second run with the same run id removes the old file. Delete it only when this run wrote it.

### F6: Medium
`.dev/issues/1104/research/run.py:814-823` records hashes of `fetch_candidates.py`, `build_shortlist.py` and `merge_related_issues.py`; its next measure refuses, and `atomic_file.py` is not listed. The pull request text should say so.

### F7: Medium
No plan command runs all of `test_clickup_claim.py`, `test_issue_orca_worktree.py`, `tests/estimate/test_estimate_table.py`. Task 3 has no run command; add one with `-k "clickup or orca or precedent or find_comment or estimate or issue_criteria"`.

### F8: Note
`estimate_lookup.py:151-154` also says the hash rule is copied exactly; update it with the function's description.

### F9: Note
The files table in `SKILL.md` needs a row for `atomic_file.py`.

### F10: Note
Task 5 depends on Tasks 1 to 4, not only Task 4.

## Findings block

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "anchor": "each still requires exactly one block with an object value (C-0859)", "claim": "The hash does not require an object today; an existing test would fail."}
{"id": "F2", "severity": "CRITICAL", "blocking": true, "category": "weakened-check", "anchor": "`write_json` in `eval_allowed_files.py`", "claim": "The new module the eval imports is missing from the eval's frozen file list."}
{"id": "F3", "severity": "CRITICAL", "blocking": true, "category": "wrong-statement", "anchor": "`eval_allowed_files.py` is frozen beside `issue_allowed_files.py`", "claim": "The reason for keeping the eval script is wrong."}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "wrong-statement", "anchor": "a repository whose name starts with `.` or `_` is refused", "claim": "The pattern refuses more cases than named."}
{"id": "F5", "severity": "MAJOR", "blocking": false, "category": "data-loss", "anchor": "the input file and active-run pointer in `estimate_filter.py`", "claim": "A failed write still deletes the old input file."}
{"id": "F6", "severity": "MAJOR", "blocking": false, "category": "missing-note", "anchor": "the outputs of `build_shortlist.py` and `fetch_candidates.py`", "claim": "A research freeze will refuse after the change."}
{"id": "F7", "severity": "MAJOR", "blocking": false, "category": "missing-check", "anchor": "A test reads the eight scripts and fails when one holds a different pattern.", "claim": "Some affected tests are never run."}
{"id": "F8", "severity": "MINOR", "blocking": false, "category": "wording", "anchor": "say so in the docstring of `definitions_hash`", "claim": "A second description needs the same update."}
{"id": "F9", "severity": "MINOR", "blocking": false, "category": "docs", "anchor": "Add `atomic_file.py`", "claim": "The files table lacks a row."}
{"id": "F10", "severity": "MINOR", "blocking": false, "category": "wording", "anchor": "Depends on: Task 4", "claim": "The dependency is incomplete."}
```
