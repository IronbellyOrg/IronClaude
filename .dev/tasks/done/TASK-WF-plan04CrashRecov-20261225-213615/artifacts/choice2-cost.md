# Issue 1779, part 04: what choice 2 would cost

Written 2026-12-26 by the worker of issue 1779, for the coordinator, on message msg_58f4e5135cbf.
State read: branch `ironbelly/issue-1779` at local commit 63e61fc41 (not pushed; the pushed head is 9bd85a3ea).

## In plain words

Background: the crash recovery skill runs a small scan script and then a helper agent (the "git-state investigator") that ask git about a project folder. Codex's security review keeps finding new ways in which a project's own git settings make git start a program during those calls (six so far: file monitor, filter, missing-object fetch, index hook, nested repository, signature checker). Choice 1 fixes the two open ones and merges. Choice 2 stops asking git about the working files and the history at all, and prints that state as "not checked".

What each answer does:
- Choice 1: the local commit 63e61fc41 is pushed (two one-line fixes and two tests); the report keeps its git section; the family of findings is named as not proven closed.
- Choice 2: the four fields below leave the scan, the git-state investigator is no longer started, and the recovery report says "git state: not checked" for every project. About one more build round (see "Work").

Risks: under choice 1 a further finding of the same kind can still come. Under choice 2 the report loses its only view of uncommitted work, which the skill itself calls the work most likely in progress at the crash.

## 1. Fields of the scan output that become "not checked"

Source: `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`, function `git_state` (starts at line 188 at 63e61fc41).

| Field of `git` | Call that fills it today | Under choice 2 |
|---|---|---|
| `dirty_files` | `status --porcelain` (reads working files) | not checked |
| `unstaged` | `diff --shortstat` (reads working files) | not checked |
| `untracked` | `ls-files --others` (reads working files) | not checked |
| `last_commit` | `log -1` (reads history) | not checked |
| `is_repo` | a test for `.git`, else `rev-parse --is-inside-work-tree` (reads settings only) | can stay; see the open point below |

The filter settings read (`config --get-regexp`) and its two `could not fully check: ... a git filter program may be set` lines are no longer needed: nothing is left for them to protect.

Open point for the owner or coordinator: `rev-parse` reads neither working files nor history, but it does read the project's settings. It has started no program in any probe so far. If "no call at all" is wanted, `is_repo` becomes "a `.git` file or folder exists in the scanned folder", and a subfolder of a repository is then reported as not a repository.

## 2. Tests that name these fields

File: `tests/unit/test_crash_recovery_bootstrap.py` (54 test functions at 63e61fc41). Line numbers are of that commit.

Assert a value of one of the four fields (must be rewritten or removed):

| Test | Line | What it asserts |
|---|---|---|
| `test_worktree_and_subfolder_are_repositories` | 583, 584 | `dirty_files` and `untracked` are 1 for the subfolder |
| `test_output_is_json_for_hostile_text` | 647 | `last_commit` ends with a title full of quotes and backslashes (the only test of JSON quoting for this field) |
| `test_scan_writes_no_index_and_starts_no_hook` | 877 | `dirty_files` is 1 |
| `test_nested_repository_is_never_entered` | 934 to 936 | `dirty_files` 1, `untracked` 1, `unstaged` empty |
| `test_signed_tip_starts_no_signature_checker` | 991 | `last_commit` ends with the commit id and title |
| `test_repository_without_commits` | 1009 | `last_commit` is an empty string |

Assert a stderr line of a call that would be gone (must be rewritten or removed):

| Test | Line | What it asserts |
|---|---|---|
| `test_failing_git_status_is_named` | 613 | a failing `status` is named on stderr |
| `test_planted_git_filter_is_not_run` (4 cases) | 774, 775 | the two "a git filter program may be set" lines |
| `test_missing_object_starts_no_remote_program` | 843 | a failing `diff` is named on stderr |

Keep passing, and become simpler (the marker stays absent because no call is made): `test_planted_git_program_is_not_run`, and the marker assertions of the five tests above that plant a program.

