---
name: sc:release-protocol
description: "Behavioral protocol for /sc:release X.Y.Z: take a tested release candidate from the staging branch to a merged release pull request, an annotated tag, a GitHub release and a merge-back. scripts/release.sh makes every permanent write (the one pinned merge, the tag, the release page, the evidence comment, the issue closes) after reads that prove the record, the ancestry, the prep data, the CI checks and the merge shape. It asks nothing: where a pull request needs a person it waits in the background. Resumable: state says where the last run stopped."
allowed-tools: Read, Write, Bash, Skill
---

# /sc:release protocol

The command has checked `<X.Y.Z>` and the optional `--check`. `<skill base>` is `~/.claude/skills/sc-release-protocol/` (installed) or `.claude/skills/sc-release-protocol/` (project copy); use the installed copy first. `release.sh` prints `CHECK <name> pass|fail|stop code=<CODE> key=value`; a stop ends the run before the next write. Roles come from `git config -f .github/branch-roles.conf --get roles.<role>` (development, staging, release); no branch name is typed here.

Three scripts of other skills are called, installed path first and project path second: `~/.claude/skills/sc-release-testing-protocol/scripts/record.sh` or `.claude/skills/sc-release-testing-protocol/scripts/record.sh` (prints `RECORD ok commit=<sha> version=X.Y.Z parent=<n>`), `~/.claude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh` or `.claude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh`, and `~/.claude/skills/sc-closeout-protocol/scripts/branch-landed.sh` or `.claude/skills/sc-closeout-protocol/scripts/branch-landed.sh`. `release.sh` finds them itself. Every `gh` call except `gh auth status` names `--repo IronbellyOrg/IronClaude`. The skill asks the person nothing and tells no person to type a command.

## Resume: where each state word goes

A rerun always starts at wave 1; the word of `state` says what is left. Every `release.sh` step is safe to rerun.

| Word | Run |
|---|---|
| `NO_PR` | waves 2 to 6. When the state line carries `untagged_merge=<sha8> pr=<n>` (the release merge is on the release branch, no tag exists, staging has moved on and the merge-back is outstanding: the tag can no longer be made), only wave 5; `before` prints a skip |
| `PR_OPEN` | the pr-submit run of wave 2 when the pull request has no pr-submit result yet, then waves 3 to 6. When the state line carries `untagged_merge=<sha8> untagged_pr=<n>`, wave 5 first, then wave 3 |
| `MERGED` | waves 4 to 6 (the pull request is merged: never wait on it) |
| `TAGGED` | wave 4 (`publish`; `tag` prints `already_final`), then waves 5 and 6 |
| `DONE` | wave 4 (`publish` makes a missing release page), then wave 6 |

## Waves

0. **Intake.** `gh auth status`; read the three roles (a missing file or role: stop and say what to add). The script checks `origin` is the fork (stop `ORIGIN`).
1. **State.** `<skill base>/scripts/release.sh state X.Y.Z` prints `word=NO_PR|PR_OPEN|MERGED|TAGGED|DONE`. Only in `NO_PR` or `PR_OPEN` run `release.sh before X.Y.Z` (reads only). With `--check` stop here, print the result block with `status: checked`, write nothing.
2. **Open the release pull request** (`NO_PR`). Run `release.sh open X.Y.Z --kind release`: it prepares a checkout and prints `cd <folder>` and the `/sc:pr-submit --monitor 3 --frozen-head ...` line; run both, then change back to the project folder (a later `open` removes that checkout and stops while you are inside it) and run `open` again. A pull request with no pr-submit result yet gets `/sc:pr-submit --monitor 3 --frozen-head --pr <n>` first, run from your clone switched to the staging branch and equal to the pull request head (in any other checkout pr-submit stops with `pr_head_mismatch`).
3. **Merge** (`PR_OPEN`). Run `release.sh merge X.Y.Z`. When it stops `REVIEW`, say in one line that the release pull request waits for an approval or the release owner's merge, and wait (see Waits). When the wait ends, rerun `release.sh state` and go on from its word: an approval means `merge` runs again, a hand merge means the word is `MERGED`.
4. **Tag and publish** (`MERGED`, `TAGGED`, `DONE`). Run `release.sh tag X.Y.Z` (it reads the title from the release notes), then `release.sh publish X.Y.Z` at once. Both are no-ops when done.
5. **Merge-back** (`TAGGED`; also `NO_PR` or `PR_OPEN` with `untagged_merge=`). Run `release.sh open X.Y.Z --kind back` (the same two commands as wave 2; after the pr-submit run change back to the project folder and run `open` again, also when the merge-back pull request is already open: that run removes the checkout), then `release.sh back X.Y.Z`. When it stops `REVIEW`, say in one line that the merge-back waits for an approval or the release owner's merge, and wait with `release.sh wait X.Y.Z --pr <m>` (`<m>` is the `pr=` of the `open` line). When the wait ends rerun `back`. At the end `release.sh state X.Y.Z` must print `DONE`; with no tag (`untagged_merge=`) the run ends `partial` here.
6. **Close** (`DONE`). Run `release.sh close X.Y.Z` and print the filled result block it prints as the result block.

