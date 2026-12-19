---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummaryRev-20261216-185922
version: "1"
priority: Medium
created_date: "2026-12-16"
---

# Close the test and text gaps found by the ledger-versus-code check (issue 1416)

Source: ./source.md
Goal: Every missing regression test and every wrong or stale statement in tracked text that the five independent readers found in the merged conformance repairs (release-prep, post-release, release-testing, release, frozen-head and branch names) is closed in one change, or has an evidence-backed no-change or owner-gated disposition written in that unit's own ledger. Owner-gated work stays undone.

## Constraints

- Owner-gated work is not done here: rehearsals and live probes, repository rulesets, issue types, scratch repositories, a second account's approval, machine installs, admin and parity runs, applying the prepared `CLAUDE.md` patch, changing the owner-controlled hash pin in `tests/core/test_project_claude_md_absolute_rules.py`, editing other owners' design files or issue bodies, and any change to the shared CI poller. A hand-off text may be completed; the action it describes is not taken. `CLAUDE.md` and that test file stay out of the diff.
- No new test may read anything that is not tracked on `origin/integration`: not the coordinator's report folder outside the repository, not an installed copy under the home folder, not a local-only ledger such as the untracked issue folders for issues 1384, 1386 and 1387. Git repositories a test builds in its own temporary folder are private test data and are allowed.
- No line cap, file-count check or other size limit is added anywhere, and none is quoted as a limit of this work.
- Proof method for every new test, used by each test task below: make a private folder with `mktemp -d`; copy into it, at the same relative paths, the tracked files the test reads, the test file and any `__init__.py` or conftest it needs; make the one named mutation on the copy with a single edit; run the test from the copy with the repository's environment (`uv run --project <repository root> pytest --rootdir <copy> -p no:cacheprovider <copied test file>::<test name> -q`) and keep the failing output; run the same test on an unmutated copy and keep the passing output. The task writes the exact mutation and both outputs to its `./artifacts/t<N>-proof.log` file (`<N>` is the task number). Delete nothing with `rm`; the private folder stays in place. The real tracked source is never edited for a proof.
- A ledger or hand-off edit keeps what the file already says honestly: a historical account stays, labelled as historical; a limit the file already states (a check never run live, a judgment made by a person) stays stated. A cited line number is checked against the live file before it is written; the numbers given in this plan are leads found on 2026-12-16, not facts to copy.
- A disposition for a reader note goes into the ledger of the unit the note is about, as one dated line (for example "Reader check 2026-12-16 (issue 1416): ..."), and is also listed in the package index of Task 13. The ledger of the release-prep unit is `.dev/tasks/done/TASK-WF-fixEveryFindingO-20261215-055052/artifacts/findings-ledger.md` (rows R-01, R-04, R-06, R-08, R-10, N-06 and N-07; F1), and Task 13 writes its dated lines.
- The work is one pull request into `integration`, opened later with `/sc:pr-submit --monitor 3`; nothing in this plan commits, pushes or merges. Distributed text under `src/superclaude/` is edited there and mirrored with `make sync-dev`; the `.claude/` mirrors are never staged.

## Phase 1: Release-prep guard tests

## Task 1: Require the staged-file recheck line between the stage line and the commit line

Covers: REQ-1416003, REQ-1416014, REQ-1416015

`src/superclaude/skills/sc-release-prep-protocol/SKILL.md` Wave 2 (lines 47 to 51) runs `scripts/release_prep.py check` before staging, stages with `git add ...`, runs the same check again ("so the scope leg reads what is now staged"), and then commits. The first check runs before anything is staged, so only the second check can catch a stray staged file. `tests/skills/test_release_prep_protocol.py` `test_check_runs_before_commit` (lines 73 to 78) takes only the first `release_prep.py check` line and asserts `check < stage < commit`, so deleting the second check fails no test.

Add `test_the_check_runs_again_after_staging_and_before_the_commit` to `tests/skills/test_release_prep_protocol.py`. It finds the first line holding `` `git add `` and the first line holding `` `git commit ``, and requires a line strictly between them that holds `release_prep.py check` and the word `staged`. Reuse `TEXT` and the style of the neighbouring tests; add no helper framework.

Acceptance criteria:
- The new test passes on the real `SKILL.md` and fails on a private copy from which only the recheck bullet (the line starting `- then run the same check again`) was removed, and also fails on a copy where that bullet is moved above the `git add` line. Both outputs and the exact mutations are in `./artifacts/t1-proof.log`.
- The existing `test_check_runs_before_commit` still passes unchanged on the real source, and `uv run pytest tests/skills/test_release_prep_protocol.py -q` passes.
- `uv run ruff check tests/skills/test_release_prep_protocol.py` passes.

## Task 2: Hold the release-prep sentences and the six unpinned repair instructions, each with its own test

Covers: REQ-1416004, REQ-1416013, REQ-1416014, REQ-1416015

Depends on: Task 1

Part A, three sentences of the release-prep skill and command have no test of their own, and the only test of the two Will Not Do bullets (`test_boundaries_match_the_skill_will_do_and_will_not_do` in `tests/commands/test_release_prep_command.py`, line 88) checks that the command equals the skill, so removing the bullet from both together fails nothing.
- `src/superclaude/skills/sc-release-prep-protocol/SKILL.md` line 29 says the lines above the script's last line are evidence, and the facts of a no-version run are to be shown to the owner.
- The same file, Wave 1, the bullet that starts `With no version the script printed facts above its last line` (line 43), says to show those lines, to name at most one version by the rule of Step 1 of the page, and that the owner types the version (the rerun after the merge needs the version typed).
- The skill's `## Will Not Do` bullet (line 96) and the command's `**Will Not:**` bullet (`src/superclaude/commands/release-prep.md` line 63) both say it does not choose the version for the owner: it shows the facts, may propose one by the Step 1 rule of the page, and the owner types it.

