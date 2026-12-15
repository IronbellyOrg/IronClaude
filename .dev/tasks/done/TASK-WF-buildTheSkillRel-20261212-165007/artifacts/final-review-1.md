FINAL: issues

# Final review: TASK-WF-buildTheSkillRel-20261212-165007 (issue 1269, /sc:release skill)

Reviewer: fresh managed FINAL (archive gate), 14 Dec 2026. Read the current plan (289 lines), the ledger (T1 to T18 `complete verdict=compliant`), every delivery file, the package logs and every file in `artifacts/retries/T*/`. Evidence below is from the current files; line numbers were read in this review, not copied from the ledger.

## Per-task acceptance criteria

### T1 (build branch and design folders)
- T1.AC1 met-at-build; the literal check exits 1 today (note N1): `git branch --show-current` prints `clayphi/issue-1269`; HEAD is `9c2a1dd08`, which was `origin/integration` from 17:44 to 20:01 UTC (`git reflog refs/remotes/origin/integration`), and the branch was created at 19:48:54 UTC (`git reflog`). Today `git merge-base --is-ancestor origin/integration HEAD` exits 1 because later fetches (20:01 to 21:45 UTC) moved `origin/integration` to `7543a9b52`; no build action caused it.
- T1.AC2 met: `.github/branch-roles.conf` exists (406 bytes); `src/superclaude/commands/pr-submit.md:8` holds `--frozen-head`.
- T1.AC3 met: `.dev/designs/20261210-release/` and `.dev/brainstorms/20261210-release/` exist as `??`; `.dev/issues/1269/` is `??` (unstaged); every package path under `.dev/tasks/` shows `A ` in `git status --short`.
- T1.AC4 met: `git log origin/integration..HEAD` lists nothing; `git diff --cached --name-only` has no path under `.dev/designs/`, `.dev/brainstorms/`, `.dev/issues/` or `.claude/`.

### T2 (release.sh helpers, ORIGIN stop, harness)
- T2.AC1 met: `tests/skills/test_release_protocol.py:612-622` (upstream remote stops every subcommand), `:625-628` (fork passes); `src/superclaude/skills/sc-release-protocol/scripts/release.sh:116-131`.
- T2.AC2 met: `test_release_protocol.py:692-699` (`why=roles_missing file=.github/branch-roles.conf`), `:599-606` (usage only, exit 2); `release.sh:133-135`, `:47-50`.
- T2.AC3 met: `test_release_protocol.py:765-778` (three refusals), `:732-744` (only commit, version, parent are read); `release.sh:148-192`.
- T2.AC4 met: `test_release_protocol.py:828-854` (whole fixture folder installed, the helper runs it), `:860-878` (harness answers `IronbellyOrg/IronClaude`).
- T2.AC5 met: `test_release_protocol.py:558`; file mode 755 (`stat`).
- T2.AC6 met: `test_release_protocol.py:562`; every `gh` line of `release.sh` carries `--repo` (`:249`, `:284`, `:428`, `:480`, `:555`, `:578`, `:601`); no banned flag (grep empty).

### T3 (shape and state)
- T3.AC1 met: `test_release_protocol.py:931-937` (good merge), `:940-955` (squash, rebase, tree, first parent, not on release; squash and rebase print `MERGE_SHAPE why=not_two_parents`); `release.sh:197-212`.
- T3.AC2 met: `test_release_protocol.py:994-1038`; the first command is asserted by `assert_reads_only` at `:984-991`, with the logs cleared per run at `:977-981`.
- T3.AC3 met: `:1078-1093` (six merges at 6.1.0, argument 6.2.0, `NO_PR`), `:1097-1103` (staging moved), `:1021-1027` (crash between merge and tag, `MERGED`).
- T3.AC4 met: `:984-991` (ORIGIN reads first, no write verb but `fetch`); `release.sh:720` runs `origin_ok` before every subcommand.

