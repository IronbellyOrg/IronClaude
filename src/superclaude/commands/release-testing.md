---
name: release-testing
version: "1.0.0"
description: "Put a chosen development commit on the staging branch through a pinned pull request, file and run the release regression tests, loop fixes (at most 2 cycles), then record the owner's go or no-go for /sc:release"
category: workflow
complexity: advanced
mcp-servers: []
personas: []
argument-hint: "[--commit <sha>] [--team <path>]"
---

# /sc:release-testing: Test a Release Candidate

Running `/sc:release-testing` is the owner's "promote now". On the repository that `origin` points at it:

- **Checks the prep.** It checks the merged prep pull request first: it holds only the allowed release and docs files, and its merge commit is the commit to test (a read-only check; release prep is not run again after the merge).
- **Promotes.** Puts one development commit on the staging branch through a pull request pinned to that commit, after the checks of the skill pass.
- **Files and runs.** Opens one candidate parent issue and one issue per catalogue test, runs the tests, and posts each result as evidence on its issue.
- **Fixes.** Turns each Blocking failure into a bug issue and a fix pull request into staging, and reruns the rows the fix touches, at most 2 fix cycles.
- **Records.** Builds the Release Candidate Record and its verdict, asks the owner for go or no-go in chat (with the read-only list of files changed since the docs update), posts it, and runs the one check that `/sc:release` runs.

The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run. The one question asked before anything is filed is who each issue is assigned to. `/sc:release-testing` is for a person or the orchestrator, never a worker: it opens issues, merges pull requests and asks the owner.

## Triggers

Explicit only: the user types `/sc:release-testing`. Nothing starts it by itself.

## Usage

```text
/sc:release-testing [--commit <sha>] [--team <path>]
```

## Options

| Argument | Required | Meaning |
|---|---|---|
| `--commit <sha>` | no | The development commit to test: 7 to 40 hex digits. Without it, the merge commit of the merged prep pull request (found by the prep check). A run in progress for another commit is not replaced |
| `--team <path>` | no | The team file (or its pointer file) that proposes who each issue is assigned to. Without it, the default team file is used; when it is missing the owner names the people |

## STOP rules (checked before Activation)

Print the usage block and stop, with no write, for: an unknown flag; a flag with no value; a repeated flag; a `--commit` that is not 7 to 40 hex digits; a `--team` whose value starts with a dash; any argument that is not a flag.

## Examples

```text
/sc:release-testing
/sc:release-testing --commit 3f2a9c1
/sc:release-testing --team ~/.config/superclaude/iteration-plan.json
```

## Outputs

One fixed result block, printed last and also after a stop (a stop of the skill, from its first wave on; a usage stop prints only the usage). It names the candidate, the parent issue, the promotion pull request, the passes, the rows, the verdict, the owner's decision, the line of the record check, the open `human` rows, any escalation, the stop code and `next`, which is `/sc:release X.Y.Z` only after a passing record check. The skill keeps its working files in a private temporary directory outside the checkout. Each time the session waits on the owner (the assignee question, a pull request approval, an escalation, the follow-up question, go or no-go) it ends its message with a last line that starts exactly `DECISION NEEDED:` and holds the question, placed after the result block.

## Boundaries

**Will:**
- Resolve `<R>` from `origin` only, and pass the three role values to every script.
- Read GitHub before every write; rerun safely after an interruption.
- Ask the owner who each issue is assigned to, once, and go or no-go once.
- Run the `agent` and `live` rows, grade each finding by its consequence, post each result with its commands and exit codes.
- Run `DOCS_DRIFT` once before go or no-go and show its list.
- Print the result block last, also after a stop; on a wait, only the `DECISION NEEDED:` line follows it.

**Will Not:**
- Merge anything by hand, approve a pull request, bypass a rule, or push anywhere but `origin`.
- Type a branch name, or use the identity file anywhere but Wave 0.
- Run a `human` row, waive a `safety` row, waive any row without the owner's own quoted words, or record a `PASS` over an open Blocking finding.
- Type the verdict, edit a posted record, or post GO over a `FAIL` verdict.
- Set the watcher's trigger label, `Approved` or Pipeline on a test issue.
- Edit product source in the owner's checkout: a fix is authored by an agent in its own worktree.
- Start a fourth pass on one candidate, or write to the Coder repo.
- Run a docs update, or print a command for a person to run one.
- Show or post a secret.

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:release-testing-protocol

Do NOT proceed with protocol execution using only this command file.
The full behavioral specification is in `~/.claude/skills/sc-release-testing-protocol/SKILL.md` (the project `.claude/skills/sc-release-testing-protocol/SKILL.md` copy in a dev checkout).

## Related Commands

| Command | Difference |
|---|---|
| `/sc:release` | Tags and ships the commit this command recorded; it runs the record check first |
| `/sc:release-prep` | Prepares the version, changelog, release notes and docs update in one pull request before this command runs; it ends at that pull request and is not run again after the merge |
| `/sc:pr-submit` | Opens each pull request this command needs and fixes its review findings |
| `/sc:closeout` | Settles the bug issue of a fix after its pull request merged |
| `/sc:post-release` | Runs its read-only `drift` route at the go decision; this command never runs the docs update |
