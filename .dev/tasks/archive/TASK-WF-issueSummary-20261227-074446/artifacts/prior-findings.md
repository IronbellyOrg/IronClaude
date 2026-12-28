review: 3 of 4

# Re-review of TASK-WF-issueSummary-20261227-073609

## In plain words

Background: third review of the offline secret scan plan.
What each answer does: No answer needed.
Risks: a detected value can stay in a saved report.

Seven of the eight earlier blocking findings are resolved. One is open (M7, restated as F1).

## Findings

F1. Blocking (Safety): pull request title and body are saved under inputs/ unmasked, and a value that `outputs` detects there or in REVIEW.md is left on disk (SKILL.md:161, 208; auggie-review.md:134-136; source.md:75). Smallest fix: keep title and body out of saved files or mask them before saving; when `outputs` names a file, do not leave that content in place (replace it with a short notice); state that the coordinator must not post after a non-zero exit; test that the value is gone from the output folder.
F2. Medium: a `collect` call refused because a file changed has no stated report result (SKILL.md:277).
F3. Medium: the unchanged reviewer file says to read the working tree in local modes (auggie-reviewer.md:56).
F4. Note: the live run does not say how the project copies are loaded.

Verdict: FAIL

## Findings block

```findings-v1
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"prior": "M3", "status": "resolved"}
{"prior": "M4", "status": "resolved"}
{"prior": "M5", "status": "resolved"}
{"prior": "M6", "status": "resolved"}
{"prior": "M7", "status": "open"}
{"prior": "M8", "status": "resolved"}
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "safety", "anchor": "scans every file in the output folder, changes none and reads no source (M7)", "anchor2": "Unless it exits 0, post nothing and set the run `partial` (M2).", "refs": ["REQ-1854004", "Task 3", "Task 4"], "claim": "Pull request title and body are saved under inputs/ without masking, and a value that outputs detects there or in REVIEW.md is left on disk, where the unattended coordinator is told to post REVIEW.md.", "repeat_of": "2:M7"}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "writes nothing when one no longer has the fingerprint the first call recorded (M8)", "anchor2": "compares fingerprints of the unmasked content that `collect` records in the manifest folder", "refs": ["REQ-1854005", "Task 3", "Task 4"], "claim": "When a local file changes during the review, the second collect call writes nothing, so the plan does not say how the comparison reports the mismatch."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "says the same, also for local and snapshot reviews (M1)", "refs": ["REQ-1854004", "Task 4"], "claim": "The unchanged reviewer agent file tells the agent to read the working tree in place for local and snapshot reviews, which conflicts with the brief's copy-only rule."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "run from this worktree's project copies", "refs": ["REQ-1854009", "Task 4"], "claim": "The plan does not say how the live run loads the project copies although an installed copy of the skill exists."}
```
