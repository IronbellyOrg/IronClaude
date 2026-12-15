---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-fixEveryFindingO-20261215-055052
version: "1"
priority: High
created_date: "2026-12-15"
---

# Fix every finding of the /sc:release-prep conformance review (issue 1387)

Source: ./source.md
Goal: All 25 findings of the review in .dev/issues/1387/review.md (13 Medium R-01 to R-13, 12 Note N-01 to N-12) end FIXED with a test that fails before the repair, OWNER-GATED with the exact reason, or NO-CHANGE with evidence, each with one line in .dev/issues/1387/findings-ledger.md.

## Constraints

- The typed commands of the skill do not change byte for byte: the bullet that stages with the git add line naming the five paths, the bullet that commits with the git commit line titled "chore(release): prepare X.Y.Z", and the propose, check and pr-submit lines. tests/skills/test_worker_contract.py (around lines 4952 to 4964) pins the first two. New typed lines may be added beside them, never in place of them.
- No size, line-count or file-count cap is added or kept as a new rule. Pull request 1381 (issue 1379) is open and removes the three existing cap tests (SKILL.md at most 80 lines, the skill folder holds one file, the command at most 70 lines). Those three assertions are not touched or re-added here. Work that grows SKILL.md, adds a refs file or grows the command is delivered in a second pull request opened after 1381 merges, with origin/integration merged into the branch first. Finding R-11 is recorded OWNER-GATED on that merge.
- The nesting of issue 1374 (prep calling post-release) is not built. Edits to the skill stay compatible with it: the new text names no wave number that a later post-release wave could not follow.
- Person-only use, the owner's hand merge, GitHub calls only through the fork, the read-only boundary of scripts/release_prep.py (the verb allowlist and the no-write-verb text scan) and the after-merge check on the merge commit stay intact.
- Skill, command and ref edits are made under src/superclaude/ and copied with make sync-dev. Nothing under .claude/ is staged. Installed primitives name no src/superclaude/ path for another primitive.
- Python work uses uv (uv run pytest). No rm command is used. Writing is plain English with no em dash and no en dash.
- Shared files (src/superclaude/core/WORKER-CONTRACT.md, HOW-WE-WORK.md, CHANGELOG.md, docs/user-guide/commands.md, docs/user-guide/flags.md, tests/skills/test_worker_contract.py) are also edited by other workers: keep every addition small and keep both sides on a conflict.
- Every fix is proven by a test that fails first and passes after. The failing-before result is observed by running the new test against the unfixed code and is kept in the ledger evidence.

## Phase 1: Script state reads and refusals

## Task 1: Fail closed when a git read fails (R-08)

In scripts/release_prep.py add one refusal token git_failed to the existing refusals. Make these reads fail closed instead of reading as clean or known: the result of git fetch origin in _context, git rev-parse --abbrev-ref HEAD in _tree_step, git status --porcelain in _tree_step, and the two git merge-base --is-ancestor calls in _tree_step (exit code 1 means not an ancestor, any other non-zero code means the read failed). Extend tests/release_prep/conftest.py so the fake world can fail one named git read, extend REFUSAL_TOKENS and CASES in tests/release_prep/test_propose.py to the new token, and update test_the_table_covers_all_fourteen_tokens to the new count. The next texts must not contain a phrase the source scan in tests/release_prep/test_script_rules.py treats as a write verb: write "the ancestry read" and not git merge-base.

Acceptance criteria:
- A failed fetch, a failed rev-parse, a failed status, and a merge-base that fails with exit 128 each print RELEASE_PREP REFUSED with token=git_failed, a next text that names the read that failed, and exit 1; none of them prints PROPOSED, PREP_IN_PROGRESS or a not_merged_back refusal.
- A merge-base exit code of 1 still gives not_merged_back and not_from_development as before (existing tests pass unchanged).
- The new tests fail on the unfixed script (each one passes through to a clean result there) and pass on the fixed one.
- The last line shape test in tests/release_prep/test_script_rules.py still passes for the new refusal.

## Task 2: Bind the prep pull request to the development base and to a real merge commit (R-05, N-08)

