# Build notes (builder, 14 Dec 2026)

Things a later reader needs that no acceptance criterion carries.

## Real record.sh rerun (Task 18 note input)

- The real `record.sh`, `promote.sh` and `file-tests.sh` are on `origin/integration` since pull request 1357 merged (1:57 PM Central, 14 Dec 2026).
- `tests/skills/test_release_protocol.py` forces the fixture stub of `record.sh` for every test whose name starts with `test_record_`, `test_before_`, `test_merge_` or `test_tag_`, because those tests steer the stub with `FAKE_RECORD_OUT` and `FAKE_RECORD_EXIT`. Setting `RELEASE_TEST_RECORD_SH` installs the real script for every other test, and the one real-script test (`test_real_record_script_reaches_record_ok_through_the_helper`) then runs.
- With the real script, `record.sh check` refuses with `head_moved` when `--head` differs from the record commit. So in `merge` the stop `PR_SELECT why=head_not_record_commit` fires only with the stub; with the real script the same case stops earlier as `RECORD why=head_moved`. Both stop the run before any write.
- A real-script run of `before` and `merge` is therefore still to be done by hand (and reported in the pull request body), not by a test; it has not been run yet.

## Output format choices the plan left open

- `state` prints `CHECK state pass word=<WORD> key=value ...`; a tag on an ordinary commit (not a merge commit) prints `word=NO_PR stray_tag=vX.Y.Z` so the `PREP` tag leg of `before` can stop it.
- `before` prints an information line `CHECK staging_prs pass count=<n>` and never stops on it.
- `open` prints `NEXT open_pr`, then `cd <folder>`, then the one `/sc:pr-submit ...` line; the body is two sentences on one printed line.
- Every `PREP` stop ends in `msg=run /sc:release-prep X.Y.Z, merge its pull request, then rerun this command`.

## Order of the tag steps (Task 7)

- `tag` reads the remote tag last: after `shape`, the record check and `CHECKS` (plan Task 7 and `design.md` step 5). If the tag is already on the remote and peels to the merge commit, the run prints `already_final`, but only once the record and the CI checks have passed again. A remote tag that peels elsewhere stops with `MERGE_SHAPE why=remote_tag_elsewhere`. The first build read the tag before the record check (so a rerun would not ask `record.sh` again); the FINAL review (finding F1, 14 Dec 2026) rejected that order and it was changed back. The parent issue is closed only after state DONE, which returns before these checks, so a TAGGED rerun still passes `record.sh check`. Untested against the real script: run `tag` twice against a real candidate once the real `record.sh` is in use.
- `state` DONE makes `tag` print `already_final` at once.

## Routing guide placement (Task 13)

- The new `/sc:release` row sits in the "Other commands" block directly after the `/sc:release-prep` row. It backticks `/sc:release-prep`, `/sc:pr-submit`, `/sc:post-release` and `/sc:release-split` (all have command files) and names release testing in plain words. The order sentence stays once, in the `/sc:release-prep` row.
- The lifecycle row "Tag and publish a release" sits in the section 3.13 lifecycle table (`Specialist deliverables and operations`), before the "Tagged-release follow-through" row; that table is outside the two scanned blocks, so it may backtick `/sc:release`.
- The plugin copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` is a byte copy (same sha256). The level table of `src/superclaude/core/CLAUDE.md` is unchanged, so no level-table copy was needed.
