---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-workflowSource-20261217-061712
version: "1"
priority: Medium
created_date: "2026-12-17"
---

# Fix the two /sc:release defects the real run found (issues 1431 and 1433)

Source: ./source.md
Goal: A finished release no longer leaves a merge-back checkout that blocks the next release's `open --kind back`, and a `/sc:release` run in state `DONE` asks the go again before it posts the evidence or closes any issue; each fix has a test that failed on the unchanged code first.

## Constraints

- Edit only `src/superclaude/skills/sc-release-protocol/scripts/release.sh`, `src/superclaude/skills/sc-release-protocol/SKILL.md` and `tests/skills/test_release_protocol.py`. The `.claude/` copies come from `make sync-dev` and are not edited by hand.
- Every fix gets a test that is written and run first, fails on the unchanged code, and is saved with its failing output under `./artifacts/`. New tests read only tracked files (the skill, the script and the scratch repository the test file builds), never a file under `.dev/`.
- `worktree_remove` stays unforced: no `--force` or `-f` on any `git worktree` call, and a dirty checkout stays in place.
- The existing pins stay true: the DONE row prefix `| `DONE` | wave 6, after the `gh release view` line` and the phrase `fails with `why=wrong_state` in `DONE`` (test lines 4026-4029 and 4216), the absence of `outside `TAGGED`` from the DONE row (4217), the wave 5 header text (4037-4042), the wave 5 phrases (4199-4202), the substring `not on `TAGGED`` of The go section (4274) and the wave 6 order (4330-4340).
- Another pull request (issue 1374) may change the result block of the same SKILL.md. Keep every SKILL.md edit small and local, and do not touch the result block, the Return contract section or `templates/result.md`.
- Staging: `.dev/tasks/` stays staged (this package and its `./artifacts/` included); `.dev/issues/` and `.dev/troubleshoot/` are never committed, and no `.claude/` path is staged.
- Decided, no change: the go prompt that printed `Checks: FAILURE` (the script re-reads the checks at the tag, `release.sh:920`) and the go typed before it was asked (SKILL.md lines 82 and 177 already say only the exact reply counts). These two are recorded in the pull request, not changed.

## Phase 1: The leftover-checkout defect is pinned by tests that fail today

## Task 1: Add the leftover-checkout tests and update the pinned stop line

Edit `tests/skills/test_release_protocol.py` in the open tests (next to `test_open_branch_checked_out_elsewhere` at line 2376). Use the existing helpers `scratch`, `run_open`, `folder_of`, `tagged_state`, `worktree_heads`, `assert_open_only_wrote_its_own_checkout` and `OPEN_WRITES`. Build each leftover as an older version's folder `ironclaude-release-back-<older version>` directly in `scratch.tmp`, made with `git worktree add` on the release branch after the main work tree has been switched off that branch (git allows a branch in one worktree only).

Write these tests, run them against the unchanged script, and save the failing output to `./artifacts/t1-fail-first.log`:
- a clean older own checkout holding the release branch: `open X --kind back` in the tagged state removes it and reaches `NEXT open_pr`, with no `worktree remove --force` call
- a dirty older own checkout: exit 1, the last line is `CHECK open fail why=checkout_failed folder=<that folder>`, the dirty file survives
- a checkout that is not the script's own (named without the `ironclaude-release-` prefix, directly in the temp root) holding the release branch: exit 1, the last line is `CHECK open fail why=branch_checked_out_elsewhere head=<head> folder=<its path>`, nothing is removed
- a checkout that carries the `ironclaude-release-` prefix but sits in a subfolder of the temp root (so its parent folder is not the temp root) holding the release branch: the same stop line naming that folder, nothing removed (this pins the parent-folder half of the ownership rule)
- the caller standing inside the older own checkout: exit 1, `inside_checkout` naming that folder, the folder still exists
- the `merge_back_done` skip (merge-back already done after a declined tag) removes this version's own leftover folder and prints `CHECK open skip why=merge_back_done`