Depends on: Task 1

In scripts/release_prep.py, in _pr_step, refuse an open prep pull request whose baseRefName is not the development branch (token open_prep_pr, a next text that names the base it has and the base it needs), and apply the same base test to the row that --pr names, whether open or merged. In _merge_commit refuse a merged pull request whose merge commit does not have two parents (a squash or rebase merge): read the parents with git rev-list --parents -n 1 and add rev-list to the read verbs of GIT_READS and to the read-verb list in tests/release_prep/test_script_rules.py. The fake world in tests/release_prep/conftest.py (World.run) answers an unknown verb with an empty result, so it must return a two-parent line for rev-list or every existing check --pr test fails; give it an option to return one parent. The title and head of a --pr row are not tied, because a fix pull request legitimately carries another title (the CHECK_FAILED next text sends the owner to such a pull request).

Acceptance criteria:
- An open prep pull request with the exact title but another base never gets the merge-this-pull-request line; it gets token=open_prep_pr with the base named. Tests in tests/release_prep/test_propose.py cover the title search and the --pr row; they fail on the unfixed script.
- A merged pull request whose merge commit has one parent is refused by check --pr with a next text that says to use the Merge commit button; a two-parent merge commit passes as before. The test fails on the unfixed script.
- The source scan that allows only read verbs still passes with rev-list added, and the write-verb text scan still finds no write verb in the script.
- The ledger line for R-05 says that tying the title and head of a --pr row is not done and why.

## Task 3: Let staged task files through, bind the notes file to the requested version, and report a committed prep (R-13, R-04 first part, R-02 script half)

Depends on: Task 2

In _dirty in scripts/release_prep.py accept any path under .dev/tasks/ whatever its status (staged, modified or untracked), because the repository rule is that task packages are always staged; keep refusing every other tracked change and every untracked file outside .dev/. Replace the any-version notes pattern (_NOTES_PATH) by the one path docs/releases/v<requested version>.md, passed from _tree_step; with no version typed, no notes file is accepted. Add the optional field state=committed to the PREP_IN_PROGRESS line when HEAD already holds the version in pyproject.toml, in CHANGELOG.md and as docs/releases/v<version>.md and no status line touches a prep path, and put state=committed into the SHAPE pattern in tests/release_prep/test_script_rules.py (position: after commit= and before token= or leg=). Update tests/release_prep/test_propose.py: test_a_staged_task_file_is_a_tracked_change_and_dirty becomes a test that a staged .dev/tasks file is not dirty, and add tests for a staged notes file of another version (dirty) and for state=committed after the first commit.

Acceptance criteria:
- A staged A  .dev/tasks/x/y.md line no longer gives token=dirty; a staged docs/releases/v9.9.9.md in a 6.2.0 prep gives token=dirty naming that path. Both tests fail on the unfixed script.
- After the first prep commit (HEAD holds the version and the prep paths are clean) propose X.Y.Z prints PREP_IN_PROGRESS with state=committed; with uncommitted prep edits it prints no state field. The test fails on the unfixed script.
- The fixed last-line shape test accepts the state field and still rejects an unknown field.

## Task 4: Add the scope leg that reads the index (R-04 second part)

Depends on: Task 3

In scripts/release_prep.py add a ninth leg named scope to LEGS, placed last. It reads the staged paths with git diff --cached --name-only (add no new verb: diff is already a read verb) and passes only when every staged path is one of the four fixed prep paths, docs/releases/v<version>.md, or a path under .dev/tasks/ (the project rule is that task packages are always staged, so they stay staged and are allowed in the index). A staged path outside that set fails the leg and the detail names the first path. When task paths are staged the leg still passes, and its detail says in plain words that N task path(s) are staged and must stay out of the prep commit, so the skill commits with the pathspec line of Task 11 instead of the plain commit line. The leg reads the index in the early check (the --base form); in the --pr form it reads the merge commit and compares the paths changed by the merge (git diff --name-only <commit>^1 <commit>) against the same allowed set (task paths included, because a fix pull request can not remove what an earlier merge carried). Nothing is required to be changed: a prep that changed four of the five paths passes. Update LEGS, BREAKS, the leg count and the help string of the check subcommand (it says eight legs) in scripts/release_prep.py and the all-legs tests in tests/release_prep/test_check.py to nine legs; give the fake world in tests/release_prep/conftest.py a staged-paths answer for git diff --cached --name-only; and add tests for a pre-staged other-version notes file (fails), a staged .dev/tasks file (passes, with the detail), a four-path prep (passes) and a merge commit that touches a sixth path (fails).

