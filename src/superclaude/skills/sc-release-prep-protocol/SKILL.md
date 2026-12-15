---
name: sc:release-prep-protocol
description: "Behavioral protocol for /sc:release-prep: prepare a release in a fixed order. A read-only script reports where prep stands and checks the result; this skill runs the release page's prep items, runs the check before it commits, opens the prep pull request through /sc:pr-submit and stops at the owner's hand merge."
allowed-tools: Read, Write, Edit, Bash, Skill
---

# /sc:release-prep protocol

The command has already validated the arguments: an optional version `X.Y.Z` and an optional `--pr <n>`. This skill runs in a person's own session, in a prep worktree cut from the development tip. It edits five files, commits them, opens one pull request and stops where the owner has to merge it. It keeps no state file: every run starts by reading the tree, the pull request and the tags again.

## Repository and GitHub call rules

- `<R>` is the `origin` repo and nothing else is consulted. The script `scripts/release_prep.py` is the only reader of state and the only source of the word that routes the run. Run it as `uv run --no-project python scripts/release_prep.py <propose|check> ...` and read only its last line.
- The release page `docs/developer-guide/release-procedure.md` owns the prep items it holds (Step 1 and Step 2 items 1 to 6). Run them in the page's order, by title, and copy none of its lines. This skill owns the gates and the two lines the page lacks: the stage line and the commit line.
- Edit and stage exactly five paths: `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md`, `docs/releases/vX.Y.Z.md` and `src/superclaude/cli/install_retired_data.py`.
- The prep pull request goes through `/sc:pr-submit --monitor 3` only, never with a frozen head, because review fixes are wanted on it.
- Plain English, no em or en dashes.

## Waves

1. **Wave 0, intake.** `scripts/release_prep.py` must exist at the top of the checkout, else STOP `E-NO-SCRIPT`. `origin` must resolve and be GitHub, else STOP `E-NO-ORIGIN`. Run `gh auth status` (failure is STOP `E-GH-AUTH`, before any other call). Nothing is written.
2. **Wave 1, state.** Run `propose` (with the version when one was given, and with `--pr <n>` when the owner typed a pull request number) and route by the word of its last line. With no version given, print the line and stop whatever its word is: `PROPOSED` also names one version with its reason, and `PREP_IN_PROGRESS` tells the owner to run again with that version; nothing is written. With a version: `REFUSED` or `PREP_PR_OPEN`: print the line and stop. `PROPOSED` or `PREP_IN_PROGRESS`: go to Wave 2. `PREP_PR_MERGED`: go to Wave 4.
3. **Wave 2, edit.** Run the page's prep items in order (precondition, version places, changelog cut, release notes from the template, retire data) and skip an item whose result is already on disk, saying `already_final`.
   - Run `uv run --no-project python scripts/release_prep.py check X.Y.Z --base origin/<base>`, where `<base>` is the `base=` value of the last line. On `CHECK_FAILED` repair that leg and run it again, at most 2 repairs, then STOP `E-CHECK` naming the leg.
   - Only after the check passes, stage with `git add pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py`
   - and commit with `git commit -m "chore(release): prepare X.Y.Z"`
   - or, when `git diff --cached --name-only` lists a path outside those five (task files under `.dev/tasks/` stay staged), commit with `git commit -m "chore(release): prepare X.Y.Z" -- pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md src/superclaude/cli/install_retired_data.py`
4. **Wave 3, pull request.** Run `/sc:pr-submit --monitor 3 --head <branch> --base <base> --title "chore(release): prepare X.Y.Z"` through the Skill tool, then run `propose` once more. Its `PREP_PR_OPEN` line is the result. Prep stops here: the owner merges the pull request in GitHub, then runs the command again. This skill never runs a later step of the page.
5. **Wave 4, after the merge.** Run `check X.Y.Z --pr <n>` with the number the owner typed, else the number `propose` printed. A pass ends with the line that names the next command and the merge commit sha.

## Return contract

One line, printed last, also after a stop: the last line of the script unchanged, or for a stop of Wave 0 or `E-CHECK` the line `RELEASE_PREP STOPPED code=<E-...> next: <one sentence>`. Above it at most three plain sentences: what was done, which pull request, what the owner does next. There is no second summary.

## Error handling

| Scenario | Behavior |
|---|---|
| Script missing from the top of the checkout | STOP `E-NO-SCRIPT`: runs only in an IronClaude checkout that has `scripts/release_prep.py`; nothing written |
| No `origin`, or not GitHub | STOP `E-NO-ORIGIN` |
| `gh auth status` fails | STOP `E-GH-AUTH`, before any other call |
| `REFUSED token=<t>` | Not a stop of the skill: the line is the result, nothing was written |
| `CHECK_FAILED` after 2 repairs | STOP `E-CHECK` naming the leg; the working tree is left as it is |
| `PREP_PR_OPEN` | The line is the result; the owner merges, then reruns |
| `CHECK_FAILED` on `check --pr` | No repair of a merged pull request: print the line, its next text says how to fix on a fresh branch |
| pr-submit ends with no pull request | The result carries its status; the next run goes to Wave 2, which is idempotent |

## Will Do

- Read the state before any write and print the script's last line.
- Edit the five paths and nothing else.
- Run the check before it stages and commits.
- Open the prep pull request only through pr-submit.
- Stop at the owner's hand merge.

## Will Not Do

- Push, merge, tag, approve or use `--admin`; pr-submit pushes the prep branch and the owner merges.
- Run a step of the page after the prep stop, or any release testing, release or post-release command.
- Choose the version by a heading rule, or make a worktree or a checkout.
- Post to GitHub except through pr-submit, or ask the owner a question.
- Edit a file outside the five paths.
