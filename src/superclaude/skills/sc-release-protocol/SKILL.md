---
name: sc:release-protocol
description: "Behavioral protocol for /sc:release X.Y.Z: take a tested release candidate from the staging branch to a merged release pull request, an annotated tag, a GitHub release and a merge-back. scripts/release.sh makes every permanent write (the one pinned merge, the tag) after reads that prove the record, the ancestry, the prep data, the CI checks and the merge shape; the owner gives one go and merges by hand. Resumable: state says where the last run stopped."
allowed-tools: Read, Write, Bash, Skill
---

# /sc:release protocol

The command has checked `<X.Y.Z>` and the optional `--check`. `<skill base>` is `~/.claude/skills/sc-release-protocol/` (installed) or `.claude/skills/sc-release-protocol/` (project copy); use the installed copy first. `release.sh` prints `CHECK <name> pass|fail|stop code=<CODE> key=value`; a stop ends the run before the next write. Roles come from `git config -f .github/branch-roles.conf --get roles.<role>` (development, staging, release); no branch name is typed here.

Two scripts of other skills are called, installed path first and project path second: `~/.claude/skills/sc-release-testing-protocol/scripts/record.sh` or `.claude/skills/sc-release-testing-protocol/scripts/record.sh` (prints `RECORD ok commit=<sha> version=X.Y.Z parent=<n>`), and `~/.claude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh` or `.claude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh`. Every `gh` call except `gh auth status` names `--repo IronbellyOrg/IronClaude`.

## Resume: where each state word goes

A rerun always starts at wave 1; the word of `state` says what is left. The go is asked again after every restart.

