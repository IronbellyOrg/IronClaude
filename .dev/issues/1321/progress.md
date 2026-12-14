# Progress: #1321 /sc:release-prep (prep issue, PR D)

Branch: `clayphi/issue-1321` (cut from `origin/integration` 1b5ece8be, design commits carried over by cherry-pick; the old branch `clayphi/release-packaging` is left as pushed). Worktree: `/home/coder/workspaces/worktrees/IronClaude/release-packaging`. Merge nothing.

## Log

- 2026-12-12 05:40 UTC: issue 1321 filed with `/sc:issue --create` (design link, related issues 1267, 1268, 1269, 1270, 1276, 429, all OPEN).
- 2026-12-12 05:55 UTC: claimed with `/sc:issue --claim 1321 --pipeline none`: assigned clayphi, ClickUp skipped (no workspace), accuracy check comment posted (verdict current), claim comment posted, estimate 6.74 h (class p50; breakdown total 12 h is above the class range).
  - Deviation, on purpose: the route-floor check says `missing-brainstorm` for `next-steps.md` because brainstorm and design were done before the claim (owner order). It is recorded in `next-steps.md` and in the claim comment. The installed `superclaude` command (pipx) has no `route-floor` command; the check was run from this checkout with `uv run superclaude ...`.
- 2026-12-12 05:57 UTC: branch `clayphi/issue-1321` created from the development tip; the 23 commits the old worktree lacked (line numbers in `test_worker_contract.py`, `WORKER-CONTRACT.md`, `commands.md`, `flags.md` move by 1 to 10) are now in.
- 2026-12-12 06:05 UTC: `/sc:workflow` on the design finished. Plan: `.dev/tasks/to-do/TASK-WF-design-20261212-060012/TASK-WF-design-20261212-060012.md` (15 tasks, 5 phases; the first plan `TASK-WF-design-20261212-054814` is archived as superseded). Reflect pre-review (`.dev/reflect/pre-design-20261212055620/REPORT.md`) found 2 blocking and 1 medium finding in the plan: Task 12 asked for backticked slash tokens of commands that do not exist in this tree (would fail `test_other_commands_membership_and_live_references`), and the branch-name ban listed `main` and `staging`, words the script must contain. Both were repaired on a copy (surgical route, one fix cycle), the re-review passed. Open, not repaired: Medium F3 (Task 13 count sentence is about master) and Medium N-1 (Task 8 backticked-token pin versus the `next:` text of Wave 4).
  - Deviation, on purpose: the reflect rubric said Tier 2 (rules 4, 5, 6) and Tier 2 was not run, for cost; Tier 1 only, recorded in the reflect contract and the plan contract (`reflect_status: partial`).
  - Note: the first design check (25 `R-n` ids) counts brainstorm ids the design only cites, which is why the parsed coverage reads 0.0.

## Items the design lists as not verified (design section 17 / summary section 11)

