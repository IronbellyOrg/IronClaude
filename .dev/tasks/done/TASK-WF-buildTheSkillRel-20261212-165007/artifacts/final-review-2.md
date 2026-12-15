FINAL: pass

# Managed FINAL review (archive gate), attempt 2
Package: .dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007

Reviewer: fresh independent FINAL, 14 Dec 2026. Read the current plan (290 lines, `## Constraints` at lines 17-29), the ledger (T1 to T18 `complete verdict=compliant`; the attempt-1 `FINAL: issues` at progress.md:39 is not reused), every delivery file at its current version and the package logs. Line numbers below were read in this review. Paths are relative to the worktree root; `PKG` = `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007`, `TRP` = `tests/skills/test_release_protocol.py`, `RSH` = `src/superclaude/skills/sc-release-protocol/scripts/release.sh`, `TWC` = `tests/skills/test_worker_contract.py`.

## Attempt-1 finding F1 (tag order): fixed and complete

- `RSH:628-683` now runs, in order: state (`:632`), `PR_SELECT` via `find_merged_pr` (`:643-645`), the first-parent walk and the two-way agreement (`:648-651`), `shape` (`:653`), `record_gate "$c"` (`:654`) with the head-equality check (`:655`), `checks` (`:656`), then the remote-tag read by exact ref (`:659-671`, `already_final` only at `:669`), then the local-tag rules (`:672-681`) and `do_tag` (`:682`). This is the plan's Task 7 order (plan line 120: "... `CHECKS` on the merged pull request; read the remote tag by exact ref ...") and design.md:160, step (4) before step (5).
- The change is a pure reorder plus a two-line comment: `diff` of `RSH` between the T18 start tree `ab249277` and now shows only lines 654-658 added and the old lines 667-669 removed. `SKILL.md`, `docs/developer-guide/release-procedure.md` and `src/superclaude/commands/release.md` are byte-identical to that tree.
- Regression test `TRP:2060-2074` (`test_tag_a_tag_already_on_the_remote_still_needs_the_record_and_checks`): with the tag already on the remote, a record refusal stops `RECORD` (`:2066-2068`), a red CI stops `CHECKS` (`:2069-2071`), and only with both good does it print `CHECK already_final pass tag=v... merge=...` (`:2072-2074`).
- The other Task 7 criteria still hold (tests pass): check-line order `TRP:1977` ends `record, checks, tag`; rerun after the push `TRP:2194-2204`; resume from an unpushed local tag `TRP:2133-2145`; local tag elsewhere `TRP:2175-2191`; remote tag elsewhere `TRP:2207-2224` (now reached after record and checks, still `MERGE_SHAPE`, no tag or push call).
- The text still matches the order: `SKILL.md:22` ("`TAGGED` | wave 4 publish (the tag step prints `already_final`)") stays true once the record and CI pass; `release-procedure.md:167` says "After a hand merge the record is read again for `<merge-sha>^2` and the CI checks again before the tag"; `PKG/artifacts/build-notes.md:21` now states the plan order. Against the real `record.sh` on `origin/integration` (`cmd_check`: an open candidate parent of the login, and a staging head equal to the record commit), a `TAGGED` rerun still passes, because the parent is closed only in wave 6 after `DONE` (`SKILL.md:23`, `:43-44`) and `find_merged_pr` already requires the merged head to equal the staging tip (`RSH:282-291`).
- Audit rows: the moved lines hold no audited write verb; `TWC` passes (the Task 14 AC5 re-check after a post-Task-12 edit).

## Per-task acceptance criteria

### T1 (build branch, design folders)
- T1.AC1 met at build; the literal check exits 1 today (note N1): `git branch --show-current` prints `clayphi/issue-1269`; HEAD `9c2a1dd08` was `origin/integration` from 17:44:20 to 20:01:12 UTC (`git reflog refs/remotes/origin/integration`), and the branch was created at 19:48:54 UTC (`git reflog`).
- T1.AC2 met: `.github/branch-roles.conf` exists (406 bytes); `src/superclaude/commands/pr-submit.md:8`, `:39`, `:57` hold `--frozen-head`.
- T1.AC3 met: `.dev/designs/20261210-release/design.md` and `.dev/brainstorms/20261210-release/merged-requirements.md` exist (both folders `??`); `.dev/issues/1269/` is `??`; all 81 entries under `.dev/tasks/` are `A ` with no working-tree change.
- T1.AC4 met: `git log origin/integration..HEAD` is empty; `git diff --cached --name-only` has no path under `.claude/`, `.dev/designs/`, `.dev/brainstorms/` or `.dev/issues/`.

