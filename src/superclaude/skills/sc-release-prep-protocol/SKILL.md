---
name: sc:release-prep-protocol
description: "Behavioral protocol for /sc:release-prep: prepare a release in a fixed order. A read-only script reports where prep stands and checks the result; this skill runs the release page's prep items, runs the check before it commits, runs the docs update and commits it apart, opens the one prep pull request through /sc:pr-submit and stops at the owner's hand merge."
allowed-tools: Read, Write, Edit, Bash, Skill
---

<!-- Extended metadata (for documentation, not parsed):
category: workflow
complexity: standard
mcp-servers: []
-->

# /sc:release-prep protocol

The command has already validated the arguments: an optional version `X.Y.Z` and an optional `--pr <n>`. This skill runs in a person's own session, in a prep worktree cut from the development tip. It edits five files, commits them, runs the docs update through `DOCS_SYNC`, commits what that wrote as a second commit, opens one pull request and stops where the owner has to merge it. It keeps no state file: every run starts by reading the tree, the pull request and the tags again.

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
- Edit and stage only these five paths: `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md`, `docs/releases/vX.Y.Z.md` and `src/superclaude/cli/install_retired_data.py`. A prep may change fewer than five of them and never more. The one other edit is the docs update of Wave 2, which leaves these five untouched.
- The prep pull request goes through `/sc:pr-submit --monitor 3` only, never with a frozen head, because review fixes are wanted on it.
- Plain English, no em or en dashes.

## Shared skill parameters

The docs update of a release is done by another skill. It is named here, once, and the Waves name only the two parameters below.

| Name | Default | Meaning |
|---|---|---|
| `DOCS_SYNC` | `/sc:post-release` | The command that Wave 2 runs through the Skill tool for the docs update. |
| `DOCS_SYNC_ARGS` | `vX.Y.Z --anchor <anchor> --output docs/testing/vX.Y.Z/ --protect <protect>` | The call shape. `<anchor>` is the full commit id that `git rev-parse HEAD` prints in Wave 2. `<protect>` is the value of the `protect:` line that `propose` prints above its last line while it says `state=committed`; the script owns that list, so this skill holds no path list of its own. |

A substitute for `DOCS_SYNC` needs only the three flags `--anchor`, `--output` and `--protect`, and must end with a result block that holds the two fields `status` and `report_path`. Prep reads nothing else back.

## Waves

Run the waves in order. `<base>` is the `base=` value of the last line of `propose`.

1. **Wave 0, intake.** The arguments must fit the command's usage (an optional version `N.N.N` with no leading `v`, and an optional `--pr <n>` that needs a version, with no other, repeated or valueless flag), else STOP `E-BAD-ARGS`: the command stops these first, so this is for a skill reached directly. `scripts/release_prep.py` must exist at the top of the checkout, else STOP `E-NO-SCRIPT`. `origin` must resolve and be GitHub, else STOP `E-NO-ORIGIN`. Run `gh auth status` (failure is STOP `E-GH-AUTH`, before any other call). Nothing is written.
   - Exit: the arguments fit, the script exists, `origin` is GitHub and `gh` is signed in.
