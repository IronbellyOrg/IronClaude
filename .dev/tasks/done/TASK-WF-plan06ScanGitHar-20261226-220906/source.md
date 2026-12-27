## Part 06: the crash recovery scan and its helper cannot be made to start a program by the scanned repository

## In plain words

Background: the crash recovery scan (`src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`) and the skill's git-state helper (`refs/investigators.md`) run version control commands inside a project that may not be trusted. A repository can carry settings that make git start a program. Part 04 (pull request 1912) closed six such ways one by one as the reviewers found them: content filters, lazy fetch, index writes, hooks, nested repositories, the signature checker. Nobody has shown that the list is complete. The owner chose to merge part 04 with that limit named (chat, 2026-12-26 03:29 UTC: "1912 fix and merge"); this part tracks the full hardening.
What each answer does: No answer needed. This is a work item, not a question.
Risks: until this part is done, a setting nobody has listed yet could still make the scan start a program of the scanned repository's choosing when a person runs crash recovery on an untrusted project.

## What is asked

1. One written list, with a source for each entry (the git documentation of the installed version), of every git setting and repository feature by which the commands the scan and the helper run can start a program or reach the network.
2. One shared, tested way to run git for both the scan and the helper (today the scan has its own guarded call and the helper's text lists its own flags), so a new protection is added in one place.
3. A decision, recorded with its reason, between two designs: keep neutralising settings one by one against the list of item 1, or run git with the repository's own configuration not trusted at all (for example reading only the files the answer needs). The cost of dropping the calls is already written down in `.dev/tasks/done/TASK-WF-plan04CrashRecov-20261225-213615/artifacts/choice2-cost.md` of pull request 1912's branch.
4. A test per entry of the list that fails when the protection is removed.

## Acceptance

- The list of item 1 exists in the skill's folder and each entry names its test.
- The scan and the helper use the same guarded call; a test fails when either runs git without it.
- For each entry, a repository built in a temporary folder with that setting does not get its program started by the scan or by the helper's commands.
- The four fields the scan reports (changed files, unstaged changes, untracked files, last commit) are still reported for an ordinary repository, or each one that is no longer reported says "not checked" with the reason.

## Not in this part

Changes to what the scan reports beyond the four fields above; the other skills that run git.

## Constraints

Added by the worker from the coordinator's start message for part 06 (msg_d8f6be724198, 2026-12-26 09:18 UTC) and the worker brief; the text above is the issue comment, unchanged.

- This part tightens a guard. Every check must refuse at least everything the code refuses today. If a step would make a check refuse less, stop and report to the coordinator.
- Failing tests first for every behaviour.
- One plan, one pull request, with the body line "Refs IronbellyOrg/IronClaude#1779 (part 06)", no closing word, no new GitHub issue.
- Change only the source under `src/superclaude/skills/` and its tests and documentation. Nothing is installed, updated or checked with the doctor command by hand on this machine; nothing under `~/.claude/` is edited.
- Tests and probes use a temporary HOME and repositories built in temporary folders only; the scan and the helper's commands are never run against the real home folder or a real project.
- Installed primitives never tell an agent to read a `src/superclaude/...` path.
- Optional small documentation task, only if it fits this one pull request (otherwise it is named under Follow-ups): the Low finding of the GLM 5.4 review of part 05, that `src/superclaude/skills/ccsession-tag/README.md` line 738 and `docs/reference/model-aliases.md` line 186 are untrue for a retired model on a token count (since part 05 a "not found" answer parks a model only on a message request, not on a token count).

Source: review threads of pull request 1912 (Codex security reviews, rounds 2 to 6). Written by the coordinator session. No separate issue is opened: the parts of this issue are kept in this issue.

## Findings of the first plan review

Added by the worker on 2026-12-26. The first plan for this part (package TASK-WF-plan06ScanGitHar-20261226-092015) was reviewed and failed with 10 blocking findings, 6 Medium findings and 4 notes. The design it chose stays: git runs through one shared script that never loads the scanned repository's own settings. This section lists what the new plan must fix and must not repeat. The facts marked "probe" were observed with git 2.47.3 in throwaway folders with a scratch HOME.

### Blocking findings the new plan must fix

- B1. The helper line `- git -C <PROJECT_PATH> stash list` is a key of the table `WRITE_VERB_CLASSIFICATION` in `tests/skills/test_worker_contract.py` (lines 3824 to 3828), and `test_classification_table_has_no_stale_entries` fails on an entry whose line is gone. The task that changes the helper prompt must remove that entry, and no new or changed file under `src/superclaude/skills/` may hold a phrase that test classifies (the word git followed by add, commit, push, merge, stash, update-ref, worktree add or worktree remove). That test file is run in every task that changes a file under `src/superclaude/skills/`.
- B2. A rule "the settings say bare, so there is no repository" would hide a linked worktree of a bare repository, which git reports and answers (probe). The bare setting is ignored for a git folder that has a separate shared folder. For a `.git` entry without a shared folder whose settings say bare, plain git answers "not inside a work tree" and fails `status` (probe); the new call reports it as not checked, with a reason. A test for each.
- B3. A filter program named in a file that the user's own settings include only under a condition (`includeIf "gitdir:..."`) is seen by today's check and is not seen from a private git folder (probe). Every file that an include line of the user's or system's settings names is read as data, whatever its condition, nested ones too; `status` and `diff` are skipped when one names a filter or cannot be read. A test.
- B4. Today's helper prompt stops after a filter is found: "run no other git command, and return only "git state not checked: a git filter program may be set"". The new prompt keeps that stop rule. A test.
- B5. From inside a `.git` folder, or inside a bare repository nested in a work tree, plain git answers "not inside a work tree" (probe). The upward search tests at each level whether the folder is itself a git folder and then answers false. A test for each.
- B6. With `core.worktree` naming another folder, plain git reports on that other folder from the top and answers "not inside a work tree" from a subfolder (probe). The value is read as data and the repository is reported as not checked when it is not the folder that holds `.git`. Tests from the top and from a subfolder.
- B7. A settings read started inside the project before the private folder exists would let git find and load the repository. Checks that need no git come first (owner, the `.git` file), then the private folder is built, then every git call, settings reads included, runs with `GIT_DIR` set to the private folder (probe: a settings file read this way is read as data, and a broken one fails with git's "bad config line" message).
- B8. Every entry of the list names an assertion that fails without its protection: a planted program with a control step, or a check that the setting is not visible to the git the guarded call runs (with the control that plain git does see it). A feature that needs no protection is not an entry; it is described under what is still read from the repository.
- B9. Today a failed `ls-files` or `log` is hidden. Each is named as "could not fully check", except a `log` that fails because the repository has no commits yet (probe: git's message holds "does not have any commits yet").
- B10. The documentation sentence may only speak of a retired model (the rule `404 not_found_error`, reason "retired model"). A model that is no longer routed (reason "model no longer routed") still switches and is parked on any request.

### Medium findings the new plan must not repeat

- M11. A `.git` folder that is not a git folder (probe: one with no `HEAD`, and one with a `HEAD` but no `objects` and `refs`) is not the top of a repository; git searches on above it. A test.
- M12. A relative path in a `.git` file or a `commondir` file is resolved from the folder of that file (probe: `commondir` of a linked worktree holds `../..`). A `.git` file that names a folder that is not a git folder fails in plain git (probe) and is reported as not checked. A test.
- M13. The plan says which folder holds which settings file: `config` is in the shared git folder, `config.worktree` in the worktree's own git folder. A case with a filter in `config.worktree` of a linked worktree.
- M14. The plan says how the script reads the owner, so that the test's stand-in works.
- M15. A format text that asks for a signature in another spelling (`%+G?`, `%-G?`, `% G?`) is refused too.
- M16. The test that nothing is written in the project also asserts that each command line ended with status 0.

### Notes

- The plan states the format of the Test column of the list.
- The static check on the scan script must allow the output key `"git"`.
- Inherited environment variables that would point git at other stored data (`GIT_COMMON_DIR`, `GIT_OBJECT_DIRECTORY`) are cleared.
- A setting of the repository with an unusable value is never loaded, so it cannot stop the call; the cost paragraph names this.
- Also named by the graders: counts can differ silently in a repository that sets line-ending or file-mode rules; `safe.directory` exceptions of the user stop working (stricter than today); the control step of a planted case runs plain git, so a separate check shows that removing the private folder is noticed.

## Revision 1

- Replaces package: TASK-WF-plan06ScanGitHar-20261226-102112 (archived under .dev/tasks/archive/TASK-WF-plan06ScanGitHar-20261226-102112/)
- Review report: .dev/reflect/pre-TASK-WF-plan06ScanGitHar-20261226-102112-20261226102957/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan06ScanGitHar-20261226-113408 (archived under .dev/tasks/archive/TASK-WF-plan06ScanGitHar-20261226-113408/)
- Review report: .dev/reflect/pre-TASK-WF-plan06ScanGitHar-20261226-113408-review2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-plan06ScanGitHar-20261226-114741 (archived under .dev/tasks/archive/TASK-WF-plan06ScanGitHar-20261226-114741/)
- Review report: .dev/reflect/pre-TASK-WF-plan06ScanGitHar-20261226-114741-review3/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 4

- Replaces package: TASK-WF-plan06ScanGitHar-20261226-115247 (archived under .dev/tasks/archive/TASK-WF-plan06ScanGitHar-20261226-115247/)
- Review report: .dev/reflect/pre-TASK-WF-plan06ScanGitHar-20261226-115247-final/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 5

- Replaces package: TASK-WF-plan06ScanGitHar-20261226-121059 (archived under .dev/tasks/archive/TASK-WF-plan06ScanGitHar-20261226-121059/)
- Review report: .dev/reflect/pre-TASK-WF-plan06ScanGitHar-20261226-121059-review/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