Add to `tests/skills/test_release_prep_protocol.py`: one test that the Waves section carries, in the bullet that starts `With no version the script printed facts`, the phrases `Show those lines`, `at most one version`, `Step 1` and `the owner types the version`; one test that the call-rules text holds `The lines above it are evidence` and `show them to the owner`; and one test that the `Will Not Do` section holds the bullet that starts `Choose the version for the owner` with `Step 1 rule of the page` and `the owner types it`. Add to `tests/commands/test_release_prep_command.py` one test that the command's `**Will Not:**` block holds that same bullet with the same two phrases, read from the command file alone and not compared with the skill.

Part B, the reader found that six of the nine legs of the check in `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md` (Part 2) have their repair or stop instruction pinned by heading only: `tests/skills/test_release_prep_recovery.py` `test_the_legs_named_in_the_ref_equal_the_legs_of_the_script` (line 92) compares the nine headings, and only `source_tags` (`test_the_retire_data_repair_runs_the_generator_and_is_never_a_hand_edit`, line 357) and `notes` (line 371) have a test of their repair text. Add `test_each_leg_without_a_content_pin_keeps_its_repair_or_stop_instruction` to `tests/skills/test_release_prep_recovery.py`, parametrized over the six legs, reading the leg's section with the file's own `section(read(REF), "`<leg>`", "###")` helper and requiring one distinctive instruction phrase per leg (re-read each phrase in the live ref before writing it; leads found on 2026-12-16): `version_format` holds `Not repairable by an edit` and `type a higher version`; `version_files` holds `set the one that differs`; `unreleased_empty` holds `move every line under it into the` and `leave the heading in place`; `section_ok` holds `never copy the older date to pass the leg`; `entries_kept` holds `git show origin/<base>:CHANGELOG.md` and `Never reword an entry to make the leg pass`; `tag_absent` holds `Not repairable by an edit` and `type the next version`.

Acceptance criteria:
- Each Part A test passes on the real files. On private copies, removing the Wave 1 bullet fails the first test, removing the call-rules sentence fails the second, removing the skill's Will Not Do bullet fails the third, removing the command's Will Not bullet fails the fourth, and removing both Will Not bullets together still fails the third and the fourth even though the existing equality test then passes.
- The Part B test passes on the real ref for all six legs. On a private copy, deleting the one named instruction phrase of a leg fails exactly that leg's case; the six deletions and their outputs are recorded. All mutations and outputs are in `./artifacts/t2-proof.log`.
- `uv run pytest tests/skills/test_release_prep_protocol.py tests/commands/test_release_prep_command.py tests/skills/test_release_prep_recovery.py -q` passes, and `uv run ruff check` passes on the three edited test files.

## Phase 2: Post-release guard tests

## Task 3: Test each never-as-worker list copy on its own line

Covers: REQ-1416005, REQ-1416014, REQ-1416015

Two documentation copies list `/sc:post-release` among the commands that are never workers, and no test reads either, so removing it leaves every test green: the bullet that starts `The never-as-worker list (` in `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` (near line 991), and the bullet that starts `Some commands are never workers:` in `docs/user-guide/orchestrator-mode.md` (line 29). The name `/sc:post-release` appears on that one line only in each file today.

Add two tests to `tests/docs/test_post_release_docs.py`, reading through its existing `ROOT` (so `POST_RELEASE_DOCS_ROOT` keeps working). Each finds exactly one line by its opening phrase (the test asserts there is exactly one such line) and requires the backticked name `/sc:post-release` inside that line itself, so an occurrence on another line cannot rescue it. Name them `test_developer_guide_never_as_worker_list_names_post_release` and `test_orchestrator_page_never_worker_list_names_post_release`.

Acceptance criteria:
- Both tests pass on the real docs. On private copies, removing `/sc:post-release` from only the developer-guide line fails the first test and removing it from only the orchestrator-page line fails the second.
- A second mutation per file moves the name to a different line of the copy (a new line of its own, with the list line left without it) and shows the test still fails, which proves a mention elsewhere does not rescue the list. Mutations and outputs are in `./artifacts/t3-proof.log`.
- The existing `test_the_tracked_issue_1386_evidence_cites_only_files_that_are_in_its_own_folder` and the rest of `uv run pytest tests/docs/test_post_release_docs.py -q` pass; `uv run ruff check tests/docs/test_post_release_docs.py` passes.

## Task 4: Prove the lineage check compares with the remote branch when the local branch is stale

Covers: REQ-1416006, REQ-1416014, REQ-1416015

`src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py` `cmd_lineage` runs `git merge-base --is-ancestor <tag commit> refs/remotes/origin/<branch>` (lines 245 to 247) after fetching the default branch. Today only a wording test on the skill text covers the rule "compare against the remote branch, never a stale local one", and no test leaves the local default branch behind, so replacing `refs/remotes/origin/{branch}` with the bare branch name passes every behaviour test.