## Waits

A wait is `release.sh wait X.Y.Z --pr <n>` started in the background (Bash `run_in_background`); the session carries on when it ends. It reads the pull request with `branch-landed.sh` and ends with one `CHECK wait` line: merged, or open and approved (it merges nothing itself). The session never merges by hand either: the rerun of `merge` or `back` makes the pinned merge. A closed or missing pull request, or a branch-landed reason that cannot change, stops the stage, and so do 30 unreadable reads in a row, a pause or time limit setting that is not valid, and `RELEASE_WAIT_MAX_SECONDS` (default 86400); say which pull request. Closing the session leaves nothing half written: the next run starts at `state`.

## Stop codes

| Code | Stops when | Say |
|---|---|---|
| `ORIGIN` | `origin` is not the fork, a remote names the upstream, or a role is missing | the remote or the file to add |
| `RECORD` | `record.sh` refuses, is missing or the version differs | `why=` token; `none` means no open candidate for this login |
| `NOT_ANCESTOR` | the release tip is not an ancestor of the record commit | the release branch holds a commit staging lacks: merge it back into the development branch, promote again and test again, or take it to the owner |
| `PREP` | the tag exists, no release tag is listed, `[Unreleased]` holds entries, the retire list lacks the newest tag, or the notes file is missing, holds a template token or has no title line (`notes_title`) | the release data is not ready: the prep stage (`/sc:release-prep`) must finish first; the tag list and retire data live in the installed-data module `install_retired_data` |
| `REVIEW` | `reviewDecision` is not `APPROVED` | the pull request waits: start the wait of wave 3 or 5 |
| `CHECKS` | CI script missing, failed, pending, empty or for another head | `why=` token; the session reruns when green |
| `PR_SELECT` | not exactly one open, non-draft pull request whose head is the record commit (in the merge-back: the release branch tip), or no matching merged one | name the pull requests found |
| `MERGE_SHAPE` | the merge is not a two-parent merge of the tested head, or a tag peels elsewhere or is not annotated | repair by a revert pull request; never tag |

## Return contract

The result block is printed after everything else the run prints, also after a stop or a failed read. Its `status` is one of four words; the key set of `templates/result.md` is fixed, and no key holds a reason: the reason goes in `next`.

- `complete`: the state is `DONE`, the evidence is posted or the parent issue was already closed, the parent issue is closed, `stop:` is `null` and `next: none`.
- `partial`: the run ended with permanent work done and a step after it failed or cannot be made, never by a stop code: for example the tag can no longer be made because staging moved after a merge whose tag step failed, or a step after the tag failed. `stop:` is `null` and `next:` says what is left.
- `stopped`: a stop code ended the run before the next write, so `stop:` holds the code and `next:` holds the `why=` token and what happens next; or a failed read ended it, so `stop:` is `null` and the reason is in `next:`.
- `checked`: `--check` ended the run after wave 1; `stop:` is `null` and nothing was written.

`next` is `none` only when the status is `complete`; for every other status it says what is left or why the run ended.

## Result keys

`release.sh close` fills the block from reads at `DONE`. After a stop the session fills it by hand from the sources below. Every key of the block has one source, and a key whose read did not run in this run is null, never guessed. Shas are the first 8 characters, except `merge_commit.sha`.

- `status`, `stop` and `next`: the Return contract above.
- `version`: the `<X.Y.Z>` argument.
- `record` (`record.parent` and `record.commit`): `parent=<n>` and `commit=<sha>` of `record.sh check` (on `TAGGED`, `parent=` of the `tag` line).
- `staging_tip`: `git ls-remote origin refs/heads/<staging>`, read before the merge; null in a block `close` fills, because it cannot be read after the merge.
- `release_pr` (`release_pr.number` and `release_pr.head`): `pr=` and `head=` of the `state` line.
- `last_good_pin` and `merge_commit.first_parent`: `git rev-parse <merge>^1`, the release branch tip before the merge.
- `merge_commit`: the merge commit of the release pull request, with the keys below.
- `merge_commit.sha`: the full 40 characters of `git rev-parse <merge>`, because the whole commit id is the one exact name of the merge; every other sha key keeps 8.
- `merge_commit.second_parent`: `git rev-parse <merge>^2`.
- `shape`: the last `CHECK shape` line of `release.sh`.
- `tag` (`tag.name`, `tag.kind` and `tag.peel`): the `CHECK tag pass` line of `release.sh` (`name=`, `kind=`, `peel=`).
- `release_url`: the `url=` of the `CHECK publish` line.
- `merge_back` (`merge_back.pr` and `merge_back.state`): the merge-back pull request of wave 5 and its state (`open`, `merged`, or `not_opened`).
- `coder`: the fixed sentence of the template.

