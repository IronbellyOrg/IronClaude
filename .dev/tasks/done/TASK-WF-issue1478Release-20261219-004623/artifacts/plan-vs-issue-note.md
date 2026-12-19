# Plan compared with issue 1478 and the model skills

Compared on 2026-12-19, before any execution (WORKER-BRIEF step 2).

- Modules added: none. No script, skill, command, template, workflow or test file is created or changed. Only `docs/designs/sc-release-testing.md` section 8 is edited (the issue's "Allowed files").
- Tests added: none. The existing `tests/skills/test_release_testing_step_files.py` is run, not changed (issue "Fix approach").
- Plan tasks map to the issue: Tasks 1 and 2 are step 1 of "What to do" (workspace, `ccsession-orca`, pairing); Tasks 3 to 7 are steps 2 and 3 (proof of G06 and A5 Parts 2 and 3, and the seven points to settle); Task 8 is the section 8 write-up.
- Cut or kept small: no new runner, no helper script, no change to `build-template.sh` (reused unchanged). The gateway-load check is the smallest number of extra sessions that answers the question.
- Model skills (`sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol`, `sc-release-protocol`): none is touched; nothing here needs to copy their shape because no skill text is written.
- Wave 4 reflect (`/sc:reflect --mode pre`) was skipped on purpose and is recorded as `reflect_status: skipped` in the package contract: the inline source has no requirement ids, which forces Tier 2, and a multi-agent debate is not justified for a one-file documentation change. This note is the review instead.
