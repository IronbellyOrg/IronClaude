# Plan note (worker step 2): module and test list against the issue

Compared with issue 1470 and with `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol` (small scripts, one test per behaviour, prose that says what the session does).

- Modules: no new file. All code is added to the existing `scripts/release_prep.py` (one import of the existing generator, five small functions, `_facts` removed). Nothing extra to cut.
- Tests: no new test file. Five small tests added to existing files (no-version pick plus unlabelled refusal, the part table, the replay, the `check` label test) and the three tests that pinned the old owner-types-it wording are deleted. The 6.10.0 over 6.9.0 test already exists (`test_propose.py:158`) and is not duplicated. No test per refusal code, no prose test, no fixture.
- Cut: nothing beyond the issue was found in the plan. Task 4 keeps the `version_format` leg words as they are because `tests/skills/test_release_prep_recovery.py:315` pins them.

Medium items from the review that the executor carries out (the Medium repair pass was skipped, see `return-contract.yaml` `unresolved`):

- M1: when the changelog at `origin/<base>` cannot be read, `propose` refuses through `_git_failed` and never picks a version; an empty `[Unreleased]` at the base also refuses.
- M2: the skill and command Will Not bullet keeps its clause about making a worktree or a checkout.
- M3: the replay skips when a tag is missing (shallow clone); the pull request says so. The 6.4.1 row needs a real added or removed command, skill or agent name between v6.4.0 and v6.4.1; confirm it when the replay runs.
- N1: change the stale wording in `SKILL.md:29` only if no test pins it (`test_release_prep_protocol.py` pins "show them to the owner"), and `release-prep.md:4`.
- N3: the module docstring says the generator's `git ls-tree` read runs outside `_run` and is read-only.