### T2 (release.sh helpers, ORIGIN stop, harness)
- T2.AC1 met: `TRP:613` (an upstream-parent remote stops every subcommand), `TRP:626` (the fork passes); `RSH:116-131`.
- T2.AC2 met: `TRP:692` (`why=roles_missing` names the file), `TRP:599` (usage only); `RSH:133-142`, `:47-50`.
- T2.AC3 met: `TRP:765`, `:771`, `:776` (missing script, non-zero exit, no `RECORD ok` line), `TRP:732` (only commit, version and parent are read); `RSH:148-192`.
- T2.AC4 met: `TRP:828` (whole fixture folder installed, the helper runs it), `TRP:860` (the harness answers `IronbellyOrg/IronClaude`).
- T2.AC5 met: `TRP:558`; file mode 755 (`stat`).
- T2.AC6 met: `TRP:562`; grep of `RSH` finds no `gh` line without `--repo` and no banned flag.

### T3 (shape and state)
- T3.AC1 met: `TRP:931` (good merge), `TRP:950` (squash, rebase, tree, first parent, not on release), `TRP:958`; `RSH:197-212`.
- T3.AC2 met: `TRP:994`, `:1005`, `:1017` (MERGED to TAGGED to DONE, the first command asserted per word).
- T3.AC3 met: `TRP:1078` (six merges at 6.1.0, argument 6.2.0, `NO_PR`), `TRP:1097` (staging moved, `NO_PR`), `TRP:1017` (crash between merge and tag, `MERGED`).
- T3.AC4 met: `RSH:718-723` (`origin_ok` before every subcommand); `TRP:1413` (no write call).

### T4 (before)
- T4.AC1 met: `TRP:1220` (no-go, `why=none`, go mismatch, missing script, version mismatch; no write call in each).
- T4.AC2 met: `TRP:1250`.
- T4.AC3 met: `TRP:1279` (tag present, annotated and plain), `:1288` (`tags_none`), `:1293` (only `v3.9`), `:1298`, `:1305`, `:1312`, `:1319` (newest semver tag, not the first line), `:1343` (`notes_missing`), `:1352` (`notes_template_left` per token), `:1368` (a capital-start link passes), `:1376` (`v1.4.10` with `1.4.1`); `RSH:342-346` (every PREP stop names `/sc:release-prep`), `:398-426`.
- T4.AC4 met: `TRP:1398`; `RSH:383-388`.
- T4.AC5 met: `TRP:1413`.

### T5 (open)
- T5.AC1 met: `TRP:1503`, `:1529` (both kinds: `--monitor 3 --frozen-head`, right head and base), `:1544` (open PR, checkout removed).
- T5.AC2 met: `TRP:1581` (`wrong_state`), `:1598` (`frozen_head_missing`), `:1618` (`branch_checked_out_elsewhere`), `:1630` (`checkout_failed`).
- T5.AC3 met: `TRP:1642`; `RSH:493-502`.
- T5.AC4 met: `RSH:449-513` (only `git fetch`, `git worktree prune` and its own `add` and `remove`; no `gh pr create`, which `TRP:562` and the raw scan `TRP:2326` also ban).

### T6 (merge)
- T6.AC1 met: `TRP:1776` (every `CHECKS` token, no `gh pr merge` call); `RSH:532-549`.
- T6.AC2 met: `TRP:1804` (`REVIEW_REQUIRED` stops `REVIEW`), `TRP:1819` (two PRs, a draft, a head that is not the record commit print `PR_SELECT`).
- T6.AC3 met: `TRP:1751` (the log equals the pin), `TRP:1911` (the only merge form); `RSH:554-557`.
- T6.AC4 met: `TRP:1888`.

### T7 (tag)
- T7.AC1 met: `TRP:1968` (merged by someone else: `state` MERGED, tag created), `:2005`, `:2013` (squash, rebase: `MERGE_SHAPE`, no `git tag`), `:2020` (another head: `RECORD`), `:2043` (red, empty, pending, other head, poll failure: `CHECKS`, no `git tag`).
- T7.AC2 met: `TRP:1979-1987` (create, compare, push, prove order from the call log), `:2133` (resume from an unpushed local tag, no second `tag -a`), `:2194` (rerun after the push: `already_final`); `RSH:610-623`.
- T7.AC3 met: `TRP:2175`; `RSH:672-676`.
- T7.AC4 met: `TRP:2090`.
- The Task 7 order instruction (plan line 120) is now followed: see the F1 section above, `RSH:653-682`.

