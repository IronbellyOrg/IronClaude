review: final, outside the 4-review cap

# Final review

Verdict: FAIL.

## F1: Blocking (Decision)

Task 3 edits the body of `src/superclaude/agents/issue-estimator.md`, whose hash is stored at `tests/agents/test_agent_frontmatter_policy.py:307` and checked at lines 362-381; refreshing it needs the owner's yes (line 49). The change would fail its tests.

Fix: drop the edit to the agent file, keep the docstring change, and remove the agent file from the Task 5 allowed list.

## Medium, recorded, not repaired

- F2: Task 4 does not name `tests/skills/test_worker_contract.py` in its test command.
- F3: `refs/claim.md:204,211` keeps the old remedy wording for `W-L2-ABSENT`.
- F4: "will refuse" should be "may refuse" when the exclude files could not be read.

## Findings block

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "anchor": "and in the grammar rule of `src/superclaude/agents/issue-estimator.md` (line 40) (M4)", "claim": "Editing the estimator body breaks a stored-hash test."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "When `l2_status` says `owned`", "claim": "Task 4 test command misses the worker contract test."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "the note, its remedy text", "claim": "claim.md keeps the old remedy wording."}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "will refuse this session's pushes", "claim": "Refusal is not certain."}
```