### T4 (before)
- T4.AC1 met: `test_release_protocol.py:1208-1242` (not_go, none, head_moved, unreadable, go_mismatch, version_differs, missing_script; `assert_no_write_call`).
- T4.AC2 met: `:1250-1259` (`NOT_ANCESTOR why=release_tip_not_in_record`).
- T4.AC3 met: `:1278-1395` (tag present annotated and plain, `tags_none`, non-semver only, `[Unreleased]` entries, `SOURCE_TAGS` stale, newest semver `v1.4.10` over `v3.9`, `notes_missing`, four `notes_template_left` tokens, three link forms pass, `v1.4.10` vs `1.4.1`); every stop names `/sc:release-prep` (`:1270-1275`); `release.sh:398-426`.
- T4.AC4 met: `:1397-1410` (skip line, exit 0, empty record log).
- T4.AC5 met: `:1413-1434`.

### T5 (open)
- T5.AC1 met: `test_release_protocol.py:1503-1526` (release kind), `:1529-1541` (back kind), `:1544-1558` (open PR, checkout removed).
- T5.AC2 met: `:1581` (wrong_state), `:1598` (frozen_head_missing), `:1618` (branch_checked_out_elsewhere), `:1630` (checkout_failed).
- T5.AC3 met: `:1642` (leftover behind `origin/<head>` replaced).
- T5.AC4 met: `:1483-1496` (no write verb, no `--force`, only `gh pr list`); `release.sh:449-513`.

### T6 (merge)
- T6.AC1 met: `test_release_protocol.py:1765-1793` (missing_script, poll_failed twice, none_listed, pending, failed, head_differs; `merge_calls == []`); `release.sh:532-549`.
- T6.AC2 met: `:1799-1813` (`REVIEW_REQUIRED` stops `REVIEW`), `:1817-1842` (two PRs, draft, cross repo, no PR, head not the record commit).
- T6.AC3 met: `:1751-1758` (the log equals the pin), `:1911` (only merge form); `release.sh:554-557`.
- T6.AC4 met: `:1888-1908`.

### T7 (tag)
- T7.AC1 met: `test_release_protocol.py:1968-1978` (two-parent merge by someone else: `state` MERGED, tag created), `:2005-2017` (squash, rebase: `MERGE_SHAPE`, no `git tag`), `:2020-2030` (another head: `RECORD`), `:2033-2057` (red, empty, pending, other head, poll failure: `CHECKS`, no `git tag`).
- T7.AC2 met: `:1979-1987` (create, compare, push, prove order from the call log), `:2116-2128` (crash after create resumes with no second `tag -a`), `:2177-2187` (rerun after push prints `already_final`).
- T7.AC3 met: `:2158-2174` (local tag elsewhere stops, no tag or push call, tag unchanged).
- T7.AC4 met: `:2073-2097` (older head go: `PR_SELECT`; newer head go: tag on the newer merge).
- Task instruction not followed (finding F1, blocking, see Notes): the plan's Task 7 order (`TASK-WF-buildTheSkillRel-20261212-165007.md:120`, "... `CHECKS` on the merged pull request; read the remote tag by exact ref (peels to `M` prints `already_final` ...") and the design of record (`.dev/designs/20261210-release/design.md:160`, step (4) record and `CHECKS`, then step (5) the remote tag) put the remote-tag read after the record check and `CHECKS`. `release.sh:654-666` reads the remote tag and returns `already_final` before `record_gate` at `:667` and `checks` at `:669`. The deviation is logged in `artifacts/build-notes.md:19-22`, but its reason (":21 after the tag the release run closes the parent issue") does not hold for `TAGGED`: the skill closes the parent only in wave 6, after `DONE` (`SKILL.md:21-23`, `:43-51`), and `DONE` already prints `already_final` at once (`release.sh:634-638`).

### T8 (pins: stop codes, banned flags, page equals script)
- T8.AC1 met: `test_release_protocol.py:2258-2281` (self-check at `:2279-2281` shows removing `PR_SELECT` fails).
- T8.AC2 met: `:2309-2316` (passes on the script; fails with `--squash` added; tripwire comment at `:2312-2313`).
- T8.AC3 met: `:2385-2397` (passes on the page; fails when `--match-head-commit <reviewed-head-sha>` is removed).
- T8.AC4 met: the three suites pass (277 passed, 1 skipped, this review); `tests/docs/test_release_procedure.py` is identical between the T8 start tree `86bc0f63` and the T9 start tree `9b2ca84c` (`git diff --stat` empty).

