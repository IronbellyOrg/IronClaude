# Summary for the owner: the release skill (`/sc:release`)

Full design: `.dev/designs/20261210-release/design.md`. In this note "the development branch" is where all work lands (today `integration`), "the staging branch" holds one release candidate while it is tested, and "the release branch" is the one that gets tagged (today `master`). No branch name is written into the skill; the roles come from the identity file that piece 1 designed. Your answers of 10 December (1:20, 1:25 and 1:43 PM Central) are applied, including renaming the role "daily" to "development" and dropping the "remote" role: every promotion is a tagged release, there is no second approver, CI is needed on this path, the version bump and changelog land on the development branch first, and the repository merge settings are not changed.

## What it is

One command, `/sc:release 6.2.0`, that an agent runs after release-testing (piece 2) has recorded a go for the commit sitting on the staging branch. It cuts the release: it opens the release pull request from the staging branch into the release branch, you merge it by hand in GitHub (you are the only reviewer), it tags the merge, publishes the GitHub release, closes the test candidate's tracking issue, and opens the pull request that brings the release branch back into the development branch, which you also merge by hand. It then prints one fixed result block and tells you to run `/sc:post-release v6.2.0`. Adding `--check` runs only the read-only half, so you can try it a day early on the real repository and nothing is written.

## What it does, step by step

1. **Checks where it is.** It confirms `origin` is your fork (never the public upstream), reads the three branch names (development, staging, release) from the identity file, with the remote always the typed name `origin`, and asks `release.sh state` how far an earlier run got (none, PR open, merged, tagged, or done). A rerun after a crash or after your hand merge therefore picks up where it stopped.
2. **Checks the candidate, writing nothing.** It calls piece 2's read-only `record.sh check`, which says whether the record on the candidate's tracking issue is a go for exactly the commit now on staging (it only finds the candidate when the agent runs under the same GitHub login that opened it, and it refuses an edited record comment). It also checks that the release branch is already inside the candidate (the last release was merged back), that the tag name is free, that the changelog's "Unreleased" part is empty, and that the list of old releases to retire from includes the newest tag.
3. **Opens the release pull request**, waits for its checks to list and finish, and reads its review state. This is the normal path: the pull request has no approval, so the run stops with a plain message naming it ("needs an approval or your bypass: merge it yourself in GitHub with the Merge commit button, then run the command again"). The skill never approves and never uses `--admin`. You merge it, then run the same command again.
4. **Asks you for one go.** After your merge (or after an approval, if one ever exists) it checks the merge has two parents and the same files as the tested commit (a squash or rebase fails this), then shows the commit, a link to the tracking issue (the score is on it; piece 2's check no longer prints the score), the state of the PR's checks, and how many other PRs are open into staging. You reply `go release 6.2.0 at <first 8 characters of the commit>`. The go covers: the merge itself if the PR was approved and you did not merge it, tag, push the tag, create the GitHub release, close the tracking issue and its still-open test issues, open the merge-back pull request and merge it if approved. A vague "yes" does not count.
5. **Merges** as a merge commit pinned to the tested commit, but only when the PR was approved. After your hand merge this step is already done.
6. **Tags** the merge commit with an annotated tag, in the order create, compare, push, prove. Tags are permanent, so the script does it and it is not typed by hand. Right before tagging it checks again that piece 2's record covers the commit actually merged, that the merge has the right shape, and that every check on the PR passed. So a hand merge of an untested, squashed or red pull request cannot be tagged.
7. **Publishes** the GitHub release from the notes file, then opens the merge-back pull request and stops the same way for your hand merge. After you merge it, the next run finishes.
8. **Reports.** It posts the evidence once on the candidate's tracking issue, closes the test issues still open under it (as "not planned", with a note naming the tag), closes the tracking issue with the tag link, prints the result block, and gives the handoff to post-release.

## What it needs

- **Piece 1** (identity file): `.github/branch-roles.conf` and the staging branch do not exist yet, so the first real run waits for piece 1's first slice. The skill reads the names with the one line piece 1 defined, and stops with "add this key" if it is missing.
- **Piece 2** (release-testing): the script `record.sh check` and the record format piece 2 defined. Release does not read the record itself.
- **You (owner), two small things in a separate pull request ("PR C")**: optionally try fetching tags in CI so one test stops being skipped, and edit one sentence in the Coder repository's monitor text. No repository setting changes, and PR C gates nothing.
- **No second approver account.** None is needed: the two rulesets (`protect-master.json`, `protect-integration.json`, which I read) require one approving review and let an admin bypass it by pull request, as PRs 1229 and 1248 did. Stopping for your hand merge is the normal path, not an error.
- Three pull requests into the development branch, each fine on its own: the page and its test, then the skill and its registration, then your small PR C.

## What was cut, and why (every cut can be reversed)

The earlier brainstorm had 7 script commands, 14 stop codes and 7 state words. This design has 4, 8 and 5. In short:

- The owner's go is now a short code typed in your reply (`at <8 characters>`), not a comment the agent posts. If a session dies after the merge, you are asked once more.
- The brainstorm's own record format is gone; piece 2's final one is used, through its one `check` line (commit, version and the tracking issue number; no score).
- The repository merge-settings stop is gone, as you asked: squash, rebase and auto-merge stay on, and the staging branch inherits the same settings. A squash done by hand is therefore caught afterwards, by the two-parent check before the tag, and repaired with a revert pull request (as PR 658 was by PR 662). The skill's own merge only ever runs the merge-commit command.
- The stop "the merge-back touches only the files of the staging fixes" is gone (what lands on the release branch always equals the tested commit). Three of the seven script commands (`merged`, `tagged`, `back`) became a function or a last step. Two state words went because the page reads first (`gh release view`, `gh pr list`) before it creates a release or a pull request.
- Not built, with a named trigger: a hook that blocks banned flags, a dry run that prints the writes, a lock for two sessions, any call into the Coder repository, a plugin copy.

The design's section "Cut or deferred" lists 20 cuts, each with how to reverse it. **CI is not cut.** On your answer, the merge step and the tag step refuse unless every check on the release pull request head passed (a check that was skipped counts as not failed). The release branch has no required status check, so this script stop is the only mechanical CI gate on this path.

## The answers I assumed (you may flip any)

| # | Question | Assumed | If you flip it |
|---|---|---|---|
| Q1 | Is every promotion into the release branch a tagged release? | Yes (you confirmed) | See below |
| Q2 | Second approver, and does the page keep your own `--admin` bypass? | You flipped it: no second approver; you merge both pull requests by hand with your bypass; the skill never uses `--admin` or approves; the page keeps your by-hand line | A named second approver: the skill's own merge becomes the normal path |
| Q3 | Switch off squash, rebase, auto-merge? | You said no: nothing changes (191 merges, no squash on the development branch since 27 Nov) | If you switch them off later: a line in PR C, and the settings stop (about 10 lines) returns |
| Q4 | Fetch tags in CI? | Yes, try it on one PR first | One test keeps being skipped in CI |
| Q5 | Edit the Coder monitor text to "do not merge while red"? | Yes | A repeat of the Coder PR 601 mistake stays possible |
| Q6 | Where does a staging fix's changelog line go? | Under the new version | Under "Unreleased", and the release stops until prep is redone |
| Q7 | Should the Coder monitor follow the tag? | Yes, a Coder change | The gap between merge and tag stays open |
| Q8 | Is the candidate the release-prep PR's merge commit? | Yes; you confirmed the bump and changelog land on the development branch first (piece 2's default is the newest commit on the development branch, its check refuses one with unreleased changelog entries, and its `--commit` option can name the prep merge) | A later commit makes release's changelog check stop, after the whole test cycle |
| Q9 | Make the scratch repository public to rehearse rulesets? | Yes, for the rehearsal | The one-review rule, your bypass and the tag lock are proved only on the first real release |
| Q10 | Keep the retire-list check? | Yes | Drop it and keep the by-hand step unchecked |
| Q11 | Page and test before the skill? | Yes | One pull request, one review, but a problem blocks both |

