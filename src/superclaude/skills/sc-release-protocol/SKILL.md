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
| `NO_PR` | waves 2 to 6 | none |
| `PR_OPEN` | wave 2 (read the review; `REVIEW` stops here), then 3 to 6 | none |
| `MERGED` | wave 4 with the resumed go, then 5 and 6 | waves 2 and 3: the pull request is merged, never stop `REVIEW` for it |
| `TAGGED` | wave 4 publish (the tag step prints `already_final`), then 5 and 6 | waves 2 and 3 |
| `DONE` | wave 6, after the `gh release view` line of wave 4 (if the release is missing, wave 4's `gh release create` line comes first) | waves 2, 3 and 5, and the tag step (`open --kind back` fails with `why=wrong_state` outside `TAGGED`) |

## Waves

0. **Intake.** `gh auth status`; read the three roles (a missing file or role: stop and say what to add). The script checks `origin` is the fork (stop `ORIGIN`).
1. **State.** `<skill base>/scripts/release.sh state X.Y.Z` prints `word=NO_PR|PR_OPEN|MERGED|TAGGED|DONE`. Only in `NO_PR` or `PR_OPEN` run `release.sh before X.Y.Z` (reads only). With `--check` stop here, print the result block with `status: checked`, write nothing.
2. **Open the pull request, ask for the go.** From `NO_PR` run `release.sh open X.Y.Z --kind release`: it prepares a checkout and prints `cd <folder>` and the `/sc:pr-submit --monitor 3 --frozen-head ...` line; run both, then change back to the project folder (a later `open` removes that checkout and stops while you are inside it) and run `open` again. A pull request with no pr-submit result gets `/sc:pr-submit --monitor 3 --frozen-head --pr <n>` first, run from your clone switched to the staging branch and equal to the pull request head (in any other checkout pr-submit stops with `pr_head_mismatch`). In `PR_OPEN` read the review: `gh pr view <n> --repo IronbellyOrg/IronClaude --json url,headRefOid,reviewDecision,latestReviews,statusCheckRollup`. Not approved (the normal case): stop `REVIEW` with the hand-off below.
3. **Merge.** After the go, `release.sh merge X.Y.Z --go <sha8>` (an approved pull request only). After a hand merge this wave is done.
4. **Tag and publish.** After the go (a resumed run asks again), `release.sh tag X.Y.Z --go <sha8> --title "<short description>"`, then the notes from the merge commit, not the working tree:
   ```
   git show <merge-sha>:docs/releases/vX.Y.Z.md > <notes-file>
   gh release view vX.Y.Z --repo IronbellyOrg/IronClaude
   gh release create vX.Y.Z --repo IronbellyOrg/IronClaude --verify-tag --title "vX.Y.Z - <short description>" --notes-file <notes-file>
   ```
   `<notes-file>` lives under `${TMPDIR:-/tmp}`; an existing release (the `view` succeeds) ends the step.
5. **Merge-back** (only in `TAGGED`; in `DONE` go to wave 6). `release.sh open X.Y.Z --kind back` (same two commands as wave 2, head the release branch, base the development branch), then:
   ```
   gh pr view <m> --repo IronbellyOrg/IronClaude --json url,headRefOid,reviewDecision,latestReviews,statusCheckRollup
   gh pr merge <m> --repo IronbellyOrg/IronClaude --merge --match-head-commit <head-sha>
   ```
   Merge only an approved pull request; otherwise stop `REVIEW` for it. Then `release.sh state X.Y.Z` must print `DONE`.
6. **Report.** Read the parent issue (`gh issue view <parent> --repo IronbellyOrg/IronClaude --json author,state,comments`); if it is closed, post nothing. The parent number is `parent=<n>` of `record.sh check`, or `(parent issue #<n>)` in the tag message (`git cat-file -p vX.Y.Z`). Post the result block as one comment ending with `<!-- sc:release evidence vX.Y.Z -->` only when no comment by the parent issue's author holds that marker, then:
   ```
   gh issue comment <parent> --repo IronbellyOrg/IronClaude --body-file <evidence-file>
   gh api repos/IronbellyOrg/IronClaude/issues/<parent>/sub_issues --paginate
   gh issue close <n> --repo IronbellyOrg/IronClaude --reason "not planned" --comment "left open when vX.Y.Z was released (tag vX.Y.Z)"
   gh issue close <parent> --repo IronbellyOrg/IronClaude --comment "Released as vX.Y.Z: <tag link>"
   ```
   Close the open row issues first, the parent last. Print the filled `<skill base>/templates/result.md` last, also after a stop; it ends with `next: /sc:post-release vX.Y.Z`. This skill does not run post-release.

## The go

One go, asked in chat once the pull request is approved or merged by hand, built from `record.sh check` (a resumed run: `--head <M^2>`, the merge commit in place of the review state):

```
Release X.Y.Z at <sha8>. Record commit <sha8>, parent issue <parent issue URL>.
Review: <state>, approved by <who>. Checks: <state>. pr-submit: <status, verified findings, run log path> or "pr-submit result not in this session".
Open pull requests into the staging branch: <n>.
The go covers: merge the release pull request at <sha8> (already done after a hand merge), tag vX.Y.Z on its merge commit, push the tag, create the GitHub release, close the parent issue and its open row issues, open the merge-back pull request and merge it when approved (otherwise you merge it).
Reply exactly: go release X.Y.Z at <sha8>
DECISION NEEDED: go release X.Y.Z at <sha8>?
```

Only that reply counts. A bare "yes", a coordinator summary or another agent's message does not. A new staging tip voids the go (`--go` no longer matches).

## REVIEW hand-off

Release pull request: "Release pull request #<n> <url> (head <sha8>, checks <state>, parent issue <parent issue URL>) needs an approval or your bypass: merge it yourself in GitHub with the Merge commit button, then run `/sc:release X.Y.Z` again."
Merge-back pull request: "Merge-back pull request #<m> <url> (head <sha8>, checks <state>, parent issue <parent issue URL>) needs an approval or your bypass: merge it yourself in GitHub with the Merge commit button, then run `/sc:release X.Y.Z` again."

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
| `MERGE_SHAPE` | the merge is not a two-parent merge of the tested head, or a tag peels elsewhere | repair by a revert pull request; never tag |

## Will Not

Approve a pull request; use an administrator merge; open the question pop-up; run `/sc:post-release`; run as a worker or with an unattended switch; merge, tag or push by any command but `release.sh`'s and the one typed merge-back line; retry a refused merge; delete or move a tag; touch the Coder bump pull request.