Add `test_lineage_compares_with_the_remote_branch_when_the_local_branch_is_stale` to `tests/skills/test_post_release_resolve.py`, using `make_repos`, `run_resolve` and `git` from `tests/skills/post_release_fixtures.py`. Build it so: the seed commits a new file and pushes it (`repos.commit(repos.seed, ...)`, `repos.push_seed()`), the seed tags that commit and pushes the tag (`repos.tag_seed("v1.5.0")`), and the work clone is never synced, so its local `prod` branch stays behind. The work clone does not hold the new commit before the resolver fetches, so the test must not run an ancestry check on it before `lineage`. Instead it records the local branch tip with `git(repos.work, "rev-parse", DEFAULT_BRANCH)` and asserts that the tag is not local yet (`git(repos.work, "tag", "--list", "v1.5.0")` is empty). It then runs `lineage v1.5.0` and requires the word `PASSED` with `default_branch` equal to `DEFAULT_BRANCH`. After the run, when the fetch has brought the commit in, it proves the setup was really stale: the local branch tip equals the recorded tip (the resolver never moves it), and `subprocess.run(["git", "merge-base", "--is-ancestor", <tag commit>, DEFAULT_BRANCH], cwd=repos.work, env=env())` returns exit code 1 (the fixture `git()` helper returns only text and raises on a non-zero exit, so the exit code is read from `subprocess` with `env` taken from the fixtures file).

Acceptance criteria:
- The test passes on the real script. On a private copy where the comparison target in `cmd_lineage` is changed from `refs/remotes/origin/{branch}` to the bare `{branch}`, it fails with the word `FAILED` instead of `PASSED`. Mutation and outputs are in `./artifacts/t4-proof.log`.
- The test reads only the script, the fixtures file and repositories it builds in its own temporary folder; `uv run pytest tests/skills/test_post_release_resolve.py -q` passes and `uv run ruff check tests/skills/test_post_release_resolve.py` passes.

## Task 5: Prove `finish` writes the report before the manifest becomes complete

Covers: REQ-1416007, REQ-1416014, REQ-1416015

`cmd_finish` in `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py` writes the report first (line 630) and the manifest last (line 634), "because the manifest is what makes this run a baseline". Only a code comment protects that order: the finish tests in `tests/skills/test_post_release_manifest.py` check outcomes and refusals, not the order of the writes.

Add `test_finish_writes_the_report_before_the_manifest_becomes_complete` to `tests/skills/test_post_release_manifest.py`, parametrized over the in-place mode and the `.new` pair mode (run `stub` once, then for the pair mode run `finish` once and `stub` again so a finished manifest exists and `stub` writes the `.new` pair). It loads `SCRIPT` in-process with `importlib.util.spec_from_file_location`, replaces the module's `_write_text` with a recording wrapper that calls the original (using `monkeypatch`), runs `cmd_finish(["v1.0.0", "--dir", <dir>, "--lineage", "passed"])`, and requires that the recorded writes are the report file and then the manifest file, and that at the moment the manifest is written the report file on disk already starts with `Status: complete`.

Acceptance criteria:
- The test passes on the real script in both modes. On a private copy where the report write and the manifest write in `cmd_finish` are swapped, it fails in both modes. Mutation and outputs are in `./artifacts/t5-proof.log`.
- No production code changes: the order is observed through the existing `_write_text` function. `uv run pytest tests/skills/test_post_release_manifest.py tests/skills/test_post_release_resolve.py -q` passes and `uv run ruff check tests/skills/test_post_release_manifest.py` passes.

## Phase 3: Release-testing hand-off and ledger

## Task 6: Complete the owner hand-off for the CLAUDE.md patch with the test pin and its new hash

Covers: REQ-1416008, REQ-1416002, REQ-1416013

The prepared patch `.dev/tasks/done/TASK-WF-review-20261215-052458/artifacts/claudemd-promote.patch` changes only `CLAUDE.md` (the exception sentence at line 152). `tests/core/test_project_claude_md_absolute_rules.py` pins the whole worktree section of `CLAUDE.md` by sha256 (`_SECTION_SHA256`, line 34 to 40), so applying the patch alone turns `test_rule_section_is_unchanged` red for that section. Neither the R-20 row of `.dev/tasks/done/TASK-WF-review-20261215-052458/artifacts/findings-ledger-snapshot.md` nor the pull request body text says so.

Re-compute both hashes without touching the repository: copy `CLAUDE.md` to a private folder from `mktemp -d`, compute the worktree-section hash with the test file's own section rule on the copy (the old value must equal the current pin), apply the patch to the copy only, and compute again. Then edit the R-20 row of the ledger snapshot to say that the owner applies the patch and changes the worktree entry of `_SECTION_SHA256` in `tests/core/test_project_claude_md_absolute_rules.py` (line 40) from the old hash to the new hash in the same owner-approved step, and that applying only the patch fails that test; give both full hashes. Add the same steps to a new short file `.dev/tasks/done/TASK-WF-review-20261215-052458/artifacts/claudemd-promote.owner-step.md` next to the patch, and have the R-20 row name it. In that new file say that `pr-body-text.md` (line 33) and `pr-body-scripts.md` (line 23) in the same folder are copies of the text of the merged pull request body, are left unchanged because the posted text cannot change, and that this file holds the complete same-step instruction. Keep every statement the row already makes (the row stays OWNER-GATED and still says no `CLAUDE.md` file is in any diff).

