# Round 2.5 invariant probe: fault-finder

"Plan line N" is TASK-WF-plan02SafeSettin-20261225-140426.md. "Source line N" is source.md. Product paths are under /home/coder/workspaces/worktrees/IronClaude/issue-1766/. I ran no commands, tests or installer. Runtime behaviour is marked "inferred".

## Entries

Count: 0 HIGH, 1 MEDIUM, the rest LOW.

ID: INV-001
CATEGORY: state_variables
ASSUMPTION: The sixteen source tests can wrap `shutil.copy2` "as seen by the writer" (plan lines 51-52) and affect only the settings backup.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `shutil` is one module object, so a wrapper set through `install_hooks` also catches the hook-script copy loop, which runs first (install_hooks.py:200, then :223; the copy is at :293). The consensus applies a source-argument filter only to the new seventeenth test. In the hook-step case of `test_failed_backup_copy_leaves_no_partial_backup`, a wrapper that raises on every call fails every script, so the result is `False` whatever the settings step does (install_hooks.py:251). A build that catches the backup error, deletes the partial file, skips the write and reports the settings step as successful would pass all four assertions of plan line 52. The bytes-unchanged and no-partial-file assertions still catch a build that writes anyway. The private-backup test (plan line 51) fails loudly with an unfiltered wrapper, so only the failed-copy test is exposed. Possible fix, one sentence at plan line 52: the wrapper acts only when the source argument is the settings file.

ID: INV-002
CATEGORY: sufficiency_challenge
ASSUMPTION: After `-I`, `grep -rnI "_backup_path" src/ tests/` prints nothing for every correct change.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Falsifier: any new name that contains the substring, for example `settings_backup_path` for the path `install_rules` now keeps (plan line 80). The plan restricts only the new helper's name (plan line 76) and the new test file (plan line 44). `backup_path`, `backup_file` and `_backup_target` do not match. The executor would see a source line and rename it, so nothing wrong ships.

ID: INV-003
CATEGORY: sufficiency_challenge
ASSUMPTION: The only text matches left in src/ and tests/ are ones the plan removes, so "prints nothing" is attainable at Task 2 and at Task 6.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Content search finds seven text lines: install_hooks.py:344 and :535 (removed by plan lines 76-78), install_user_setup.py:37 and :165 (plan line 79), tests/cli/test_install_hooks.py:34, :533 and :536 (plan line 81, including the rename of `test_backup_path_format`). The new test file may not hold the string (plan lines 44 and 68) and none of the listed test names contains it. I found no ignored text files of the usual kinds under src/ or tests/ (`.pytest_cache`, non-compiled files in `__pycache__`); the three .log fixtures under tests/troubleshoot did not show in the content search. That search tool skips ignored files, so this rests also on the advocates' observed run.

ID: INV-004
CATEGORY: interaction_effects
ASSUMPTION: Fixing plan lines 88 and 169 removes the unfixed search command from the executor's path.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Plan line 165 says "Then run the source's acceptance checks", and the source's check 3 is still `grep -rn` without `-I` (source line 148). Lines 168-170 restate the three checks, so an executor will most likely use the corrected form, and at Task 6 time the old form should pass too (inferred, Makefile:361 rewrites the plain compiled files). Possible fix: line 165 says "as restated below".

ID: INV-005
CATEGORY: state_variables
ASSUMPTION: Which compiled files hold the old name at each check no longer matters.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Plain and pytest-tagged `.pyc` files exist today for `install_hooks`, `install_keep` and `install_user_setup`, plus tests/cli/__pycache__/test_install_hooks.cpython-311-pytest-9.2.0.pyc. All are binary, and `-I` skips binary files, so task order (2 before or after 3) has no effect.

ID: INV-006
CATEGORY: state_variables
ASSUMPTION: The new test's wrapper, set through `install_keep` but active for every module, hits only the save.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The only call with the link path as source is `shutil.copy2(target, backup)` (install_keep.py:51), where `target` is `dest_file = dest / dest_name` (install_hooks.py:282). The update copy, the seed copy (install_hooks.py:591) and the settings backup have other sources. The linked content differs, so `backup_if_differs` does reach `copy2` (install_keep.py:48-51). `monkeypatch` restores the real function afterwards.

ID: INV-007
CATEGORY: sufficiency_challenge
ASSUMPTION: The seventeenth test fails on today's code and on a build that catches the save error and overwrites anyway.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Today: no call has the link path as source, so assertion 1 fails; the linked file is overwritten and made 755 (install_hooks.py:293-294), so 2, 3, 5 and 6 fail (inferred). Swallow-and-overwrite build: the wrapper raises once, the next copy has the shipped file as source and goes through, so 2 and 3 fail. A build that stops the loop at the failure fails 7. A build that replaces the link with a plain file fails 4. The failure text matches `f"{dest_name}: {exc}"` (install_hooks.py:297).

ID: INV-008
CATEGORY: collection_boundaries
ASSUMPTION: `freshness-post-read.sh` comes after `freshness-pre-edit.sh` in the copy loop and the test's stand-in holds it.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The order is the order of `_FRESHNESS_SCRIPTS` (install_hooks.py:273, list at :42-103): pre-edit is third, post-read fourth. The fixture the plan tells the test to copy holds all 22 listed names (tests/cli/test_install_hooks.py:89-112). A smaller stand-in would report "source missing" for the rest and make the success case of `test_linked_hook_script_is_saved_then_updated` fail loudly, so the implementer would notice.