### T9 (result template)
- T9.AC1 met: `src/superclaude/skills/sc-release-protocol/templates/result.md:1` (stub line), `:3-31` (one yaml block, last), `:30` `next: /sc:post-release vX.Y.Z`; keys pinned at `test_release_protocol.py:2427-2433`, `:2454-2462`.
- T9.AC2 met: `:2465-2477`.
- T9.AC3 met: `:2462`; `grep src/superclaude` on the skill folder hits only `release.sh:409` (the allowed hit).

### T10 (SKILL.md)
- T10.AC1 met: `test_release_protocol.py:2499-2511`; the folder holds exactly `SKILL.md`, `scripts/release.sh`, `templates/result.md`; `SKILL.md` is 88 lines; frontmatter `SKILL.md:1-5`.
- T10.AC2 met: `uv run pytest tests/skills/test_turn_end_marker.py` passes (part of 1602 passed, this review); `SKILL.md:63`.
- T10.AC3 met: `test_release_protocol.py:2514-2560`; `SKILL.md:57-64` (go prompt, `DECISION NEEDED:` last), `:73-84` (eight codes), `:11` (both scripts by installed and project path).
- T10.AC4 met: `:2563-2574`; `SKILL.md:88` (Will Not), `:80` (PREP reason, no path), `:41` (the one merge-back merge line).
- T10.AC5 met: `:2615-2627` (`test_evidence_posted_once`), `:2630-2642` (`test_review_message_names_pr_and_rerun`); `SKILL.md:44-49`, `:70-71`.
- T10.AC6 met: `:2645-2653`; `SKILL.md:33-35`.
- T10.AC7 met: `:2656-2659`; `SKILL.md:51`.

### T11 (command)
- T11.AC1 met: `tests/commands/test_release_command.py` 13 passed; `src/superclaude/commands/release.md:32-37` (only `<X.Y.Z>` and `--check`), `:39-41` (STOP rules before Activation), `:69-75` (activation names `Skill sc:release-protocol`), `:52` (`DECISION NEEDED:`), 84 lines.
- T11.AC2 met: `grep src/superclaude` hits nothing in `release.md`; the command test passes its write-verb check.
- T11.AC3 met: `make lint-architecture` prints "PASS ... 0 errors, 5 warnings" (this review); `test_turn_end_marker.py` passes.

### T12 (never-as-worker and write-verb audit)
- T12.AC1 met: `uv run pytest tests/skills/test_worker_contract.py` passes (this review); 15 release rows at `tests/skills/test_worker_contract.py:4433-4508` (4 for `SKILL.md`, 11 for `release.sh`).
- T12.AC2 met: `src/superclaude/core/WORKER-CONTRACT.md:24`, `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:991`, pinned sentence `test_worker_contract.py:89`, tuple `:981-995` (`/sc:release` at `:989`); all four also keep `/sc:release-prep`.
- T12.AC3 met: no release row is `wc9-allowed`; reasons `:2995-3002` name the never-as-worker list.

### T13 (routing guide, plugin copy, routing tests)
- T13.AC1 met: `sha256sum` prints `2d2a97ae...103a` for both `src/superclaude/core/HOW-WE-WORK.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.
- T13.AC2 met: `tests/core/test_how_we_work_routing_table.py` and `tests/recommend/test_routing_refresh.py` pass (this review); `test_how_we_work_routing_table.py:34` adds `sc:release`, `test_routing_refresh.py:37` adds `release`.
- T13.AC3 met: `HOW-WE-WORK.md:306` (Other commands row, "It is not `/sc:release-split`"), `:237` (lifecycle row inside section 3.13, heading `:223`, next to "Tagged-release follow-through" at `:238`), order sentence once in the prep row `:305`.

### T14 (user guide, changelog, sync)
- T14.AC1 met: `make verify-sync` prints "All components in sync"; no staged path under `.claude/`.
- T14.AC2 met: `docs/user-guide/commands.md:109` (table row), `:477-484` (section with `/sc:release <X.Y.Z> [--check]`), `:11` (count updated to 40; 40 command files in `src/superclaude/commands/`).
- T14.AC3 met: `CHANGELOG.md:18-22`, under `## [Unreleased]` at `:5`; the 1351 and 1353 entries are untouched.
- T14.AC4 met: suites and lints pass in this review except the one known failure listed in `artifacts/known-failures.md:5-7` (not counted, as instructed).
- T14.AC5 met: the audit rows match the current text of `SKILL.md` and `release.sh` (`test_worker_contract.py` passes; rows are keyed by line text).