**What Q1 changes for the team.** Every promotion into the release branch becomes a real release: a version decision, a changelog section, release notes, and a permanent `vX.Y.Z` tag. The habit of promoting without a tag (six times since v6.1.0: PRs 854, 856, 876, 911, 1229, 1248) ends: each promotion needs a version decision and a tag, and a fix after a tag becomes a new patch version. The Coder's main template follows the release branch, so it can still see an untagged commit for the short time between the merge and the tag (Q7 would close that gap).

## Where this design disagrees with piece 2

Piece 2 finished its update at 18:24 UTC on 10 December and its rename (development, no remote role) at 18:45 UTC, and now matches your answers, so the list shrank from fifteen to one. Six of the seven differences I had listed are closed, each checked in piece 2's final text: CI green on the staging head is its own test that cannot be waived (release also has its own `CHECKS` stop); its promotion check now refuses a commit with entries still under "Unreleased" and one that lacks the release branch's history, and it leaves the retire-list check to release (which keeps both); it says release asks you for its own go; it states that open test issues are closed as "not planned" and which call lists them; its "drop a candidate" commands also cover a merge you decided not to tag; and staging has the same approval rule as the development branch, with its promotion and fix pull requests waiting for a person and carrying on after a hand merge, as release does.

The one that remains, in the design's section "Mismatches with piece 2": **who reviews a pull request into the development branch.** Piece 2's question 8 still assumes "a second person" reviews the flow-back pull request, and its section on flow-back says "a second reviewer or the owner's bypass". Your answer is that there is no second person, so piece 2 changes both to "the owner's bypass by hand". Release changes nothing.

## Handoff to post-release

The tag `vX.Y.Z`, annotated, pushed and proved. The merge commit and the version are in the result block, and the tracking issue number is in the tag message (post-release does not call piece 2's check, because no open candidate exists after the tag). Post-release should match the tag exactly (its search by substring could match `v1.4.1` to `v1.4.10`, not checked), and it assumes "the release gate tags the version", which needs a one-line fix.

## Not checked

The second `gh pr create` and `gh release create` being refused (the page reads first, so the design does not depend on it; the rehearsal tries it), that `gh pr checks` lists the checks of a merged pull request, that your bypass works through the Merge commit button on these two pull requests (read in the ruleset files and from how PRs 1229 and 1248 merged, not run), any CI log, and the script's size (my estimate is 220 to 280 lines). Also not run: piece 2's own unverified calls that release depends on (reading the logged-in user with `gh api user`, an unedited comment keeping its edit time, and the call that lists a tracking issue's sub-issues); piece 2's script `record.sh` does not exist yet. The comparison is against piece 2's final design as read on 10 December.
