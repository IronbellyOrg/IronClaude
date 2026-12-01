review: 2 of 3

# Re-review of the regenerated plan (issue 963)

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261201-011941/TASK-WF-issueSummary-20261201-011941.md`. Two read-only reviewers (opus analyzer, haiku qa) reviewed it against its source. Grades below are the orchestrator's, set by the review severity rule (the reviewers' own labels are information). The 22 prior items M1 to M20 plus the two probe points were all decided RESOLVED by the analyzer reviewer. This was a re-review by two reviewers with no second debate and no blind calibration.

## Blocking findings (to repair)

### N1 Blocking (Decision)
Task 12 acceptance bullet 2 ("The paragraph is character-identical to the one in the T3 and T1 files") and Task 13 acceptance bullet 2 ("... the T3 and T2 files") cannot pass when their task ends: Task 12 depends only on Task 8 and Task 13 runs after it, so at the end of Task 12 the T1 file still has the old paragraph and at the end of Task 13 nothing makes the claim about the other file false only if order differs. Task 16 already asserts that the three paragraphs are identical. Affected action: the Task 12 and Task 13 acceptance checks.
Fix: in Task 12 replace the second acceptance bullet with: "The paragraph is the new paragraph defined in Task 11 (the identity of the three worker paragraphs is asserted in Task 16)." In Task 13 replace the second acceptance bullet the same way. Nothing else changes.

### N2 Blocking (Decision)
Task 8 step 0 (and the Constraints comment decision and Task 4's `Source:` line) key the re-run edit on "the marker and the full draft directory name". The draft directory name contains a timestamp taken at each run, so a re-run makes a new name, never finds the earlier comment, and posts a second one, which breaks the plan's own rule that the comment is edited, not repeated. Affected action: the comment branch of Task 8 step 0.
Fix: key the comment on the marker plus the slug plus the first 8 hex characters of the sha256 of the text of `<D>/description.md`, written in the `Source:` line as `Source: /sc:issue --create <slug> <8 hex>`. Replace "the full draft directory name" with "the slug and the first 8 hex characters of the sha256 of the description" in the Constraints comment bullet, in Task 4's `related-comment.md` text, in Task 8's step 0 comment branch and in Task 8's acceptance bullet 2.

### N3 Blocking (Decision)
Task 18 acceptance bullet 4 says every other changed file is listed in the plan, but the working tree also holds `.dev/reflect/pre-issue963-plan-20261201001649/`, the archived first plan and this plan's own package folder (it gets `progress.md`), none of which the plan lists, so the check cannot pass as written. Affected action: Task 18 acceptance bullet 4.
Fix: replace the last clause with: "and every changed file under `src/`, `tests/`, `docs/designs/` and `docs/user-guide/` is listed in this plan."

## Medium findings (recorded, never repaired in this run)

- Task 7 acceptance lists only "zero questions" among phrases the question-scenario tests pin, and the "Empty notes ... ask zero questions" sentence must change because empty notes with a Duplicate now ask (analyzer N4).
- Unattended Overlap whose recommendation is "comment on #M instead": step 0's comment branch runs only for a person's choice, and with several Overlaps the one commented issue is undefined (analyzer N5).
- The negative fixtures 771 and 881 may share branch-protection words with issue 723; assert they rank below 702 instead (analyzer N6).
- Constraints ban em and en dashes in every changed file, but `docs/user-guide/commands.md` and `tests/skills/test_worker_contract.py` already contain some; the rule should say none is added (analyzer N7).
- No replay of the five scenarios at all three depths with GitHub writes intercepted (issue body test plan, line 107) (qa 1).
- No test for the unavailable-support dependency case (issue body test plan, line 103) (qa 2).

## Notes

- Task 11 ties `test_body_states_github_git_and_write_rules` to the paragraph constant, but it is the two tool-input tests that read it (N8). Task 15's table audit also keys `gh pr` lines and git verbs and scans `commands/` (N9). `candidates.json` and `dependency-<M>.json` have no template, and `Body fetched: not fetched` cannot appear in a shortlisted row (N10). The qa reviewer's third finding (a clash between "every added gh command carries --repo" and the `gh api` commands) is not a defect: Task 5 states the rule as "every `gh` line carries `--repo` and every `gh api` path starts with `repos/<R>/`" and the existing test checks only issue, pull request and label commands.

## Follow-up candidates

The six Medium findings above.

verdict: FAIL
finding_counts: {blocking: 3, label_high: 3, medium: 6, note: 4}

## Findings block

```findings-v1
{"id": "N1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "The paragraph is character-identical to the one in the T3 and T1 files.", "refs": ["Task 12"], "claim": "The Task 12 acceptance check compares with a T1 file that Task 13 has not yet changed, so it cannot pass at the end of Task 12."}
{"id": "N2", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "matched by the marker and the full draft directory name", "refs": ["Task 8"], "claim": "The draft directory name carries a per-run timestamp, so a re-run never finds the earlier comment and posts a second one."}
{"id": "N3", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "every other changed file is listed in this plan", "refs": ["Task 18"], "claim": "The working tree also holds unlisted review, archive and package files, so the check cannot pass as written."}
```