### T15 (release procedure page)
- T15.AC1 met: 9 H2 headings (`docs/developer-guide/release-procedure.md:9,20,28,40,97,125,215,241,260`), 8 contents links `:11-18`; `test_contents_links_resolve` passes.
- T15.AC2 met: `:132` and `:227` (`--frozen-head` lines), the only `gh pr create` is `:83` (Step 2 prep fallback, role placeholders); `/sc:release-prep` at `:3`, `:42`; "Prep stops here" `:95`.
- T15.AC3 met: Step 2 `:70-71`, `:77-78`, `:89-90`; Step 3 `:113`, `:119-120`; Step 4 `:139-141`, `:149-151`, `:159-164`, `:172-179` (the `git show` line `:178` before `gh release create` `:179`), `:198-201`, table `:206-213`; `grep -E 'uv build|update\.sh'` prints nothing.
- T15.AC4 met: Step 2 precondition `:44-51` ("do Step 5 first" at `:51`); Step 3 different check `:119-120` with its fetch and `:123`.
- T15.AC5 met: Step 2 `:93`, Step 4 `:154` (`APPROVED`, `REVIEW_REQUIRED`); Step 4 `:144` ("no checks reported", "until it lists at least one check"); hand merge and rerun in Step 4 `:127`, `:154` and Step 5 `:217`, `:239`.
- T15.AC6 met: kept lines in Step 4 `:139-141`, `:149`, `:151`, `:159-164`, `:172-177`.
- T15.AC7 met: `:3`, `:127` name `/sc:release X.Y.Z`; by-hand lines stay.
- T15.AC8 met: Step 6 `:241-258` has neither "line 74" nor "human-run test guides".
- T15.AC9 met: `grep -E 'G1-G9|go/no-go gate|rides along|No workflow, script or Makefile|every step\. No'` prints nothing; no `integration` or `master` anywhere on the page.
- T15.AC10 met: page `:113` equals the contract form, and the real usage line on `origin/integration` (`git show origin/integration:src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh`, line 11: `record.sh check --staging <role value> --repo <R> --head <40-hex>`; lines 155-156 the `RECORD ok` and `RECORD refuse` forms) matches it.

### T16 (page test)
- T16.AC1 met: `tests/docs/test_release_procedure.py` passes, prep parity at `:258-266` with no skip; `make lint` "All checks passed!".
- T16.AC2 met: `tests/skills/test_release_protocol.py` passes against the page (`test_page_lines_match_the_script` `:2385`).
- T16.AC3 met: `test_verify_tag_on_the_release_line`, `test_every_gh_line_names_the_fork`, `test_banned_merge_options`, `test_contents_links_resolve` are byte-identical to `HEAD` (function-by-function compare, this review) and pass.
- T16.AC4 met: each `_REQUIRED_COMMANDS` row (`:24-72`) is a substring check on the page (`:130-132`); removing a line fails its row.
- T16.AC5 met: `grep -n 'release.sh' tests/docs/test_release_procedure.py` prints nothing (exit 1).