Change `test_open_branch_checked_out_elsewhere` so its expected last line is `CHECK open fail why=branch_checked_out_elsewhere head=candidate folder=<the main work tree path>`.

Acceptance criteria:
- Each new test, and the changed `test_open_branch_checked_out_elsewhere`, fails when run against the unchanged `release.sh`, and the failing output is saved at `./artifacts/t1-fail-first.log`.
- Every new test that runs `open` also calls `assert_open_only_wrote_its_own_checkout`, so a `--force` on any worktree call or a git write verb fails it.
- The file's other open tests (`test_open_checkout_failed_on_a_dirty_leftover`, `test_open_reuses_a_clean_current_leftover_checkout`, `test_open_with_an_open_pull_request_reports_it_and_removes_its_checkout`) are not edited and still pass on the unchanged script.

## Phase 2: `open` finds, removes or names the leftover checkout that blocks it

## Task 2: Make cmd_open remove its own older leftover and name any other holder

Depends on: Task 1

Edit `cmd_open` in `src/superclaude/skills/sc-release-protocol/scripts/release.sh` (the function at lines 624-715, dispatched at line 980; no other caller).

Define the folder prefix `ironclaude-release-` once, in a shell variable used by the folder line (674) and the new check. Replace the yes/no holder check at lines 700-702 (`other=$(git worktree list --porcelain ... found + 0)` then `fail open why=branch_checked_out_elsewhere "head=$head"`) with a lookup that collects every `worktree <path>` line seen before a `branch refs/heads/<head>` line (git normally holds a branch in one worktree, so the list normally has one path, but the code handles each holder). Decide who owns each holder: it is the script's own leftover only when its parent folder equals `dirname "$folder"` (the `real_path`-resolved temp root) and its name starts with the prefix. If any holder is not an own leftover, stop first with `fail open why=branch_checked_out_elsewhere "head=$head" "folder=<that holder path>"` and remove nothing. Otherwise remove each own leftover with the existing `worktree_remove` (dirty stays and fails `checkout_failed folder=<it>`; a caller inside it fails `inside_checkout`), then the run continues to the `local_branch_ahead` check at line 705.

On the `merge_back_done` return (lines 665-671) remove this version's own leftover folder when it exists before returning, so the folder is computed before that return. Leave the `wrong_state` handling of state `DONE` (lines 661-664) as it is.

Acceptance criteria:
- All tests added in Task 1 pass, including the changed `test_open_branch_checked_out_elsewhere`, and the unchanged open tests of `tests/skills/test_release_protocol.py` still pass.
- No `git worktree` call in the script carries `--force` or `-f`, and `open` still writes only `git worktree add`, `git worktree remove`, `git fetch` and `git worktree prune` (the comment above `cmd_open` and `assert_open_only_wrote_its_own_checkout` agree).
- The header comment of `cmd_open` says it also removes the script's own older leftover checkouts that hold the head branch, and the `folder=` key is named in it.

## Phase 3: The skill text tells the model to run `open` again and names the new stop key

## Task 3: Add the wave 5 text test

Depends on: Task 1

Edit `tests/skills/test_release_protocol.py` next to `test_skill_reads_the_ci_checks_before_the_merge_back_merge` (line 4322). Add one test that reads the wave 5 text with the existing helper `wave_text("5. **Merge-back**", "6. **Report.**")` and checks that it says to change back to the project folder, to run `open X.Y.Z --kind back` again before the merge, and to do so also when the merge-back pull request is already open. Run it against the unchanged SKILL.md and save the failing output to `./artifacts/t3-fail-first.log`.

Acceptance criteria:
- The new test fails on the unchanged `SKILL.md` and its failing output is saved at `./artifacts/t3-fail-first.log`.
- The existing wave 5 tests (lines 4037-4042, 4199-4202 and 4322-4327) are not edited.

## Task 4: Spell out the second open in wave 5 and the folder key in the failed-reads row

Depends on: Task 3, Task 2