Acceptance criteria:
- The R-20 row and the new owner-step file both carry the old hash, the new hash (recomputed in this task; on 2026-12-16 the readers found `c2d2576872fcd877220616c7209d0c117d32ced673556ad6f8cb58432570f207` and `3daf2eb224c7f2a51a86fb4b84aa0bb830cf3f55447012244f6376c3b317a47b`), the pin file and line, and the words "same step"; the recomputation commands and their output are in `./artifacts/t6-hashes.log`.
- The owner-step file states that the two pull-request-body copies are historical and unchanged, with the reason; `git diff --stat` and `git status --short` show no change to `CLAUDE.md`, to `tests/core/test_project_claude_md_absolute_rules.py`, to the patch itself or to the two body copies.

## Task 7: Record the release-testing fix-cycle disposition in the ledger

Covers: REQ-1416009, REQ-1416001, REQ-1416013

Depends on: Task 6

The release-testing unit keeps 2 fix cycles (3 passes) while the output style (`src/superclaude/output-styles/pragmatic.md` lines 320 to 321) says a review loop runs at most 3 fix cycles and 4 reviews and lets a protocol with its own model keep it. Decide from tracked text only. Search the tracked release-testing sources, the user guide section, the step files under `docs/testing/release/` and the tests for any text that says three fix cycles for this unit's fix loop (`src/superclaude/skills/sc-release-testing-protocol/`, `src/superclaude/commands/release-testing.md`, `docs/user-guide/commands.md`, `docs/designs/sc-release-testing.md`, `docs/testing/release/`, `tests/skills/test_release_testing_*.py`, `tests/commands/test_release_testing_command.py`). Leads found on 2026-12-16: `scripts/record.sh` lines 197 to 199 call 2 cycles and 3 passes the unit's own limit and say it must not be kept in step with the output-style rule; `SKILL.md` lines 60 and 72, `refs/run.md` line 41, `commands/release-testing.md` line 18 and `docs/user-guide/commands.md` line 734 all say 2; the design file says 2 and calls it the repo-wide rule when the rule was 2 (`docs/designs/sc-release-testing.md` lines 54, 450, 514, 525 and 528); the three in `docs/testing/release/G03-review-reflect.md` is the output style's rule for review loops, checked there against the installed output style.

When the search finds no tracked source that says three for this unit's loop (the expected result), change no code: append the disposition to the A-01 row of `.dev/tasks/done/TASK-WF-review-20261215-052458/artifacts/findings-ledger-snapshot.md` (and one pointing sentence to the A-02 row): the search commands and what they found, that the unit's limit stays 2 and 3, that the output-style rule of three governs review loops, and that whether the unit should follow the new rule is the owner's decision, with what flipping would change (`pass_cap`, the `of 3` and `of 2` text of `record.sh build`, the ESCALATE threshold, about 40 record tests, and the design lines above). Mention that the design's statement that 2 is the repo-wide rule is now stale and belongs to the design owner. Keep the row status FIXED and all its existing text. If the search does find a tracked source that says three fix cycles for this unit's own loop (a sentence about the release-testing fix loop, not the general review-loop rule), the issue requires the alignment instead: first write the failing boundary case in `tests/skills/test_release_testing_record.py` (four passes accepted, a fifth head refused with `pass_cap`, the fourth-pass failure escalates, `BUILD` prints `of 4` and `of 3`), then change `scripts/record.sh` (`CAP_SENTENCE`, the `pass_cap` refusal at about line 428, the ESCALATE threshold and the `BUILD` line at about line 570), `SKILL.md`, `refs/run.md`, `refs/record.md`, `src/superclaude/commands/release-testing.md`, the `docs/user-guide/commands.md` sentence and every test that pins the old numbers (`tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_protocol.py`) together, keep the safety-waiver and open-Blocking-finding rules unchanged, run `make sync-dev` and `make verify-sync`, and record the source and the change in the A-01 row. Never change the output style, the design file or another protocol's own limit.

Acceptance criteria:
- The A-01 row holds the dated disposition with the search commands, the paths and lines that say 2, the paths and lines that say 3 and what they govern, and the owner-decision note; the search output is saved in `./artifacts/t7-search.log`.
- When the search finds no such source (the expected result), `git diff --stat` shows no change under `src/superclaude/skills/sc-release-testing-protocol/`, `src/superclaude/commands/release-testing.md`, `docs/designs/` or any `tests/skills/test_release_testing_*.py` file, and the release-testing paragraph of `docs/user-guide/commands.md` (the `/sc:release-testing` section, the fix-cycle sentence near line 734) has no diff hunk; a later edit of line 499 of that file by another task does not affect this check. In either case `src/superclaude/output-styles/pragmatic.md` and `docs/designs/` are unchanged.

## Task 8: Refresh the stale citations, separate the historical accounts and record the reader notes in the release-testing ledger snapshot

Covers: REQ-1416013, REQ-1416001

Depends on: Task 7

