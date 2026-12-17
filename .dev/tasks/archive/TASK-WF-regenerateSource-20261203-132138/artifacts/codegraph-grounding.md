# Codegraph grounding

## Run state

- index_state: stale (token graph:stale)
- access mode: Grep, Glob and Read floor; no codegraph lookup was used in this run
- note: the readiness check was done once earlier in this session and was not repeated

## Resolved symbols

Inherited from the previous package (TASK-WF-regenerateSource-20261203-130342) and its two reviews, which read scripts/worktree_cleanup.py (assess, decide, UNREAD_PREFIXES, _rule6, _folder_digests, _PartWriter, archive_parts, Runner._execute) and the fixtures in tests/worktree_cleanup/.

## Dependents

Named per task in the plan (Acceptance criteria lists the callers and tests that must keep working).

## Pre-check

Not run as a separate step. The probe of git bundle create and verify with a dash could not run in this launched session (the launch guard blocks git commands that name some words), so the plan keeps its stop-and-say rule.