### T8 (stop codes, banned flags, page equals script)
- T8.AC1 met: `TRP:2275` (the self-check at `:2296-2298` shows removing `PR_SELECT` fails).
- T8.AC2 met: `TRP:2326` (passes on the script, fails with `--squash`; tripwire comment `:2329-2330`).
- T8.AC3 met: `TRP:2402` (passes on the page, fails without `--match-head-commit`, fails with no push segment).
- T8.AC4 met: `TRP` passes in full (selection below); `git diff --stat` of `tests/docs/test_release_procedure.py` between the T8 start tree `86bc0f63` and the T9 start tree `9b2ca84c` is empty.

### T9 (result template)
- T9.AC1 met: `src/superclaude/skills/sc-release-protocol/templates/result.md:1` (stub line), `:3-31` (one yaml block, last), `:30` (`next: /sc:post-release vX.Y.Z`); keys pinned at `TRP:2444-2450`, test `TRP:2471`.
- T9.AC2 met: `TRP:2482`.
- T9.AC3 met: `TRP:2479`; grep of the skill folder for `src/superclaude` hits only `RSH:409` (the allowed hit, plan line 26).

### T10 (SKILL.md)
- T10.AC1 met: `TRP:2516` (exactly three files; at most 127 lines, `SKILL.md` is 88), `TRP:2524`; frontmatter `src/superclaude/skills/sc-release-protocol/SKILL.md:1-5`.
- T10.AC2 met: `uv run pytest tests/skills/test_turn_end_marker.py` passes (54 passed together with the CLAUDE.md rules test, this review); `SKILL.md:63`.
- T10.AC3 met: `TRP:2531` (go sentence; `DECISION NEEDED:` is the last line), `TRP:2559` (eight codes), `TRP:2568` (both scripts by installed and project path); `SKILL.md:57-64`, `:73-84`, `:11`.
- T10.AC4 met: `TRP:2580`; `SKILL.md:88` (Will Not), `:80` (PREP reason, no path), `:41` (the one merge-back merge line).
- T10.AC5 met: `TRP:2632` (`test_evidence_posted_once`), `TRP:2647` (`test_review_message_names_pr_and_rerun`); `SKILL.md:44`, `:70-71`.
- T10.AC6 met: `TRP:2662`; `SKILL.md:33-35`.
- T10.AC7 met: `TRP:2673`; `SKILL.md:51`.

### T11 (command)
- T11.AC1 met: `tests/commands/test_release_command.py` passes; `src/superclaude/commands/release.md:32-37` (only `<X.Y.Z>` and `--check`), `:39-41` (STOP rules before Activation), `:69-72` (`Skill sc:release-protocol`), `:52` (`DECISION NEEDED:`), 84 lines.
- T11.AC2 met: `tests/commands/test_release_command.py:124-127`; grep finds no `src/superclaude` in `release.md`.
- T11.AC3 met: `make lint-architecture` prints "PASS ... (5 warning(s))", 0 errors (this review); `test_turn_end_marker.py` passes.

### T12 (never-as-worker, write-verb audit)
- T12.AC1 met: `TWC` passes (this review); 15 release rows at `TWC:4433-4508` (within 12 to 28).
- T12.AC2 met: `src/superclaude/core/WORKER-CONTRACT.md:24`, `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:991`, pinned sentence `TWC:89`, tuple entry `TWC:989`; `/sc:release-prep` kept in all four.
- T12.AC3 met: every release row is `read-only` or `never-worker` (`TWC:4433-4508`); the reasons `TWC:2995-3002` name the never-as-worker list.

