# Release Procedure

This is how a maintainer cuts an IronClaude release: the version bump, the release notes, the record of a tested candidate, the checks before the merge, the tag, the GitHub release and the docs update that release prep runs before its pull request opens; `/sc:post-release` stays only as the repair after the tag. For the whole agent path, run `/sc:release-pipeline` without arguments in your own session. It makes the prep checkout, waits for the prep merge before testing, then runs release and follows the Coder pin through merge. Repeat the same command to resume. You can still run `/sc:release-prep X.Y.Z`, `/sc:release-testing` and `/sc:release X.Y.Z` separately or follow the manual steps below. The CI workflows run on pushes and pull requests to the release and development branches, never on tags (`.github/workflows/test.yml:3-7`).

The procedure generalizes the one used for v5.0.0 (`.dev/releases/current/v5.0.0/DECISIONS.md`, decisions 7.1 to 7.7 and T1). Its old numbered gate was replaced by the reads in Step 3 and by the record that release testing writes. The changelog rules it relies on are in `src/superclaude/rules/core/changelog_maintenance.md` (installed as a rule file).

In the commands below, replace `X.Y.Z` with the version you are releasing, for example `5.1.0`. The three branch roles are `<development>` (where ordinary pull requests land), `<staging>` (the tested candidate, the head of the release pull request) and `<release>` (what is tagged). Read each name with `git config -f .github/branch-roles.conf --get roles.<role>`.

## Contents

