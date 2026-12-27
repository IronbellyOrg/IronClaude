---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan06ScanGitHar-20261226-092015
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Crash recovery: the scanned repository cannot make git start a program (issue 1779, part 06)

Source: ./source.md
Goal: The crash recovery scan and its git-state helper ask git through one shared guarded call that never loads the scanned repository's own settings, a written list names every way those settings or the repository's files could start a program or reach the network, and each entry of the list has a test.

## Constraints

- This part tightens a guard. Every check must refuse at least everything the code refuses today. If a step would make a check refuse less, stop and report to the coordinator.
- Failing tests first: each task that changes behaviour shows its new tests failing before the change and passing after it.
- Change only files under `src/superclaude/skills/`, `tests/` and `docs/`. Nothing is installed, updated or checked with the doctor command by hand; nothing under `~/.claude/` is edited; never stage a `.claude/` path.
- Tests and probes use a temporary HOME and repositories built in temporary folders only. The scan, the guarded call and the helper's commands are never run against the real home folder or a real project.
- Installed files never tell an agent to read a `src/superclaude/...` path. A text that names a script of this skill names the installed copy `~/.claude/skills/sc-crash-recovery/scripts/<name>` first and the project copy `.claude/skills/sc-crash-recovery/scripts/<name>` second.
- Out of scope: what the scan reports beyond the four git fields (`dirty_files`, `unstaged`, `untracked`, `last_commit`); other skills that run git; the shared codebase-search sentence of `SKILL.md` that names `git remote get-url origin` (it is not a command of the scan or of the git-state helper; it is named under Follow-ups).
- The decision this plan carries out (source item 3): git runs with the repository's own settings not trusted at all. The guarded call builds a private git folder that holds its own settings file and only links to the repository's stored data, so no setting of the repository is ever loaded. The one-by-one flags of today stay in place as a second layer. A probe on 2026-12-26 (recorded in `./artifacts/codegraph-grounding.md`) showed that this answers every question the scan and the helper ask, for a repository and for a linked worktree, and starts none of the planted programs.
- One pull request, with the body line "Refs IronbellyOrg/IronClaude#1779 (part 06)", no closing word, no new GitHub issue.
- The names used below: "the guarded call" is the new script `src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh`; "the scan" is `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`; "the helper prompt" is the fenced prompt under `## 4. git-state` of `src/superclaude/skills/sc-crash-recovery/refs/investigators.md`; "the test file" is `tests/unit/test_crash_recovery_bootstrap.py`; "the guard list" is the new file `src/superclaude/skills/sc-crash-recovery/refs/git-guard.md`. A "planted program" is a program that leaves a marker file when it is started (helper `_plant` of the test file).

## Phase 1: The decision and the list

## Task 1: Write the guard list and the decision record

Create `src/superclaude/skills/sc-crash-recovery/refs/git-guard.md` and add it to the installed-file list of `tests/unit/test_cli_install.py` (the lines that list `sc-crash-recovery/refs/...`, near line 210). Source items 1 and 3.

The file has these sections, in this order:

