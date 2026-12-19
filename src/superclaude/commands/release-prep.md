---
name: release-prep
version: "1.0.0"
description: "Prepare a release in a fixed order: pick the version by rule, bump it, cut the changelog, write the release notes, regenerate the retire data, run an early check, make the prep commit, run the docs update and make a second commit for it, then open the one prep pull request. It stops at the owner's hand merge."
category: workflow
complexity: standard
mcp-servers: []
personas: [analyzer]
argument-hint: "[X.Y.Z] [--pr <n>]"
---

# /sc:release-prep: Prepare a Release

`/sc:release-prep X.Y.Z` runs the first phase of a release in a fixed order, so a skipped step cannot reach the test round. A read-only script reports where prep stands (nothing started, in progress, a pull request open or merged) and checks the result against nine named legs (the ninth, the scope leg, reads the index before the commit). The skill runs the release page's prep items, runs the check before it commits, makes one commit `chore(release): prepare X.Y.Z`, then runs the docs update itself, so the release docs and install scripts are brought up to date before the merge and with no tag needed. It checks that the docs update left the five prep files as they were, makes a second commit `docs(release): sync the docs of X.Y.Z`, opens ONE prep pull request through `/sc:pr-submit --monitor 3` and stops at your hand merge. It never prints a command for you to run for the docs.

With no version it picks one version by the rule of the release page, prints the part raised and why, and writes nothing. Prep ends when its one pull request is open, green and clean, and it prints no command for a person to run; prep is not run again after the merge. The check of the merged prep pull request (only the allowed release and docs files, and its merge commit is the commit to test) is made by `/sc:release-testing` as its first step. `/sc:release-prep` is for a person, never a worker.

## Triggers
Explicit only: the user types `/sc:release-prep`.

## Usage
`/sc:release-prep [X.Y.Z] [--pr <n>]`

## Options
| Argument | Required | Meaning |
|---|---|---|
| `[X.Y.Z]` | no | The version to prepare, three numbers and no leading `v`. With no version the run is a read-only proposal |
| `--pr <n>` | no | The number of the prep pull request, when its title is not the fixed one; needs a version |

## STOP rules (checked before Activation)
Print the usage block and stop, with no write, for: a version that is not `N.N.N` (a leading `v` is refused); `--pr` with no version; an unknown flag; a flag with no value; a repeated flag.

## Examples
```text
/sc:release-prep
/sc:release-prep 6.2.0 --pr 1400
```

## Outputs
One line, printed last and also after a stop: `RELEASE_PREP <WORD> ... next: <text>`. The words are PROPOSED, PREP_IN_PROGRESS, PREP_PR_OPEN, PREP_PR_MERGED, CHECKED_OK, REFUSED and CHECK_FAILED, or STOPPED when the skill stops itself. The `state` field of the `PREP_IN_PROGRESS` line is `committed` (the prep commit exists and the docs commit does not) or `synced` (both exist). Above it, at most three plain sentences say what was done and what you do next. No sentence repeats a command that pr-submit printed; a held draft is said in words.

A STOPPED line reads `RELEASE_PREP STOPPED code=<code> next: <text>`, with one of these codes:
- `E-BAD-ARGS`: bad arguments reached the skill directly.
- `E-NO-SCRIPT`: the checkout has no `scripts/release_prep.py`.
- `E-NO-ORIGIN`: `origin` is missing or is not GitHub.
- `E-GH-AUTH`: `gh` is not signed in.
- `E-NO-LINE`: the script printed no `RELEASE_PREP` line.
- `E-CHECK`: a check leg still fails after two repairs, or no edit can repair it.
- `E-COMMIT`: the prep commit was refused, or a hook changed files.
- `E-SYNC`: the docs update did not finish. next: the docs update did not finish; read its report at `<report_path>` (or: no report was written), fix what it names, then run `/sc:release-prep X.Y.Z` again: the rerun starts the docs update again over the files it left
- `E-PROTECT`: the docs update changed a file prep owns, or its check failed a leg. next: the docs update changed what prep protects: `<path or leg>`; its report is at `<report_path>` (or: no report was written); discard that change (restore a changed file from the prep commit, remove a new file), then run `/sc:release-prep X.Y.Z` again
- `E-DOCS-COMMIT`: the docs commit was refused, or a hook changed files. next: the prep commit stands and the docs are staged; fix what the hook names and commit them with the title `docs(release): sync the docs of X.Y.Z`, or run `/sc:release-prep X.Y.Z` again; the docs update's report is at `<report_path>` (or: no report was written)
- `E-SUBMIT`: there is no head branch, or pr-submit did not start or ended with no pull request.

## Boundaries
**Will:**
- Read the state before any write and print the script's last line.
- Edit the five paths and nothing else; the docs update goes through `DOCS_SYNC`.
- Run the check before it stages and commits.
- Run the docs update once, through `DOCS_SYNC`, after the prep commit and before the pull request, and commit what it wrote as a second commit.
- Open the prep pull request only through pr-submit.
- Stop at the owner's hand merge.

**Will Not:**
- Push, merge, tag, approve or use `--admin`; pr-submit pushes the prep branch and the owner merges.
- Run a step of the page after the prep stop, or any release testing or release command, or print a command for a person to run (for the docs or for anything after the merge).
- Run again after the merge, or run `check --pr`: that check belongs to release testing.
- Choose a version of its own (it reports the version the script picked by the rule, and the owner may type another above the newest release tag), or make a worktree or a checkout.
- Post to GitHub except through pr-submit, or ask the owner a question.
- Edit a file outside the five paths, except through `DOCS_SYNC`, which commits apart and leaves the five untouched.
- Write a status or escalation sentence of its own beyond the three sentences above the result line.
- Repeat, in any sentence or in the `next:` field, a command, flag or snippet that pr-submit or another skill printed, or build one from its text; say in words what the owner does.

## Activation
**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:release-prep-protocol

Do NOT proceed with protocol execution using only this command file.
The full behavioral specification is in `~/.claude/skills/sc-release-prep-protocol/SKILL.md` (the project `.claude/skills/sc-release-prep-protocol/SKILL.md` copy in a dev checkout).

## Related Commands
| Command | Difference |
|---|---|
| `/sc:release-testing` | Starts after the prep merge and checks the merged prep pull request itself, so this command is not run again |
| `/sc:release` | Merges to the release branch and tags. It has no docs step |
| `/sc:post-release` | The docs update this command runs itself before its pull request; alone it is only the repair after the tag |
| `/sc:release-split` | Plans a split of a release; it is not this command |