| Word | Run | Skip |
|---|---|---|
| `NO_PR` | waves 2 to 6; but when the state line carries `untagged_merge=<sha8> pr=<n>` (a declined tag: the release merge is on the release branch, no tag of the name exists, staging has moved since, and its merge-back is still outstanding, meaning the release tip is not yet in the development branch; once the merge-back is done the key is gone and a same-version fix-forward is a normal run), only waves 5 and 6: `release.sh before` prints `CHECK before skip ... untagged_merge=<sha8>` and the tag can no longer be made; `release.sh open X.Y.Z --kind back` prints `CHECK open_merged_by_version` for that merge | none |
| `PR_OPEN` | wave 2 (read the review; `REVIEW` stops here), then 3 to 6; but when the state line carries `untagged_merge=<sha8> untagged_pr=<n>` (an untagged release merge of this version whose merge-back is still outstanding, with a new release pull request already open), run wave 5 first and skip `before`: it prints `CHECK before skip state=PR_OPEN untagged_merge=<sha8>` (the record check would stop `head_moved`), `open --kind back` prints `CHECK open_merged_by_version`, then go on with wave 2 | none |
| `MERGED` | wave 4 with the resumed go (the run asks the go again; a decline of the tag ends `partial`, see Declined or unanswered go), then 5 and 6 | waves 2 and 3: the pull request is merged, never stop `REVIEW` for it |
| `TAGGED` | wave 4 publish from the tag message (the tag step prints `already_final ... parent=<n>`, with `CHECK tagged_resume` when staging moved); the resumed go and the release title are built from the tag message, never from `record.sh check` and never from the notes, so there is no `PREP` stop on this path; then 5 and 6 | waves 2 and 3 |
| `DONE` | wave 6, after the `gh release view` line of wave 4 (if the release is missing, wave 4's `gh release create` line comes first); the run asks the go again first, built from the tag message, and closes nothing without it | waves 2, 3 and 5, and the tag step (`open --kind back` fails with `why=wrong_state` in `DONE`) |

## Waves

0. **Intake.** `gh auth status`; read the three roles (a missing file or role: stop and say what to add). The script checks `origin` is the fork (stop `ORIGIN`).
1. **State.** `<skill base>/scripts/release.sh state X.Y.Z` prints `word=NO_PR|PR_OPEN|MERGED|TAGGED|DONE`. Only in `NO_PR` or `PR_OPEN` run `release.sh before X.Y.Z` (reads only; with `untagged_merge=` on the state line, in `NO_PR` or `PR_OPEN`, it prints a skip and the run does wave 5 first). With `--check` stop here, print the result block with `status: checked`, write nothing.
2. **Open the pull request, ask for the go.** From `NO_PR` run `release.sh open X.Y.Z --kind release`: it prepares a checkout and prints `cd <folder>` and the `/sc:pr-submit --monitor 3 --frozen-head ...` line; run both, then change back to the project folder (a later `open` removes that checkout and stops while you are inside it) and run `open` again. A pull request with no pr-submit result gets `/sc:pr-submit --monitor 3 --frozen-head --pr <n>` first, run from your clone switched to the staging branch and equal to the pull request head (in any other checkout pr-submit stops with `pr_head_mismatch`). In `PR_OPEN` read the review: `gh pr view <n> --repo IronbellyOrg/IronClaude --json url,headRefOid,reviewDecision,latestReviews,statusCheckRollup`. Not approved (the normal case): stop `REVIEW` with the hand-off below.
3. **Merge.** After the go, `release.sh merge X.Y.Z --go <sha8>` (an approved pull request only). After a hand merge this wave is done.
4. **Tag and publish.** After the go (a resumed run asks again), `release.sh tag X.Y.Z --go <sha8> --title "$(cat <title-file>)"`, then the notes from the merge commit, not the working tree:
   ```
   git show <merge-sha>:docs/releases/vX.Y.Z.md > <notes-file>
   gh release view vX.Y.Z --repo IronbellyOrg/IronClaude
   gh release create vX.Y.Z --repo IronbellyOrg/IronClaude --verify-tag --title "vX.Y.Z - $(cat <title-file>)" --notes-file <notes-file>
   ```
   `<notes-file>` and `<title-file>` live in the private `<work-dir>` that "The go" makes; an existing release (the `view` succeeds) ends the step. A declined tag skips the tag and the publish: go to wave 5 and see Declined or unanswered go.
5. **Merge-back** (in `TAGGED`; in `MERGED` after a declined tag; after a declined tag whose merge-back is still outstanding when staging has moved: `state` prints `untagged_merge=` on its `NO_PR` or `PR_OPEN` line; in `DONE` go to wave 6). `release.sh open X.Y.Z --kind back` (same two commands as wave 2, head the release branch, base the development branch; after the pr-submit run change back to the project folder and run `release.sh open X.Y.Z --kind back` again before the merge, also when the merge-back pull request is already open: that run removes the checkout, which `open` can no longer do once the state is `DONE`), then:
   ```
   gh pr view <m> --repo IronbellyOrg/IronClaude --json url,headRefOid,reviewDecision,latestReviews,statusCheckRollup
   bash <poll-ci-checks.sh> --pr <m> --repo IronbellyOrg/IronClaude
   gh pr merge <m> --repo IronbellyOrg/IronClaude --merge --match-head-commit <head-sha>
   ```
   Read the CI checks before the merge (`<poll-ci-checks.sh>` is the installed copy first, the project copy second, the two paths of the cross-skill scripts above): stop `CHECKS` unless it prints state `clean`, at least one check, and a `head_sha` equal to the head of the merge-back pull request.
   Merge only an approved pull request; otherwise stop `REVIEW` for it. Then `release.sh state X.Y.Z` must print `DONE`. In `MERGED` after a declined tag there is no tag, so `state` still prints `MERGED` after the merge-back: read the merge-back result from `gh pr view <m> --repo IronbellyOrg/IronClaude --json state`, and `open --kind back` skips with `merge_back_done` (`CHECK open skip why=merge_back_done`) when it is already done. No consent covers the merge-back merge after a declined tag (see Declined or unanswered go). Then skip wave 6's closes: with no tag the parent issue stays open.
6. **Report.** Skipped after a declined tag (the parent issue stays open). Read the parent issue (`gh issue view <parent> --repo IronbellyOrg/IronClaude --json author,state,comments`); if it is closed, post nothing. When the run started in `DONE` (the word wave 1 read) ask the go first (see The go): the closes are on its list even when no merge or tag is left, so without it post no evidence and close nothing, and end `stopped` with `next:` saying the go is awaited for the closes; a run that got the go in wave 4 already has it, and the `DONE` that wave 5 ends on does not ask again; when the parent issue is closed and no row issue is open there is nothing left to ask and the run is `complete`. The parent number is `parent=<n>` of `record.sh check`, or `(parent issue #<n>)` at the end of the tag message (`git cat-file -p vX.Y.Z`). The evidence is the filled result block written to `<evidence-file>`, which is `.dev/issues/<parent>/release-evidence-vX.Y.Z.md` (stub first: copy the template, fill every placeholder, write the file, then print and post it). Its status is the one the run will have if the closes below succeed, said in a line `status as posted: complete` before the marker; a run that ends `partial` or `stopped` posts no evidence comment, so a later run that does complete finds no marker and posts. Post it as one comment ending with `<!-- sc:release evidence vX.Y.Z -->` only when no comment by the parent issue's author holds that marker, then:
   ```
   gh issue comment <parent> --repo IronbellyOrg/IronClaude --body-file <evidence-file>
   gh issue view <parent> --repo IronbellyOrg/IronClaude --json comments
   gh api repos/IronbellyOrg/IronClaude/issues/<parent>/sub_issues --paginate
   gh issue close <n> --repo IronbellyOrg/IronClaude --reason "not planned" --comment "left open when vX.Y.Z was released (tag vX.Y.Z)"
   gh issue close <parent> --repo IronbellyOrg/IronClaude --comment "Released as vX.Y.Z: <tag link>"
   ```
   After the post, read the parent issue again (the second `gh issue view` line) and confirm the evidence marker is there before any close; if it is not, stop, say so and close nothing. Close the open row issues first, the parent last. Print the filled `<skill base>/templates/result.md` as the result block, also after a stop; its `next` is `/sc:post-release vX.Y.Z` only when the status is `complete` (see Return contract). When the run needs the owner (the go prompt or a REVIEW hand-off), the result block comes first and one `DECISION NEEDED:` line follows it as the last line of the chat message; the go prompt keeps its own last line. This skill does not run post-release.

## The go

One go, asked in chat once the pull request is approved or merged by hand, built from `record.sh check` (a resumed run: `--head <M^2>`, the merge commit in place of the review state):

```
Release X.Y.Z at <sha8>. Record commit <sha8>, parent issue <parent issue URL>.
Review: <state>, approved by <who>. Checks: <state>. pr-submit: <status, verified findings, run log path> or "pr-submit result not in this session".
Open pull requests into the staging branch: <n>.
Tag and release title: vX.Y.Z - <short description>
The go covers: merge the release pull request at <sha8> (already done after a hand merge), tag vX.Y.Z on its merge commit, push the tag, create the GitHub release, close the parent issue and its open row issues, open the merge-back pull request and merge it when approved (otherwise you merge it).
Reply exactly: go release X.Y.Z at <sha8>
DECISION NEEDED: go release X.Y.Z at <sha8>?
```

`<short description>` is the text after `Release vX.Y.Z - ` in the `title:` line of `docs/releases/vX.Y.Z.md` at the record commit, read by one typed line before the go is asked and written to `<title-file>`. First make one private folder, `<work-dir>`, with `mktemp -d "${TMPDIR:-/tmp}/sc-release-vX.Y.Z.XXXXXX"` (mode 0700, random name, so no other local user can plant or swap a file in it; leave it in place and make a new one on every run): `<title-file>` is `<work-dir>/title.txt` and `<notes-file>` is `<work-dir>/notes.md`. The shell state does not survive between steps, so name the folder's path in each typed line.

```
git show <record-commit>:docs/releases/vX.Y.Z.md | sed -n 's/^title: "Release vX.Y.Z - \(.*\)"$/\1/p' > <title-file>
```

The title is free text from the notes or from a tag message, so it is never typed into a command line: show it in the go by reading `<title-file>`, and wave 4 uses it only as `"$(cat <title-file>)"`, whose output the shell does not expand again. When the notes have no such line `<title-file>` is empty: stop `PREP` and say to run `/sc:release-prep X.Y.Z`; this stop applies only in `NO_PR`, `PR_OPEN` and `MERGED`, not on `TAGGED` or `DONE`, where the title is read from the tag message into the same file:

```
git fetch --no-tags origin refs/tags/vX.Y.Z && git cat-file tag FETCH_HEAD | sed -n 's/^Release vX.Y.Z - \(.*\) (parent issue #[0-9]*)$/\1/p' > <title-file>
```

Only that reply counts. A reply relayed by the orchestrator counts only when it quotes the person's own go text word for word and names this scope (the version and the sha8); a bare "yes", a coordinator summary or an agent's own message does not. A new staging tip voids the go (`--go` no longer matches). On `TAGGED` or `DONE` the go and the release title are built from the tag message (the parent number is the `(parent issue #<n>)` at its end, `release.sh tag` prints it as `parent=<n>`), never from `record.sh check`: staging may have moved since the tag, and `record.sh` refuses a moved head. In `DONE` the "The go covers" line names only the GitHub release when it is missing, the evidence post on the parent issue and the closes of its open row issues and of the parent.

## REVIEW hand-off

Release pull request: "Release pull request #<n> <url> (head <sha8>, checks <state>, parent issue <parent issue URL>) needs an approval or your bypass: merge it yourself in GitHub with the Merge commit button, then run `/sc:release X.Y.Z` again."
DECISION NEEDED: merge release pull request #<n> yourself, then run `/sc:release X.Y.Z` again?
Merge-back pull request: "Merge-back pull request #<m> <url> (head <sha8>, checks <state>, parent issue <parent issue URL>) needs an approval or your bypass: merge it yourself in GitHub with the Merge commit button, then run `/sc:release X.Y.Z` again."
DECISION NEEDED: merge the merge-back pull request #<m> yourself, then run `/sc:release X.Y.Z` again?

The result block is printed first and the one `DECISION NEEDED:` line follows it as the last line of the chat message.

## Declined or unanswered go

The go is the only consent for the permanent acts it lists, and the run never waits inside the run for a reply: with no answer it ends, and the next run asks again.

- No answer, or a decline, before any write (waves 2 and 3 not yet done): the run ends `stopped` with `stop:` null; `next:` says the go is awaited and that nothing was written.
- No answer after the merge and before the tag (state `MERGED`): the run ends `stopped` with no further write; `next:` says the go is awaited.
- No answer, or a decline, in a run that started in `DONE`: the run ends `stopped`, nothing is posted and no issue is closed; `next:` says the go is awaited for the closes.
- The owner declines the tag after a valid merge: skip the tag and the publish, run wave 5 and print `partial` (see Return contract).
- After a declined tag no consent covers the merge-back merge: wave 5 prints the `open X.Y.Z --kind back` hand-off and the owner merges it by hand, or the owner gives a separate scoped line `go merge-back X.Y.Z at <sha8>`, which alone allows the one typed merge-back merge.

## Stop codes

| Code | Stops when | Say |
|---|---|---|
| `ORIGIN` | `origin` is not the fork, a remote names the upstream, or a role is missing | the remote or the file to add |
| `RECORD` | `record.sh` refuses, is missing, the version differs or `--go` is not a prefix of its commit | `why=` token; `none` means no open candidate for this login |
| `NOT_ANCESTOR` | the release tip is not an ancestor of the record commit | the release branch holds a commit staging lacks: merge it back into the development branch, promote again and test again, or take it to the owner |
| `PREP` | the tag exists, no release tag is listed, `[Unreleased]` holds entries, the retire list lacks the newest tag, or the notes file is missing or holds a template token | run `/sc:release-prep X.Y.Z`; the tag list and retire data live in the installed-data module `install_retired_data` |
| `REVIEW` | `reviewDecision` is not `APPROVED` | the hand-off above |
| `CHECKS` | CI script missing, failed, pending, empty or for another head | `why=` token; rerun when green |
| `PR_SELECT` | not exactly one open, non-draft pull request whose head is the record commit, or no matching merged one | name the pull requests found |
| `MERGE_SHAPE` | the merge is not a two-parent merge of the tested head, or a tag peels elsewhere or is not annotated | repair by a revert pull request; never tag |

## Return contract

The result block is printed after everything else the run prints, also after a stop or a failed read; the one exception is the `DECISION NEEDED:` line of an owner hand-off, which follows it as the last line of the chat message. Its `status` is one of four words; the key set of `templates/result.md` is fixed, and no key holds a reason: the reason goes in `next`.

- `complete`: the state is `DONE`, the evidence is posted or the parent issue was already closed, the parent issue is closed, `stop:` is `null` and `next: /sc:post-release vX.Y.Z`.
- `partial`: the run ended with permanent work done and a recovery left, never by a stop code: the owner declined the tag after a valid merge, or a step after the tag failed or is left for the owner. `stop:` is `null` and `next:` says what is left. With no tag the parent issue stays open, `candidate_open` of release-testing refuses the next candidate until the owner drops it or a later run tags it, and a later tag is possible only while staging has not moved (once it moves `state` prints `NO_PR`; the merge-back still runs while it is outstanding, because `open --kind back` finds the untagged release merge by its version).
- `stopped`: a stop code ended the run before the next write, so `stop:` holds the code and `next:` holds the `why=` token and what to do; or a failed read or an unanswered go ended it, so `stop:` is `null` and the reason in `next:`.
- `checked`: `--check` ended the run after wave 1; `stop:` is `null` and nothing was written.

`next` is the post-release line only when the status is `complete`; for every other status it says what is left or why the run ended.

## Result keys

Every key of the block has one source, and a key whose read did not run in this run is null, never guessed. Copy the template, fill every placeholder, write the block to the evidence file first (stub first), then print and post it. Shas are the first 8 characters, except `merge_commit.sha`.

- `status`, `stop` and `next`: the Return contract above.
- `version`: the `<X.Y.Z>` argument.
- `record` (`record.parent` and `record.commit`): `parent=<n>` and `commit=<sha>` of `record.sh check` (on `TAGGED`, `parent=` of the `tag` line).
- `staging_tip`: `git ls-remote origin refs/heads/<staging>`, read before the merge.
- `release_pr` (`release_pr.number` and `release_pr.head`): `pr=` and `head=` of the `state` line.
- `last_good_pin` and `merge_commit.first_parent`: `git rev-parse <merge>^1`, the release branch tip before the merge.
- `merge_commit`: the merge commit of the release pull request, with the keys below.
- `merge_commit.sha`: the full 40 characters of `git rev-parse <merge>`, because the hand-off to post-release reads it; every other sha key keeps 8.
- `merge_commit.second_parent`: `git rev-parse <merge>^2`.
- `shape`: the last `CHECK shape` line of `release.sh`.
- `tag` (`tag.name`, `tag.kind` and `tag.peel`): the `CHECK tag pass` line of `release.sh` (`name=`, `kind=`, `peel=`).
- `release_url`: the URL that the release page read or create prints.
- `merge_back` (`merge_back.pr` and `merge_back.state`): the merge-back pull request of wave 5 and its state (`open`, `merged`, or `not_opened`).
- `coder`: the fixed sentence of the template.

## Failed reads

A `fail` line of `release.sh` (`CHECK <name> fail why=<token>`) or a failed typed `gh` or `git` line is not a stop code and adds none. Print the result block with `stop:` null and the reason in `next:`. The status is `stopped`, or `partial` when the tag is already pushed (the word read was `TAGGED` or `DONE`, or this run pushed it): the merge and the tag are permanent and a rerun finishes the rest. A refused merge or push is never retried. Two rows end in an existing stop code instead (the CI poll before the merge-back stops `CHECKS`, the missing notes title stops `PREP`): they end `stopped` with that code in `stop:`.

| Read or write | Tell the owner |
|---|---|
| `jq_missing` | `jq` is not installed; install it and run `/sc:release X.Y.Z` again |
| `fetch_failed`, `ls_remote_failed`, `gh_failed`, `gh_unreadable` | a read of git or GitHub failed or printed nothing readable; name the token, check the network and `gh auth status`, run again |
| `staging_missing`, `release_missing` | the staging or release branch is missing on origin; say which and stop |
| `branch_checked_out_elsewhere`, `checkout_failed`, `inside_checkout`, `local_branch_ahead`, `frozen_head_missing` | the temporary checkout of `open` could not be made or removed; give the token and its `msg=` or `folder=`, nothing was written to the project; `branch_checked_out_elsewhere` carries `folder=` naming the checkout that holds the branch: `open` removes its own clean older leftover itself, so this stop means another checkout holds it, and the owner moves it off the branch (switch the project folder to another branch, or remove a checkout someone else made); an own leftover with uncommitted changes stops `checkout_failed` with `folder=`, and the owner clears it by hand |
| `merge_commit_unreadable`, `tag_commit_unreadable` | a commit that the merge or the tag names cannot be read; run `release.sh state X.Y.Z` and report its word |
| `merge_refused` | the pinned merge was refused; never retried: the owner merges it by hand in GitHub with the Merge commit button, then runs the command again |
| `tag_create_failed`, `tag_compare_failed` | the local tag was not made, or its commit could not be read; no push happened; report it, the script never deletes or moves a tag (a tag that names another commit is the `MERGE_SHAPE` stop) |
| `push_failed` | the tag push was refused; never retried; no tag is on the remote; report it and the owner pushes by hand after looking |
| `tag_not_annotated` | the pushed tag is not annotated; report it; the tag stays, repair is led by a person |
| `tag_appeared` | a tag appeared while this run read; run `/sc:release X.Y.Z` again, `state` then reads `TAGGED` |
| `tag_message_unreadable` | the tag message cannot be read or holds no parent issue number; give the tag name and stop |
| `wrong_state` | `open` was run in a state it does not serve; run `state` and follow its word |
| `gh auth status` (wave 0) | not logged in; say `gh auth login`; nothing was written; status `stopped` |
| the merge-back pull request read (wave 5) | the read failed; report it; `partial`, rerun `/sc:release X.Y.Z` |
| the merge-back merge (wave 5) | refused; never retried; the owner merges it by hand in GitHub, then runs the command again; `partial` |
| `gh release view` and `gh release create` (wave 4) | the release page was not read or made; the tag is pushed; report it; `partial`, rerun `/sc:release X.Y.Z` (state `TAGGED`) |
| `gh issue view` and `gh issue comment` (wave 6) | the parent issue was not read or the evidence was not posted; close nothing; report it; `partial`, rerun |
| `gh issue close` (wave 6) | an issue was not closed; report which; `partial`, rerun |
| the `sub_issues` read (wave 6) | the open row issues cannot be listed; close nothing; report it; `partial`, rerun |
| the CI poll before the merge-back (wave 5) | the poll is missing, failed or not clean; stop `CHECKS` and say the token |
| the evidence read-back (wave 6) | the evidence marker is not on the parent issue after the post; close nothing; report it; `partial` |
| the missing notes title (wave 4) | the notes file holds no `title:` line; stop `PREP` and say to run `/sc:release-prep X.Y.Z` (not on `TAGGED`) |

## Will Do

- Read the state from git and GitHub and resume from its word, never from a file.
- Print one go prompt and accept only its exact reply, or a relayed reply that quotes it.
- Make every permanent write through `release.sh` or the one typed merge-back merge, after reads that prove it.
- Publish the release from the merge commit, open and settle the merge-back, post the evidence on the parent issue and close it.
- Print the filled result block after everything else the run prints, with the status `complete`, `partial`, `stopped` or `checked`, and the reason in `next` whenever the status is not `complete`; only the one `DECISION NEEDED:` line of an owner hand-off follows it.

## Will Not

Approve a pull request; use an administrator merge; open the question pop-up; run `/sc:post-release`; run as a worker or with an unattended switch; merge, tag or push by any command but `release.sh`'s and the one typed merge-back line; retry a refused merge; delete or move a tag; touch the Coder bump pull request.