2. **Wave 1, state.** Run `propose` (with the version when one was given, and with `--pr <n>` when the owner typed a pull request number) and route by the word of its last line. With no version given, print the line and stop whatever its word is: `PROPOSED` also names one version with its reason, and `PREP_IN_PROGRESS` tells the owner to run again with that version; nothing is written. With a version: `REFUSED` or `PREP_PR_OPEN`: print the line and stop. `PROPOSED` or `PREP_IN_PROGRESS`: go to Wave 2, except `PREP_IN_PROGRESS` with `state=committed` (the prep commit exists and the docs commit does not) and with `state=synced` (both exist): run the check first. It is `uv run --no-project python scripts/release_prep.py check X.Y.Z --base origin/<base> --docs` when `git diff --cached --name-only` lists a path other than the five prep paths and task files under `.dev/tasks/` (the docs of an earlier attempt are staged), and the plain check of Wave 2 otherwise, so a rerun after `E-DOCS-COMMIT` or after a failed docs check does not stop at the wrong check; a failed leg is STOP `E-CHECK` (the commits exist and this skill never amends them); a pass with `state=committed` goes to the docs update of Wave 2, without a second prep commit; a pass with `state=synced` goes to Wave 3, with no second docs update. `PREP_PR_MERGED`: go to Wave 4.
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
   - Docs update, which starts here once HEAD holds the prep commit (a run routed here by Wave 1 starts at this bullet): run `propose` again with the arguments of Wave 1. Its last line is `PREP_IN_PROGRESS`. With `state=committed` the line above it that starts with `protect:` holds the protect value, kept as printed; with `state=synced` the docs update already exists, so skip the rest of this wave.
   - Set `<anchor>` to the output of `git rev-parse HEAD`, then run `DOCS_SYNC` with `DOCS_SYNC_ARGS` through the Skill tool. That call is the standing permission to edit files in this working tree; it is no permission to commit, push or open a pull request, and nothing is printed for the owner to run in its place. Read back only `status` and `report_path` from its result block. `success` or `partial` means it finished (`partial` records honest gaps and is not a failure); `failed`, a missing result block, or a call that could not start is STOP `E-SYNC`.
   - Run `git diff --quiet HEAD -- <the five paths>`; a nonzero exit means the update changed a file prep owns, so STOP `E-PROTECT`, with the tree left as it is and nothing restored.
   - Paths are data, never shell text: read them in the NUL-separated form (`git status --porcelain=v1 -z --untracked-files=all`) and pass each path to the stage and the commit as its own single-quoted argument, never by pasting the listing into a command line; a listing that cannot be quoted safely is STOP `E-PROTECT`.
   - Stage what the docs update wrote with `git add -- <paths>`, where `<paths>` are the paths that `git status --porcelain --untracked-files=all` lists, except those under `.dev/`
   - then run `uv run --no-project python scripts/release_prep.py check X.Y.Z --base origin/<base> --docs`; on `CHECK_FAILED` STOP `E-PROTECT`, naming the leg and the report path, with no repair and nothing unstaged
   - and commit with `git commit -m "docs(release): sync the docs of X.Y.Z" -- <paths>`
   - A docs commit that exits with an error, or whose output says a hook changed files, is STOP `E-DOCS-COMMIT`: retry nothing and never skip the hooks.
   - Run `propose` once more with the arguments of Wave 1. A `REFUSED` line is the result: print it and push nothing (this is where a changelog line that development gained during the docs update is seen). A `state=synced` line goes on to Wave 3.
   - Exit: HEAD holds the prep commit and the docs commit.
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
| `PREP_IN_PROGRESS` with `state=committed` | Not a stop by itself: run the check (the docs check when docs paths are staged); a pass goes to the docs update of Wave 2 and the prep commit is never made twice, a failed leg is STOP `E-CHECK` (the commit exists and is not amended) |
| `PREP_IN_PROGRESS` with `state=synced` | Not a stop: run the check, then go to Wave 3; there is no second docs update and no second docs commit |
| No version: `PROPOSED`, `PREP_PR_OPEN` or `PREP_PR_MERGED` | Not a stop: show the facts and the line, name at most one version, the owner types it; nothing written |
| `CHECK_FAILED` after 2 repairs, or on a leg no edit of this skill repairs | STOP `E-CHECK` naming the leg; the working tree is left as it is |
| The scope leg says task paths are staged | Not a failure: commit with the pathspec line; the task files stay staged and out of the commit |
| The commit exits with an error, or a hook changed files | STOP `E-COMMIT`; nothing is retried and the hooks are never skipped; no prep commit exists, so a rerun starts at Wave 2 |
| The docs update did not finish (`DOCS_SYNC` ended `failed`, printed no result block, or could not start) | STOP `E-SYNC` with next: the docs update did not finish; read its report at `<report_path>` (or: no report was written), fix what it names, then run `/sc:release-prep X.Y.Z` again: the rerun starts the docs update again over the files it left; nothing is pushed |
| The docs update changed a file prep owns (the byte diff of the five paths is not empty, or the docs check of Wave 2 failed a leg) | STOP `E-PROTECT` with next: the docs update changed what prep protects: `<path or leg>`; its report is at `<report_path>` (or: no report was written); discard that change (restore a changed file from the prep commit, remove a new file), then run `/sc:release-prep X.Y.Z` again; nothing is repaired here and nothing is pushed |
| The docs commit exits with an error, or a hook changed files | STOP `E-DOCS-COMMIT` with next: the prep commit stands and the docs are staged; fix what the hook names and commit them with the title `docs(release): sync the docs of X.Y.Z`, or run `/sc:release-prep X.Y.Z` again; the docs update's report is at `<report_path>` (or: no report was written); nothing is retried and the hooks are never skipped |
| `git branch --show-current` answers nothing (detached HEAD) | STOP `E-SUBMIT`: there is no head branch to give pr-submit; nothing is pushed |
| pr-submit does not start, or ends with no pull request (the last `propose` line is not `PREP_PR_OPEN`) | STOP `E-SUBMIT`; both commits stay, so a rerun goes straight to Wave 3 |
| `PREP_PR_OPEN` | The line is the result; the owner merges, then reruns with the version typed |
| `CHECK_FAILED` on `check --pr` | No repair of a merged pull request: print the line, its next text says how to fix on a fresh branch |

## Will Do

- Read the state before any write and print the script's last line.
- Edit the five paths and nothing else; the docs update goes through `DOCS_SYNC`.
- Run the check before it stages and commits.
- Run the docs update once, through `DOCS_SYNC`, after the prep commit and before the pull request, and commit what it wrote as a second commit.
- Open the prep pull request only through pr-submit.
- Stop at the owner's hand merge.

## Will Not Do

- Push, merge, tag, approve or use `--admin`; pr-submit pushes the prep branch and the owner merges.
- Run a step of the page after the prep stop, or any release testing or release command, or print a command for a person to run in place of `DOCS_SYNC`.
- Choose the version for the owner (it shows the facts and may propose one by the Step 1 rule of the page, and the owner types it), or make a worktree or a checkout.
- Post to GitHub except through pr-submit, or ask the owner a question.
- Edit a file outside the five paths, except through `DOCS_SYNC`, which commits apart and leaves the five untouched.
- Write a status or escalation sentence of its own beyond the three sentences above the result line.
