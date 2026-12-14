---
name: release-prep
version: "1.0.0"
description: "Prepare a release in a fixed order: choose the version, bump it, cut the changelog, write the release notes, regenerate the retire data, run an early check and open the prep pull request. It stops at the owner's hand merge."
category: workflow
complexity: standard
mcp-servers: []
personas: [analyzer]
argument-hint: "[X.Y.Z] [--pr <n>]"
---

# /sc:release-prep: Prepare a Release

`/sc:release-prep X.Y.Z` runs the first phase of a release in a fixed order, so a skipped step cannot reach the test round. A read-only script reports where prep stands (nothing started, in progress, a pull request open or merged) and checks the result against eight named legs. The skill runs the release page's prep items, runs the check before it commits, opens the prep pull request through `/sc:pr-submit --monitor 3` and stops at your hand merge.

With no version it only proposes one and writes nothing. Run it again after the merge: it checks the merge commit and prints the next command with its commit sha. `/sc:release-prep` is for a person, never a worker.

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
One line, printed last and also after a stop: `RELEASE_PREP <WORD> ... next: <text>`. The words are PROPOSED, PREP_IN_PROGRESS, PREP_PR_OPEN, PREP_PR_MERGED, CHECKED_OK, PREP_MERGED, REFUSED and CHECK_FAILED, or STOPPED when the skill stops itself. Above it, at most three plain sentences say what was done and what you do next.

## Boundaries
**Will:**
- Read the state before any write and print the script's last line.
- Edit the five paths and nothing else.
- Run the check before it stages and commits.
- Open the prep pull request only through pr-submit.
- Stop at the owner's hand merge.

**Will Not:**
- Push, merge, tag, approve or use `--admin`; pr-submit pushes the prep branch and the owner merges.
- Run a step of the page after the prep stop, or any release testing, release or post-release command.
- Choose the version by a heading rule, or make a worktree or a checkout.
- Post to GitHub except through pr-submit, or ask the owner a question.
- Edit a file outside the five paths.

## Activation
**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:release-prep-protocol

Do NOT proceed with protocol execution using only this command file.
The full behavioral specification is in `~/.claude/skills/sc-release-prep-protocol/SKILL.md` (the project `.claude/skills/sc-release-prep-protocol/SKILL.md` copy in a dev checkout).

## Related Commands
| Command | Difference |
|---|---|
| `/sc:release-testing` | Starts after the prep merge, with the commit sha this command prints |
| `/sc:release`, `/sc:post-release` | Merge to the release branch and tag; follow the tag |
| `/sc:release-split` | Plans a split of a release; it is not this command |