### T17 (CLAUDE.md patch, CONTRIBUTING, rule file)
- T17.AC1 met: `git diff --stat -- CLAUDE.md` is empty; `tests/core/test_project_claude_md_absolute_rules.py` passes; `artifacts/claude-md-patch.md:1` ("waiting for the issue 769 owner"), `:14-24` (edit 1), `:30-40` (edit 2, "five cases" with five listed); its "before" texts equal `CLAUDE.md:135` and `:152` today; `CLAUDE.md` is 18560 bytes, ceiling `_MAX_CLAUDE_MD_BYTES = 18563` (`tests/core/test_project_claude_md_absolute_rules.py:90`).
- T17.AC2 met: `CONTRIBUTING.md:74` names the staging branch and the release branch.
- T17.AC3 met: `src/superclaude/rules/core/changelog_maintenance.md:133` (under Step 4) and `:148` (under Step 5), no other change in its diff; every `release-procedure` link in `docs`, `CLAUDE.md`, `CONTRIBUTING.md` still points at the existing page.

### T18 (held pull request split)
- T18.AC1 met: `artifacts/pr-split-hold.md:9-37` (A, B, C, D with files), `:39-41` (A then B, D merged).
- T18.AC2 met: `:55` (Tasks 2, 4, 6, 7, 10), `:57` (Tasks 15, 16), `:56` (hand-run fallback).
- T18.AC3 met: `:45` (design folders in no file list), `:47` (`release.sh open` only in the patch; B waits or names the gap).
- T18.AC4 met: `git status --short .dev/tasks | grep -v -e artifacts/retries/ -e artifacts/superseded-prompts/` prints no `??`; every `.dev/tasks` entry is `A `, none `AM`.
- T18.AC5 met: `git ls-remote --heads origin clayphi/issue-1269` prints nothing; `git log origin/integration..HEAD` lists nothing; with no remote branch no pull request can exist for it.

## evidence=
- `uv run pytest tests/skills/test_release_protocol.py tests/commands/test_release_command.py tests/docs/test_release_procedure.py -q`: 277 passed, 1 skipped (the real-record test, no `RELEASE_TEST_RECORD_SH`).
- `uv run pytest tests/skills/test_worker_contract.py tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py tests/skills/test_turn_end_marker.py tests/core/test_project_claude_md_absolute_rules.py -q`: 1602 passed.
- `make lint`: All checks passed. `make lint-architecture`: PASS, 0 errors, 5 warnings. `make verify-sync`: All components in sync.
- `git diff --stat -- CLAUDE.md`: empty. `git diff --cached --name-only | grep -v '^.dev/tasks/'`: empty. `git ls-remote --heads origin clayphi/issue-1269`: empty. `git log origin/integration..HEAD --oneline`: empty.
- `git merge-base --is-ancestor origin/integration HEAD`: exit 1 (remote moved after the build; note N1).
- Saved reviewer prompts: all 24 files `artifacts/retries/T*/prompt-*.md` checked by script against the closed template of `~/.claude/skills/sc-implement-protocol/refs/qa.md:321-352`: line 1 equals the task's ledger `start` sha and the `Start sha:` slot; the seven slot lines are present in order; every non-blank line after the last slot equals the template. No difference, so no `superseded-prompts/` folder is needed (none exists).
- Review files: every blocking finding of `review-1.md` in T2, T3, T4, T8, T10, T15 is marked resolved in that task's `review-2.md`; T5, T6, T7, T9, T11 to T14, T16 to T18 passed their first review.
- Real `record.sh` on `origin/integration` (pull request 1357 merged as `904ee8148`): its `check` usage line matches the page line and the `release.sh` call.

## Notes

