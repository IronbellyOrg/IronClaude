# Rehearsal runbook for /sc:release (review finding B1, OWNER-GATED)

Who must act: the person who runs the rehearsal, with a GitHub account that can create a private repository and type `gh pr merge` by hand. Where the output goes: a comment on issue 1269 (the feature issue of `/sc:release`) before that issue is closed.

Why this is not a code change: the rehearsal needs a private scratch repository on GitHub with a third long-lived `staging` branch, live `gh` access, and a person who types the hand merges that stand in for the owner's bypass. No test in this repository can create that repository or type those merges, so no change to `release.sh`, `SKILL.md` or the tests can close the finding. What this repository can do, and now does, is the stub tests of every stop code and of the hand-merge resume (`tests/skills/test_release_protocol.py`).

The five cycles below are the full procedure: nothing outside this page is needed to run them. They were first written in section 12 of the design of `/sc:release`, which is history here. The design copy lives on the branch `clayphi/release-skill` (file `.dev/designs/20261210-release/design.md`, not on `integration`) and is not needed to run this.

## Setup

1. Make a name-swapped private copy of the rehearsal repository `clayphi/ironclaude-release-rehearsal-826`: merge-commit only, no rulesets (the rulesets answer 403 on a private repository without them), the three long-lived branches (development, staging, release), a stub `.github/branch-roles.conf` that names them, and the `Tests` workflow triggered on all three.
2. Make a stub parent issue with a record that a stub `record.sh check` accepts, one open row issue under it, and one fix seeded on the staging branch that must flow back.
3. Swap the fork name for the scratch name in a copy of the page lines and of `release.sh` (the text-file method of issue 826: only the repository name and the tag change, and a grep of the copy for the real owner and name must print nothing). In the copy the review read returns `APPROVED`, because the scratch repository has no review rule. The helper refuses any command that names the real repository. There is no repository switch in the production script.
4. Use a tag name that does not start with `v`, because real `v*` tags are permanent. Unverified until cycle 1: that pr-submit opens its pull requests on the scratch repository (it takes the target from `origin`), and that `--frozen-head` keeps it from pushing.

## The five cycles

| Cycle | Run | What it proves |
|---|---|---|
| 1 | The normal path: both pull requests opened with `release.sh open` and `/sc:pr-submit --monitor 3 --frozen-head`, then the release pull request and the merge-back pull request merged by hand (a person types `gh pr merge --merge`); one fix made on staging, one row issue left open under the stub parent; run the skill again after each hand merge | the `REVIEW` hand-off, then resume at `MERGED` and at `TAGGED`; the fix reaches development; the open row issue and then the parent are closed; `state` ends `DONE` |
| 2 | Refusals: a no-go record; a go sha8 for another commit; a push to staging after the go | `RECORD`; no write |
| 3 | The release branch moves after the go | `NOT_ANCESTOR`, or inside the window `MERGE_SHAPE`; no tag |
| 4 | A one-parent squash made by hand (squash enabled on the scratch repository for this cycle only), then `tag`; a hand merge of a head that has no record, then `tag`; a hand merge with a red check, then `tag` | `MERGE_SHAPE`; `RECORD`; `CHECKS` (this proves the merged-pull-request CI read, because a hand merge through the bypass is stopped by no rule); no tag in any of the three |
| 5 | Kill the session after each act (the `merge` writer on a second candidate too) and rerun; run `release.sh open` (with the pr-submit run between) and the release create line a second time; list the sub-issues of the stub parent and close an already closed issue | no second pull request, tag or release; resume from each word; whether GitHub refuses the duplicates; whether the `sub_issues` call lists the rows and a repeated close is harmless |

Cycle 4 runs `tag` after each hand merge so that the CI read on the merged pull request, which release.sh makes at the tag step, is exercised for real.

## Report

Attach the commands run and their output for each cycle, and the facts marked unverified above, as one comment on issue 1269. What a private scratch repository cannot prove stays with the first real release, which the owner watches after a `--check` run the day before: the one-review rule, the owner's bypass and the tag lock.
