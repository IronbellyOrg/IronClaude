---
name: release
version: "1.0.0"
description: "Release a tested candidate: take the staging branch to a merged release pull request, an annotated tag, a GitHub release and a merge-back; it asks nothing and waits in the background for the two pull request merges"
category: workflow
complexity: standard
mcp-servers: []
personas: [analyzer]
argument-hint: "<X.Y.Z> [--check]"
---

# /sc:release: Release a Tested Candidate

After `/sc:release-prep X.Y.Z` merged the release data and `/sc:release-testing` recorded a go for the exact commit, `/sc:release X.Y.Z` takes that commit from the staging branch to a published release:

1. It reads where the last run stopped (`NO_PR`, `PR_OPEN`, `MERGED`, `TAGGED` or `DONE`) from git and GitHub, never from a file, and checks the record, the ancestry of the release branch, the prep data, the CI checks and the shape of the merge before any permanent step.
2. It opens the release pull request through `/sc:pr-submit --monitor 3 --frozen-head` and asks nothing. Where the pull request needs an approval or the release owner's merge, it waits in the background and carries on from the state when the wait ends.
3. A script makes the one pinned merge (when the pull request is approved), the annotated tag and the GitHub release. The skill then opens the merge-back, waits for its merge the same way, posts the evidence on the parent issue and closes the issues.

Only a person may run it: `/sc:release` is never a worker. It prints one fixed result block after everything else, also after a stop; its `next` is `none` only when the status is `complete`.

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

One YAML result block, printed after everything else the run prints and also after a stop (a usage stop prints only the usage). It holds the status, the stop code, the record commit and parent issue, the release pull request, the merge commit and its two parents, the tag and its peel, the GitHub release, the merge-back and one next step. The status is one of four words:

- `complete`: the release is settled and the parent issue is closed.
- `partial`: permanent work is done and a step after it failed or cannot be made, for example the tag can no longer be made because staging moved after a merge whose tag step failed.
- `stopped`: a stop code or a failed read ended the run.
- `checked`: `--check` ended the run after the read; nothing was written.

The stop code is a code of the skill's table; `stop:` is null after a failed read. There is no reason key: the reason after a stop or a failed read is printed in `next`, which is `none` only when the status is `complete`. The four statuses and the failed-read rows are defined in the Return contract of `~/.claude/skills/sc-release-protocol/SKILL.md` (the project `.claude/skills/sc-release-protocol/SKILL.md` copy second).

## Boundaries

**Will:**
- Check the remote is the fork, read the three branch roles from the roles file, and name the fork on every GitHub call.
- Ask nothing: resume from the state word, skipping what is done.
- Wait in the background where a pull request needs an approval or the owner's merge.

**Will Not:**
- Approve a pull request, use an administrator merge, or open the question pop-up.
- Merge, tag or push by any command other than the script's own pinned ones.
- Retry a refused merge, or delete or move a tag.
- Run `/sc:post-release`, or touch the Coder bump pull request.
- Run as a worker.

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
| `/sc:post-release` | Has no part in a release; it only repairs the docs after a tag |
| `/sc:pr-submit` | Opens a pull request and watches its reviews; `/sc:release` calls it for the two pull requests |
