# Plan review: TASK-WF-part10Source-20261227-231227

Review method: one independent read-only `reflect-reviewer` sub-agent; the full reflect waves were not run. Verdict: FAIL.

## Findings

- F1 Blocking (Decision): the reference-search criterion cannot pass, because `docs/designs/sc-release-testing.md:215` names `_LEGACY_SCRIPTS`, the plan's `git grep` does not exclude that file and the source says not to edit it. Fix: add `':(exclude)docs/designs/sc-release-testing.md'` to that command.
- F2 Medium: the source asks for the same registration after an install; the new test checks bytes and mode only. Add a check that the written `settings.json` registers `~/.claude/hooks/session-init.sh`.
- F3 Note: run the large test command before the move too, and say in the notes that the worker cannot run `tests/cli/test_install_hooks.py`.
