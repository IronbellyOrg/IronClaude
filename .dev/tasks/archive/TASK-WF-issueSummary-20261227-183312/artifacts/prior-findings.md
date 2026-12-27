review: 1 of 4

Outside review by the coordinator (message msg_9d4c869ff423, 2026-12-27). Its words: "(1) Leave the deletion of reflection.py and self_correction.py out of this plan: finding C-1221 itself says removal needs the owner's word that the old execution engine is retired, and I have not got it. I am asking the owner; if the answer is yes it comes as a later step with a CHANGELOG entry that does not name the files. (2) Blocking fault: C-0743 would be only half fixed, because duplicate task ids and unknown dependencies are still reported as "Circular dependency detected" (execution/parallel.py:121-132). Validate ids before planning, with a test. Keep everything else in part 2."

## K1 (Blocking, Decision): the plan must not delete anything

Required changes to the plan:

- No file is deleted, no public name is removed, no document is edited. Remove the document task and every breaking-change mention. `tests/unit/test_reflection_context.py` stays. CHANGELOG.md is not touched.
- C-1221, C-1222 and C-0870 are not fixed in this part: recorded as "open: removal waits for the owner's decision that the old execution engine is retired". C-0740 stays not a defect (pull request 1993); its example stays in the file.
- Because the two modules stay, their faults stay in part 2 and are fixed by one task, each with a test in the new file `tests/unit/test_execution_engines.py` that fails before the fix:
  - C-0741, `execution/__init__.py`: `intelligent_execute` treats a returned None as failure and drops the real exception. Decide failures from each task's status and pass `task.error` to the correction engine; a returned None is success.
  - C-0744, `execution/reflection.py:265-266`: reads a `mistake` field the writer never stores. Read `error_message`.
  - C-0745, `get_reflection_engine` and `get_self_correction_engine`: the repository path is ignored after the first call. A call with a different `repo_path` returns an engine for that path.
  - C-0746, `execution/self_correction.py`: the memory file is rewritten in place and a damaged file crashes the error handler. Write a temporary file in the same folder and `os.replace` it; on a damaged file, rename it aside without deleting it and start a new memory, without raising.
- The record task: 27 lines = 8 settled in pull request 2035; 6 fixed here (C-0741, C-0742, C-0743, C-0744, C-0745, C-0746); 1 not a defect (C-0740); 3 open awaiting the owner (C-1221, C-1222, C-0870); 9 known notes for parts 3 and 4. REQ-1776003: the description states that this part removes, moves or merges no file.
- Title, Goal and Constraints match the above. Issue 1776 is still named with `Refs`.

## K2 (Blocking, Decision): C-0743 is half fixed

`ParallelExecutor.plan` (`src/superclaude/execution/parallel.py:121-132`) reports duplicate task ids and unknown dependencies as "Circular dependency detected". The parallel executor task must validate ids before planning: a duplicate id raises ValueError naming the ids, a dependency on an unknown id raises ValueError naming the task and the dependency, a real cycle keeps the circular message. One test covers the three cases and fails before the change for the first two.

## Findings block

```findings-v1
{"id": "K1", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "## Task 1: Remove reflection.py and self_correction.py and trim the package exports", "refs": ["REQ-1776001"], "claim": "The plan deletes two modules without the owner's word."}
{"id": "K2", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "## Task 2: Skip dependents of a failed task and guard the speedup division", "refs": ["REQ-1776002"], "claim": "Duplicate and unknown ids are still reported as a circular dependency."}
```