- `## In plain words`: what the file is for, in a few sentences.
- `## Decision`: the two designs of source item 3, the one chosen (the repository's settings are never loaded; the one-by-one flags stay as a second layer), the reason (a list of settings can never be shown complete; a call that loads none of them does not depend on the list), the cost (the guarded call answers only a fixed set of questions; a repository whose format the private folder cannot mirror is reported as not checked; settings that change how files compare, such as line-ending or file-mode settings, are not applied, so a count can differ from a plain call in such a repository), and a pointer to the cost of the other design by its facts (the four fields and the helper would be dropped), not by a path under `.dev/`.
- `## What is still read from the repository`: the files read as data (the `.git` entry, `HEAD`, the settings files through `git config --file`, the index, the stored objects and references, `info/exclude`, `.gitignore`, `.gitattributes`), and for each why reading it starts nothing.
- `## Trusted, not closed`: the user's own environment variables and the user's own user-level and system-level git settings, with the one rule kept from today (a filter program named there skips `status` and `diff`).
- `## The list`: one table row per entry with the columns Entry, What it could start, Source, How it is closed, Test. Source names the manual page of the installed git (version 2.47.3) and the setting or section, for example `git-config(1), core.fsmonitor`. Test names one test function of the test file (the tests are added in Tasks 2 and 5; this task writes the names).
- `## Limits`: the list is complete against the manual of git 2.47.3, not proven against git's source code; what a newer git adds is not covered until the list is redone.

The list holds at least these entries. Settings of the repository: `core.fsmonitor`; `core.hooksPath` and the hooks folder (the hook `post-index-change`); `filter.<name>.clean`, `.smudge` and `.process`; `diff.external`; `diff.<name>.command`; `diff.<name>.textconv`; `core.pager` and `pager.<cmd>`; `gpg.program` and `gpg.<format>.program` together with `log.showSignature`; `format.pretty` and `pretty.<name>` holding a signature placeholder; a partial copy that fetches a missing object (`extensions.partialClone`, `remote.<name>.promisor`, `remote.<name>.url`, `protocol.<name>.allow`, `core.sshCommand`); settings that send git into a nested repository (`submodule.recurse`, `status.submoduleSummary`, `diff.submodule`); `include.path` and `includeIf.<condition>.path`; the per-worktree settings file (`extensions.worktreeConfig`); `alias.<name>`; network settings (`core.gitProxy`, `credential.helper`, `core.askPass`, `http.proxy`, `url.<base>.insteadOf`); and one group entry for every setting that names a program only for a command the guarded call never runs (each name written out, taken from `git help --config`: among them `core.editor`, `sequence.editor`, `core.alternateRefsCommand`, `merge.<name>.driver`, `difftool.<tool>.cmd`, `mergetool.<tool>.cmd`, `browser.<tool>.cmd`, `man.<tool>.cmd`, `gc.recentObjectsHook`, `uploadpack.packObjectsHook`, `gpg.ssh.defaultKeyCommand`). Features of the repository's files: a `.git` file whose `gitdir:` line points at another folder; the hooks folder inside the git folder; attribute files that name a filter or diff driver; nested repositories; index extensions (file monitor data, untracked cache, split index); the alternates file; replace references; signed commits and tags.

Write `./artifacts/t1-setting-names.md`: the count of setting names and of sections that `git help --config` of the installed git prints, and for each section one line with its class (names a program, reaches the network, sends git into another repository or file, or none of these) and, for every class other than "none", the list entry that covers it. Run `git help --config` from a folder outside any repository.

Acceptance criteria:
- `src/superclaude/skills/sc-crash-recovery/refs/git-guard.md` exists with the six sections above in that order, and `tests/unit/test_cli_install.py` lists it; `uv run pytest tests/unit/test_cli_install.py -q` passes (summary in `./artifacts/t1-test.md`).
- Every entry named above is a row of `## The list`, and every row has a non-empty Source that names a manual page of git 2.47.3 and a non-empty Test.
- `./artifacts/t1-setting-names.md` holds one line for each section that `git help --config` prints, and every section classed other than "none" names a row of the list that exists.
- The Decision section states the chosen design, its reason and its cost, and names no path under `.dev/` and no path under `src/superclaude/`.
- No file other than the two delivery files and the two artifacts is changed.

## Phase 2: The shared guarded call

## Task 2: Add the guarded call with its tests

Depends on: Task 1

Create `src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh` (executable) and add it to the installed-file list of `tests/unit/test_cli_install.py`. Add its tests to `tests/unit/test_crash_recovery_bootstrap.py`, reusing the helpers `_scan_env`, `_project`, `_repo`, `_stand_in` and `_plant`. Write the tests first and record them failing (the script does not exist yet). Source item 2.

Usage: `guarded_git.sh <project-path> <question> [option ...]`. Behaviour:

- Questions. Only these are answered: `is-repo`, `status`, `diff`, `log`, `ls-files`, `stash list`, `branch --show-current`. Only these option words are accepted after the question: `--short`, `--porcelain`, `--stat`, `--shortstat`, `--staged`, `--cached`, `--oneline`, `--others`, `--exclude-standard`, a dash followed by digits, `--format=<text>` where the text holds no `%G`, and a final `-- .`. Any other question or word ends with status 2 and one line on stderr that names the refused word; git is not started.
- Finding the repository without git. From the physical project path upward, the first folder that holds a `.git` entry is the top of the work tree. The search stops, as git's own does, at a folder named in `GIT_CEILING_DIRECTORIES` and at a file system boundary. A `.git` folder is the git folder. A `.git` file must hold one `gitdir: <path>` line; that path is the git folder, and a `commondir` file inside it names the shared git folder. No `.git` entry found: `is-repo` prints `false` and every other question ends with status 3 and no output.
- Not checked. Each of these ends with status 4 and exactly one line on stderr of the form `guarded_git.sh: not checked: <reason>`, after git's own message where git printed one, and starts no git command in the repository: the folder that holds `.git`, the `.git` entry or the git folder is owned by another user (reason `the repository belongs to another user`; git's `safe.directory` advice is never printed); a `.git` file or `commondir` file that cannot be read or names no folder; a settings file of the repository (`config`, and `config.worktree` when present) that `git config --file <file> --list` cannot read (git's message, for example `bad config line`, stays on stderr); `core.repositoryformatversion` above 1, an object format other than sha1, a reference storage other than files, or an `extensions.<name>` other than `worktreeConfig`, `partialClone`, `objectFormat` and `refStorage` (reason `the repository uses a format this check does not read`). For `is-repo` these cases print `false` on stdout as well.
- Bare repository. When the settings file read as data says `core.bare` is true, `is-repo` prints `false` and the other questions end with status 3.
- Filter rule, kept from today. `status` and `diff` end with status 4 and the reason `a git filter program may be set` when a `filter.<name>.clean` or `filter.<name>.process` setting is named in the user's own settings (read by git from inside the private folder) or in a settings file of the repository read as data, or when a settings file of the repository holds an `include.path` or `includeIf.<condition>.path` line, or when either read fails. The other questions are still answered.
- The private git folder. For every other case the script makes a new folder with `mktemp -d` (mode 700, under `TMPDIR` or `/tmp`), removes it when it ends, and puts into it: a copy of the git folder's `HEAD`; a settings file the script writes itself (format version 0, not bare); and links to `objects`, `refs`, `packed-refs`, `info`, `logs` and `shallow` of the shared git folder, each only when it exists. It holds no hooks folder and no copy of or link to any settings file of the repository.
- Running git. The script changes into the project folder and runs `git --no-pager` with `GIT_DIR` set to the private folder, `GIT_WORK_TREE` set to the top of the work tree, `GIT_INDEX_FILE` set to the git folder's `index`, `GIT_NO_LAZY_FETCH=1`, `GIT_OPTIONAL_LOCKS=0`, `GIT_NO_REPLACE_OBJECTS=1`, `GIT_TERMINAL_PROMPT=0`, and the five settings of today passed with `-c` (`core.fsmonitor=false`, `core.hooksPath=/dev/null`, `diff.autoRefreshIndex=false`, `submodule.recurse=false`, `log.showSignature=false`). It adds `--ignore-submodules=all` to `status` and `diff`, `--no-ext-diff --no-textconv` to `diff` and `log`, and `--no-show-signature` to `log` and `stash list`. Git's stdout, stderr and exit status pass through unchanged.
- `is-repo` prints `true` when a work tree was found and none of the cases above applies.

Tests to add (names are part of this task; the guard list's Test column uses them):

- `test_guarded_call_answers_like_plain_git`: for an ordinary repository with one changed file, one new file, one stash and one commit, each of the ten command lines the scan and the helper use (`status --porcelain -- .`, `status --short`, `diff --shortstat -- .`, `diff --stat`, `diff --stat --staged`, `ls-files --others --exclude-standard`, `log -1 --format=%ci %h %s`, `log -10 --oneline`, `stash list`, `branch --show-current`) prints what plain git prints for the same question, from the top folder, from a subfolder and from a linked worktree.
- `test_guarded_call_refuses_other_questions_and_words`: parametrized over at least `commit`, `fetch`, `config`, an alias-like unknown word, `-c`, `-C`, `--git-dir=x`, `--show-signature`, `--format=%G?`, `--ext-diff`, `--textconv`, `--output=x`, `--no-index`, `--recurse-submodules`: status 2, the word on stderr, and a stand-in `git` first on `PATH` that leaves a marker is not started.
- `test_guarded_call_loads_no_repository_settings`: a stand-in `git` records its environment and arguments; `GIT_DIR` is a folder outside the repository that holds no `hooks` entry, its `config` file is a regular file whose text does not hold a marker word written into the repository's settings file, and the private folder is gone after the call.
- `test_guarded_call_writes_nothing_in_the_project`: the list of files under the repository's git folder with their sizes and times, the index included, is the same before and after all ten command lines, with a file that was only touched (same content, newer time).
- `test_guarded_call_names_what_it_does_not_check`: parametrized over a settings file with a line that is not valid (git's `bad config line` message and the `not checked:` line), `core.repositoryformatversion = 2`, `extensions.objectFormat = sha256`, an unknown `extensions.<name>`, a `.git` file that names a missing folder, and another owner (a stand-in `id` or `stat` first on `PATH` makes the owner differ): status 4, exactly one `not checked:` line with the reason, `is-repo` prints `false`, the text `safe.directory` is not printed.
- `test_guarded_call_keeps_the_filter_rule`: parametrized over a filter in the repository's settings, a filter in the user's own settings (`GIT_CONFIG_GLOBAL` pointing at a file in the temporary folder), and an `include.path` line in the repository's settings: `status` and `diff` end with status 4 and the reason `a git filter program may be set`; `log -1 --format=%h` and `ls-files --others --exclude-standard` still answer.
- `test_guarded_call_finds_no_repository_above_a_ceiling`: a plain folder inside a repository whose top is named in `GIT_CEILING_DIRECTORIES` is not a repository (`is-repo` prints `false`, `status` ends with status 3); a bare repository gives the same two answers.

Acceptance criteria:
- `./artifacts/t2-fail.md` shows the seven new tests failing before the script exists; `./artifacts/t2-test.md` shows them and the whole of `tests/unit/test_crash_recovery_bootstrap.py` and `tests/unit/test_cli_install.py` passing after it.
- `src/superclaude/skills/sc-crash-recovery/scripts/guarded_git.sh` is executable, passes `bash -n`, and every behaviour bullet above is met as written; nothing in it reads or links a settings file of the repository other than through `git config --file`.
- Refuses at least what git refuses today for the same repository: a repository of another user, a settings file that cannot be read and an unknown repository format each end without an answer and are named on stderr.
- The scan and the helper prompt are not changed by this task.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:16

## Phase 3: The scan uses the guarded call

## Task 3: Route every git call of the scan through the guarded call

Depends on: Task 2

Change the function `git_state` of `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` (lines 180 to 244 at commit 311c111e6) so that it starts git only through `guarded_git.sh`, found beside the scan script (the folder of `BASH_SOURCE`). Write the new tests in `tests/unit/test_crash_recovery_bootstrap.py` first and record the ones that can fail before the change as failing. Source item 2 and the fourth acceptance line of the source.

- `is_repo` comes from `guarded_git.sh <project> is-repo`. An answer of `false` with a `not checked:` line, or a failed call, prints the message on stderr, adds the line `could not fully check: git repository check in <project>` and reports `{"is_repo":false}`, as a refused repository does today. A guarded call that is missing or cannot be run is handled the same way.
- `dirty_files`, `unstaged`, `untracked` and `last_commit` come from the same four questions as today (`status --porcelain -- .`, `diff --shortstat -- .`, `ls-files --others --exclude-standard`, `log -1 --format='%ci %h %s'`), each through the guarded call.
- Status 4 with the reason `a git filter program may be set` on `status` or `diff` gives the same two stderr lines as today (`could not fully check: git status in <project>: a git filter program may be set` and the same for `git diff`), with `dirty_files` 0 and `unstaged` empty.
- Any other failure of `status` or `diff` keeps git's message on stderr and adds `could not fully check: git status in <project>` or `could not fully check: git diff in <project>`, as today.
- The exported `GIT_NO_LAZY_FETCH=1 GIT_OPTIONAL_LOCKS=0` of line 16 stay. The comment block above `git_state` is rewritten to say what the guarded call does, and the header sentence "No network, no writes" becomes true to the letter: nothing is written in the project; the guarded call uses a private temporary folder that it removes.
- The scan's own filter read (`config --name-only --get-regexp`, line 221) and its direct `rev-parse` calls are removed: the guarded call now holds both rules.

Tests to add:

- `test_scan_starts_git_only_through_the_guarded_call`: no line of `bootstrap_scan.sh` outside comments starts `git` (the word `git` appears only inside the name `guarded_git.sh`, inside message texts and inside comments), and with a stand-in `git` first on `PATH` that records its environment, every recorded call of a scan of an ordinary repository has `GIT_DIR` set to a folder outside the project.
- `test_scan_reports_the_four_git_fields`: for an ordinary repository with one changed file and one new file the scan reports `dirty_files` 2, `untracked` 1, a non-empty `unstaged` and a `last_commit` that ends with the commit title, from the top folder and from a linked worktree; stderr is empty.
- `test_scan_names_a_repository_it_does_not_check`: for `core.repositoryformatversion = 2` the scan reports `{"is_repo":false}`, exits 0, and stderr holds the guarded call's `not checked:` line and a `could not fully check: git repository check` line.
- `test_scan_names_a_missing_guarded_call`: a copy of the scan script alone in a temporary folder (no `guarded_git.sh` beside it) scanning a repository exits 0, reports `{"is_repo":false}` and names `git repository check` on stderr.

Acceptance criteria:
- `./artifacts/t3-fail.md` shows `test_scan_starts_git_only_through_the_guarded_call`, `test_scan_names_a_repository_it_does_not_check` and `test_scan_names_a_missing_guarded_call` failing before the change; `./artifacts/t3-test.md` shows the whole of `tests/unit/test_crash_recovery_bootstrap.py` passing after it.
- These existing tests pass with their bodies unchanged: `test_worktree_and_subfolder_are_repositories`, `test_warning_from_git_does_not_hide_a_repository`, `test_refused_repository_is_named_from_a_subfolder`, `test_failing_git_status_is_named`, `test_output_is_json_for_hostile_text`, `test_planted_git_program_is_not_run`, `test_planted_git_filter_is_not_run`, `test_missing_object_starts_no_remote_program`, `test_scan_writes_no_index_and_starts_no_hook`, `test_nested_repository_is_never_entered`, `test_signed_tip_starts_no_signature_checker`, `test_plain_folder_is_not_a_repository`, `test_repository_without_commits`, `test_stderr_is_empty_when_nothing_is_wrong`. If one of them cannot pass unchanged, the task stops and the test and the reason are reported to the coordinator before any test body is edited.
- The four fields `dirty_files`, `unstaged`, `untracked` and `last_commit` are reported for an ordinary repository, and each case in which they are not is named on stderr with its reason.
- `bash -n` passes for the scan; the scan's JSON output keys are unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:12

## Phase 4: The helper uses the guarded call

## Task 4: Route the git-state helper and the skill's permissions through the guarded call

Depends on: Task 3

Change the helper prompt (section `## 4. git-state` of `src/superclaude/skills/sc-crash-recovery/refs/investigators.md`, lines 107 to 140 at commit 311c111e6), the `allowed-tools` line of `src/superclaude/skills/sc-crash-recovery/SKILL.md` (line 4), and the text tests of `tests/unit/test_crash_recovery_bootstrap.py`. Write the changed tests first and record them failing. Source item 2 and the second acceptance line of the source.

- The prompt's command list becomes six lines, each starting with `~/.claude/skills/sc-crash-recovery/scripts/guarded_git.sh '<PROJECT_PATH>'` followed by one of: `status --short`, `diff --stat`, `diff --stat --staged`, `log -10 --oneline`, `stash list`, `branch --show-current`. One sentence says: when that file does not exist, run the project copy `.claude/skills/sc-crash-recovery/scripts/guarded_git.sh` the same way.
- The separate filter check command and the paragraph of flags (line 128) are replaced by these sentences, word for word: "Run git only through this script. Never run git yourself, in this project or in a folder inside it, and never ask for a signature to be shown or checked." and "When a command prints a line that starts with `guarded_git.sh: not checked:`, report that line as the answer to that question and go on with the next command." The quoting sentence (constant `QUOTING` of the test file) stays in the prompt.
- `SKILL.md` line 4 loses the two entries `Bash(git status *)` and `Bash(git ls-files *)`; the entry `Bash(~/.claude/skills/sc-crash-recovery/scripts/*)` already covers the guarded call. The sentence of the constant `NO_GIT_STATE` stays in `SKILL.md` twice, unchanged. Add to the scan step of `SKILL.md`, after the sentence that starts "Never repeat or propose git's `safe.directory` advice", one sentence: "The scan and the git-state investigator ask git only through `~/.claude/skills/sc-crash-recovery/scripts/guarded_git.sh`; the reasons are in `refs/git-guard.md`. Run no git command in a scanned project yourself."
- In the test file: `test_skill_pre_approves_only_these_tools` expects the set without the two git entries. The four tests that pin today's flags (`test_git_prompt_turns_fsmonitor_off`, `test_git_prompt_checks_for_a_filter_first`, `test_git_prompt_fetches_nothing_and_writes_no_index`, `test_git_prompt_enters_no_nested_repository_and_checks_no_signature`) are replaced by `test_git_prompt_runs_git_only_through_the_guarded_call`: every line of the prompt that starts with `- ` and holds the word `git` starts with `- ~/.claude/skills/sc-crash-recovery/scripts/guarded_git.sh '<PROJECT_PATH>' `; the six questions are present; the two sentences above are present; the project copy is named; no line of the prompt holds `git -C` or `git -c`. Add `test_skill_says_git_runs_only_through_the_guarded_call` for the new `SKILL.md` sentence.

Acceptance criteria:
- `./artifacts/t4-fail.md` shows `test_skill_pre_approves_only_these_tools`, `test_git_prompt_runs_git_only_through_the_guarded_call` and `test_skill_says_git_runs_only_through_the_guarded_call` failing before the text changes; `./artifacts/t4-test.md` shows the whole of `tests/unit/test_crash_recovery_bootstrap.py` passing after them, together with `tests/skills/test_worker_contract.py` and `tests/skills/test_issue_worker_agents.py` (they name `SKILL.md` and `refs/investigators.md` of this skill).
- The helper prompt holds no command that starts git directly, and the skill pre-approves no git command.
- `test_quoting_sentence_is_in_all_four_places`, `test_skill_starts_no_git_investigator_when_a_filter_is_set` and `test_skill_routes_by_every_named_place` pass with their bodies unchanged.
- No text of the skill names a `src/superclaude/` path; `grep -rn 'src/superclaude' src/superclaude/skills/sc-crash-recovery` prints nothing.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-crash-recovery/SKILL.md:60

## Phase 5: One test per entry of the list

## Task 5: Add a planted-program test for every entry and tie the list to its tests

Depends on: Task 4

Add to `tests/unit/test_crash_recovery_bootstrap.py` one test case per row of `## The list` of `src/superclaude/skills/sc-crash-recovery/refs/git-guard.md`, and correct the Test column of the list where a name changed. Source item 4 and the first and third acceptance lines of the source.

- `test_no_entry_of_the_guard_list_starts_a_program`, parametrized with one case per entry that can be planted in a temporary repository. Each case builds a repository in the temporary folder, plants a program through that entry (helper `_plant`), and then: a control step runs the plain git command that the entry affects and asserts that the marker appears (this is the proof that the test fails when the protection is removed); the marker is removed; the scan runs (`_run_scan`); every command line of the helper prompt runs, taken from the prompt text by the test with `<PROJECT_PATH>` replaced by the repository and the installed script path replaced by the script under test; the marker must not exist afterwards and the scan exits 0. The cases cover at least: `core.fsmonitor`; a `post-index-change` hook in the repository's hooks folder and through `core.hooksPath`; `filter.<name>.clean` and `filter.<name>.process`; `diff.external`; `diff.<name>.command`; `diff.<name>.textconv`; `gpg.program` with `log.showSignature` on a signed commit; `format.pretty` holding a signature placeholder on a signed commit; a partial copy with a missing object and a remote that names a program; a nested repository whose own settings plant a program, with `status.submoduleSummary` and `diff.submodule` set in the outer repository; `include.path` pointing at a file that plants `core.fsmonitor`; a per-worktree settings file that plants `core.fsmonitor`; a `.git` file whose `gitdir:` line points at a git folder whose settings plant `core.fsmonitor`.
- An entry for which plain git, with the commands the scan and the helper use, does not start the program in the test environment (for example `core.pager`, which needs a terminal) has a case without the control assertion; the case says so in a comment and the list row says "no control: <reason>".
- `test_settings_for_other_commands_start_nothing`, parametrized over every setting name of the group entry (settings that name a program only for a command the guarded call never runs) and over `alias.status`, `alias.log` and the network settings: the setting is written into the repository's settings with a planted program as its value, the scan and the helper's command lines run, and the marker does not exist.
- `test_every_guard_entry_names_an_existing_test`: reads the table of `## The list`; every row's Test cell names a function of the test file that exists, and every case id of the two parametrized tests above is named in some row.

Acceptance criteria:
- `./artifacts/t5-test.md` shows the three tests and the whole of `tests/unit/test_crash_recovery_bootstrap.py` passing.
- `./artifacts/t5-control.md` shows, for one case chosen by the executor and named in the file, the same test failing when the scan and the helper commands are replaced by the plain git command (a temporary edit of the test that is reverted before the task ends; the product files are not changed for this check).
- Every row of the list names a test that exists, and every row that plants a program has a case; a row without a control step states its reason in the list.
- The task changes no file other than the test file and `src/superclaude/skills/sc-crash-recovery/refs/git-guard.md`. If a case shows the marker after the scan or the helper commands, the task stops: the finding is a defect of Task 2, 3 or 4 and is reported with the case name before anything else is changed.

## Phase 6: Documentation left over from part 05

## Task 6: Correct the two sentences about a retired model and a token count

Change one sentence in `src/superclaude/skills/ccsession-tag/README.md` (the Failover row of the table, line 738 at commit 311c111e6) and one in `docs/reference/model-aliases.md` (the bullet "Immediate switches", line 186). Both say that a retired or unrouted model switches immediately, without the limit that part 05 of issue 1779 added in `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`: the line `if reason == "retired model" and not self._is_message_request(): reason = ""` in `_forward_tier`. Source: the optional documentation task of the Constraints section of the source.

- Each sentence gains the limit in plain words: a "not found" answer for a retired or unrouted model switches and parks the model only on a message request; on a token count it is passed back and the model is not parked.
- No other sentence of either file changes, and no code file changes.

Acceptance criteria:
- Both files hold the limit, and each new sentence is true of `_forward_tier` and `_is_message_request` in `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` as they are at the time of the task.
- `git diff --stat` for this task names only these two files, with at most a few changed lines each.
- `./artifacts/t6-test.md` shows every test file that names `model-aliases.md` or the launcher `README.md` passing (found with a search of `tests/` for those two file names; when none is found the file says so).