### T13 (routing guide, plugin copy, routing tests)
- T13.AC1 met: `sha256sum` prints `2d2a97ae...54103a` for both `src/superclaude/core/HOW-WE-WORK.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.
- T13.AC2 met: both routing tests pass (this review); `tests/core/test_how_we_work_routing_table.py:34`, `tests/recommend/test_routing_refresh.py:37`.
- T13.AC3 met: `src/superclaude/core/HOW-WE-WORK.md:306` ("It is not `/sc:release-split`"), `:237` (lifecycle row in section 3.13, heading `:223`, beside `:238` "Tagged-release follow-through"); the order sentence appears once, in the prep row `:305`.

### T14 (user guide, changelog, sync)
- T14.AC1 met: `make verify-sync` prints "All components in sync" (this review); no staged path under `.claude/`.
- T14.AC2 met (wording note N5): `docs/user-guide/commands.md:109` (table row), `:477-511` (section: usage `:484`, `--check` `:492`, hand-merge hand-off `:496`, result block `:498`), `:11` (count 40; `src/superclaude/commands/` holds 40 command files plus `README.md`).
- T14.AC3 met: `CHANGELOG.md:18-22`, under `## [Unreleased]` at `:5` (next release heading `:163`); the issue 1321 entry at `:12` is untouched.
- T14.AC4 met: both lints pass (this review); the one failure of the full Task 14 run is listed in `PKG/artifacts/known-failures.md:7` as also failing on a clean `origin/integration`.
- T14.AC5 met: `RSH` was edited after Task 12 (the F1 reorder); `TWC` passes again, so no audit row is stale or missing.

### T15 (release procedure page)
- T15.AC1 met: 9 H2 headings (`docs/developer-guide/release-procedure.md:9,20,28,40,97,125,215,241,260`), 8 contents links `:11-18`; `test_contents_links_resolve` passes.
- T15.AC2 met: `:132` and `:227` (the two `--frozen-head` lines); the only `gh pr create` is `:83` (Step 2 prep fallback, role placeholders); `/sc:release-prep` at `:3`, `:42`; "Prep stops here" `:95`.
- T15.AC3 met: Step 2 `:70-71`, `:77-78`, `:89-90`; Step 3 `:113`, `:119-120`; Step 4 `:139-141`, `:149-151`, `:159-164`, `:172-179` (`git show` `:178` before `gh release create` `:179`, which names `--notes-file <notes-file>`), `:198-201`, table `:206-213`; `grep -E 'uv build|update\.sh'` on the page prints nothing.
- T15.AC4 met: Step 2 precondition `:44-51` ("do Step 5 first" `:51`); Step 3 different check `:119-120` with its own fetch, sentence `:123`.
- T15.AC5 met: Step 2 `:93`, Step 4 `:154` (`APPROVED`, `REVIEW_REQUIRED`); Step 4 `:144` ("no checks reported", "until it lists at least one check"); hand merge and rerun in Step 4 `:127`, `:154` and Step 5 `:217`, `:239`.
- T15.AC6 met: kept lines in Step 4 `:139-141`, `:149`, `:151`, `:159-164`, `:172-177`.
- T15.AC7 met: `:3`, `:127`, `:271` name `/sc:release X.Y.Z` and its skill; every by-hand line stays.
- T15.AC8 met: Step 6 `:241-258` holds neither "line 74" nor "human-run test guides"; `:250` cites "the WARN bullet of Wave 0".
- T15.AC9 met: `grep -E 'G1-G9|go/no-go gate|rides along|No workflow, script or Makefile|every step\. No'` prints nothing; no `integration` or `master` appears anywhere on the page.
- T15.AC10 met: page `:113` equals the contract form, and the real usage line on `origin/integration` (`src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:11`, `record.sh check --staging <role value> --repo <R> --head <40-hex>`) matches it.

### T16 (page test)
- T16.AC1 met: `tests/docs/test_release_procedure.py` passes, prep parity `:258-266` with no skip; `make lint` prints "All checks passed!".
- T16.AC2 met: `TRP:2402` passes against the current page.
- T16.AC3 met: `test_verify_tag_on_the_release_line`, `test_every_gh_line_names_the_fork`, `test_banned_merge_options`, `test_contents_links_resolve` (and the helpers `_fenced_lines`, `_section`, `_h2_headings`, `_slug`) are byte-identical to `HEAD` (AST source compare, this review) and pass.
- T16.AC4 met: each `_REQUIRED_COMMANDS` row (`tests/docs/test_release_procedure.py:24-72`) is a substring check (`:130-132`); every `HEAD` row is kept (with role placeholders) except the three the plan deletes (`git switch --detach`, `gh run list`, `.files | length`).
- T16.AC5 met: `grep -n 'release.sh' tests/docs/test_release_procedure.py` prints nothing.

### T17 (CLAUDE.md patch, CONTRIBUTING, rule file)
- T17.AC1 met: `git diff --stat -- CLAUDE.md` is empty; `tests/core/test_project_claude_md_absolute_rules.py` passes; `PKG/artifacts/claude-md-patch.md:1` ("waiting for the issue 769 owner"), `:14-24` (edit 1; its "before" equals `CLAUDE.md:135`), `:30-40` (edit 2; its "before" equals `CLAUDE.md:152`; "five cases" with five listed).
- T17.AC2 met: `CONTRIBUTING.md:74` names the staging branch and the release branch.
- T17.AC3 met: `src/superclaude/rules/core/changelog_maintenance.md:133` and `:148`; the diff adds only those two lines; no anchor link to the page exists outside `.dev/`, and every plain link names the existing file.

