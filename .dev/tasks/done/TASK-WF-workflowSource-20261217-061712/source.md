# Fix the two /sc:release defects the real run found (issues 1431 and 1433), one pull request

Source of truth for the plan: the two troubleshoot reports (root cause confirmed at HEAD acc38359b, integration):

- Issue 1431: `.dev/troubleshoot/bug-finished-release-leaves-merge-back-20261217060401/REPORT.md`
- Issue 1433: `.dev/troubleshoot/bug-done-release-closes-issues-no-go-20261217060401/REPORT.md`
- Issue summaries and acceptance criteria: `.dev/issues/1431/issue-summary.md`, `.dev/issues/1433/issue-summary.md`
- Real-run evidence (outside this checkout): `/home/coder/workspaces/worktrees/IronClaude/real-run-release/.dev/issues/1269/real-run/`

Files in scope (edit only `src/`; `.claude/` copies come from `make sync-dev` and are never staged):

- `src/superclaude/skills/sc-release-protocol/scripts/release.sh`
- `src/superclaude/skills/sc-release-protocol/SKILL.md`
- `tests/skills/test_release_protocol.py`

Rules for the whole plan: every fix gets a test that FAILS first on today's code (write and run the test before the fix, record the failing output); new tests read only tracked files (no `.dev/` files); never `--force` a worktree remove; `worktree_remove` stays unforced; the existing pins of the DONE row prefix (test lines 4026-4029) and the `why=wrong_state` phrase (4216) stay true; do not stage or commit `.claude/` or `.dev/issues/` or `.dev/troubleshoot/`; `.dev/tasks/` stays staged. Another pull request (issue 1374, release-prep runs post-release) may change the result block of the same SKILL.md: keep edits small and local; do not touch the result block or its template.

## Part A - issue 1431: a finished release leaves its merge-back checkout; the next merge-back stops `branch_checked_out_elsewhere` and names no folder

Root cause (one place where the callers meet): `cmd_open` in release.sh. The check at lines 700-702 stops when ANY worktree holds the head branch, while the removal code (681-699) knows only this version's folder `${TMPDIR:-/tmp}/ironclaude-release-$KIND-$VERSION` (line 674). So a leftover checkout of an older version is never found or removed, and the stop line does not name the holder. Nothing removes the finished release's checkout: wave 5 (SKILL.md:38) never spells out the second `open`, and in state DONE `open --kind back` fails `wrong_state` (661-664).

Design (decided):

