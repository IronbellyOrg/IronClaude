# Coordinator changes received after the plan was approved (2026-12-27)

The approved plan text is unchanged. These words from the coordinator apply on top of it.

> [coordinator] Veto on one item while you build part 3 (record it in the plan folder and PR body): keep HALLUCINATION_RED_FLAGS, it is public through the superclaude import and outside code could read it; record that part of C-0756 as kept with that reason, not as fixed. Do the other part of the same finding, which the plan omits: say in the docstrings that the checks read caller-supplied flags. Also fix the layout note at pytest_plugin.py:87-88, since the reflexion_pattern fixture will no longer pre-create the mistakes folder.

What this changes:

- Task 2 also corrects the layout note in `src/superclaude/pytest_plugin.py`.
- Task 3 keeps `SelfCheckProtocol.HALLUCINATION_RED_FLAGS`. It removes the two unused helpers only, and adds to the `ConfidenceChecker` and `SelfCheckProtocol` docstrings that the checks read what the caller supplies. The reference search after the change still finds the kept list.
- Task 4 records the list as "kept: public through the superclaude import and outside code could read it", not as fixed.