Edit `src/superclaude/skills/sc-release-protocol/SKILL.md`. In wave 5 (line 38, after "same two commands as wave 2, head the release branch, base the development branch"), say: after the pr-submit run change back to the project folder and run `release.sh open X.Y.Z --kind back` again before the merge, also when the merge-back pull request is already open, because that run removes the checkout and `open` can no longer do so once the state is `DONE`. Keep the wave 5 header text and every phrase listed in the Constraints. In the failed-reads row of `branch_checked_out_elsewhere` (line 154) add that the line carries `folder=` naming the checkout that holds the branch, that `open` itself removes its own older leftover, and that the owner removes any other holder by hand.

Acceptance criteria:
- The test of Task 3 passes, and every test in `tests/skills/test_release_protocol.py` and `tests/commands/test_release_command.py` still passes.
- The wave 5 header (`5. **Merge-back** (in `TAGGED`; ... in `DONE` go to wave 6)`) is unchanged, and the result block and Return contract sections are untouched.

## Phase 4: A run in state DONE asks the go before the evidence post and the closes

## Task 5: Add the DONE go test

Depends on: Task 3

Edit `tests/skills/test_release_protocol.py` next to `test_skill_resume_rows_say_where_the_go_and_the_title_come_from` (line 4205), using the existing helpers `skill_text`, `skill_section` and `wave_text`. Add one test that checks: the DONE row says the run asks the go again and closes nothing without it; wave 6 (`wave_text("6. **Report.**", "## The go")`) holds the sentence "In `DONE` ask the go first" before its first `gh issue comment <parent>` and before `gh issue close`; the go section says `TAGGED` or `DONE` for the tag-message build; the Declined or unanswered go section has a bullet for `DONE` that says no issue is closed. Run it against the unchanged SKILL.md and save the failing output to `./artifacts/t5-fail-first.log`.

Acceptance criteria:
- The new test fails on the unchanged `SKILL.md` and its failing output is saved at `./artifacts/t5-fail-first.log`.
- The existing DONE tests (lines 4026-4029, 4216-4217, 4274 and 4330-4340) are not edited.

## Task 6: Put the go in the DONE row, wave 6, The go and the unanswered-go list

Depends on: Task 5, Task 4

Edit `src/superclaude/skills/sc-release-protocol/SKILL.md` only, five places. The DONE row (line 23): keep its prefix and the `fails with `why=wrong_state` in `DONE`` phrase, and add that the run asks the go again first, built from the tag message, and closes nothing without it. Wave 6 (line 46), first sentence after "6. **Report.**": "In `DONE` ask the go first (see The go): the closes are on its list even when no merge or tag is left, so without it post no evidence and close nothing, and end `stopped` with `next:` saying the go is awaited for the closes; when the parent issue is already closed and no row issue is open there is nothing left to ask, post nothing, and the run is `complete`." This sentence holds neither `gh issue comment <parent>` nor `gh issue close`. The go section (line 82): the tag-message build covers `TAGGED` or `DONE`, and in `DONE` the go covers line names only the evidence post and the closes. Line 76: keep `not on `TAGGED`` and extend the sentence so it also excludes `DONE` from the `PREP` stop. Declined or unanswered go (after line 100): add one bullet for `DONE`: the run ends `stopped`, nothing is posted, no issue is closed, and `next:` says the go is awaited for the closes.

Acceptance criteria:
- The test of Task 5 passes, and every test in `tests/skills/test_release_protocol.py` and `tests/commands/test_release_command.py` still passes, including the pins listed in the Constraints.
- The DONE row has no `outside `TAGGED`` text, no `gh issue close` or `gh issue comment` text appears in the command file `src/superclaude/commands/release.md`, and the result block and Return contract sections of SKILL.md are untouched.
- After Tasks 1 to 6, `make lint` passes, `make sync-dev` then `make verify-sync` exits 0 (the `.claude/` copies it writes are not staged), and `uv run pytest tests/skills/test_release_protocol.py tests/commands/test_release_command.py -q` passes.