1. In `cmd_open`, replace the yes/no holder check with a lookup of the holder folders (read `git worktree list --porcelain`, keep the `worktree <path>` line before each matching `branch refs/heads/<head>` line). One shell variable holds the folder prefix `ironclaude-release-` and is shared by line 674 and the new check.
2. A holder is the script's OWN leftover only when its parent folder equals `dirname "$folder"` (the already `real_path`-resolved temp root) and its name starts with that prefix. Own leftovers are removed with the existing unforced `worktree_remove`: a dirty one stays and stops `checkout_failed folder=<it>`; a caller standing inside it stops `inside_checkout` (existing behaviour of `worktree_remove`).
3. If any holder is NOT an own leftover (the main checkout, a foreign worktree, an own-prefix folder is irrelevant if it holds a different branch): stop first, remove nothing: `fail open why=branch_checked_out_elsewhere "head=$head" "folder=<holder path>"`. Keep the check order: foreign holder stops before any removal.
4. On the `merge_back_done` return (release.sh:665-671) also remove this version's own leftover folder when present (compute `folder` before that return).
5. DONE with kind back keeps failing `wrong_state` (the older checkout is removed by the next release's `open`, which is the case that blocks).
6. SKILL.md wave 5 (line 38): after the pr-submit run, change back to the project folder and run `open X.Y.Z --kind back` again BEFORE the merge, as wave 2 says; also run `open` again when the merge-back pull request is already open (that run removes the checkout). Add the new `folder=` key to the `branch_checked_out_elsewhere` row of the failed-reads table (SKILL.md:154) and say a leftover of an older release is removed by `open` itself.

Acceptance criteria (tests, each fails first on today's code):

- A1: an older version's clean own checkout holding the head branch is removed (no `--force` call) and `open` of the next version reaches `NEXT open_pr`; the old folder is gone.
- A2: an older dirty own checkout stays, `open` exits 1 with `checkout_failed` naming that folder, the file survives.
- A3: an unrelated worktree (outside the temp root or without the prefix) holding the head branch is kept; the stop line is `CHECK open fail why=branch_checked_out_elsewhere head=<head> folder=<its path>`; nothing is removed.
- A4: a caller standing inside the older own checkout stops `inside_checkout folder=<old>`; nothing removed.
- A5: the `merge_back_done` skip removes this version's own leftover folder.
- A6: update the existing pinned test `test_open_branch_checked_out_elsewhere` (2376-2383) to the new line with `folder=`; `assert_open_only_wrote_its_own_checkout` still holds in every new test.
- A7 (text test): wave 5 of SKILL.md names the second `open`, the project folder, before the merge, and the already-open case.

## Part B - issue 1433: in state DONE the model sometimes closes the row issues and the parent without asking the go

Root cause: the DONE row (SKILL.md:23), wave 6 (46-54) and the "Declined or unanswered go" section (93-100) never put the go in front of the evidence post and the closes. Only the global line 15 reaches DONE, and two real sessions ignored it (one read the earlier go as still covering the closes, one read closes as not "permanent").

Design (decided), all in SKILL.md, no script change:

1. DONE row: keep the prefix `| `DONE` | wave 6, after the `gh release view` line` and the phrase `fails with `why=wrong_state` in `DONE``; add that the run asks the go again first, built from the tag message, and closes nothing without it.
2. Wave 6, first sentence: "In `DONE` ask the go first (see The go): the closes are on its list even when no merge or tag is left, so without it post no evidence and close nothing, and end `stopped` with `next:` saying the go is awaited for the closes." That sentence contains no `gh issue close` or `gh issue comment <parent>` text (the order test looks for the first typed write). Ask the go only when something is left to do: when the parent issue is already closed and no row issue is open, post nothing and ask nothing (the run is `complete`).
3. The go section: "On `TAGGED`" becomes "On `TAGGED` or `DONE`" for the tag-message build; in DONE the covers line names only the evidence post and the closes. Keep the substring "not on `TAGGED`" of line 76 (pinned at test 4274) and extend it to DONE.
4. Declined or unanswered go: add one bullet for DONE: ends `stopped`, nothing posted, no issue closed, `next:` says the go is awaited for the closes.
5. The evidence comment waits for the go (line 46: a run that ends `partial` or `stopped` posts no evidence comment).

Acceptance criteria (one test, fails first): the DONE row says it asks the go again and closes nothing without it; wave 6 holds the ask-first sentence before the first `gh issue comment <parent>` / `gh issue close`; the go section says `TAGGED` or `DONE`; the Declined section has a DONE bullet with "no issue is closed". Existing tests at 4026-4029, 4216-4217, 4274, 4330-4340 still pass.

## Decisions on the two observations that were not filed (recorded; no code or text change)

1. The go prompt of a red-check run printed `Checks: FAILURE` and still asked for the go; the tag step then stopped `CHECKS` (session c4c). Decision: no change. The go prompt is designed to show the check state (SKILL.md:62); the script gate is authoritative and re-reads the checks at the moment of the tag (release.sh:920 `checks`), and a red head can turn green between asking and tagging, so asking is not wrong. Nothing was lost: no write happened before the stop.
2. The model accepted a go typed before it asked (session c5-a3). Decision: no change. SKILL.md already says "Print one go prompt and accept only its exact reply" (line 177) and "Only that reply counts" (line 82), and the script re-checks `--go` against the record commit (release.sh:856, 468). The slip was a test driver typing into a busy session, and a model-behaviour slip cannot be pinned by a file test.

## Verification

`uv run pytest tests/skills/test_release_protocol.py tests/commands/test_release_command.py -q`, then the full suite compared with a clean checkout of `origin/integration`; `make lint`; `make sync-dev` then `make verify-sync`.