1. [What a release is here](#what-a-release-is-here)
2. [Step 1: Choose the version](#step-1-choose-the-version)
3. [Step 2: Prepare the release in development](#step-2-prepare-the-release-in-development)
4. [Step 3: Check the candidate before the merge](#step-3-check-the-candidate-before-the-merge)
5. [Step 4: Open the release PR, merge, tag and publish](#step-4-open-the-release-pr-merge-tag-and-publish)
6. [Step 5: Merge the release branch back into the development branch](#step-5-merge-the-release-branch-back-into-the-development-branch)
7. [Step 6: Post-release follow-through](#step-6-post-release-follow-through)
8. [Sources](#sources)

## What a release is here

- IronClaude is not published to PyPI. Users install from git with `pipx install git+https://github.com/IronbellyOrg/IronClaude`, then `superclaude install` (`scripts/README.md:5`).
- An unpinned `pipx install git+https://github.com/IronbellyOrg/IronClaude` follows the default branch; a tagged install uses `@vX.Y.Z`. A release is a version number, a changelog section, a release-notes file, the docs update of that version, an annotated tag and a GitHub release on the fork.
- `<release>` and `<development>` take pull requests only: the server refuses direct pushes, force pushes and deletion, and release tags (`v*`) cannot be deleted, rewritten or moved (see [Branch Protection](branch-protection.md)). Ordinary PRs target `<development>`. A person promotes a tested batch with a release PR from `<staging>` to `<release>`, merged as a merge commit, and the annotated tag goes on that merge commit. `<release>` is then merged back into `<development>` by pull request. Creating a new tag stays open: Step 4 creates it, on the merge commit of the release PR.
- Every pull request into `<release>`, `<staging>` or `<development>` also needs one approving review before it can merge (code-owner review where it changes `.github/issue-watch-approvers/` or `.github/CODEOWNERS`), and a push to the pull request voids earlier approvals. The author cannot approve their own pull request, so each of the three pull requests of a release (release-prep, release, merge-back) needs a second reviewer, or the release owner's hand merge in GitHub with the bypass of the review rule, which is the normal path (Step 4). The command-line `--admin` merge is the release owner's alone and the procedure never types it. See [Branch Protection](branch-protection.md).
- Every `gh` command carries `--repo IronbellyOrg/IronClaude`. This repository is a fork, and without `--repo` the GitHub CLI targets the upstream parent.

## Step 1: Choose the version

`/sc:release-prep` with no version picks the version and prints why (`release_prep.py propose` does the same by hand). It reads the commands, skills and agents shipped at the newest release tag and at the development tip, and the `###` headings under `## [Unreleased]`. Every such heading starts with one of five labels: `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`; the script names a heading that has none and picks no version while one exists. The rule is the one in `changelog_maintenance.md`:

| Part | Given when |
|---|---|
| X | Something users type or set up stops working: a removed or renamed slash command, a removed skill users type (a skill folder whose name does not end in `-protocol`), a removed or renamed command-line group or flag, a removed MCP server, or a `Breaking:` heading. Or the release is large: 20 or more headings under `[Unreleased]` that do not start with `Fixed`. |
| Y | Anything added (command, skill, agent, command-line group, flag, hook); any `New:` or `Changed:` heading; any removal users do not type (an agent, a protocol skill), under `Removed:`. |
| Z | Only `Fixed:` headings and no added or removed command, skill or agent. |

The script reads names of commands, skills and agents, so a removed command-line group, flag or MCP server reaches X through its `Breaking:` heading. Numbers do not roll over: 6.9.0 is followed by 6.10.0. A version typed after `/sc:release-prep` still works and must be above the newest release tag.

A removed command, flag, core file or MCP server is a breaking change. That is why the release after 4.3.5 became 5.0.0 (decision 7.1).

## Step 2: Prepare the release in development

Run `/sc:release-prep X.Y.Z`, or follow the items by hand. A release takes three PRs. The release-prep PR goes into `<development>` and carries the version bump, the changelog cut, the release notes and the docs update, as a second commit. The release PR goes from `<staging>` to `<release>` and carries nothing new: it only promotes what `<staging>` already holds, the commit that release testing recorded a go for. The merge-back PR goes from `<release>` into `<development>`. Items 2 to 5 are done on a branch cut from `origin/<development>`.

1. **Precondition: the previous release is merged back.** `<release>` must already be an ancestor of `<development>`:

   ```bash
   git fetch origin <release> <development> --tags
   git merge-base --is-ancestor origin/<release> origin/<development>
   ```

   Exit code 0 means go on. Exit code 1 means the previous release was not merged back into `<development>`: do Step 5 first, with this check as its proof.
2. **Version.** Set the same version in three places that must agree (`release_prep.py check` looks at them):
   - `version = "X.Y.Z"` in `pyproject.toml`
   - `__version__ = "X.Y.Z"` in `src/superclaude/__init__.py`
   - `uv run superclaude --version` then prints `SuperClaude, version X.Y.Z`
3. **Changelog cut.** In `CHANGELOG.md`, move every entry under `## [Unreleased]` into a new `## [X.Y.Z] - YYYY-MM-DD` section directly below it, and leave `## [Unreleased]` empty above it. Add a link to the release notes in the new section, as the 5.0.0 section does.
4. **Release notes.** Write `docs/releases/vX.Y.Z.md`, starting from the template `~/.claude/templates/workflow/changelog_template.md` (in a dev checkout the project copy `.claude/templates/workflow/changelog_template.md` also works). The file is tracked and is the body of the GitHub release (decision 7.3). Do not save release notes under `.claude/`: that folder is git-ignored. A detailed notes file is required for every major or minor version, for breaking changes and for 10 or more changed files (`changelog_maintenance.md:88-96`).
5. **Retire data.** `superclaude install` and `superclaude update` remove the commands, skills and agents an earlier release shipped and this one does not, but only files whose SHA-256 matches the shipped file. The list is generated, not edited by hand. Regenerate it from the previous release's tag and commit the result:

   ```bash
   git fetch --tags
   uv run python scripts/gen_retired_install_data.py --tag vPREVIOUS   # add --tag for every older release still worth retiring from
   uv run python scripts/gen_retired_install_data.py --tag vPREVIOUS --check
   ```

   The script writes `src/superclaude/cli/install_retired_data.py` (`scripts/gen_retired_install_data.py:1-27`). It reads names and file hashes with `git ls-tree` and `git cat-file` against each tag and compares them with the files git tracks in the working tree, so an untracked leftover hides nothing, and a new command or skill counts as shipped only once it is staged. A workspace that skips a release only keeps retiring older names if every older tag is passed too.
6. **Check the result, then stage and commit it.** The read-only script proposes a version and checks the result with nine legs: `version_format`, `version_files`, `unreleased_empty`, `section_ok`, `entries_kept`, `tag_absent`, `source_tags`, `notes` and `scope`. The ninth, `scope`, reads the index (what is staged) before the commit and, after the merge, the paths the merge commit changed. It fails on any path that is not one of the five prep paths, and lets task files under `.dev/tasks/` through, because they are always staged in this repository. Before the docs commit the check runs with `--docs`, and the scope leg then reads the staged docs paths; after the merge it also accepts the paths any commit of the pull request changed (the docs commit or a review fix); a path in a product-code folder never passes.

   ```bash
   uv run --no-project python scripts/release_prep.py propose X.Y.Z
   uv run --no-project python scripts/release_prep.py check X.Y.Z --base origin/<development>
   ```

   Only after the check passes, stage and commit exactly the five prep paths:

   ```bash
   git add pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py
   git commit -m "chore(release): prepare X.Y.Z"
   ```

   The skill runs the check once more after the stage line, so that the scope leg reads what is staged. When task files are staged, the commit line above would take them into the prep commit (it commits the whole index). By hand, run `git diff --cached --name-only` first: when it lists anything besides the five prep paths, commit with the same message and the five paths named after a double dash, `git commit -m "chore(release): prepare X.Y.Z" -- pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py`, which leaves the task files staged and out of the commit. The skill does the same.

   **The docs update.** After the prep commit the skill runs the docs update itself, through its `DOCS_SYNC` setting. It then checks that the five prep files are byte for byte unchanged, stages what the update wrote, runs `check X.Y.Z --base origin/<development> --docs`, and makes a second commit, `docs(release): sync the docs of X.Y.Z`. The page gives no by-hand line for the docs update: it is the skill's step, and a release prepped without it is the case Step 6 repairs after the tag.
7. **Open the release-prep PR** with `/sc:pr-submit --monitor 3 --head <branch> --base <development> --title "chore(release): prepare X.Y.Z"` in Claude Code. Fallback when that command cannot run:

   ```bash
   gh pr create --repo IronbellyOrg/IronClaude --base <development> --head <branch> --title "chore(release): prepare X.Y.Z" --body-file <body-file>
   ```

8. **Merge the release-prep PR.** Read the review state, then merge:

   ```bash
   gh pr view <p> --repo IronbellyOrg/IronClaude --json reviewDecision,mergeStateStatus --jq '{reviewDecision, mergeStateStatus}'
   gh pr merge <p> --repo IronbellyOrg/IronClaude --merge --match-head-commit <prep-head-sha>
   ```

   `reviewDecision` must be `APPROVED`; `REVIEW_REQUIRED` means get the approval first (a second reviewer, or the release owner's hand merge in GitHub). The prep PR is merged by the person, not by the monitor.

Prep stops here: the pull request carries both commits. Changes merged into `<development>` after the prep merge are not in the docs update; the next release's update, which starts from the stored anchor, covers them. Prep ends when its one pull request is open, green and clean. The owner merges it in GitHub; prep is not run again after the merge and prints no command to run. Release testing starts with the check of the merged prep pull request (it holds only the allowed release and docs files, and its merge commit is the commit to test) and then records a go for that exact commit. Anything that merges into `<staging>` after the go needs a new record.

## Step 3: Check the candidate before the merge

Every read must pass. **Any failure is a no-go: stop and take the result back to the release owner.** Do not tag, and do not work around a failed check (decisions 7.7 and T1). `/sc:release X.Y.Z --check` runs the state read and the `ORIGIN`, `RECORD`, ancestry and `PREP` reads and writes nothing (the `CHECKS` read needs the pull request and runs at the merge and again at the tag); by hand, these reads run on the reviewed head before the merge. The old numbered gate moved as follows.

| Check | Was | Where its verdict is now |
|---|---|---|
| Fork target | G1 | `ORIGIN`: `origin` and its push URL name `IronbellyOrg/IronClaude`, and no remote names the upstream parent |
| CI on the exact commit | G2 | `CHECKS`: the CI checks of the pull request head are all listed and green (read before the merge and again before the tag) |
| Version consistency, changelog cut | G3, G4 | `PREP`: the tag is absent, `[Unreleased]` is empty, the retire data names the newest tag and the notes file holds no template token |
| Full suite, upgrade path, release-specific checks | G5, G7, G8 | Release testing: its record holds the verdict and the owner's go |
| Package build | G6 | Dropped: nothing is published |
| Open pull requests meant for this release | G9 | An information line, never a stop |

Release testing's record is read by `record.sh`, found the way the skill finds it: the installed copy `~/.claude/skills/sc-release-testing-protocol/scripts/record.sh` first, the project copy `.claude/skills/sc-release-testing-protocol/scripts/record.sh` second. The script is not on the command path, so call it by its full path through `bash`; in a checkout that has no installed copy, use the project copy path instead. Run from the repo root:

```bash
bash ~/.claude/skills/sc-release-testing-protocol/scripts/record.sh check --staging <staging> --repo IronbellyOrg/IronClaude --head <head-sha>
```

It prints `RECORD ok commit=<sha> version=X.Y.Z parent=<n>` when the record is a go for exactly `<head-sha>`; anything else (a refusal, a missing script) is a no-go. Then check that the release branch holds nothing that staging lacks:

```bash
git fetch origin <release> <staging>
git merge-base --is-ancestor origin/<release> origin/<staging>
```

Exit code 1 means the release branch holds a commit that staging lacks: stop and take it to the release owner. This is a different check from the Step 2 precondition, which asks whether the previous release was merged back into `<development>`.

## Step 4: Open the release PR, merge, tag and publish

The agent path is `/sc:release X.Y.Z`, once the command is installed. A SuperClaude install or checkout older than the change that added `/sc:release` does not have it, and then the by-hand steps below are the whole procedure. The normal path has a hand merge in it: the release owner is the author and the only reviewer, so the release PR is merged by the owner in GitHub with the Merge commit button, using the bypass of the review rule. The skill waits in the background on the pull request and says so; after the owner's merge it resumes at the tag.

Open the release PR through pr-submit with a frozen head. First switch your own clone to the head branch (`git switch <staging>`), because pr-submit binds its local branch to the head by name:

```text
/sc:pr-submit --monitor 3 --frozen-head --head <staging> --base <release> --title "chore(release): X.Y.Z" --body "<body>" --timeout 1800
```

`--frozen-head` makes pr-submit arm, wait for the reviewers and CI, record its findings and make no edit, commit or push, so the protected head stays the tested commit. Then record the two values the merge pins:

```bash
git fetch origin <release> <staging> --tags
gh pr view <n> --repo IronbellyOrg/IronClaude --json headRefOid --jq .headRefOid
git rev-parse origin/<release>
gh pr checks <n> --repo IronbellyOrg/IronClaude --watch
```

The two recorded values are `<reviewed-head-sha>` (the PR's `headRefOid`) and `<release-tip>` (`origin/<release>`). If `<staging>` moves, record both again and repeat from the `gh pr checks` line; a push to `<staging>` also voids an earlier approval (`dismiss_stale_reviews_on_push`), so the approval must be given on the head that is recorded and merged. Run right after the PR is opened, `gh pr checks` can print `no checks reported` and exit 1 before GitHub has registered the checks. The release PR into `<release>` always runs the `Tests` workflow (`.github/workflows/test.yml:3-7`), so repeat the command until it lists at least one check.

Read the merge setting and the review state, then merge:

```bash
gh api repos/IronbellyOrg/IronClaude --jq '{merge: .allow_merge_commit, squash: .allow_squash_merge, rebase: .allow_rebase_merge, auto: .allow_auto_merge}'
gh pr view <n> --repo IronbellyOrg/IronClaude --json reviewDecision,mergeStateStatus --jq '{reviewDecision, mergeStateStatus}'
gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <reviewed-head-sha>
```

`merge` must be `true`, or the run stops. `reviewDecision` must be `APPROVED` (a second reviewer approved the recorded head); `REVIEW_REQUIRED` means get that approval first, which here means the release owner's hand merge in GitHub, which the skill waits for. `mergeStateStatus` must not be `BLOCKED`. Never use `--squash`, `--rebase`, `--delete-branch` or `--auto`. A blocked merge is a stop. The one command-line bypass is `--admin` by the release owner, and only after every read of Step 3 has passed and the review is the only thing missing; comment on the tracking issue with who, when and why, as `branch-protection.md` asks for each use of the admin bypass.

After the merge, capture what was merged:

```bash
gh pr view <n> --repo IronbellyOrg/IronClaude --json state,baseRefName,headRefName,headRefOid,mergeCommit
git fetch origin <release> <development> --tags
git rev-parse --verify -q <merge-sha>^2
git rev-parse --verify -q <merge-sha>^3
git rev-parse <merge-sha>^1 <merge-sha>^2
git rev-parse <merge-sha>^{tree} <reviewed-head-sha>^{tree}
```

Pass only if `state` is `MERGED`, `baseRefName` is `<release>`, `headRefName` is `<staging>` and `mergeCommit.oid` is not null (that value is `<merge-sha>`); the `^2` line prints a hash and the `^3` line prints nothing and exits 1; `^1` equals `<release-tip>` and `^2` equals `<reviewed-head-sha>`; the two trees are equal. Any failure: stop before tagging. A squash or rebase merge has no `^2`; `<release>` moving after the recorded value breaks the `^1` and tree checks. After a hand merge the record is read again for `<merge-sha>^2` and the CI checks again before the tag.

Tag the release PR's merge commit (never a later `<release>` commit) with an annotated tag, push the tag to `origin`, and create the GitHub release from the release notes as they are in the merge commit, not from the working tree:

```bash
git tag --list vX.Y.Z
git ls-remote --tags origin vX.Y.Z
git tag -a vX.Y.Z <merge-sha> -m "Release vX.Y.Z - <short description> (parent issue #<n>)"
git rev-parse vX.Y.Z^{commit}
git push origin vX.Y.Z
git ls-remote origin 'refs/tags/vX.Y.Z^{}'
git show <merge-sha>:docs/releases/vX.Y.Z.md > <notes-file>
gh release create vX.Y.Z --verify-tag --repo IronbellyOrg/IronClaude --title "vX.Y.Z - <short description>" --notes-file <notes-file>
```

Run the lines one at a time and stop at the first failure; the order is create, compare, push, prove, because a pushed tag is permanent. The first two commands must print nothing: the tag must not exist locally or on `origin`. The `rev-parse` line is the compare: it must print `<merge-sha>` before the push. After the push, the `ls-remote` line, whose pattern names `^{}` so that it shows the commit the annotated tag points to, must print `<merge-sha>` too, before `gh release create` runs. `<notes-file>` is a scratch file outside the checkout.

`--verify-tag` is there because without it a failed push lets `gh release create` build a lightweight tag "from the latest state of the default branch", and the `v*` tag ruleset then makes that tag permanent. Never suggest a force push, a tag move or a tag deletion.

Check the result:

```bash
git cat-file -t vX.Y.Z
gh release view vX.Y.Z --repo IronbellyOrg/IronClaude
```

`git cat-file -t` prints `tag` for an annotated tag. The release URL must start with `https://github.com/IronbellyOrg/IronClaude/`. Never push the tag to the `upstream` remote.

When the merge-back PR of Step 5 is done, post the evidence on the parent issue and close the open row issues and then the parent:

```bash
gh issue comment <parent> --repo IronbellyOrg/IronClaude --body-file <evidence-file>
gh api repos/IronbellyOrg/IronClaude/issues/<parent>/sub_issues --paginate
gh issue close <n> --repo IronbellyOrg/IronClaude --reason "not planned" --comment "<text naming the tag>"
gh issue close <parent> --repo IronbellyOrg/IronClaude --comment "<tag link>"
```

If something goes wrong:

| Situation | What to do |
|---|---|
| The release PR merged but no tag was made (untagged) | Run `/sc:release X.Y.Z` again: `state` prints `MERGED` and it tags with no question. By hand, run the tag lines above |
| The merge is right but the tag step failed and could not be repeated (untagged) | Do not touch the release branch. Do the merge-back anyway: `/sc:release X.Y.Z` opens it after an untagged merge and waits for its merge; otherwise the next release stops at `NOT_ANCESTOR`. The result is `partial`. The parent issue stays open, and release-testing refuses the next candidate with `candidate_open` until the owner drops it or a later run tags it. A later tag is possible only while staging has not moved: once it moves, `state` prints `NO_PR` |
| The merge-back is wrong | A revert pull request into `<development>`, led by a person. The next run's `NOT_ANCESTOR` shows whether `<development>` holds the release branch |
| The merge is not a two-parent merge of the reviewed head (a squash or a rebase) | Never tag it. Repair with a revert PR, as PR 658 was repaired by PR 662, and take it to the release owner |
| A defect is found after the merge and before the tag (untagged) | Fix forward: a fix PR into `<staging>`, a new record, and the same version number, because no tag exists. The new run starts only after the merge-back (Step 5) has carried the untagged merge into `<development>` and a promotion has put it into `<staging>`; otherwise the ancestry check of Step 3 refuses it |
| A defect is found after the tag | A new patch version. A tag is never moved or deleted: the `v*` tag ruleset refuses it |
| A wrong tag was pushed | The ruleset keeps it. Take it to the release owner; the fix is a new patch version |
| The Coder bump PR | The standalone release stage reports the tagged merge commit. After merge-back and parent closure, the pipeline starts the Coder pin workflow if needed and waits for a person to approve held checks and merge the bump PR. It lists any workspace steps left to a person by testing without adding a stop. |

## Step 5: Merge the release branch back into the development branch

The release PR put the merge commit on `<release>`. `<development>` must contain it, or the next release starts from a diverged history. The agent path is the same command (`/sc:release X.Y.Z` opens this PR and merges it when it is approved). With no approval the skill waits in the background and goes on after the owner's merge in GitHub. The merge-back is also done after an untagged merge, whose tag step failed. First check whether the merge-back is already done:

```bash
git fetch origin <release> <development> --tags
git merge-base --is-ancestor <merge-sha> origin/<development>
```

If that exits 0, record "already merged back" and skip the rest. Otherwise open the PR through pr-submit with a frozen head, after switching your own clone to the head branch (`git switch <release>`):

```text
/sc:pr-submit --monitor 3 --frozen-head --head <release> --base <development> --title "chore(release): merge <release> into <development> after X.Y.Z" --body "<body>" --timeout 1800
```

Then run the lines in order:

```bash
gh pr view <m> --repo IronbellyOrg/IronClaude --json headRefOid --jq .headRefOid
gh pr checks <m> --repo IronbellyOrg/IronClaude --watch
gh pr view <m> --repo IronbellyOrg/IronClaude --json reviewDecision,mergeStateStatus --jq '{reviewDecision, mergeStateStatus}'
gh pr merge <m> --repo IronbellyOrg/IronClaude --merge --match-head-commit <head-sha>
```

Stop at the first failure. "no checks reported" is not a pass: `<development>` requires `Evidence guard`, so when `gh pr checks` prints it, repeat the command until it lists that check. Both checks come before the merge, because the merge command does not wait for a check. The merge-back PR needs the same review as the release PR: the `gh pr view ... reviewDecision,mergeStateStatus` line just before the merge must print `reviewDecision` `APPROVED` for the recorded `<head-sha>` (a push voids an approval) and a `mergeStateStatus` other than `BLOCKED`; on `REVIEW_REQUIRED` do not merge: the owner merges by hand in GitHub and the skill goes on after it (the command-line `--admin` merge stays the release owner's alone, under the conditions of Step 4). The first `gh pr view` line prints `<head-sha>`, the head the checks run on, and the merge line pins it with `--match-head-commit`, so GitHub refuses the merge if `<release>` has moved since. If it refuses, start again from the `gh pr view` line. A merge-back that carries content is expected when a fix PR went into `<staging>` after the first test: it brings those commits into `<development>`. If a check fails or the PR conflicts, do not merge: take it to the release owner. After the merge, fetch again and check that the first proof exits 0. The same ancestry fact, `git merge-base --is-ancestor origin/<release> origin/<development>`, is the precondition of the next release (the Step 2 precondition).

## Step 6: Post-release follow-through

This step is the repair path, not part of a normal release: release prep makes the docs update in Step 2, before its pull request opens. Use this step for a release that was prepped without the docs update, or for docs that drifted after it. Once the tag exists and `<release>` is merged back, cut a branch from the development role:

```bash
git fetch origin
git switch -c post-release-vX.Y.Z origin/<development>
```

`post-release-vX.Y.Z` is an exception to the work-branch form, listed under "Also allowed as named" in [`HOW-WE-WORK.md`](../../src/superclaude/core/HOW-WE-WORK.md), section "Worktrees and branches".

A branch cut before the release-prep PR merged carries the old version metadata, and the WARN bullet of Wave 0 of `sc-post-release-protocol` then raises a false release-integrity finding. Then run in Claude Code:

```text
/sc:post-release vX.Y.Z
```

The command takes an existing release tag (for example `v5.0.0`) and brings the release's external surface up to date: user docs, technical docs, and install and deploy scripts checked by real end-to-end runs. By default it writes its report and manifest to `docs/testing/vX.Y.Z/`. It matches the tag by its exact name. A repair run keeps the anchor an earlier run stored: when the manifest of this version already holds an anchor, the repair run writes it into its own manifest unchanged, so the next release's update still starts from that anchor and not from the tag.

Then start the next cycle: keep adding changes under `## [Unreleased]` in `CHANGELOG.md`.

## Sources

| Claim | Source |
|---|---|
| The numbered gate this page replaced, and its commands | `.dev/releases/current/v5.0.0/RELEASE-READINESS.md`, section 6.3 (history) |
| Decisions: any failure goes back to the owner; tag on green, then `/sc:post-release` (the decision of v5.0.0, replaced since: release prep now runs the docs update before the merge) | `.dev/releases/current/v5.0.0/DECISIONS.md`, decisions 7.7 and T1 |
| Release notes at `docs/releases/vX.Y.Z.md`, used as the notes file | `DECISIONS.md` decision 7.3; `src/superclaude/rules/core/changelog_maintenance.md:104-109` |
| Semantic-versioning rule | `changelog_maintenance.md:164-174` |
| Annotated tag; the GitHub release command always names the fork | `changelog_maintenance.md:126-144`; the `v5.0.0` tag is annotated (`git cat-file -t v5.0.0` prints `tag`) |
| No PyPI publishing | `scripts/README.md:5` |
| CI triggers and `test-summary` job | `.github/workflows/test.yml:3-7,191-200` |
| The agent path: the checks, the merge, the tag and the stop codes | the `/sc:release` command and its skill `sc-release-protocol` (its `scripts/release.sh`) |
| The record call and its output | the `sc-release-testing-protocol` skill, `scripts/record.sh` (usage line at the top of the script) |
| The prep items and the early check | the `/sc:release-prep` command and `scripts/release_prep.py` |
| `/sc:post-release` input and output | the `/sc:post-release` command text (`post-release.md`): its input, its options `--anchor`, `--since`, `--protect`, `--manifest` and `--head`, its `drift` route, its tag match and its `--output` default |
| Branch rules, tag rules and merge method | `docs/developer-guide/branch-protection.md` and `.github/rulesets/` |