Edit `.dev/tasks/done/TASK-WF-review-20261215-052458/artifacts/findings-ledger-snapshot.md` only. Locate every cited test and text by its test name or sentence in the live file, then correct the line number. Leads from the reader on 2026-12-16 (verify each; also verify the ones not listed):
- R-02 tests `:1319` and `:1467` of `tests/skills/test_release_testing_protocol.py` are near `:1439` and `:1611`; R-03 `:1359` and `tests/commands/test_release_testing_command.py:196` are near `:1497` and `:191`; R-04 `docs/testing/release/XC-cross-cutting.md:353` and `:355` are near `:364` and `:366` (the Part 3 expected result and the SKIP rule), its tests near `tests/pr_submit/test_planted_instruction.py:142` and `:158` and `tests/skills/test_release_testing_step_files.py:127`; R-05 tests `:216` and `:239` of `test_release_testing_step_files.py` are near `:330` and `:367`; R-06, R-07, R-10, R-11, R-12, R-13, R-15, R-16, R-17, R-18, R-19, R-21, R-22, R-24, R-27, A-01 and A-02 carry the same drift (test lines of `test_release_testing_protocol.py`, `test_release_testing_step_files.py`, `test_release_testing_record.py` and `test_release_testing_promote.py`).
- R-14 cites the shared Unreleased-counting lines as `release.sh:422` and `release_prep.py:511`; they are near `src/superclaude/skills/sc-release-protocol/scripts/release.sh:479` and `scripts/release_prep.py:671`; its join test `tests/release_prep/test_check.py:218` is near `:313`.
- R-10 has a builder note that the module docstring of `tests/skills/test_release_testing_protocol.py` still describes the deleted verb rule; read the docstring and, if it no longer does, replace the note with a dated line saying the note is withdrawn and quoting what the docstring says now.
- R-09 and R-25 each carry the text "the row said while 1381 was open" inside the same cell as the current account. Keep that text but put it under an explicit label (for example "Historical account, written while pull request 1381 was open; not the current state:") after the current account, so a reader sees the current state first and the history clearly marked.
- The ledger and its evidence cells cite `.dev/issues/1384/review.md`, `.dev/issues/1384/accuracy-check.md` and `.dev/issues/1384/progress.md`, which are not tracked on `origin/integration`. For each, use `git ls-files` to check; replace the citation with a tracked file that holds the same text where one exists (the package's own `source.md` holds the review's findings; its `progress.md` is the executor ledger), and otherwise mark the citation "local-only, not on integration" and quote the relevant sentence in the row. Do not invent an artifact.
- R-01 still says a person pushes `staging`; read the live branch with the read-only call `gh api repos/IronbellyOrg/IronClaude/branches/staging` and add a dated sentence that the branch exists while the ruleset and the rehearsal are still open (check `gh api repos/IronbellyOrg/IronClaude/rulesets` for the staging ruleset before writing it).
- R-02 gets one sentence that the choice between the Orca route and a base override in `/sc:issue` was made by the builder (the first route the review listed) and the owner may confirm it, and that `docs/designs/sc-release-testing.md` (around line 501) still lists "`/sc:issue --claim` can start from staging" as a rehearsal fact, which belongs to the design owner.
- Reader notes that need no change get one dated line in the row they belong to, with the evidence: R-03 (the `pass_cap` row at `SK/SKILL.md` near line 131 carries the marker but is outside the test table of `test_every_owner_wait_names_the_decision_marker`: a harmless extra, no change), R-04 and R-19 (Part 3 and the `--worktree` run were never done live; the row already says so, no change), R-16 (the file-table and waiver-wording builder notes: text outside this issue's list, no change), R-23 and R-26 (comments on issue 1267, issue body is the owner's; issue 1379 is still open so the order against caps cannot be checked from the repository), A-02 (the step greps the installed output style, the test reads the source copy; the two agree on a fresh install).

Acceptance criteria:
- Every `path:line` citation of a test or of repository text in the file was re-read against the live file and names the line where that test or sentence is; the checking commands and any citation that could not be re-found are listed in `./artifacts/t8-citations.log`.
- No row's status, grade or counts block changes (FIXED 26, OWNER-GATED 3), no earlier honest statement is removed, no cell cites `.dev/issues/1384/` as if the reader could open it without the local-only marker, and each reader note listed above has its dated line in its row.

## Phase 4: Post-release ledger

## Task 9: Correct the post-release ledger wording, refresh its citations and record the reader notes

Covers: REQ-1416013, REQ-1416005, REQ-1416006, REQ-1416007, REQ-1416001

Depends on: Task 5

