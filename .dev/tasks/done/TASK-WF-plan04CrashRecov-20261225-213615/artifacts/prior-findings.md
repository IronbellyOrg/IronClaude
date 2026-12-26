review: 2 of 4

Plan under review: `/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan04CrashRecov-20261225-213011/TASK-WF-plan04CrashRecov-20261225-213011.md`. All three problems that blocked the last review are fixed. I found one new wording slip, which does not block.

## Evidence block

These are the changed lines from the supplied `diff -w` output. For long lines I quote only the changed sentences.

**BEFORE (baseline)**
```
< slug: TASK-WF-plan04CrashRecov-20261225-204206
< - `test_closed_session_log_folder_is_named` (skipped for root): the session log folder under the temporary home has mode 000. Exit 0, `recent_sessions` is an empty list, and stderr holds a `could not fully check:` line that names that folder.
< - `test_home_with_a_space_lists_whole_session_paths`: the temporary home folder is named `ho me`. `recent_sessions` holds the full path of the session log.
< Save the output of the first run of the whole test file on the unchanged scan to `./artifacts/t1-failing-run.log`.
< the scan stopping (unreadable folder, failing `find`, closed session log folder), the place not named on stderr (unreadable execution log), `is_repo` false or the neighbour's file counted (working copy and subfolder), stdout not parsing or a value changed (hostile text, long log line)
< the project is a repository when `.git` exists as a file or a folder, or when `git rev-parse --is-inside-work-tree` (errors hidden) prints `true`.
< `test_worktree_and_subfolder_are_repositories` and `test_planted_git_program_is_not_run` pass.
< `test_unreadable_execution_log_is_named` and `test_closed_session_log_folder_is_named` pass (the three that need a closed folder or file are skipped when run as root;
< each path the scan names on stderr in a `could not fully check:` line is listed once under "What I could not determine", and its investigator is still started (`~/.claude` paths belong to claude-sessions, `.superclaude` paths to project-memory, git to git-state, everything else to pipeline-artifacts).
< A source named on stderr is `unscanned`, never "nothing there": a zero count with such a line must not trigger the skip rule.
< - `./artifacts/t6-failing-run.log` shows the five text tests failing on the unchanged text; after the edits they pass.
```

**AFTER (candidate)**
```
> slug: TASK-WF-plan04CrashRecov-20261225-213011
> The test also creates the folder under the name today's scan builds (`-`, then the path without its first `/`, each `/` replaced by `-`) and closes it the same way, so the unchanged scan stops there; both modes are restored at the end, and only the helper's folder is asserted (F1).
> - `test_closed_superclaude_folder_is_named` (skipped for root): the project holds `.superclaude/memory/one.md` and `.superclaude` has mode 000 (mode restored at the end). Exit 0, stdout parses as JSON, and stderr names `.superclaude` and holds a `could not fully check:` line. The unchanged scan stops at this folder (F2).
> - `test_refused_repository_is_named_from_a_subfolder`: a repository with a subfolder `sub`, then an invalid line added to `.git/config`, and the scan run on `sub`. Exit 0, stdout parses as JSON, `git` equals `{"is_repo": false}`, and stderr holds git's message and a line that starts `could not fully check: git repository check`. The unchanged scan prints nothing on stderr (F3).
> The log is written under both folder names, the helper's and today's (as in the closed-folder test), so the unchanged scan finds it and cuts its path at the space; only the helper's path is asserted, and no other test uses today's name (F1).
> That run is not made as root, where the closed-folder test is skipped (F1).
> closed session log folder, closed `.superclaude` folder (F2)) ... a refused repository not named on stderr (F3)
> With no `.git` there, a failing `rev-parse` is silent only when git's whole message is the plain-folder one ... Any other message stays on stderr, the scan adds the line `could not fully check: git repository check in <path>`, and `git` stays `{"is_repo": false}` (F3).
> `test_refused_repository_is_named_from_a_subfolder` (F3)
> `test_closed_superclaude_folder_is_named` (F2) pass (the four that need a closed folder or file are skipped when run as root;
> - `test_skill_routes_by_every_named_place`: `SKILL.md` holds the routing sentence below. The unchanged text has no such sentence (F2).
> "List and route by every place that any message on stderr names, `find` and git messages included: ..." ... A search's `could not fully check:` line holds only the searched folder, so that folder is listed and routed only when no other message names a place for it, as after a `find` that fails without one (F2). A source named on stderr is `unscanned`, never "nothing there": a zero count with such a message must not trigger the skip rule.
> - `./artifacts/t6-failing-run.log` shows the six text tests (F2) failing on the unchanged text; after the edits they pass.
```