**F1 (blocking): `tag` reads the remote tag before the record check and `CHECKS`, against the explicit Task 7 order and the design of record.**
- Where: `src/superclaude/skills/sc-release-protocol/scripts/release.sh:654-666` (remote tag read, `already_final` return) comes before `:667` (`record_gate`) and `:669` (`checks`).
- Anchor (quoted, byte-present at plan line 120): "`CHECKS` on the merged pull request; read the remote tag by exact ref (peels to `M` prints `already_final`". The design gives the same order (`design.md:160`, step (4) then step (5)) and states why the tag step re-reads CI: "the tag step is where a red CI is caught".
- Four answers: ac-outcome-missing no (no AC fixes this order; T7.AC1 to AC4 pass); false-claim no; harmful-effect no (no write is added; `do_tag` still runs only after `record_gate` and `checks`); quoted-constraint-breach yes (explicit task instruction, anchor above). Origin: present in the reviewed T7 tree and flagged there only as information (T7 `review-1.md`, "F1.3 (tag read order)"), so it is `late` and still blocks.
- Effect: on a resumed run in `TAGGED` whose tag already sits on the remote (for example a tag made by hand after a hand merge), `tag` prints `already_final` with no record check and no CI check, and the skill then publishes the GitHub release and opens the merge-back (`SKILL.md:22`, `:31-43`). The logged reason (`artifacts/build-notes.md:21`, the parent issue is closed after the tag) applies only to `DONE`, which already returns at `release.sh:634-638`, because the parent is closed in wave 6 after `DONE` (`SKILL.md:43-51`).
- Fix: move the remote-tag block (`release.sh:654-666`) to just after `checks "$MP_NUM" "$MP_HEAD"`, keep the local-tag block after it, update `artifacts/build-notes.md:19-22`, and rerun `tests/skills/test_release_protocol.py` and `tests/skills/test_worker_contract.py` (the moved lines hold no audited write verb). Or have the owner record acceptance of the current order.

**N1 (note): `origin/integration` moved after the build (T1.AC1).** The branch was cut at `9c2a1dd08` when that was `origin/integration` (reflog), and nothing was committed. Later fetches moved `origin/integration` to `7543a9b52` (pull requests 1357, 1358, 1364, 1365, 1369 and 1370 merged since), so the literal ancestry check exits 1 today. Four answers: ac-outcome-missing no (the outcome, a branch cut from the then-current base, exists and is proven by the reflog), false-claim no, harmful-effect no, quoted-constraint-breach no. The plan's held step rebases before any pull request (`artifacts/pr-split-hold.md:51`); it cannot be fixed now without a commit, which the plan forbids. Risk for that step: upstream changed files pull request B also edits (`WORKER-CONTRACT.md`, `HOW-WE-WORK.md`, `CHANGELOG.md`, `docs/user-guide/commands.md`, `tests/skills/test_worker_contract.py` +886 lines, both routing tests), so expect conflicts and redo the write-verb audit rows after the rebase.

**N2 (note): `artifacts/build-notes.md:10` says "A real-script run of `before` and `merge` was therefore done by hand (see the pull request body)".** No pull request exists and no log of such a run is in the package. I cannot confirm it false (it may mean a run to be reported later), and no AC or constraint rests on it; `pr-split-hold.md:56` and `:58` keep the hand run as a pending step. Four answers: no, no (not confirmed), no, no. Reword to future tense.

**N3 (note): the planned rerun against the real `record.sh` will not exercise `before`, `merge` or `tag` through tests.** The harness forces the stub for every `test_record_`, `test_before_`, `test_merge_` and `test_tag_` test (`build-notes.md:8`), so with `RELEASE_TEST_RECORD_SH` set only the helper test uses the real script; with the real script the head-not-record case in `merge` stops as `RECORD why=head_moved` instead of `PR_SELECT` (`build-notes.md:9`). This is disclosed in `pr-split-hold.md:58` and covered by the hand-run fallback (`:56`), as Task 18 allows. Four answers all no.

**N4 (note): hold status.** The real `record.sh` is now on `origin/integration` (`904ee8148`, pull request 1357), so the held steps can run. `pr-split-hold.md:5` records the go to end the hold as a "Later order from the coordinator"; the plan's Constraints say the owner says when. Nothing was opened or pushed. Four answers all no.

**N5 (note): `src/superclaude/commands/release.md:82` and `:14` backtick `/sc:release-testing`, whose command file is not on this branch (`HEAD`) but is on `origin/integration`.** No routing test scans the command file, and the rebase brings the file in. Four answers all no.

**N6 (note): known failure.** `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` is listed as pre-existing in `artifacts/known-failures.md:5-7` and was not counted.

Not checked in this review: the full `uv run pytest tests/skills tests/commands tests/core tests/recommend tests/docs` run (only the targeted suites above were run), and the stub-to-real rerun, which the plan leaves to the held step.