Edit `.dev/tasks/done/TASK-WF-review-20261215-062601/artifacts/issue-1386/findings-ledger.md` and `.dev/tasks/done/TASK-WF-review-20261215-062601/artifacts/issue-1386/extra-rows.md` only. Do not write the text `.dev/issues/1386/` in either file (the test `test_the_tracked_issue_1386_evidence_cites_only_files_that_are_in_its_own_folder` in `tests/docs/test_post_release_docs.py` bars it). Re-read every citation against the live file before writing it.
- B1 row: add a dated sentence that the two documentation copies of the never-as-worker list (the developer guide list and the orchestrator page list) are now pinned by `test_developer_guide_never_as_worker_list_names_post_release` and `test_orchestrator_page_never_worker_list_names_post_release` (Task 3 of this change).
- M1 row: add a dated sentence that the two gaps the reader named (the ancestry check against a stale local branch, and the report-before-manifest write order of `finish`) are now pinned by `test_lineage_compares_with_the_remote_branch_when_the_local_branch_is_stale` and `test_finish_writes_the_report_before_the_manifest_becomes_complete`.
- N7 row: the ledger says the design is "not in this checkout, so code cannot read it"; the design `design.md` of the post-release update is readable on the remote branch `origin/clayphi/release-post-release-update`. Correct the sentence to say it is not on `origin/integration` and not in this checkout, but readable on that branch, and that the decision stays with its owner. Check the branch with `git ls-remote origin refs/heads/clayphi/release-post-release-update` before writing it.
- Stale citations: `tests/skills/test_worker_contract.py` lines `:89`, `:1045`, `:3757` are near `:143`, `:1108`, `:3860`; the release procedure page lines `:250` and `:256` are near `:254` and `:260`; `CHANGELOG.md:34` is near `:39`. Verify each and fix. The header sentence of the ledger about when its line numbers were taken (it says 2026-12-15) gets one dated line under it naming the citations refreshed on 2026-12-16.
- Tests cited as proof that pass on the old text too: `test_waves_zero_and_one_name_no_branch` (M8), `test_skill_folder_is_named_with_the_protocol_suffix` (N3) and `test_step6_names_the_command_output_and_not_the_guides` (M6). Where a row lists one of them beside tests that do fail on the old text, mark it "guard: passes before and after the repair" so a reader does not take it as a failing-first test. Keep the other tests of those rows as they are.
- Reader notes that need no change get one dated line in the row they belong to: M7 (scanners run inline in a checkout that has project agents: the row states this cost, a safer choice), M8 (one long line of about 1,800 characters remains in `SKILL.md` near line 134, the additive-mode decision list; no test keys on its whole text, so the coupling the review described is gone), N2 (the command's `Will` list is interface only and the parity test compares Will Not only, as for its sibling commands; the wiring file `post_release_command_contract.yaml` is model-driven and was not re-run).

Acceptance criteria:
- Each edit above is present, each new or changed citation matches the live file, and the commands used to re-find them are listed in `./artifacts/t9-citations.log`.
- `uv run pytest tests/docs/test_post_release_docs.py -q` passes, and no row's status changes.

## Phase 5: Release hand-off wording and release-skill ledger

## Task 10: Repair the release rehearsal runbook, ledger citations, counts and owner rows

Covers: REQ-1416010, REQ-1416011, REQ-1416002, REQ-1416013, REQ-1416001

Edit `.dev/issues/1385/artifacts/rehearsal-runbook-B1.md` and `.dev/issues/1385/findings-ledger.md` only, plus one dated line in `.dev/issues/1385/progress.md` saying where its "Texts left to their owners" note now lives as ledger rows. No design copy and no issue body is edited. Re-read every citation against the live file before writing it.
- Reads first, all read-only, saved to `./artifacts/t10-reads.log`: the design copy from the remote branch (`git ls-remote origin refs/heads/clayphi/release-skill`, then `git show origin/clayphi/release-skill:.dev/issues/1385/design.md` after a `git fetch origin clayphi/release-skill`; if that path does not exist on the branch, find it with `git ls-tree -r --name-only origin/clayphi/release-skill` filtered for `design.md`) and the body of issue 1269 (`gh issue view 1269 --repo IronbellyOrg/IronClaude --json body`). If a read fails, write the row from `.dev/issues/1385/progress.md` lines 19 and 35 alone and say in the row that the design text was not read.
- Runbook line 7 says its source is `.dev/issues/1385/design.md` section 12, which is not tracked on `origin/integration`; the ledger B1 row also cites `design.md:183-193`. Replace the dependency so every source the runbook names is reachable: state in the runbook itself that the five cycles it lists are the full procedure (they are already in its Setup and cycle sections), and name the design only as history ("the design copy lives on the branch `clayphi/release-skill` and is not needed to run this"). Point the B1 row at the runbook's own cycle list instead of `design.md:183-193`, with the design named as history only. Keep the B1 row OWNER-GATED and its artifact path and "Who must act" wording.
- Ledger M12 cites `tests/skills/test_release_protocol.py:3718`; the `"Skill"` assertion is at `:3945` to `:3946`. Ledger N4 cites `release.sh:683`; the `git worktree add -B` call is near `:708` (and `promote.sh` near `:481` uses `-b`; re-read `promote.sh` around line 478 and fix the "`-b` only" wording only if it is wrong). Keep `2bb70aefa` in the M12 row and keep N4 a cite inside the file range.
- Add two new rows, with ids `OG-1` and `OG-2` (ids that do not match the `[BMN][0-9]+` pattern the ledger test reads), status OWNER-GATED, grade "not graded (review change list)": `OG-1` names, in plain words, the passages of the release design copy that the review's change list asked to edit and this work did not (the design text that says where a failed read's reason goes, what a tagged resume reads, the relayed-go clause and the tag-and-title wording; the lines are 58, 64, 133 and 160 of that design copy per `progress.md` lines 19 and 35; say which governing choice each now disagrees with) and `OG-2` names the one line of the body of issue 1269 (line 24) that the review asked to change. Each row says who acts (the design owner, the owner of issue 1269) and that nothing in this repository can do it. Do not edit those sources.
- The Counts line of the ledger (near line 33) still reads `OWNER-GATED 3 (B1, M11, N3)` for 23 lines; update it to list `OG-1` and `OG-2` separately from the 23 review rows (for example "plus 2 owner-gated rows outside the review ids: OG-1, OG-2").
- M11 row: do not let it imply the poller owner was told. Say that the note file is for the poller owner and that nothing in the ledger shows the owner was notified; notifying is out of scope.
- M3 row: say that `test_release_protocol.py` near `:1830` is the real shell-and-Python parity test and the one near `:1842` only self-checks the `disagreements` helper, so the revert protection comes from the first.
- M7 row: keep, and make sure it states, the residual that the marker gate, the read-back decision and the no-second-post rule are model decisions pinned as text, so "accepted but not stored, then restart" is not executed by any test.
- One dated no-change line in the row it belongs to: the ledger test `test_before_the_ledger_evidence_of_owner_gated_and_no_change_lines_is_real` checks that a cited line lies inside its file and cannot catch a stale cite; this is left as it is, because a check that the cited text still sits on the cited line would fail on every later edit of `release.sh`.
- Keep the ledger test green: the ledger still has 23 rows with ids B, M and N plus digits, the OWNER-GATED set stays B1, M11 and N3 (the `OG-` rows are outside the pattern), the NO-CHANGE set stays N1, N4 and N7, every FIXED row keeps a `test_` name that exists plus the word "failed" or "mutation run", M12 keeps `2bb70aefa`, and N7 keeps `1377`, `scope check` and `pr-body.md`.