Text tests of the skill and prompt that would be removed or rewritten, because the git-state prompt would be gone or reduced: `test_git_prompt_turns_fsmonitor_off`, `test_git_prompt_checks_for_a_filter_first`, `test_git_prompt_fetches_nothing_and_writes_no_index`, `test_git_prompt_enters_no_nested_repository_and_checks_no_signature`, `test_skill_starts_no_git_investigator_when_a_filter_is_set`, and the git-state part of `test_quoting_sentence_is_in_all_four_places` and of `test_skill_routes_by_every_named_place`.

No other test file names these fields for this skill (the other hits of `dirty_files` and `last_commit` under `tests/` belong to the worktree cleanup and troubleshoot tools).

## 3. Acceptance checks of part 04 that name them

Part text: `.dev/issues/1779/sub-issues/04-crash-recovery-any-project.md`. Plan: `.dev/tasks/done/TASK-WF-plan04CrashRecov-20261225-213615/TASK-WF-plan04CrashRecov-20261225-213615.md`.

| Where | What it requires | Under choice 2 |
|---|---|---|
| Part text, line 17 (item 3, "Git state") | "The counts cover the scanned folder only. `git status` stops hiding its errors ... Every git call passes `-c core.fsmonitor=false`" | No counts and no `status` call exist; the item is met only in its first sentence (what counts as a repository). The part text must be amended by the coordinator. |
| Part text, line 51 (test table, planted `core.fsmonitor` program) | control step, then the scan leaves no marker | Still met, trivially. |
| Plan, line 48 | `git.dirty_files` and `git.untracked` are 1 for `sub` | Cannot be met. |
| Plan, line 50 | a failing `git status` is named on stderr | Cannot be met. |
| Plan, line 60 | `git.last_commit` is an empty string after `git init` | Cannot be met as written. |
| Plan, lines 175, 188, 196 | the fsmonitor sentence in the git-state prompt; the sentence "The git counts cover the scanned folder only; the git-state investigator still looks at the whole repository." in the skill | Both sentences would be removed. |

The plan is finished and archived; these checks passed at the time. Choice 2 reverses them on purpose and needs a new short plan.

## 4. Can the skill's report still be written?

Yes, with one section reduced. Read from `src/superclaude/skills/sc-crash-recovery/SKILL.md` and `refs/report-template.md`:

- The report template uses git state in one line: `- Branch: <current branch> (<dirty | clean>)` (line 14). It would read `- Git state: not checked`.
- The one-line summary per project (SKILL.md line 79, example ending "dirty git") loses that word.
- The multi-project sort rule (SKILL.md line 132: "dirty git with no recent commit" rises to the top) loses that signal; failed or blocked work still sorts first.
- The "no artifacts found" sentence (SKILL.md line 138) offers "last git commit / last session log timestamp"; only the session log timestamp is left.
- The git-state investigator (one of five) is not started. Its goal, in its own words: "report uncommitted changes that represent literal in-flight work." The other four (pipeline artifacts, session logs, project memory, semantic search) are untouched, and the session logs still show which files were being edited.
- The skill's `allowed-tools` line still pre-approves `git status` and `git ls-files`; under choice 2 these two entries should be removed so that the session itself is not invited to run them.

What is lost in substance: the report can no longer say whether a project has uncommitted or untracked files, how much is unstaged, on which branch, or when the last commit was. A user who wants that runs `git status` in the project by hand, and so accepts that project's settings knowingly.

## 5. Work under each choice

- Choice 1: push 63e61fc41, answer and resolve the two threads, ask the reviewers again. Checked on that commit: the new scan test failed first and passes; five affected test files, 1972 passed; lint, format and sync pass. Not checked: the full test run, and whether `git stash list` (a form of `log`) honours the signature setting (the fix passes the switch to every investigator command, so it is covered either way).
- Choice 2: remove `status`, `diff`, `ls-files --others`, `log` and the filter read from the scan; remove the git-state investigator section and its routing sentences; reduce the template line; remove two `allowed-tools` entries; rewrite about 9 tests and remove about 7. One short plan, one commit. The six planted-program tests stay as regression tests.

## 6. Not covered by either choice

`rev-parse` and `config` still read the project's settings (no program started in any probe). The other four investigators and the semantic search read files only. Codebase search uses `git remote get-url origin` (SKILL.md line 111), which reads settings only.
