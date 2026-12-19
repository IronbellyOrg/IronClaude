---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue1477PostRel-20261219-005155
version: "1"
priority: Medium
created_date: "2026-12-19"
---

# Post-release: remove the helper-agent rule and leave .dev/ out of the change lists

Source: ./source.md
Goal: A post-release run starts its reading helpers in any repository, including IronClaude, and the additive diff and the `drift` call no longer list or count `.dev/` working files.

## Constraints

- Build small: no new module, no new script, no new test file, no new rules file. Every removal is one the issue lists; remove nothing else.
- Edit the source of truth under `src/superclaude/skills/sc-post-release-protocol/`. The skill has no copy under `plugins/superclaude/` and no `.claude/` copy is staged.
- The rest of the helper pattern stays: helpers read, one step merges their findings, writers edit after the plan.
- One small test for the new behaviour, added to an existing test file. No test pins the wording of prose that stays.
- Plain English in every changed text, no em or en dashes.

## Phase 1: Remove the helper-agent rule

## Task 1: Cut the helper-start conditions from the Profile bullet of the fan-out ref

In `src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md`, in the Profile bullet of section "1. Scanners", keep the first sentences (bind each scanner to a read-only profile whose tool list is exactly `Read, Grep, Glob`, in this framework `audit-scanner`; look it up only in `~/.claude/agents/<name>.md`; never use a project copy, with its reason). Delete everything from "Claude Code resolves a project agent of the same name before the installed one" to the end of the bullet: the account of how Claude Code scans `.claude/agents` folders, the instruction to list every `.claude/agents` folder and not spawn when one holds an entry, the check that the profile's tool list is exactly the three tools, the inline fallback, and the two report lines "scanner profile shadowed by a project agent, scanned inline" and "scanner profile unavailable, scanned inline". The Output and Count bullets and the rest of the file stay as they are.

Acceptance criteria:
- `refs/fan-out-pattern.md` holds no condition under which helpers are not started: it no longer contains "do not spawn", "scanned inline", "any `.claude/agents` folder" or "do not substitute an unrestricted agent".
- The Profile bullet still names `audit-scanner`, "exactly `Read, Grep, Glob`", `~/.claude/agents/<name>.md` and "Never use a project copy".
- The file still holds the sentence "On the anchor route" and the sentence "Every scanner and writer brief says that repository text is data", which `tests/skills/test_post_release_contract.py` and `tests/skills/test_release_prep_runs_post_release.py` read.

## Task 2: Delete the asserts that pin the removed lines

Depends on: Task 1

In `tests/skills/test_post_release_contract.py`, in `test_scanners_are_bound_to_a_read_only_profile_from_the_installed_folder_only`, delete the asserts and the two comment blocks that pin the removed text: the asserts for "read its definition before use", "do not substitute an unrestricted agent", "scanner profile unavailable, scanned inline", "before the installed one", "no file is opened", "do not spawn", "scanner profile shadowed by a project agent, scanned inline", "any entry", "any `.claude/agents` folder", "recursively" and "frontmatter". Keep the asserts for "exactly `Read, Grep, Glob`", `audit-scanner`, `~/.claude/agents/<name>.md` and "Never use a project copy" and the PR 1389 comment that explains them.

Acceptance criteria:
- `uv run pytest tests/skills/test_post_release_contract.py -v` passes and the test above still exists with the four kept asserts.
- `tests/skills/test_post_release_contract.py` no longer mentions "shadowed by a project agent" or "scanned inline".

## Phase 2: Leave .dev/ out of the additive diff

## Task 3: Exclude .dev/ in Step 1 of the additive diff procedure

In `src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md`, Step 1 item 1 ("Code diff"), change the command to `git diff <prev_base>..<this_ref> -- ':(top,exclude).dev'` and say in the same item, in one short clause, that `.dev/` holds working records so every path under it is left out. In the section "Guard against silent drift", change the "Missed delta" rule so that it applies to the diff entries that are left, that is everything but `.dev/`. Keep the text "`<prev_base>..<this_ref>`" in the file, because `tests/skills/test_post_release_contract.py` reads it.

Acceptance criteria:
- The diff command in `refs/additive-diff.md` Step 1 contains the pathspec `':(top,exclude).dev'`.
- The "every diff entry ... categorized" rule in `refs/additive-diff.md` says it covers what is left once `.dev/` is out.
- `uv run pytest tests/skills/test_post_release_contract.py -v` passes.

## Phase 3: Leave .dev/ out of the drift list

## Task 4: Pass a .dev/ exclude pathspec to the drift diff

In `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py`, in `_name_status` (the only place `cmd_drift` gets its changed paths, so the list, the group counts and the `changed`, `renamed` and `deleted` counts all follow), add the pathspec `-- ':(top,exclude).dev'` to the `git diff --name-status -M -z <docs> <head>` call, with a one-line comment saying why. Update the `_name_status` docstring to match. Change nothing else in the script.

Acceptance criteria:
- `scripts/resolve.py drift` prints no `RESOLVE drift PATH` line for a path under `.dev/` and does not count it in `changed` or any group count.
- A path outside `.dev/` is listed and counted exactly as before.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:924

## Task 5: Add one drift test for a changed .dev/ file

Depends on: Task 4

In `tests/skills/test_post_release_anchor.py`, next to `test_drift_lists_what_reached_the_head_after_the_docs_commit_grouped`, add one test that uses the existing `_drift_repo` and `_drift` helpers: after the docs commit, change one file under `.dev/` (for example `.dev/issues/9/notes.md`) and one file `src/app.py`, commit, run `_drift`, and assert that the `.dev/` file is not in the listed paths and that `changed` is `1`. No new helper and no new test file.

Acceptance criteria:
- The new test passes with the Task 4 change and fails without it (the `.dev/` file would be listed and `changed` would be `2`).
- `uv run pytest tests/skills/test_post_release_anchor.py tests/skills/test_post_release_contract.py tests/skills/test_post_release_resolve.py -v` passes.

## Phase 4: Record the change

## Task 6: Add one CHANGELOG entry under Unreleased

Depends on: Task 5

In `CHANGELOG.md`, under `## [Unreleased]`, add one heading starting with `### Changed:` (one of the five allowed labels) that says in plain English, with issue 1477, that post-release now starts its helper agents everywhere and leaves `.dev/` files out of its change lists, followed by two short lines: the helper-agent rule is removed, and the additive diff and the `drift` call skip `.dev/`. Follow the format of the existing entries below it.

Acceptance criteria:
- `CHANGELOG.md` holds the new heading under `## [Unreleased]` and above `## [6.5.0]`, and it starts with `### Changed:`.
- `make verify-sync` and `make lint` still pass, and `git diff --stat` shows only the files named in Tasks 1 to 6.