ID: INV-009
CATEGORY: count_divergence
ASSUMPTION: Plan line 41's "three source locators" matches the fixture it cites.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The fixture replaces four: `_get_hooks_source`, `_get_hooks_scripts_source`, `_get_legacy_scripts_source` and `_get_hooks_source_root` (tests/cli/test_install_hooks.py:123-138). Neither card raised it. An implementer who stops at three, most likely leaving out the fourth, would have the hook step read the real package's seed file and copy it into the temporary home (install_hooks.py:235-238), against "no test reads or writes outside `tmp_path`" (plan line 66). Read only, no user data at risk. Fix: "three" becomes "four".

ID: INV-010
CATEGORY: count_divergence
ASSUMPTION: Changing plan lines 36, 66 and 168 (plus the new bullet) covers every place that counts or lists the tests.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: "sixteen" appears in the plan at lines 36 and 66 only. The per-task lists at lines 87, 101, 128 and 144 belong to other tasks. The new test belongs to Task 6, whose line 168 runs the whole file. Line 67 (failing-first) holds for it, see INV-007.

ID: INV-011
CATEGORY: guard_conditions
ASSUMPTION: The retention script and a backup name held by a dangling link behave as the source requires (consensus row 8).
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: "While that name exists ... as `_backup_target` does" (plan line 96) follows links (install_keep.py:36), so the dangling name is picked and the "only if new" create fails on it (inferred from POSIX exclusive-create rules; source line 214 says it was not run). Only "the file this call created" is deleted. No retention test covers it, so two wrong builds would go unnoticed: one that uses a link-aware existence test and silently writes `-2`, and one that deletes on a failed create. Both are excluded by the plan's words.

ID: INV-012
CATEGORY: interaction_effects
ASSUMPTION: The new line-22 ban does not contradict anything the plan itself runs.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The by-hand check calls Python functions (plan line 170). The plan runs `make sync-dev` and `make verify-sync` only; `make doctor` and `make verify` do run `superclaude doctor` (Makefile:40, :57) but no task calls them. It agrees with plan line 21.

ID: INV-013
CATEGORY: sufficiency_challenge
ASSUMPTION: The line-22 sentence restores everything the plan narrowed in the source's safety rules (source lines 174-175).
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Source line 174 also says every run, not only every test, sets the other path overrides the code reads (`CLAUDE_CONFIG_DIR` and the like). The plan does this for tests (plan line 40); the by-hand run sets `HOME` and explicit paths only (plan lines 21 and 170). No effect on the code involved: install_hooks.py reads no environment override for these paths, and install_user_setup.py handles `CLAUDE_CONFIG_DIR` only at :513-514, outside the three functions the by-hand run calls. Optional: add "with `CLAUDE_CONFIG_DIR` pointing under `$T`" to line 170.

ID: INV-014
CATEGORY: sufficiency_challenge
ASSUMPTION: One constraints line is enough for the ordering rule.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Falsifier: deliverable 3, 10 or 11 is already being worked on elsewhere. I did not check that. Their own specs state the same order (03-pinned-plugin-and-browser.md:94,110; 10-remove-unused-code.md:73,89; 11-one-copy-loop.md:103-104), so the added line matches them.

ID: INV-015
CATEGORY: sufficiency_challenge
ASSUMPTION: The reworded permission-test sentence (plan line 84) is true.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The fixture creates only `home/.claude` (tests/cli/test_install_hooks.py:146-147), the test makes it read-only (:468-469), creating `hooks` fails first and returns "Could not create hooks dir" (install_hooks.py:195-198), which satisfies :479. No branch of the planned change runs before that line.

ID: INV-016
CATEGORY: count_divergence
ASSUMPTION: The plan's 2 lines plus 16 more is the full set of places that say hook scripts get no copy.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: A wider phrase search outside .dev/, .claude/, docs/testing/ and tests/ finds the 18 listed lines, upgrading.md:68 and :458 (Task 7), install_keep.py:9 (Task 6) and CHANGELOG.md history; I found no further one. upgrading.md:71-72 is advice to copy a changed hook script first, which stays harmless and is not a statement of the rule. Falsifiers that remain: other wording, and line numbers moving when `origin/integration` is taken in (plan line 29).

## Checked with no finding

- Verdict and blocking grade: the search check as written fails on a correct change (the advocates' observed run), so FAIL on that one finding holds. I found nothing that should be raised to blocking.
- Exit status of the corrected search: a clean result prints nothing and exits 1 (inferred from grep's documented behaviour). The criterion is stated as "prints nothing", the same as before.
- `tests/ci_support/timings.json` mentions the installer tests but holds no `_backup_path`.
- The new test against Task 6's wording (plan line 158): both put the save inside the existing `try` and report the script as failed.
- The line-30 fix against Task 7's acceptance (plan lines 185-186): the listed places are only named, not edited, so the "only upgrading.md" check still holds.
- The import chain the advocates relied on for Task 6: cli/__init__.py:13 loads main, main.py:588 loads the issue watcher, and launch.py:24 loads `install_user_setup`; Makefile:361 imports `install_hooks`.
- Rows 9 (coverage table, cards' form): not probed, no plan text changes with them.

Seen outside the scope of this plan, not graded: the seed-file step uses the same follows-links existence test (install_hooks.py:587-591), so a dangling link at `~/.claude/auggie-projects.txt` would have its target created by a plain install (inferred, not run). The source's rule covers hook scripts only.