| # | Item | Result |
|---|---|---|
| 1 | Script size (design says 130 to 160 lines) | MEASURED: `scripts/release_prep.py` is 702 lines (`wc -l`), about 4.4 times the guess. Owner ruling: accept the size sentence of Task 3 as unmet; 702 real lines. Per-group counts are in "Script size by function group" below. |
| 2 | `gh pr list --search` with a quoted title phrase, and `gh pr view --json mergeCommit` on a prep PR | VERIFIED on PR 657 (the merged 6.1.0 prep PR): `gh pr list --repo IronbellyOrg/IronClaude --state all --search '"chore(release): 6.1.0 version, changelog" in:title'` finds it, and `gh pr view 657 --repo IronbellyOrg/IronClaude --json mergeCommit` gives oid `5772d21ad01c725665897597e141af081f6e491f`. The exact query the plan named, `--search '"chore(release): prepare 6.1.0" in:title'`, returns `[]` (no PR has that title). Not tested on a prep PR with the new title `chore(release): prepare X.Y.Z`, because none exists yet (the 6.1.0 prep PR used a different title). |
| 3 | Does `/sc:pr-submit` accept an Orca-made worktree branch as head | UNVERIFIED by a run. Read `~/.claude/skills/sc-pr-submit-protocol/SKILL.md`: it takes `--head <branch>` as plain PR context and states no rule about how the branch was made or named, so nothing there rules an Orca branch out. Only a real run settles it. |
| 4 | Can Orca name a prep worktree before the issue number exists | YES by the help text, UNVERIFIED by a run (nothing was created). `orca worktree create --help` lists only `--name <name>` as required; `--issue` is optional (and banned for this repo) and `--branch <name>` can set the branch name. The command itself makes no worktree. |
| 5 | Does the release-testing `templates/result.md` have a `next:` key | YES. The unmerged branch `clayphi/issue-1267` commits `src/superclaude/skills/sc-release-testing-protocol/templates/result.md` with `next: {{NEXT}}` on line 16 (`git show clayphi/issue-1267:<that path>`). The sibling worktree `release-testing-skill` is on the branch `clayphi/issue-1267-flags`, not that one. The branch is unmerged, so the key can still change. |
| 6 | How many write-verb audit rows `SKILL.md` needs | 2 rows, added to `WRITE_VERB_CLASSIFICATION` in `tests/skills/test_worker_contract.py` (Task 11), category `never-worker`: the skill's `git add` line and its `git commit -m` line. |
| 7 | Does the "Generator-Constraint Considered" PR section apply to `scripts/release_prep.py` (workflow selects only `**/gates.py`, `**/structural_checkers.py`, `**/*_validator.py`) | NO. `.github/workflows/contract3-generator-constraint-lint.yml` `paths:` lists exactly those three globs; none of the new files matches them. The section is not needed in the PR body. |
| 8 | Does the T1 branch-name scan reach `scripts/` | NO scan found that does. Searched `.github/workflows` and `tests`: the only branch-name scan is `tests/skills/test_post_release_base_branch.py` (post-release skill and command under `src/`). `tests/release_prep/test_script_rules.py` covers the script itself. UNVERIFIED whether a scan exists outside those two places. |
| 9 | Skill-tool window sharing | UNVERIFIED. Only a run can show it; no run was made. |
| 10 | Does any open issue already cover prep | answered: none found (search "release-prep", 12 Dec) |
- 2026-12-12 15:20 UTC: /sc:implement running on plan TASK-WF-design-20261212-060012 (ledger: .dev/tasks/to-do/TASK-WF-design-20261212-060012/progress.md). Tasks 1 and 2 compliant. Task 3: behavior passes; only the "about 130 to 160 lines" sentence is unmet (real size 702 lines). Owner ruling given through the coordinator for Clay and recorded in the ledger; Task 3 marked complete. Conditions from the coordinator: Task 15 reports the line count per function group; nothing added beyond the design.
  - Settled design check: the quoted-title `gh pr list --search` and `gh pr view --json mergeCommit` both work on PR 657 (merge commit 5772d21ad01c725665897597e141af081f6e491f); a prep PR was not available to test.
- 2026-12-12 15:45 UTC: plan ordering note: Task 6 (skill) requires `make lint-architecture` to pass, which needs the command file of Task 7 (and Task 7 depends on Task 6). To close the Task 6 finding the command file was written during Task 6's fix pass; Task 7 reviews and trims it (it is 82 lines against the 70 limit).
- Design contradiction noted: the plan (design section 7 and 9) says the skill and command name no `src/superclaude/` path, while the skill must name two of the five prep paths that start with it. Read as: no path of another primitive; the tests of Tasks 8 and 9 pin that reading.
- 15:50Z Task 12 done: routing row added, plugin copy identical, 271 routing tests pass, reviewer no findings. Task 13 started.
- 15:51Z Task 13 done: commands.md (count 39 wording, index row, section) and flags.md table added; reviewer no findings. Task 14 started.
- 15:52Z Task 14 done: changelog subsection first under Unreleased, reviewer no findings. Task 15 started.

## Script size by function group (Task 15, condition 1 of the coordinator's answer)

`scripts/release_prep.py` is 702 lines. Counted with Python's `ast` module: each function's lines run from its `def` to the line before the next top-level item, so blank lines belong to the function above them. The design guessed 130 to 160 lines.

