# Task 3 attempt A2 compliance review

## Earlier blocking findings

F3.1 resolved

The required log now contains the per-case availability matrix and boundary observations, including the three confinement outcomes. Evidence: .dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:16–75. Independently checked all 59 log rows against both the separate matrix and their retained boundary JSON files; every row matched.

## Acceptance criteria

T3.AC1 met — tests/swarm/test_e2e_user_guide.py:134–200 and tests/swarm/test_resume_context.py:733–843 parameterize each independently missing candidate, both absent logs, retained files and a directory at the JSONL filename. Their real-emitter wrappers check each field against file availability, call the real emitter and compare the persisted YAML. Removals follow real normalization or the accepted resume state write, not input validation. No fixture is restored to populate a reference.

T3.AC2 met — tests/swarm/test_resume_context.py:773–807 records availability at emission, while tests/swarm/test_resume_context.py:822–843 checks final YAML, terminal state, absent logs and byte-identical retained logs. The state-deletion cases distinguish the empty captured reference from the state file recreated later. Retained example: .dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av12/out/return-contract.yaml:66–71. Fixtures use the task-owned output tree, outside historical diagnosis directories.

T3.AC3 met — tests/swarm/test_e2e_user_guide.py:145–194 and tests/swarm/test_resume_context.py:817–837 change to the temporary directory, pass literal relative output `out` in the relative variants, invoke the actual CLI and assert exact resolved-root paths in the saved contract. Absolute variants run alongside them.

T3.AC4 met — tests/swarm/test_resume_context.py:846–904 implements the paired missing, escaping and valid in-root JSONL cases. The wrapper calls real redispatch/normalization, checks marker retirement and dispatching state, then replaces only the temporary JSONL candidate. Escape requires a nonzero exit, OutputConfinementError, unchanged prior contract, dispatching state and no marker; the outside file must remain unchanged. Missing and in-root cases succeed and publish the marker, demonstrating enabled completion-marker publication. Retained escape observation: .dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_partial_resume_log_confin1/confinement-boundary.json:2–7. The start-snapshot diff adds tests without modifying existing confinement tests or product code.

T3.AC5 met — tests/swarm/test_resume_context.py:89–134 retains caller, target/checksum and next-command assertions. tests/swarm/test_resume_context.py:733–843 covers completed, repeated and partial resume, forbids completed redispatch, preserves successful worker bytes and original indexes, compares context with fresh execution and checks manifest identity when available. Commands and recorded results are in .dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:5–14; matrix and observations are in that same file at lines 16–75, with all 59 referenced snapshots retained under its sibling reference-availability directory.

## Findings

No new findings.

## Review checks and limits

Read the live tests and relevant production emission order. Against start SHA 9406790b0e6e0862ed105c5f6d0d4daf008e1efa, the scoped source diff contains only the 243 added test lines; commands.py has no Task 3 change. Independently validated all 56 availability-case saved YAML bundles against their retained emission observations, exact resolved-root paths, final non-state file availability and recreated terminal state. Both read-only UV checks exited 0. The recorded 59-test pass is retained execution evidence, not a fresh test run by this reviewer; no tests were rerun. The log also discloses its formatting-check exit 1 rather than claiming that check passed.

Only this review file was written. No product/test edits, staging, other reviewers, Orca operations or historical-evidence reads were performed. No overall verdict is issued; the orchestrator computes it.