Acceptance criteria:
- check X.Y.Z --base origin/<development> with a staged file outside the allowed set prints CHECK scope fail naming it and ends CHECK_FAILED leg=scope; a clean index passes. The tests fail on the unfixed script (it has no scope leg).
- A prep that changed only four of the five paths passes the scope leg.
- A staged .dev/tasks file passes the leg with the detail naming the count, and the first check of a repository that follows the always-staged rule is not failed by it (this keeps R-13 and R-04 compatible).
- check --pr fails the scope leg when the merge changed a path outside the set, and passes for a normal prep merge.
- The existing eight legs keep their order and their tests, and the script still prints the one fixed last line.

## Task 5: Route a no-version rerun after the merge, and trim the script's next texts (R-06 script half, N-04, N-08)

Depends on: Task 4

In cmd_propose of scripts/release_prep.py, when no version is typed, read the changelog of origin/<development> before _pr_step runs (so the role_branch refusal of _tree_step can not come first when the owner stands on the development branch after the merge); when its newest heading version has no release tag, run the existing _pr_step with that version as the lookup version: a merged prep pull request prints PREP_PR_MERGED version=<that version> pr=<n> with the check command in its next text, an open one prints PREP_PR_OPEN, and when _pr_step finds nothing the run continues and the release_pending refusal stays. This makes a no-version rerun after the merge print the version and pull request number to check; the skill still stops after printing that line (its Wave 1 stops every no-version run), and the owner then types the version for the merge-commit check, which prints the sha. Change the release_pending next text so it first says to run /sc:release-prep with that version (which prints the merge commit for /sc:release-testing --commit <sha>) and only then names finishing the release by other means. Shorten the next text of PREP_IN_PROGRESS and CHECKED_OK to name the next word only and not restate the wave order. Script texts must not contain a write-verb phrase that the source scan matches (for example the words git merge-base, git tag or git branch). Make _tags return None when no vN.N.N tag is listed (an archive-only list) so the facts block never prints v0.0.0 and the tag legs fail closed, and give CHECK_FAILED in the --pr form its own next text when the failed leg is tag_absent or version_format (the version is already released: start the next release with /sc:release-prep and no version).

Acceptance criteria:
- A no-version propose on a development branch that holds an untagged 6.2.0 heading and a merged prep pull request for 6.2.0 prints PREP_PR_MERGED version=6.2.0 pr=<n>; the same state with no merged pull request prints REFUSED token=release_pending whose next text contains /sc:release-prep 6.2.0 and --commit. The tests fail on the unfixed script.
- A tag listing that holds only archive/... and other non-release names is refused with token=tag_list_failed instead of proposing 0.0.1, 0.1.0 and 1.0.0; the existing sort test and the failed-listing test still pass.
- check --pr with the tag already present prints a next text that does not tell the owner to open a fix pull request; the test fails on the unfixed script.
- No next text of the script names the order of the skill's waves (a test greps the script's next texts for the words stage, commit and open the PR together).

## Phase 2: Check legs

## Task 6: Make the source_tags leg prove the whole generated retire data (R-07)

Depends on: Task 4