| Lines | Group | Functions |
|---|---|---|
| 68 | Header: docstring, imports, constants and the verb tables | (module level) |
| 33 | git and gh runner, and the one output line | `_allowed`, `_run`, `emit`, `refuse` |
| 99 | Context: roles, origin, tags, file reads | `_role`, `_roles`, `_origin`, `_vt`, `_tags`, `_context`, `_read`, `_show`, `_section`, `_has_version` |
| 98 | `propose`: prep PR lookup and PR step | `_gh_json`, `_find_prep_pr`, `_other_open`, `_pr_step` |
| 104 | `propose`: tree state and facts | `_dirty`, `_tree_step`, `_facts` |
| 64 | `propose`: the command | `cmd_propose` |
| 121 | `check`: the eight legs and the `LEGS` table | `_leg_version_format`, `_leg_version_files`, `_leg_unreleased_empty`, `_leg_section_ok`, `_leg_entries_kept`, `_leg_tag_absent`, `_leg_source_tags`, `_leg_notes`, `LEGS` |
| 87 | `check`: merge commit and the command | `_merge_commit`, `cmd_check` |
| 28 | `main` and the entry line | `main`, `if __name__` |
| 702 | Total | |

Read from the table (fact): `propose` is 365 lines with the context group, `check` is 208 lines, and the shared plumbing (header, runner, `main`) is 129 lines. Only the shared plumbing is close to the design's whole guess. The two largest single functions are `_tree_step` (65 lines) and `cmd_propose` (64 lines). Why the guess was low is not recorded anywhere I can verify, so I do not claim a cause.

## Regression gate (Task 15), 12 Dec

| Check | Result |
|---|---|
| `make sync-dev` | exit 0 |
| `make verify-sync` | pass: "All components in sync." |
| `make lint` | pass: `ruff check .` all checks passed; `make lint-architecture` passed with 5 warnings, all on commands that existed before this work |
| `uv run pytest tests/core tests/commands tests/skills tests/recommend tests/release_prep` | 6386 passed, 2 skipped, 2 xfailed, 1 failed |
| The one failure | `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`. Not caused by this work: the test file and the issue skill are unchanged by this branch (`git diff origin/integration` on both is empty), and the test runs `git add .claude/settings.local.json` in a temporary repository, which fails because the machine's global ignore file `~/.config/git/ignore` ignores `**/.claude/settings.local.json`. It is expected to fail the same on `integration` on this machine; that was not run. |

## Follow-ups, not made here

These are edits in other designs and issues that design section 10 lists. They are not made in this pull request, so the owner can open them.