Acceptance criteria:
- The runbook and the B1 row name no untracked file as a thing the reader must open; `git ls-files` lists every path the runbook cites as a source (checked in `./artifacts/t10-paths.log`).
- The ledger holds `OG-1` and `OG-2` as described, the updated Counts line, the corrected M12, N4, M11, M3 and M7 text, and `uv run pytest tests/skills/test_release_protocol.py -q -k "ledger"` passes.

## Task 11: Reconcile the "printed last" wording of the release result block with its final decision line

Covers: REQ-1416013, REQ-1416014, REQ-1416015, REQ-1416016

Depends on: Task 10

`src/superclaude/skills/sc-release-protocol/SKILL.md` says in line 91 that the result block is printed first and the one `DECISION NEEDED:` line follows it as the last line of the chat message, in line 117 (Return contract) that the result block is printed last, and in line 180 (`## Will Do`) "Print the filled result block last, with the status ...". `src/superclaude/commands/release.md` (line 52 and line 20) and `docs/user-guide/commands.md` (line 499) also say printed last. Keep the shipped behaviour (block first, decision line last) and change the sentences that say "last" so they say what is true: the block is printed after everything else the run prints, also after a stop or a failed read, except the one `DECISION NEEDED:` line of an owner hand-off, which follows it as the last line of the chat message. Change all of: `SKILL.md` lines 117 and 180, `release.md` lines 20 and 52, and `docs/user-guide/commands.md` line 499; make the five texts agree in meaning with line 91.

Add `test_the_return_contract_and_will_do_name_the_decision_line_as_the_only_thing_after_the_block` to `tests/skills/test_release_protocol.py` (the Return contract paragraph and the `## Will Do` result bullet each hold the exception for the `DECISION NEEDED:` line), and one test each to `tests/commands/test_release_command.py` for the command's Outputs paragraph and for the `**The result block:**` paragraph of `docs/user-guide/commands.md`. The command test also requires the exception in the sentence of `release.md` line 20 that says the block is printed last (F2). First run `grep -rn "printed last" tests/` and `grep -rn "result block last" tests/` and keep any existing test that pins the old wording in step with the new wording in the same change.

Acceptance criteria:
- The new tests pass on the real text and fail on private copies where, in turn, the exception clause is removed from the Return contract paragraph of the skill, from the `## Will Do` bullet of the skill (line 180), from the command's Outputs paragraph, from the command's line-20 sentence (F2) and from the user guide. Mutations and outputs are in `./artifacts/t11-proof.log`.
- `make sync-dev` was run after the `src/superclaude/` edits and `make verify-sync` passes; `.claude/` mirrors are not staged.
- `uv run pytest tests/skills/test_release_protocol.py tests/commands/test_release_command.py tests/docs -q` passes, `make lint` passes, and no existing test was weakened to make this pass.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-protocol/SKILL.md:117

## Phase 6: Frozen-head ledger and the disposition record

## Task 12: Correct the frozen-head ledger and owner hand-off for who can create staging and what is done

Covers: REQ-1416012, REQ-1416002, REQ-1416013, REQ-1416001

Depends on: Task 11

Edit `.dev/issues/1388/findings-ledger.md` (the OI-1 row, line 23, and the counts text if it names the pending list) and `.dev/tasks/done/TASK-WF-reviewRev1-20261215-083201/artifacts/owner-handoff.md` (section 5, the list at lines 77 to 83, seven items) only. The OI-1 row says the owner (an admin login) must create the `staging` branch; the runbook (`docs/developer-guide/branch-protection.md`, step R1) says any account with push access can, from a person's own shell, and the branch now exists. Read the live state with read-only calls before writing: `gh api repos/IronbellyOrg/IronClaude/branches/staging` (name, sha, protected), `gh api repos/IronbellyOrg/IronClaude/rulesets` (is there a staging ruleset), and `gh api repos/IronbellyOrg/IronClaude/rules/branches/staging`. Then: say push access was sufficient and mark step R1 (creating the branch) done on the date read, with the sha; keep the ruleset (R2), the admin parity runs (R4 to R6, R8), the machine installs, the proof pull request and the app-owner steps as pending unless the live read shows otherwise; and say in plain words that the branch existing does not make staging ready. Make the owner-handoff list carry the same facts (the branch item done; items 1 and 3 to 7 pending; read the file and map each item to its runbook step before writing). Keep every existing distinction between code tests, helper checks and live-model proof; weaken none.

