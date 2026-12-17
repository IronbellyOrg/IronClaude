---
name: sc:release-prep-protocol
description: "Behavioral protocol for /sc:release-prep: prepare a release in a fixed order. A read-only script reports where prep stands and checks the result; this skill runs the release page's prep items, runs the check before it commits, opens the prep pull request through /sc:pr-submit and stops at the owner's hand merge."
allowed-tools: Read, Write, Edit, Bash, Skill
---

<!-- Extended metadata (for documentation, not parsed):
category: workflow
complexity: standard
mcp-servers: []
-->

# /sc:release-prep protocol

The command has already validated the arguments: an optional version `X.Y.Z` and an optional `--pr <n>`. This skill runs in a person's own session, in a prep worktree cut from the development tip. It edits five files, commits them, opens one pull request and stops where the owner has to merge it. It keeps no state file: every run starts by reading the tree, the pull request and the tags again.

`<skill base>` below is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-prep-protocol/` when installed; the project `.claude/skills/sc-release-prep-protocol/` copy in a dev checkout). Read other skill files from the installed copy first and from the project copy second.

## Files of this skill

| Path (skill-relative) | Loaded or used |
|---|---|
| `refs/prep-items.md` | Wave 2: for each prep item of the page, the result on disk that makes it `already_final`; for each leg of the check, what to repair and how |

The script `scripts/release_prep.py` is not in this folder: it sits at the top of the checkout and is the only reader of state.

## Repository and GitHub call rules

- `origin` is the only repo consulted. This skill makes no `gh` call of its own except `gh auth status`; every other GitHub call is the script's or pr-submit's. The script `scripts/release_prep.py` is the only reader of state and the only source of the word that routes the run. Run it as `uv run --no-project python scripts/release_prep.py <propose|check> ...`. Its last line routes the run. The lines above it are evidence: the facts of a no-version run (show them to the owner) and the `CHECK <leg> fail ...` lines of a failed check (read them to repair).
- A script run that prints no line starting with `RELEASE_PREP` (a traceback, exit 2, `uv` not found) is STOP `E-NO-LINE`: show what it printed, retry nothing and guess nothing.
- The release page `docs/developer-guide/release-procedure.md` owns the prep items it holds (Step 1 and Step 2 items 1 to 6). Run them in the page's order, by title, and copy none of its lines. This skill owns the gates and the stage line and the commit line; the page repeats those two lines and a test keeps both copies equal.
- Edit and stage only these five paths: `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md`, `docs/releases/vX.Y.Z.md` and `src/superclaude/cli/install_retired_data.py`. A prep may change fewer than five of them and never more.
- The prep pull request goes through `/sc:pr-submit --monitor 3` only, never with a frozen head, because review fixes are wanted on it.
- Plain English, no em or en dashes.

## Waves

Run the waves in order. `<base>` is the `base=` value of the last line of `propose`.

1. **Wave 0, intake.** The arguments must fit the command's usage (an optional version `N.N.N` with no leading `v`, and an optional `--pr <n>` that needs a version, with no other, repeated or valueless flag), else STOP `E-BAD-ARGS`: the command stops these first, so this is for a skill reached directly. `scripts/release_prep.py` must exist at the top of the checkout, else STOP `E-NO-SCRIPT`. `origin` must resolve and be GitHub, else STOP `E-NO-ORIGIN`. Run `gh auth status` (failure is STOP `E-GH-AUTH`, before any other call). Nothing is written.
   - Exit: the arguments fit, the script exists, `origin` is GitHub and `gh` is signed in.
2. **Wave 1, state.** Run `propose` (with the version when one was given, and with `--pr <n>` when the owner typed a pull request number) and route by the word of its last line. With no version given, print the line and stop whatever its word is: `PROPOSED` also names one version with its reason, and `PREP_IN_PROGRESS` tells the owner to run again with that version; nothing is written. With a version: `REFUSED` or `PREP_PR_OPEN`: print the line and stop. `PROPOSED` or `PREP_IN_PROGRESS`: go to Wave 2, except `PREP_IN_PROGRESS` with `state=committed` (the prep commit already exists): run the check of Wave 2 first; a failed leg is STOP `E-CHECK` (the commit exists and this skill never amends it), and a pass goes to Wave 3 without a second commit. `PREP_PR_MERGED`: go to Wave 4.
   - With no version the script printed facts above its last line (the current version, the newest release tag, the `[Unreleased]` headings, three candidates). Show those lines. For a `PROPOSED` line, name at most one version by the rule of Step 1 of the page (a breaking change makes a major version, a new feature a minor one, anything else a patch) and give the reason from the heading counts the script printed. Say that the owner types the version, and that the rerun after the merge needs the version typed, because only a typed version gets the merge-commit check and the commit sha.
   - With no version and a line of `PREP_PR_OPEN` or `PREP_PR_MERGED`, print it, give its `version=` and `pr=` values, and say the same: type the version to go on.
   - Exit: the last line is printed and the run is routed or ended.
3. **Wave 2, edit.** Load `refs/prep-items.md` from the skill base. Run the page's prep items in the page's order, by their titles: Precondition, Version, Changelog cut, Release notes, Retire data. The ref says, for each item, what on disk makes it already done: skip that item and say `already_final`. Then check, stage and commit:
   - Run `uv run --no-project python scripts/release_prep.py check X.Y.Z --base origin/<base>`. On `CHECK_FAILED` repair the leg named in `leg=` as the ref says and run it again, at most 2 repairs in all, then STOP `E-CHECK` naming the leg. A leg the ref marks as not repairable by an edit is STOP `E-CHECK` at once.
   - Only after the check passes, stage with `git add pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py`
   - then run the same check again, `uv run --no-project python scripts/release_prep.py check X.Y.Z --base origin/<base>`, so the scope leg reads what is now staged; on `CHECK_FAILED` repair, stage again and check again within the same 2 repairs, else STOP `E-CHECK`
   - and commit with `git commit -m "chore(release): prepare X.Y.Z"`
   - or, when `git diff --cached --name-only` lists a path outside those five (task files under `.dev/tasks/` stay staged), commit with `git commit -m "chore(release): prepare X.Y.Z" -- pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py`
     - This line leaves the staged task files staged and out of the commit; the commit line before it takes the whole index.
   - A commit that exits with an error, or whose output says a hook changed files, is STOP `E-COMMIT`: retry nothing and never skip the hooks.
   - Exit: the check passed on the staged paths and HEAD holds the prep commit.
4. **Wave 3, pull request.** Take `<branch>` from `git branch --show-current`; an empty answer (a detached HEAD) is STOP `E-SUBMIT`, because pr-submit needs a head branch. Run `/sc:pr-submit --monitor 3 --head <branch> --base <base> --title "chore(release): prepare X.Y.Z"` through the Skill tool, then run `propose` once more with the arguments of Wave 1. Its `PREP_PR_OPEN` line is the result; a pr-submit that did not start or ended with no pull request, or any other last line, is STOP `E-SUBMIT`. Prep stops here: the owner merges the pull request in GitHub, then runs the prep command again with the version typed. This skill never runs a later step of the page.
   - Exit: `propose` prints `PREP_PR_OPEN`.
5. **Wave 4, after the merge.** Run `check X.Y.Z --pr <n>` with the number the owner typed, else the number `propose` printed. A pass ends with the line that names the next command and the merge commit sha. This is the first check of the final pull request content: the early check ran before pr-submit's review fixes, and nothing reads the head between those fixes and the owner's hand merge. A failed check is not repaired here: print the line.
   - Exit: `PREP_MERGED` or `CHECK_FAILED` is printed.

## Return contract

One line, printed last, also after a stop: the last line of the script unchanged, or for a stop of this skill (every `E-` code of the table below) the line `RELEASE_PREP STOPPED code=<E-...> next: <one sentence>`. Above it at most three plain sentences: what was done, which pull request, what the owner does next. The script's own lines (the facts, the `CHECK` lines) are its text and not one of the three. There is no second summary.

## Error handling

| Scenario | Behavior |
|---|---|
| Bad arguments reach the skill directly (a version that is not `N.N.N`, a leading `v`, `--pr` with no version, an unknown, repeated or valueless flag) | STOP `E-BAD-ARGS`, before any call; nothing written; the next sentence gives the usage `[X.Y.Z] [--pr <n>]` |
| Script missing from the top of the checkout | STOP `E-NO-SCRIPT`: runs only in an IronClaude checkout that has `scripts/release_prep.py`; nothing written |
| No `origin`, or not GitHub | STOP `E-NO-ORIGIN` |
| `gh auth status` fails | STOP `E-GH-AUTH`, before any other call |
| The script printed no line starting with `RELEASE_PREP` (exit 2, a traceback, `uv` not found) | STOP `E-NO-LINE`; what it printed is shown; nothing is retried |
| `REFUSED token=<t>` | Not a stop of the skill: the line is the result, nothing was written |
| `PREP_IN_PROGRESS` with `state=committed` | Not a stop by itself: run the check; a pass goes to Wave 3 and the commit is never made twice, a failed leg is STOP `E-CHECK` (the commit exists and is not amended) |
| No version: `PROPOSED`, `PREP_PR_OPEN` or `PREP_PR_MERGED` | Not a stop: show the facts and the line, name at most one version, the owner types it; nothing written |
| `CHECK_FAILED` after 2 repairs, or on a leg no edit of this skill repairs | STOP `E-CHECK` naming the leg; the working tree is left as it is |
| The scope leg says task paths are staged | Not a failure: commit with the pathspec line; the task files stay staged and out of the commit |
| The commit exits with an error, or a hook changed files | STOP `E-COMMIT`; nothing is retried and the hooks are never skipped; no commit exists, so a rerun starts at Wave 2 |
| `git branch --show-current` answers nothing (detached HEAD) | STOP `E-SUBMIT`: there is no head branch to give pr-submit; nothing is pushed |
| pr-submit does not start, or ends with no pull request (the last `propose` line is not `PREP_PR_OPEN`) | STOP `E-SUBMIT`; the commit stays, so a rerun goes straight to Wave 3 |
| `PREP_PR_OPEN` | The line is the result; the owner merges, then reruns with the version typed |
| `CHECK_FAILED` on `check --pr` | No repair of a merged pull request: print the line, its next text says how to fix on a fresh branch |

## Will Do

- Read the state before any write and print the script's last line.
- Edit the five paths and nothing else.
- Run the check before it stages and commits.
- Open the prep pull request only through pr-submit.
- Stop at the owner's hand merge.

## Will Not Do

- Push, merge, tag, approve or use `--admin`; pr-submit pushes the prep branch and the owner merges.
- Run a step of the page after the prep stop, or any release testing, release or post-release command.
- Choose the version for the owner (it shows the facts and may propose one by the Step 1 rule of the page, and the owner types it), or make a worktree or a checkout.
- Post to GitHub except through pr-submit, or ask the owner a question.
- Edit a file outside the five paths.
- Write a status or escalation sentence of its own beyond the three sentences above the result line.
