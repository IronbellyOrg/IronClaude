# Plan compared with issue 1469 and the model skills (brief step 2)

Modules the plan touches: `release.sh` (one file, four new subcommands), `SKILL.md`, `templates/result.md`, `release.md`, `HOW-WE-WORK.md` (two rows) with its plugin copy, `release-procedure.md`, `release-pipeline.md`, `commands.md`, `CHANGELOG.md`. No new script, no new file, no new rules file. Tests: all in the existing `test_release_protocol.py` (13 small new test cases: wait 3, publish 3, back 3, close 3, tag title 1), plus deletions of prose-pinning tests in three existing test files.

Cut or kept after the comparison:
- Kept, beyond the issue's list, each with its reason: the `wait` subcommand (the corrections of spec review 2 need the wait rules somewhere, and the issue forbids a new wait script, so they live in `release.sh`, not in typed shell in the skill); `tag` reading its title from the notes and dropping `--title` (the title file lived in the removed "The go" section); the edits to `release-pipeline.md` and `commands.md` (both say the go exists).
- Cut: a per-code test, a recorded fixture, a rewrite of `branch-landed.sh` or `poll-ci-checks.sh`, a change to `open`, `before`, `state` or the untagged-merge keys, an evidence file in the checkout, and any new stop code (the new failures use `why=` tokens of the existing `fail` form).
- Size model: `sc-closeout-protocol` has one skill file and two scripts; this change adds about four short functions to one script.