### T18 (held pull request split)
- T18.AC1 met: `PKG/artifacts/pr-split-hold.md:9-37` (A, B, C, D with files), `:39-41` (A then B, D merged).
- T18.AC2 met: `:55` (Tasks 2, 4, 6, 7, 10), `:57` (Tasks 15, 16), `:56` (hand-run fallback).
- T18.AC3 met: `:45` (design folders in no file list), `:47` (`release.sh open` only in the patch; B waits or names the gap; the general clause of `CLAUDE.md:152`).
- T18.AC4 met: `git status --short .dev/tasks` shows only `A ` entries (81): no `??` and no `AM`.
- T18.AC5 met: `git ls-remote --heads origin clayphi/issue-1269` is empty; `git log origin/integration..HEAD` is empty; `gh pr list --repo IronbellyOrg/IronClaude --head clayphi/issue-1269 --state all` prints `[]`.

### Plan `## Constraints` (lines 17-29)
- No pull request, push or merge: met (T18.AC5 evidence). Nothing under `.claude/` or `.dev/issues/` is staged; `.dev/tasks/` is staged: met.
- Installed text names no `src/superclaude/` path except the allowed `RSH:409`: met. Cross-skill scripts are named installed path first, project second: `SKILL.md:11`, `RSH:154-156`, `:517-519`.
- Shared-file edits add `/sc:release` beside `/sc:release-prep` and never replace it: met (`WORKER-CONTRACT.md:24`, developer guide `:991`, `TWC:89`, `TWC:989`, `HOW-WE-WORK.md:305-306`, `_OTHER_COMMANDS`, `_POST_REFRESH_ADDITIONS`, `docs/user-guide/commands.md:108-109`, `CHANGELOG.md:12`, `:18`).
- `CLAUDE.md` not edited: met.

## Cheap checks

- `uv run pytest tests/skills/test_release_protocol.py tests/commands/test_release_command.py tests/docs/test_release_procedure.py tests/skills/test_worker_contract.py tests/core tests/recommend -q`: 2084 passed, 1 skipped (the real-record test, `RELEASE_TEST_RECORD_SH` unset), exit 0.
- `git diff --stat -- CLAUDE.md`: empty.
- `git diff --cached --name-only | grep -v '^.dev/tasks/'`: empty.
- `git ls-remote --heads origin clayphi/issue-1269`: empty.
- `git log origin/integration..HEAD --oneline`: empty.
- Extra: `uv run pytest tests/skills/test_turn_end_marker.py tests/core/test_project_claude_md_absolute_rules.py -q` 54 passed; `make lint` "All checks passed!"; `make lint-architecture` PASS, 0 errors, 5 warnings; `make verify-sync` "All components in sync."; `git status --short` line count unchanged (27) after these runs.

## evidence=

- F1 fix: `RSH:653-682` (shape, record_gate, checks, then remote tag read, local tag, do_tag); diff against T18 start tree `ab249277` is the reorder plus a comment only; regression test `TRP:2060-2074`.
- Text consistency: `SKILL.md:22`, `docs/developer-guide/release-procedure.md:167`, `PKG/artifacts/build-notes.md:21`.
- Real `record.sh` (`origin/integration`, pull request 1357): usage `record.sh:11`, `RECORD ok`/`RECORD refuse` forms `:155-156`, `cmd_check` requires an open candidate parent and staging head equal to the record commit; consistent with a `TAGGED` rerun.
- Suites: 2084 passed, 1 skipped; turn-end and CLAUDE.md rules 54 passed; lint, lint-architecture, verify-sync pass.
- Git state: branch `clayphi/issue-1269` at `9c2a1dd08`; nothing committed, pushed or opened (`gh pr list ... --state all` prints `[]`); only `.dev/tasks/` staged (81 `A ` entries).
- Page test: four untouched tests and helpers byte-identical to `HEAD` (AST compare); T8 left the page test unchanged (empty diff `86bc0f63`..`9b2ca84c`).
- Routing copy: both `HOW-WE-WORK.md` files sha256 `2d2a97ae...54103a`.
- `CLAUDE.md` patch "before" texts equal `CLAUDE.md:135` and `:152`; `CLAUDE.md` 18560 bytes, ceiling 18563 (`tests/core/test_project_claude_md_absolute_rules.py:90`).