Add a --ref option to scripts/gen_retired_install_data.py so that, with --ref <commit>, the names that the working tree provides today (_shipped_files, _shipped_skills) and the committed data file are read from that commit through git ls-tree and git show, not from the working tree; without --ref nothing changes. In scripts/release_prep.py extend _leg_source_tags: after the newest-tag test, run the generator with --check, once with every tag listed in SOURCE_TAGS (read from the same file as today), through the one _run function, and add the generator to the allowed commands of _allowed as the one non-git, non-gh command (the current interpreter, scripts/gen_retired_install_data.py and --check, nothing else); use --ref <merge commit> in the --pr form. A generator exit code other than 0 fails the leg and the detail says whether the data is out of date or the generator could not run. The generator with --check writes no file. The fake world in tests/release_prep/conftest.py answers an unknown command with an empty successful result, so give it an explicit generator answer (a pass by default, a failure option) or the existing check tests would pass for the wrong reason. Add tests to tests/release_prep/test_check.py (a hand-edited tuple that still names the newest tag now fails; a regenerated file passes), a test of --ref in the generator's own test file (find it with Grep for gen_retired_install_data under tests/), and extend the one-place and read-only tests in tests/release_prep/test_script_rules.py for the new allowed command.

Acceptance criteria:
- A SOURCE_TAGS tuple that still contains the newest tag but whose hashes were edited by hand fails the source_tags leg in both the --base and the --pr form; before the fix it passed. The test fails on the unfixed script.
- The generator without --ref behaves byte for byte as before (its existing tests pass) and with --ref reads names and the committed data from the given commit; a test builds a throwaway git repository to prove it.
- The script's runner still refuses every write verb and every command that is not a read git, a read gh or the one generator form; the text scan still finds no write verb in the script.
- The leg detail tells the repair in plain words: run the generator with the previous tag, never edit the tuple by hand.

## Task 7: Strengthen the changelog and notes legs (R-12)

Depends on: Task 6