## Failed reads

A `fail` line of `release.sh` (`CHECK <name> fail why=<token>`) is not a stop code and adds none. Print the result block with `stop:` null and the reason in `next:`. The status is `stopped`, or `partial` when the tag is already pushed (the word read was `TAGGED` or `DONE`, or this run pushed it): the merge and the tag are permanent and the next run finishes the rest. A refused merge or push is never retried.

| Read or write | Tell the owner |
|---|---|
| `jq_missing` | `jq` is not installed; it must be installed before the next run |
| `fetch_failed`, `ls_remote_failed`, `gh_failed`, `gh_unreadable` | a read of git or GitHub failed or printed nothing readable; name the token, the network and `gh auth status` are the first things to check; the session reruns |
| `staging_missing`, `release_missing` | the staging or release branch is missing on origin; say which and stop |
| `branch_checked_out_elsewhere`, `checkout_failed`, `inside_checkout`, `local_branch_ahead`, `frozen_head_missing` | the temporary checkout of `open` could not be made or removed; give the token and its `msg=` or `folder=`, nothing was written to the project; `branch_checked_out_elsewhere` carries `folder=` naming the checkout that holds the branch: `open` removes its own clean older leftover itself, so this stop means another checkout holds it, and the owner moves it off the branch (switch the project folder to another branch, or remove a checkout someone else made); an own leftover with uncommitted changes stops `checkout_failed` with `folder=`, and the owner clears it by hand |
| `merge_commit_unreadable`, `tag_commit_unreadable` | a commit that the merge or the tag names cannot be read; the session reruns `state` and reports its word |
| `merge_refused` | the pinned merge was refused; never retried: the pull request waits for the owner's merge by hand in GitHub with the Merge commit button, and the wait or `state` carries on after it |
| `tag_create_failed`, `tag_compare_failed` | the local tag was not made, or its commit could not be read; no push happened; report it, the script never deletes or moves a tag (a tag that names another commit is the `MERGE_SHAPE` stop) |
| `push_failed` | the tag push was refused; never retried; no tag is on the remote; report it and the owner pushes by hand after looking |
| `tag_not_annotated` | the pushed tag is not annotated; report it; the tag stays, repair is led by a person |
| `tag_appeared` | a tag appeared while this run read; the session reruns, `state` then reads `TAGGED` |
| `tag_message_unreadable` | the tag message cannot be read or holds no parent issue number or title; give the tag name and stop |
| `wrong_state` | a subcommand was run in a state it does not serve; the session runs `state` and follows its word |
| `pr_closed`, `wait_unreadable`, `wait_timeout` | the wait ended without a merge: the pull request is closed or missing; or it cannot be read (the `reason=` says why: a lasting `branch-landed.sh` reason, `bad_setting`, or `no_answer` after 30 unreadable reads in a row); or `RELEASE_WAIT_MAX_SECONDS` (default 86400) passed. Name the pull request and stop |
| `release_failed`, `notes_unreadable` | the release page was not made, or the release notes of the tag's commit could not be read; the tag is pushed; report it; `partial`, the session reruns |
| `post_failed`, `evidence_not_read_back` | the evidence comment was not posted, or its marker is not on the parent issue after the post; nothing was closed; report it; `partial`, the session reruns |
| `close_failed` | an issue was not closed (`issue=` says which); report it; `partial`, the session reruns |
| `gh auth status` (wave 0) | not logged in to GitHub; tell the person to log in; nothing was written; status `stopped` |

## Will Do

- Read the state from git and GitHub and resume from its word, never from a file.
- Make every permanent write through `release.sh`, after reads that prove it, and never ask the person to confirm.
- Wait in the background where a pull request needs an approval or the owner's merge.
- Publish the release from the merge commit, settle the merge-back, post the evidence on the parent issue and close it.
- Print the filled result block after everything else the run prints, with the status `complete`, `partial`, `stopped` or `checked`, and the reason in `next` whenever the status is not `complete`.

## Will Not

Approve a pull request; use an administrator merge; open the question pop-up; run `/sc:post-release`; run as a worker or with an unattended switch; merge, tag or push by any command but `release.sh`'s; retry a refused merge; delete or move a tag; touch the Coder bump pull request.