## Notes

Each note gives the four answers (ac-outcome-missing, false-claim, harmful-effect, quoted-constraint-breach). None has a confirmed yes, so none is `issues`.

**N1: `origin/integration` moved after the build (T1.AC1).** The branch was cut at `9c2a1dd08` when that was `origin/integration` (reflog, 17:44:20 to 20:01:12 UTC); later fetches moved it to `7543a9b52`, so `git merge-base --is-ancestor origin/integration HEAD` exits 1 today. Known note per the review brief; the held step rebases (`PKG/artifacts/pr-split-hold.md:51`). Answers: no, no, no, no. Risk for the held step: upstream changed files that pull request B also edits, so expect conflicts and redo the audit rows after the rebase.

**N2: `--go` filters the merged pull request in every subcommand, not only in `tag`.** `find_merged_pr` reads the global `GO` (`RSH:286-289`), and `parse_args` accepts `--go` for every subcommand (`RSH:697-702`). Plan line 67 says "the optional `--go` is read only by `tag`". Effect outside `tag`: `merge --go <x>` (go is required there) in `MERGED` with a go that does not start the merged head prints `NO_PR` and stops `PR_SELECT why=no_open_pr` instead of `already_final`; `before --go <x>` in the same case runs its reads and stops `RECORD why=go_mismatch` instead of the skip line. The skill never passes `--go` to `state` or `before` (`SKILL.md:28`), and with the go the skill builds (the record commit, which is the merged head) the result is unchanged. Answers: ac-outcome-missing no (T3 and T4 tests pass without a go); false-claim no; harmful-effect no (both outcomes are stops with no write, and only on a wrong go); quoted-constraint-breach not confirmed (the line is a parenthetical in the Task 3 body, not a `## Constraints` item; the same task gives `state` the `[--go <sha8>]` argument, and `tag`, the case the line describes, behaves as written). A one-line guard (`[ "$SUB" = tag ] || ...` around the go filter) would make it literal, if the owner wants that.

**N3: the stub-to-real rerun will not exercise `before`, `merge` or `tag` through tests.** The harness forces the record stub for every `test_record_`, `test_before_`, `test_merge_` and `test_tag_` test (`PKG/artifacts/build-notes.md:8`); with the real script, the head-not-record case in `merge` stops as `RECORD why=head_moved` instead of `PR_SELECT` (`:9`), and the new `TAGGED` path (record and CI before `already_final`) is untested against the real script (`:21`). Disclosed in `pr-split-hold.md:56-58`; my read of the real `cmd_check` finds nothing that refuses a `TAGGED` rerun while the parent is open and staging has not moved. Answers: no, no, no, no.

**N4: wording in `PKG/artifacts/build-notes.md:21`.** "it was changed back" reads as if the plan order had been the first build's order; the first build had the other order, and the fix moved it to the plan order. Same line correctly says the parent is closed only after `DONE`. Answers: no, no (the meaning is clear from the same sentence), no, no.

**N5: `docs/user-guide/commands.md:484` writes the usage as `/sc:release <X.Y.Z> [--check]`, while T14.AC2 names `/sc:release X.Y.Z [--check]`.** The angle-bracket form is the command file's own usage (`src/superclaude/commands/release.md:29`), and the examples at `commands.md:507-508` show the concrete form. Answers: no, no, no, no.

**N6 (carried from attempt 1): `src/superclaude/commands/release.md:14` and `:82` backtick `/sc:release-testing`, whose command file is not on this branch's `HEAD` but is on `origin/integration`.** No routing test scans the command file, and the rebase brings the file in. Answers: no, no, no, no.

**N7 (carried): hold status.** `pr-split-hold.md:5` records the end of the hold as a coordinator order; the plan's Constraints (line 23) say the owner says when. Nothing was opened or pushed. Answers: no, no, no, no.

**N8: known failure.** `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` is outside this run's selection and listed as pre-existing in `PKG/artifacts/known-failures.md:7`.

Not checked in this review: the full Task 14 run (`uv run pytest tests/skills tests/commands tests/core tests/recommend tests/docs`; only the selection above was run; the files changed after Task 14 are the page, its test, the Task 17 docs and the `RSH` reorder, and the tests that read them are in the selection), and the stub-to-real rerun, which the plan leaves to the held step.