In scripts/release_prep.py add to the legs: every older changelog section of the base (every ## [x.y.z] block below the new one) is still present and unchanged in the result (extend _leg_entries_kept or add the check inside the section_ok leg, keeping the nine-leg list stable); the new section heading has the form ## [X.Y.Z] - YYYY-MM-DD and a date that is not earlier than the date of the next older section (compare the text, add no datetime import); duplicate entry lines are compared as counts, not as a set, so a lost duplicate line fails; and the notes leg also flags lowercase bracket placeholders of the changelog template (for example [feature-category] and [source_type]). Decide the lowercase rule by running it over every file docs/releases/v*.md in the repository (all must pass; docs/releases/v6.1.0.md holds a legitimate [--apply] that a naive lowercase rule would flag) and over the repository copy of the template src/superclaude/templates/workflow/changelog_template.md, never the home-directory copy, so CI can run it (its placeholder lines must be flagged); keep release.sh unchanged, so the script is the stricter side and the parity tests of Task 8 compare a subset. Add tests to tests/release_prep/test_check.py for each case, including a probe built from the real shape of the 6.3.0 prep (an older section deleted).

Acceptance criteria:
- Deleting a whole older changelog section, a malformed or backdated date, and a lost duplicate line each fail a leg with a detail that names the problem; each test fails on the unfixed script.
- A lowercase template placeholder in a notes file fails the notes leg; every existing docs/releases/v*.md still passes it (a test iterates them).
- The earlier tests (links, checkboxes, mixed-case placeholders) still pass.

## Phase 3: Agreement tests with the sibling scripts

## Task 8: Add parity tests and a role-name check (R-09)

Depends on: Task 7

In scripts/release_prep.py validate the three branch-role names that _role reads: refuse a name that is not a plain branch name by the same two rules as src/superclaude/cli/branch_roles.py (BRANCH_NAME and _GIT_REJECTS), copied into the script because the script runs with no project environment; a bad name gives token=no_role with a next text that names the role. Add tests/release_prep/test_parity.py: feed the same fixtures to the script and to the shell copies in src/superclaude/skills/sc-release-protocol/scripts/release.sh (newest_remote_tag and notes_token_line are functions, run by sourcing the file in bash, which its BASH_SOURCE guard allows; the SOURCE_TAGS read is inline inside the before subcommand and release.sh stays unchanged, so the test extracts that one regex line from release.sh by text, runs it in bash on the fixture text, and also asserts that its pattern, normalized from POSIX classes, equals the pattern in the script) and assert the newest tag agrees and that every notes text release.sh refuses the script also refuses; assert that the five-path list is equal in the skill (the stage line), the script (PREP_PATHS plus the notes path) and the test file tests/skills/test_release_prep_protocol.py (FIVE_PATHS); assert that the script and branch_roles.py accept and reject the same table of role names.

Acceptance criteria:
- A role name with a space, a leading dash or a git-rejected sequence is refused by the script with token=no_role; the test fails on the unfixed script.
- Changing the tag filter, the notes token set or the SOURCE_TAGS read in only one of the two copies makes a parity test fail (shown once by a temporary one-line change that is reverted, with the failing output kept in the ledger evidence).
- The five-path test fails when one path is dropped from the skill's stage line.

## Task 9: Replace the copied line-4 test by a run of the real promote.sh (R-10)

Depends on: Task 7

In tests/release_prep/test_check.py remove test_the_prep_tree_meets_the_three_conditions_of_the_release_testing_line_4 (the inline copy of the rule) and add, in a new file tests/release_prep/test_promote_line4.py, a test that builds a throwaway git repository in tmp_path holding the GOOD prep files, a bare origin and the role file, and runs the real check_version_files of src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh (promote.sh is not source-safe: it runs its dispatcher unconditionally and its check reads GitHub through gh, so run promote.sh check end to end with the existing harness of tests/skills/test_release_testing_promote.py, which puts a fake gh and a thin git on PATH; name that harness as the route, and add no network call). Cases: the prep tree passes; a tree with a different version in pyproject.toml, a non-empty [Unreleased], and a tag that already exists each fail with promote.sh's own version_not_ready refusal; the same prep tree also passes the script's own check.

Acceptance criteria:
- The test runs the real promote.sh and no copy of its rule; a one-line change of the real rule in a scratch copy makes the test fail (shown once and reverted).
- The old copied-rule test is gone and no other test in the unit duplicates the rule.
- The test writes only under tmp_path and needs no network.

## Task 10: Give the issue's proof selectors real test names (N-01)

Depends on: Task 9

Rename the existing tests so the five selectors written in issue 1321 select at least one test each: propose_readonly, order_of_reads, tag_sort, merged (already selects 8) and "py310 or readonly or no_branch_name". For example test_no_version_prints_facts_and_picks_none becomes test_propose_readonly_no_version_prints_facts_and_picks_none, test_merged_pr_is_found_before_the_tree_is_tested gets order_of_reads in its name, test_release_tags_sort_by_number_and_ignore_other_names gets tag_sort, and the Python 3.10, read-only and branch-name tests in tests/release_prep/test_script_rules.py get py310, readonly and no_branch_name. Add tests/release_prep/test_proof_selectors.py that reads the test function names of the unit with ast and asserts each selector matches at least one name.

Acceptance criteria:
- Running uv run pytest tests/release_prep -k with each of the five selectors selects at least one test and passes; before the renames four of them select none (the failing-before run is kept in the ledger evidence).
- test_proof_selectors.py fails if a selector would match no test name.

## Phase 4: Skill, command and release page text

## Task 11: Rewrite the skill waves with per-item and per-leg repair, recovery and a refs file (R-01, R-02, R-03, R-04, R-06, R-07, N-03, N-05, N-06, N-09)

Depends on: Task 5, Task 6, Task 7

Edit src/superclaude/skills/sc-release-prep-protocol/SKILL.md and add src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md, then run make sync-dev. The refs file holds, per prep item of Step 2 of docs/developer-guide/release-procedure.md and by the page's exact bold titles (Precondition, Version, Changelog cut, Release notes, Retire data), the on-disk result that makes the item already_final, and, per leg of the script (all nine), what to repair and how, never by hand-editing SOURCE_TAGS (the repair is the generator run with the previous tag). SKILL.md loads the ref in Wave 2, gains a Files of this skill table, wave exit criteria, and these rules: with PREP_IN_PROGRESS and state=committed go to Wave 3 and do not commit again; run the same check command again after staging and before committing (a new typed line; the stage and commit bullets stay byte for byte); when the scope leg says task paths are staged, commit with a new typed pathspec bullet placed after the pinned commit bullet (the commit line followed by a double dash and the five paths, which leaves the staged task files staged and out of the commit), because the pinned commit line takes the whole index; take <branch> from git branch --show-current and stop on an empty answer; with no version, show the facts the script printed above its last line, name one version by the Step 1 rule of the page and say that the rerun after the merge needs the version typed; remove the unused <R> definition; add an extended metadata comment; say the first check of the final pull request content is check --pr after the merge. Add error rows with new STOP codes: E-NO-LINE (the script printed no RELEASE_PREP line), E-COMMIT (the commit was refused or rewritten by a hook), E-SUBMIT (pr-submit did not start or ended with no pull request), E-BAD-ARGS (bad arguments reached the skill directly), and give every STOP the RELEASE_PREP STOPPED code=<E-...> next: form. Add to Will Not Do the line that the skill writes no status or escalation sentence of its own beyond the three sentences above the result line. Reword the Will Not Do line "Choose the version by a heading rule" to "Choose the version for the owner (it shows the facts and may propose one by the Step 1 rule of the page, and the owner types it)", in the skill and the command together so Boundaries stay equal. Keep these existing tests passing: the backticked slash commands in the Waves section must stay exactly the pr-submit one (write the prep command without backticks inside Waves), the text must hold no git merge, git push or git tag phrase (so never write git merge-base), and refs/prep-items.md must type no git add, git commit or gh pr text because the write-verb audit of tests/skills/test_worker_contract.py scans every file under the skills: it says the stage line and the commit line instead. Add one classification row for the new pathspec bullet to tests/skills/test_worker_contract.py next to the two existing release-prep rows (a small shared-file addition, kept on conflict). Replace the stale claim in the call rules that the page lacks the stage and commit lines (the page has them since PR 1375).

Acceptance criteria:
- The two bullets with the git add and git commit lines are byte for byte as before and stay first in their order (its pins and the page-equality test still pass); tests/skills/test_worker_contract.py gains only the one row for the new pathspec bullet.
- Every item title named in SKILL.md and the ref exists as a bold item title in Step 2 of the page (checked by Task 13), and every leg of LEGS in the script has a repair line in the ref.
- SKILL.md carries the new error rows and no other file of the unit needs a size test to pass: the three cap tests are not touched, and this task is merged only after pull request 1381 has removed them.
- The skill still names Prep stops here, still routes pr-submit only through the Skill tool and never with a frozen head, still contains no real branch name and no source-tree path other than the two edited source files, and contains no em or en dash.

## Task 12: Fix the command text and the release page (R-06, R-01, N-06)

Depends on: Task 11

In src/superclaude/commands/release-prep.md replace the sentence at its line 16 ("Run it again after the merge: it checks the merge commit and prints the next command with its commit sha") by: with the version typed, the rerun after the merge checks the merge commit and prints the next command with its commit sha; with no version it prints the version and pull request number to check (Task 5) and stops. Change the number of legs from eight to nine, keep Boundaries equal to the skill's Will Do and Will Not Do (including the new Will Not Do line), and add the new STOPPED code list to Outputs. In docs/developer-guide/release-procedure.md Step 2 describe the nine legs and the scope leg where item 6 mentions check, and keep its stage and commit lines equal to the skill (the test tests/docs/test_release_procedure.py compares them). Add one line to CHANGELOG.md under [Unreleased] for the release-prep repairs. Run make sync-dev.

Acceptance criteria:
- tests/commands/test_release_prep_command.py and tests/docs/test_release_procedure.py pass without changing their cap-related lines.
- The command promises nothing the script does not do: a test in Task 13 compares the rerun sentence with the script behavior.
- The page and the skill agree on the stage and commit lines and on the number of legs.

## Task 13: Add the skill, command and page tests (R-01, R-03, N-11, N-06)

Depends on: Task 12

Add tests/skills/test_release_prep_recovery.py and adjust tests/skills/test_release_prep_protocol.py only where an existing assertion pins an old fact (the E- code set pinned in test_the_stop_codes_of_the_error_table_equal_those_in_the_text becomes the new set; the three size assertions are untouched). The new tests: every item title named in SKILL.md and the ref exists in Step 2 of the page; the legs named in the ref equal the script's LEGS; the RELEASE_PREP STOPPED form in the skill matches a shape regex built from the script's own and every STOP code of the table can be rendered in it; the two stage and commit bullets of SKILL.md equal the strings pinned in tests/skills/test_worker_contract.py (read from that file, so the two cannot drift); the error table has a row for each of: no script line, refused commit, pr-submit not starting, a failed leg after two repairs, bad arguments; Will Not Do of the command and the skill stay equal.

Acceptance criteria:
- Each new test fails against the pre-edit skill, command or page text (shown by running it on the base commit's text) and passes after Tasks 11 and 12.
- The N-11 guard test fails if either bullet line is changed in SKILL.md without the pinned strings in test_worker_contract.py being changed with it.
- uv run pytest tests/skills/test_release_prep_protocol.py tests/commands/test_release_prep_command.py tests/skills/test_release_prep_recovery.py tests/docs/test_release_procedure.py passes once 1381 has merged and origin/integration is merged into the branch.

## Phase 5: Ledger and gates

## Task 14: Write the findings ledger and run the regression gates (all 25 findings)

Depends on: Task 8, Task 10, Task 13

Write .dev/issues/1387/findings-ledger.md as a table with exactly 25 lines, one for each of R-01 to R-13 and N-01 to N-12, with columns finding ID, grade, meaning in plain English, status, evidence, and links to the repair or supporting evidence. A finding with several parts (R-04, R-05, R-06, R-07, R-09, R-12, N-08) accounts for every part in its evidence. FIXED lines name the changed file and the test that fails without the fix, with the failing-before and passing-after results. OWNER-GATED lines name the person or live system, the exact reason and the remaining check. Also write .dev/issues/1387/practice-check.md: one row per comparison skill (sc-issue-protocol, sc-brainstorm-protocol, sc-workflow-protocol, sc-implement-protocol, sc-pr-submit-protocol, sc-post-release-protocol, sc-troubleshoot-protocol, sc-reflect-protocol) and one column each for recovery rules, refs, result format, tests and boundaries, read from the real skill files (installed copies under ~/.claude/skills) and compared with the repaired release-prep skill; sizes are never copied as requirements. Pull request plan: the first pull request holds Tasks 1 to 10 and the ledger lines for them; the second holds Tasks 11 to 13 and is opened only after pull request 1381 has merged and origin/integration is merged into its branch; while 1381 is open the gates of this task run with the three cap tests deselected and say so. OWNER-GATED lines: R-11 (the three size tests are removed by pull request 1381 for issue 1379; waits on the owner's merge and on merging origin/integration into this branch) and N-07 (an attended rehearsal of pr-submit through the Skill tool needs a live GitHub run by a person). NO-CHANGE lines with evidence: N-02 (a statement about the review's assumption, evidence is the measured 61-line skill and the cap tests in the review itself), N-10 (history of pull request 1353, nothing to change in the unit; evidence is the diff statistic), N-12 (a DECISION NEEDED line is not owed: WORKER-CONTRACT.md names the command never-as-worker and tests/commands/test_release_prep_command.py pins that there is no unattended section). Record every builder decision in .dev/issues/1387/progress.md under Answered by the builder. Run the targeted tests, the registration tests (tests/skills/test_worker_contract.py tests/core tests/recommend tests/commands), make lint, make verify-sync and the full make test; fix any regression this work caused. A fresh reviewer agent compares the ledger with the diff and the review file and returns PASS only when no finding lacks a line and no FIXED line lacks evidence.

Acceptance criteria:
- The ledger has 25 lines, each with a status of FIXED, OWNER-GATED or NO-CHANGE and a non-empty evidence cell; the counts are printed at the end of the file. practice-check.md has eight rows of five columns, each cell citing the skill file it was read from.
- uv run pytest tests/release_prep tests/skills/test_release_prep_protocol.py tests/skills/test_release_prep_recovery.py tests/commands/test_release_prep_command.py passes, the registration tests pass, make lint and make verify-sync pass, and the full make test result is recorded with any failure that existed before this work named as such.
- The independent reviewer returns PASS, or each of its blocking findings is repaired within the two fix cycles.
