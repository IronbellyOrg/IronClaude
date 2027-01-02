---
name: release-testing
version: "1.0.0"
description: "Put a chosen development commit on the staging branch through a pinned pull request, file and run the release regression tests, loop fixes (at most 2 cycles), then post the go for /sc:release when the verdict is PASS"
category: workflow
complexity: advanced
mcp-servers: []
personas: []
argument-hint: "[--commit <sha>] [--fast] [--coder-repo <owner/repo>] [--coder-workflow <file>]"
---

# /sc:release-testing: Test a Release Candidate

Running `/sc:release-testing` is the owner's "promote now". On the repository that `origin` points at it:

- **Checks the start.** One script checks the repository, the branch roles, `gh` and `jq`, and the merged prep pull request first: it holds only the allowed release and docs files, and its merge commit is the commit to test (a read-only check; release prep is not run again after the merge).
- **Promotes.** Puts one development commit on the staging branch through a pull request pinned to that commit, after the checks of the skill pass.
- **Builds the Coder test template.** Starts the Coder test template build for the promoted commit, reads that one run back and reports the template version it built. A build that fails or cannot be proven is reported in one plain line and the tests go on.
- **Files and runs.** Opens one candidate parent issue and one issue per catalogue test (with `--fast`, only the tests whose safety column is yes; every issue is filed unassigned and nothing is asked first), runs the tests, and posts each result as evidence on its issue.
- **Fixes.** Turns each Blocking failure into a bug issue and a fix pull request into staging, waits for that pull request to land (it asks nobody to run it again), and reruns the rows the fix touches, at most 2 fix cycles.
- **Records.** Builds the Release Candidate Record and its verdict, files one issue for each Medium finding (a Medium finding never changes the verdict), shows the read-only list of files changed since the docs update, posts GO when the verdict is PASS without asking, and runs the one check that `/sc:release` runs.

The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run. The one stop for the owner is the escalation after two failed fix rounds. `/sc:release-testing` is for a person or the orchestrator, never a worker: it opens issues and merges pull requests.

## Triggers

Explicit only: the user types `/sc:release-testing`. Nothing starts it by itself.

## Usage

```text
/sc:release-testing [--commit <sha>] [--fast] [--coder-repo <owner/repo>] [--coder-workflow <file>]
```

## Options

| Argument | Required | Meaning |
|---|---|---|
| `--commit <sha>` | no | The development commit to test: 7 to 40 hex digits. Without it, the merge commit of the merged prep pull request (found by the prep check). A run in progress for another commit is not replaced |
| `--fast` | no | No value. Files and runs only the catalogue rows whose safety column is yes. The mode is fixed when the parent is filed: a resumed run keeps it, and `--fast` against an open full parent stops |
| `--coder-repo <owner/repo>` | no | The Coder repository that holds the staging template workflow. Without it, the skill setting `CODER_REPO` is used |
| `--coder-workflow <file>` | no | The workflow file of that repository that builds the Coder test template. Without it, the skill setting `CODER_WORKFLOW` is used |

## STOP rules (checked before Activation)

Print the usage block and stop, with no write, for: an unknown flag; a flag with no value (`--fast` is the one flag that takes none); a repeated flag; a `--commit` that is not 7 to 40 hex digits; a `--coder-repo` that is not `owner/repo`; a `--coder-repo` that names the public upstream project (`superclaude-org/superclaude_framework`, in any letter case); a `--coder-workflow` that is not a file name ending `.yml` or `.yaml`; any argument that is not a flag.

## Examples

```text
/sc:release-testing
/sc:release-testing --commit 3f2a9c1
/sc:release-testing --fast
```

## Outputs

One fixed result block, printed last and also after a stop (a stop of the skill, from its first wave on; a usage stop prints only the usage). It names the candidate, the parent issue, the promotion pull request, the passes, the rows, the verdict, the owner's decision, the line of the record check, the open `human` rows, any escalation, the stop code and `next`, which says in words that the release stage is next only after a passing record check (it names no command to type). The result block is unchanged (no new key), and the Coder test template build is said in plain words where it happens. The skill keeps its working files in a private temporary directory outside the checkout. The one time the session waits on the owner (the escalation after two failed fix rounds, or a waiver that needs the owner's own words) it ends its message with a last line that starts exactly `DECISION NEEDED:` and holds the question, placed after the result block.

## Boundaries

**Will:**
- Resolve `<R>` from `origin` only, and pass the three role values to every script except `scripts/preflight.sh`, `scripts/build-template.sh` and `scripts/live-session.sh` (no role flag) and `scripts/run-test.sh` and `scripts/record.sh check` (only `--staging`).
- Read GitHub before every write; rerun safely after an interruption.
- File every issue unassigned, and ask the owner nothing before filing.
- Wait for pull requests in the background instead of stopping, and run the same command again when one lands.
- Run the `agent` and `live` rows, grade each finding by its consequence, post each result with its commands and exit codes.
- File one issue for each Medium cause, and post GO on a PASS verdict.
- Run `DOCS_DRIFT` once before posting the record and show its list as information.
- Print the result block last, also after a stop; on an escalation wait, only the `DECISION NEEDED:` line follows it.
- Start the Coder test template build for the promoted commit, read it back and report its version; a build that fails or cannot be proven is reported and the tests go on.

**Will Not:**
- Merge anything by hand, approve a pull request, bypass a rule, or push anywhere but `origin`.
- Type a branch name of the origin repository, or read the identity file anywhere but in `scripts/preflight.sh`.
- Run a `human` row, waive a `safety` row, waive any row without the owner's own quoted words, or record a `PASS` over an open Blocking finding.
- Type the verdict, edit a posted record, or post GO over a `FAIL` verdict.
- Set the watcher's trigger label, `Approved` or Pipeline on a test issue.
- Edit product source in the owner's checkout: a fix is authored by an agent in its own worktree.
- Start a fourth pass on one candidate, or write to the Coder repo other than the one dispatch of `scripts/build-template.sh`.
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