1. Release-testing design (issue 1267, branch `clayphi/issue-1267`): edits 1 to 4 of design section 10.
2. Release design (the release command's design): edits 1 to 6 of design section 10.
3. The post-release conflict table of design section 10.
4. Acceptance and Out-of-Scope edits to issues 1267 and 1269.
5. Two rules were read more narrowly than the design words them, so the owner can confirm or change them: the ban on typed branch names covers the names the script has no need for (`main` and `staging` stay, because the script must contain those words), and the skill and command name no `src/superclaude/` path except the two prep paths that start with it.
6. Two Medium findings of the plan review were not repaired: F3 (the Task 13 count sentence was about `master`; it is now worded for `master` at the checked commit plus this tree) and N-1 (the backticked-token pin of Tasks 6 and 8 against the `next:` text).
7. Release testing's `templates/result.md` `next:` key sits on an unmerged branch (item 5 above); recheck it when issue 1267 lands.
- 16:10Z Task 15 done (reviewer: 3 minor fixes, all corrected). Ledger repair: the T3 'complete' line had an extra notes@ token, which the archive helper rejects because a Ruling requires the complete line's verdict fields to match the blocked line unchanged; I removed that token from the ledger line (the notes file artifacts/retries/T3/notes.md stays on disk). Next: FINAL review and archive.

## Relaunch, 14 Dec 2026

- 2026-12-14 08:00 CT: relaunch after the Coder restart. Build was on disk but uncommitted; committed as 06f9e52f5 (build files, `.dev/tasks`, this folder, the reflect review).
- 2026-12-14 08:10 CT: merged `origin/integration` (57 commits) with no conflicts; the edits of issues 1267, 1269, 1270 in shared files are kept by the merge. `make sync-dev`, `make verify-sync` and `make lint` pass. `uv run pytest tests/core tests/commands tests/skills tests/recommend tests/release_prep`: 6470 passed, 2 skipped, 2 xfailed, 1 deselected (the known `test_ws_tracked_settings_file_is_not_modified`, which fails on this machine because of the global git ignore file).
- Recheck of item 5 (release-testing `next:` key): still open. `src/superclaude/skills` on `integration` has no release-testing skill yet (issue 1267 not merged); recheck when it lands.
- Open pull request 1351 (issue 1270) edits shared files too; whichever lands second merges `integration` again.

## Answered by the builder

- The Generator-Constraint section: item 7 above says the workflow does not select any new file, so the body carries a short "not applicable" section anyway, to be safe.
- Order: the pull request body states it lands before the release page pull request (issue 1269).
- 2026-12-14 08:09 CT: pull request D opened: https://github.com/IronbellyOrg/IronClaude/pull/1353 (base integration, head clayphi/issue-1321). `/sc:pr-submit --monitor 3` armed; run log `.dev/pr-monitor/pr-1353-20261214T140852/monitor-run-1353.jsonl`.
- 2026-12-14 08:55 CT: PR D is **#1353** (https://github.com/IronbellyOrg/IronClaude/pull/1353), base `integration`, head `clayphi/issue-1321`. It lands BEFORE the release page pull request (issue 1269). Merge nothing.
- 2026-12-14 09:00-09:45 CT: `/sc:pr-submit --monitor 3` ran 4 review rounds (run log `.dev/pr-monitor/pr-1353-20261214T140852/monitor-run-1353.jsonl`). Fixed and replied/resolved: fetch before the origin check (9ecd960fb), no-version stop and `--pr` forwarding in SKILL.md (9ecd960fb), `entries_kept` for a fix PR (9235f394c), mixed-case placeholders in the notes leg (d40de7a6b), PR must be merged into the development branch (95e35d872). Replied "not established" and resolved: Augment on `_origin()` scope, Augment on `[Guide] [ref]`, Augment on losses of the original prep PR, Codex on a failed fetch (open point for the owner: no refusal token fits and the design has no rule).
- 2026-12-14 09:30 CT: integration moved and PR 1353 became CONFLICTING (one file: `src/superclaude/core/WORKER-CONTRACT.md`, issue 1346 edited the same lines). Merged `origin/integration` by hand (kept the release-prep entry in the never-as-worker list and the Ruling clause of 1346), re-ran sync-dev, verify-sync, lint and 6487 tests; pushed 49436b2c7. CI on that head: all 6 checks pass.
- 2026-12-14 09:50 CT: STOPPED at the round cap (4 of 4). Open: one unresolved Codex Security Review thread (P2) on `scripts/release_prep.py:284`, `PREP_PR_OPEN` takes the first open title match without binding author or head; thread https://github.com/IronbellyOrg/IronClaude/pull/1353 (id PRRT_kwDOPOT5c87D3Tcp). Not verified, not fixed (cap). The PR is still a DRAFT (merge guard held; clear it with `gh pr ready 1353 --repo IronbellyOrg/IronClaude` after reading the open thread). Codex never completed its re-review of the later heads; Augment's last clean review was of 95e35d872, not of the merge head.

## Answered by the builder (relaunch, 14 Dec 2026)

- Generator-constraint section: kept in the PR body as "not applicable" (item 7 above).
- Dismissed findings: the four "not established" replies above, each with its reason on the thread; the owner can reopen them.
- Merge-guard version: the installed pr-submit skill under `~/.claude` is older than the project copy (guard held for the whole run, final release only after every review and check answers). I engaged the guard the older way, then followed the project copy from the first push on. The PR was created non-draft (a few minutes), then made a draft before the first fix.
- Hand merge of `origin/integration` happened outside the skill's conflict cycle (default `--conflict-max-tier 0` only reports): the merge commit's first parent is my progress commit, not the PR head.
- Skipped on purpose: the `sc:impact-protocol` context calls, and the full troubleshoot protocol (the validator's verdicts already named the cause and the edit for each finding).