Add reader-note lines to the OI-1 row or to the rows they belong to, each dated and with its evidence: CR-02 (the freeze rule is prose the model follows, plus a log fold and a reference model in code: a stated limit, no change), CR-08 and CR-09 (the tests passed before and after the fix; the mutation log and the equality guard are the proof, the helper self-check only shows the extractor sees a change: no change), CR-10 (the release-testing design sentence D19.2 near `docs/designs/sc-release-testing.md:539` still says level 1 waits for CI without the arming condition: the design owner's text, already in the owner hand-off, owner-gated).

Acceptance criteria:
- The OI-1 row no longer says an admin must create the branch, says creation is done with the sha and date, lists the remaining owner steps, and still says the item stays OWNER-GATED; the owner hand-off section 5 agrees; the live read output is saved in `./artifacts/t12-live-reads.log` (read-only calls only).
- The four reader-note lines are in the ledger. `uv run pytest tests/docs/test_branch_protection_rulesets.py tests/identity -q` still passes, and no file under `docs/` or `src/` changes in this task.

## Task 13: Write the disposition index that maps every reader note to a change or a reasoned no-change

Covers: REQ-1416013, REQ-1416001, REQ-1416002

Depends on: Task 12

Write `./artifacts/dispositions.md` in this package: one table with the columns Reader report, Note, Disposition (closed by Task N, no change with the reason, or owner-gated with who acts) and Evidence (the ledger row or test that holds it). It is the index; the entry itself lives in the unit's own ledger (Tasks 7 to 12; for the release-prep notes, the tracked ledger named in Constraints, edited by the ledger step below; F1). The readers' reports are outside the repository, so each note is stated in plain words in the row; the file must be readable alone. Rows to include, each exactly once:
- Release-testing reader: R-01 rehearsal not run (owner-gated; staging now exists, ruleset and rehearsal open; Task 8 adds the dated sentence); R-02 route choice and the design line about `/sc:issue --claim` (Task 8, design owner); R-03 `pass_cap` row carries the marker but is outside the test table (no change, Task 8 line); R-04 stale citation lines and Part 3 never run live (Task 8); R-09 and R-25 historical accounts (Task 8); R-10 stale builder note (Task 8); R-14 shared Unreleased-counting lines (Task 8); R-16 builder notes about the file table and the waiver wording (no change, Task 8 line); R-19 runtime unverified (no change, already stated, Task 8 line); R-20 hand-off without the pin (Task 6); R-23 and R-26 comments on issue 1267 (no change, Task 8 line); A-01 fix-cycle (Task 7); A-02 installed copy versus source copy (no change, Task 8 line); untracked review, accuracy-check and progress files (Task 8); all stale test and text line citations (Task 8).
- Release reader: B1 runbook and ledger row cite an untracked design (Task 10); B2 and B3 design and issue-body edits left to other owners (Task 10, rows `OG-1` and `OG-2`); M3 parity test versus helper self-check (Task 10); M7 residual model decisions (Task 10 keeps it explicit); M11 owner notification not shown (Task 10); M12 and N4 stale citations (Task 10); result block ordering (Task 11); the ledger line-citation test checks only that a line is in range (no change, Task 10 line); the Counts line (Task 10).
- Post-release reader: B1 two list copies (Task 3, Task 9); M1 stale local branch and write order (Tasks 4, 5 and 9); M7 scanners run inline where project agents exist (no change, Task 9 line); M8 one long line near `SKILL.md` line 134 (no change, Task 9 line); N2 wiring file not re-run and Will list is interface only (no change, Task 9 line); N7 design readable on a branch (Task 9); stale citations and guard-not-fix tests (Task 9).
- Release-prep reader (ledger edited here, in the tracked copy named in Constraints; F1): R-04 recheck line (Task 1); R-06 and the Will Not Do sentences (Task 2, Part A); N-06 Will Not Do held only by equality (Task 2, Part A); R-01 repair lines pinned by heading only for six of nine legs (Task 2, Part B), and the `scope` leg stays held by `pathspec` only (no change; F3); R-08 residual, failed `git show` read as absent in three helpers (no change: unrelated script behaviour, disclosed in the R-08 line of that unit's ledger that the ledger step writes, not permission to repair); N-07 attended invocation uncertainty (owner-gated, stays explicit); the untracked `.dev/issues/1387` folder is not tracked, so no new test reads it, and the tracked copy named in Constraints is edited here (F1); R-10 tests skip when git, bash or jq is missing (no change: the promote script cannot run without them).
- Frozen-head reader: OI-1 (Task 12); CR-10 design D19.2 still says level 1 waits for CI (owner-gated, Task 12 line); CR-02 freeze rule is prose the model follows (no change, Task 12 line); CR-08 and CR-09 tests pass before and after (no change, Task 12 line).
Re-check each disposition's evidence path or task against the finished edits before writing it; a row whose evidence is not found is written as "not verified" and never as closed.

Ledger step (F1): also edit `.dev/tasks/done/TASK-WF-fixEveryFindingO-20261215-055052/artifacts/findings-ledger.md`. Read it first, then write into each of its rows R-01, R-04, R-06, R-08, R-10, N-06 and N-07 one dated line "Reader check 2026-12-16 (issue 1416): ..." that gives that note's disposition and evidence from its finished and re-checked index row (N1); the R-08 line states the leftover gap itself (`scripts/release_prep.py` `_show` returns None on any failed `git show`, the same as an absent file) and the R-10 line gives its reason (the test file's own skip guard: git, bash and jq are all needed to run the promote script); keep every status and count the file already carries. Nothing else in the file changes, and the index rows cite these rows.

Acceptance criteria:
- Every note named above has exactly one row with a disposition and an evidence path or task number, and no row says closed for work a task did not do; `./artifacts/dispositions.md` states at the top the date, the base commit and that nothing owner-gated was performed.
- The file cites no path that is not tracked on `origin/integration` or created by this package, checked with `git ls-files` and listed in `./artifacts/t13-paths.log`.
- The seven release-prep rows (R-01, R-04, R-06, R-08, R-10, N-06, N-07) of the ledger file named in the ledger step each carry their "Reader check 2026-12-16 (issue 1416)" line with every status and count unchanged, and `git ls-files --error-unmatch` on that ledger file succeeds (F1).
