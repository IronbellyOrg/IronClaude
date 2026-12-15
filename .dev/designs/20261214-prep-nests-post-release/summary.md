# Summary: release-prep nests post-release, no tag needed (issue 1374)

Status: design only, for the owner's review. Nothing is built. Full design: `.dev/designs/20261214-prep-nests-post-release/design.md`. Issue: https://github.com/IronbellyOrg/IronClaude/issues/1374 (assigned to `clayphi`). Times are US Central.

## The problem in one sentence

`/sc:post-release` needs the release tag, so the docs of release X are written after the tag and ship with release X+1. Proof: the docs sync for 6.0.0 (commit `bc3d796aa`, 12:31 PM on 18 Nov 2026) came about two hours after the commit the `v6.0.0` tag points at (10:30 AM; the tag object itself was made at 10:39 AM) and shipped inside 6.1.0.

## What the design does

| # | Decision | Plain meaning |
|---|---|---|
| 1 | Anchor | The docs sync reads the prep commit (`chore(release): prepare X.Y.Z`) instead of a tag. `/sc:post-release` gets a new `--anchor <commit>` option. Run alone with no `--anchor`, it still needs the tag, as today. |
| 2 | Nesting | `/sc:release-prep` runs the sync once, after its own commit and before the pull request. The sync is named through a parameter `DOCS_SYNC` (default `/sc:post-release`); prep reads back only `status` and `report_path` and says nothing about the sync's insides. |
| 3 | Landing | The docs are a second commit of the same prep pull request into `integration`. The commit that `/sc:release-testing` tests is then the commit that ships. |
| 4 | Script | `scripts/release_prep.py` does not change (eight checks, the `_dirty` check, the handoff line). After the sync, prep compares the five prep files byte for byte and stops if the sync touched them; the sync is told to leave them alone (`--protect`). |
| 5 | Install proof | `/sc:release-testing` keeps the install proof of record (`docs/testing/release/e2e-install.sh`). The sync's install workstream keeps only its own quick smoke. No second install script. |
| 6 | After the tag | Nothing is required. `/sc:post-release` stays a command: the repair path (6.4.0 is the first case, because its prep runs on today's prep) and the default engine behind `DOCS_SYNC`. |

## What changes (all of it for a later build)

- Prep: one parameter section and about four new lines in Wave 2, one new stop code (`E-SYNC`), two sentences in Waves 3 and 4, and the ban on "any post-release command" is lifted (it is the line that blocks nesting today). The command file follows the skill. The two tests that cap prep at 80 and 70 lines are removed.
- Post-release: `--anchor` and `--protect` options; the tag-only stops and the "tag is not an ancestor" warning get an anchor version; the baseline for the next release reads the manifest's `anchor_commit`; manifest and report gain `anchor_commit`, `anchor_kind` and a `Needs the tag:` line.
- Release page: Step 2 says prep carries the docs sync; Step 6 stays as the repair path and loses three stale sentences.
- `/sc:release-testing`: one added line, "a fix pull request that changes a documented surface updates that doc in the same pull request".
- `/sc:release` (issue 1269): its result block ends `next: none` plus a repair sentence instead of `next: /sc:post-release`.

## What the docs can and cannot promise

Can: current user docs, technical docs and install and deploy scripts as of the prep commit, and every release-testing fix that follows the new one-line rule. Cannot: docs for code merged into `integration` after the prep commit (the next release's diff covers it), and an install by tag name from GitHub (no existing proof covers it, and the tag points at the tree already tested).

## Size limits

Struck, per the coordinator's 5:50 PM correction: no line budget is used anywhere. The debate was re-scored without any size factor (the chosen base changed on a tiebreaker, no score changed). One thing the owner should know: two existing tests assert the prep limits (`test_release_prep_protocol.py:56-57`, `test_release_prep_command.py:66-67`), so the build removes them. The issue body on GitHub still carries the old limit and was not edited.

## What the owner is asked to confirm

The design recommends an answer to every open point; 18 are listed in section 15 of the design with what flipping each would change. The ones that matter most:

1. F1 anchor: an explicit `--anchor` flag, not an implicit "tag if any, else `HEAD`".
2. F3 landing: same prep pull request, not a second pull request.
3. F7 and F8: `/sc:post-release` stays standalone and nothing is required after the tag.
4. F9: only the sync becomes a parameter; `/sc:pr-submit --monitor 3` stays a fixed name in prep.
5. F16: the one line added to `/sc:release-testing` (without it the claim narrows to "docs current at the prep commit").

## Honest limits

- The debate ended at convergence 1.0 on all 42 points, but the three variants shared the same facts, so that is a weak signal. The independent check found three HIGH gaps (`--protect`, the release-testing fix rule, later merges into `integration`); their fixes were merged without a debate round, so the status is partial and these three need the owner's confirmation.
- Not verified: whether a skill run inside prep can spawn its own agents (the build proves it once in a dry run first), and why commit `a41d1c2ed` (#1270, yesterday) removed the earlier pre-tag route. This design reverses part of it on purpose, with an explicit flag and no fuzzy match.
- One reviewer made a mechanical diff check of the design against the files at HEAD `7543a9b52`: PASS, no blocking finding, 2 MEDIUM and 13 NOTE; the report is `review.md` beside this file. The design was corrected for both MEDIUM findings (a wrong rebase claim, and four stale user-guide and page lines that were missing from the change list) and for the notes about test pins.

## Next

Nothing runs until the owner replies. If the design is accepted, the build goes through `/sc:workflow` then `/sc:implement` with every pull request opened directly against `integration` through `/sc:pr-submit --monitor 3`. No `CLAUDE.md` edit is needed.
