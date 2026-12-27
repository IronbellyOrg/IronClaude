# Live snapshot runs with the secret scan (2026-12-27)

How they were run: a separate agent followed the project copies of the review command and skill by hand, with this worktree's `.venv` first on `PATH` (after `make sync-dev`, no install). The slash command `/sc:auggie-review` itself was not invoked: the Skill tool loads the installed `~/.claude` copy, which does not have the change.

Project copies loaded (all under this worktree's `.claude/`): `commands/sc/auggie-review.md`, `skills/sc-auggie-review-protocol/SKILL.md`, `refs/auggie-prompts.md`, `refs/severity-rubric.md`. No `~/.claude` copy of these was loaded.

Run 1, `--snapshot tests/commands/test_auggie_review_secret_scan.py --no-post-pr --no-remediation-offer`: status success. Report: `.dev/reviews/snapshot-tests-commands-test_auggie_review_secret_scan.py-20261227094612/REVIEW.md`. Line: `**Secret scan**: completed (0 hits)`. `outputs` exit 0.

Run 2, the same on a temporary file `zz-live-1854/fake.py` holding one fake token made at run time: status success. Report: `.dev/reviews/snapshot-zz-live-1854-fake.py-20261227094737/REVIEW.md`. Line: `**Secret scan**: completed (1 hits)`; the one hit is at line 2, the line the token was written on. `outputs` exit 0. The temporary file was removed afterwards.

Planted value: a search for the token shape in both report folders and in `.dev/evidence/` found it in no file.

Programs: neither an `auggie` nor a `kingfisher` program was run. Code search used the MCP tool.

Departures the agent reported: it used `cat`, `ls`, `grep`, `head`, `cut` and `sed`, which the skill's allowed list does not hold; it corrected search counts in audit logs with `sed`; so these runs do not show that the review works under the allowed list.

Seen during the runs:
- `collect` printed 42 hits (whole tree) while the report line counts hits in the reviewed files (0 and 1). The skill now says which number goes in the line (changed after these runs).
- A first try of an earlier hand run with the temporary file under `.dev/` ended `incomplete`, because a snapshot inside `.dev/` searches all of `.dev/`.
