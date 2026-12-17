---
name: release
version: "1.0.0"
description: "Release a tested candidate: take the staging branch to a merged release pull request, an annotated tag, a GitHub release and a merge-back, on one go from the owner"
category: workflow
complexity: standard
mcp-servers: []
personas: [analyzer]
argument-hint: "<X.Y.Z> [--check]"
---

# /sc:release: Release a Tested Candidate

After `/sc:release-prep X.Y.Z` merged the release data and `/sc:release-testing` recorded a go for the exact commit, `/sc:release X.Y.Z` takes that commit from the staging branch to a published release:

1. It reads where the last run stopped (`NO_PR`, `PR_OPEN`, `MERGED`, `TAGGED` or `DONE`) from git and GitHub, never from a file, and checks the record, the ancestry of the release branch, the prep data, the CI checks and the shape of the merge before any permanent step.
2. It opens the release pull request through `/sc:pr-submit --monitor 3 --frozen-head`, shows the owner one go prompt, and stops at the review hand-off when nobody approved: the owner merges by hand in GitHub and runs the same command again.
3. After the go, a script makes the one pinned merge (when the pull request is approved) and the annotated tag. Then the skill publishes the GitHub release from the merge commit, opens and settles the merge-back, posts the evidence on the parent issue and closes it.

Only a person may run it, and a go relayed by the orchestrator counts only when it quotes the person's own go text word for word and names this scope (the version and the sha8), the same rule as the skill: `/sc:release` is never a worker. It prints one fixed result block after everything else, also after a stop, and only the one `DECISION NEEDED:` line of an owner hand-off follows it as the last line of the chat message; its `next` is `/sc:post-release vX.Y.Z` only when the status is `complete`.

## Triggers

Explicit only: the user types `/sc:release X.Y.Z`.

## Usage

```text
/sc:release <X.Y.Z> [--check]
```

## Options

| Argument | Required | Meaning |
|---|---|---|
| `<X.Y.Z>` | yes | The version as three numbers with no `v`; the tag is `v` plus it |
| `--check` | no | Read-only: print the state and, in `NO_PR` or `PR_OPEN`, the pre-merge checks, then the result block with `status: checked`; nothing is written |

## STOP rules (checked before Activation)

Print the usage block and stop, with no result block and no write, for: no `<X.Y.Z>`; a value that is not three numbers joined by dots (a leading `v` included); an unknown flag; a repeated flag; a flag with a value (`--check` takes none).

## Examples

```text
/sc:release 6.2.0 --check
/sc:release 6.2.0
```

## Outputs

One YAML result block, printed after everything else the run prints and also after a stop (a usage stop prints only the usage); only the one `DECISION NEEDED:` line of an owner hand-off follows it, as the last line of the chat message. It holds the status, the stop code, the record commit and parent issue, the release pull request, the merge commit and its two parents, the tag and its peel, the GitHub release, the merge-back and one next step. The status is one of four words:

- `complete`: the release is settled and the parent issue is closed.
- `partial`: permanent work is done and a recovery is left, for example the owner declined the tag after a valid merge.
- `stopped`: a stop code, a failed read or an unanswered go ended the run.
- `checked`: `--check` ended the run after the read; nothing was written.

The stop code is a code of the skill's table; `stop:` is null after a failed read, a declined tag or an unanswered go. There is no reason key: the reason after a stop or a failed read is printed in `next`, which is the post-release line only when the status is `complete`. The four statuses and the failed-read rows are defined in the Return contract of `~/.claude/skills/sc-release-protocol/SKILL.md` (the project `.claude/skills/sc-release-protocol/SKILL.md` copy second). When the run needs the owner, the last line of the chat message starts with `DECISION NEEDED:`: the go prompt and both REVIEW hand-offs, after the result block.

## Boundaries

**Will:**
- Check the remote is the fork, read the three branch roles from the roles file, and name the fork on every GitHub call.
- Ask for one go, `go release X.Y.Z at <sha8>`, and accept no other reply (after a declined tag, a separate `go merge-back X.Y.Z at <sha8>` alone allows the merge-back merge).
- Resume from the state word, skipping what is done.
- Hand an unapproved pull request to the owner and stop.

**Will Not:**
- Approve a pull request, use an administrator merge, or open the question pop-up.
- Merge, tag or push by any command other than the script's own pinned ones and the one typed merge-back merge.
- Retry a refused merge, or delete or move a tag.
- Run `/sc:post-release`, or touch the Coder bump pull request.
- Run as a worker, or take any switch that skips the owner's go.

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:release-protocol

Do NOT proceed with protocol execution using only this command file.
The full behavioral specification is in `~/.claude/skills/sc-release-protocol/SKILL.md` (the project `.claude/skills/sc-release-protocol/SKILL.md` copy in a dev checkout).

## Related Commands

| Command | Difference |
|---|---|
| `/sc:release-prep` | Makes the release data (version, changelog, notes) before testing; `/sc:release` refuses a candidate that lacks it |
| `/sc:release-testing` | Tests the candidate and records the go; `/sc:release` reads that record and never writes it |
| `/sc:post-release` | Runs after the tag; `/sc:release` ends by naming it |
| `/sc:pr-submit` | Opens a pull request and watches its reviews; `/sc:release` calls it for the two pull requests |