## Prior blocking findings

**F1 (two tests failed on today's scan for the wrong reason): resolved.**
- The old folder name in candidate line 45 matches what scan line 37 builds.
- Closed log folder: on today's scan, `-d` at line 72 is still true. `find` then fails with its errors hidden, `pipefail` passes the failure up, and `set -e` ends the scan at line 143. That is the stated reason.
- Home with a space: today's scan finds the log under its own folder name, and `awk '{print $2}'` (line 74) cuts the path at the space. The assertion on the new-name path then fails.
- After the change, both tests can pass, because the new scan looks only under the new name.
- The failing run is now excluded for root (the administrator account).

**F2 (a closed folder could be listed as "." and read as empty): resolved.**
- The skill now lists and routes by every place any error message names. For a closed `.superclaude`, the `find` message names it, so it goes to project memory. The general "." line is used only when no other message names a place.
- On today's scan the new test fails as stated. `find .` at line 144 cannot enter the folder, and the scan stops.
- After the change it can pass. The `find` message names `.superclaude`, the new line is added, and the plain-folder git message stays silent.
- The new skill-text test fails today, because `SKILL.md` has no such sentence.

**F3 (a repository git refuses to read looked like a plain folder from a subfolder): resolved.**
- Line 81 now keeps git's message and adds a git line for anything except the plain-folder message.
- On today's scan, `sub` has no `.git`, so line 79 never calls git and nothing about git reaches stderr. The new test therefore fails for the stated reason.
- After the change, git should die on the bad config line, which is not the plain-folder message, so the test can pass.
- The silent case fits the test setup. The script forces the C locale, and the test environment stops git's upward search at the temporary folder, which should give the plain-folder message. The "stderr is empty" guard test would catch it if not.
- The JSON keys and types are unchanged.

## New findings

**N1 (Note, not blocking, from a changed line).** Candidate line 51 says "no other test uses today's name", but the closed-folder test (line 45) also uses it. The same sentence says "as in the closed-folder test", so the meaning is clear: no test other than these two. No product file or check changes.

No new blocking or Medium findings.

## Follow-up candidates

- N1 above.
- The earlier Medium findings F4 to F7 and the Note F8 were not rechecked, as instructed.

## What I covered

- **Reviewed:** all changed lines and the three prior blocking findings. I read the current scan, `SKILL.md`, the existing test file, the specification, the revision log and both prior reports.
- **Acceptance lines:** each new test is named in the right task (subfolder test in Task 2, closed `.superclaude` test in Task 4, routing-sentence test in Task 6). The counts "four" closed-folder tests and "six" text tests are correct.
- **Reasoned, not run:** I ran no commands. The behaviour of the scan under `set -euo pipefail`, git's messages for a plain folder, the search limit and a bad config line, and the pass-after-change results all come from reading the code and general git knowledge.
- **Quote check:** I searched both files for the key quoted phrases and found each on the expected side.
- **Not opened:** the log parser, `refs/investigators.md` and the launcher's naming script, which the changed lines do not alter.

verdict: PASS
scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "only the helper's path is asserted, and no other test uses today's name", "refs": [], "claim": "Read literally, the sentence says the closed-folder test does not use today's folder name although it does; the words 'as in the closed-folder test' make the meaning clear, so only the wording is wrong.", "origin": "changed"}
```