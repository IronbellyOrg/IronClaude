# Round 2: advocate for variant 1

Short names used below (all under /home/coder/workspaces/worktrees/IronClaude/issue-1766):
- "plan": .dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/TASK-WF-part13Source-20261226-230724.md
- "installer": src/superclaude/cli/install_user_setup.py
- "tests": tests/cli/test_install_user_setup.py
- "defaults": src/superclaude/cli/user_settings_defaults.json
- "guide": docs/getting-started/installation.md

No test and no installer was run. The only program run on the code was `ruff` (the code style checker) in its read-only mode.

## Positions

**S-001 (card layout).** HOLD. No plan defect. The other advocate agrees variant 2's write-up is slightly easier to audit; nothing in the plan depends on it.

**C-001 (the kept two-copies test cannot pass after Task 1).** HOLD, Blocking. The other advocate's added step is right and matches my Round 1: moving the test removal into Task 1 also moves the name search of plan line 65 there, and changes plan lines 45, 71 and 76.

**C-002 (wrong read count in Task 2's check).** HOLD, Blocking. The other advocate conceded that variant 2 missed it and reached the same grade from its own search. Tested again below.

**C-003 (the two "keep" tests can pass before the edit).** HOLD, Medium. Tested below.

**C-004 (the guide sentence about dropping the kept entry is not always true).** HOLD, Medium. Installer lines 451-452 and 509 confirm both cases. The other advocate added nothing against it.

**C-005 (Task 1 saves no search for the underscore names it removes).** CONCEDE the correction to variant 1's repair: the pattern `understand[-_]anything` does nothing with the fixed-text option `-F` that plan lines 23 and 37 use. The defect and the Medium grade stand. The better repair is what plan line 23 already asks: one saved search per removed name (`UNDERSTAND_ANYTHING_SHA` and the three removed tests), as Task 2 does at plan line 65. I do not agree that the closing search of plan line 140 has an equally serious blind spot: plan lines 52 and 102 search the shorter word `understand` in the three code files.

**C-006 (no test reads the installer's message).** HOLD, Medium, as the weakest of the Mediums. Tested below.

**C-007 (the review's own coverage table lacks a row).** HOLD. Not a plan defect. The other advocate withdrew it.

**C-008 (changelog check against the required new entry).** HOLD, Note. Plan line 140 already allows the new entry.

**X-001 (number of blockers and labels).** HOLD. Two blockers; variant 2's split of the rest into Medium and Note is the better labelling. The other advocate's criticism of variant 1's flat "MINOR" labels is fair and I accept it.

**A-001 (Task 3 findings assume Task 3 is approved).** HOLD (qualify). I accept the other advocate's extra plan lines: dropping Task 3 would touch plan lines 15, 115, 119, 137 and 144, not one task only.

**A-002 (the repair of C-001 is safe).** CHANGE from "qualify" to plain agreement that it is safe, with the same follow-on edits listed under C-001. I checked again: the constant at tests line 173 is read only at lines 193, 896 and 956, all inside tests that are replaced or removed.

## Grade tests

### a. C-003: should it be Blocking?

**Strongest case for Blocking.** Plan line 100 is an acceptance check: the saved run must show "the two keep tests failing". Plan lines 93-94 describe the settings only as holding `legacy-tool@ironclaude`. Built literally, no shipped pinned plugin is on, installer line 509 skips the catalog write, the on-disk file is left alone, and both keep tests pass on today's code. The required red run does not exist.

**Why it stays Medium.** The check can be met without changing any plan text. Lines 93-95 list what the fixture holds; they do not say the settings hold nothing else. Turning `ponytail@ironclaude` on (with its install records) fits the description, and then both keep tests fail on today's code, because installer line 513 overwrites the file with the shipped catalog. The plan also forces the builder to notice: with the bare fixture, the test of plan line 95 ("the file equals the shipped catalog") fails even after the edit, so plan line 101 ("every test passes") cannot be met until a shipped plugin is turned on. Adding one sentence about the fixture changes no decision, behaviour, check or number.

**Decision: Medium** (plan lines 91-95; checked by lines 100-101). The sentence worth adding: every Task 3 fixture turns on a shipped pinned plugin and has its install record and the registered marketplace.

### b. C-002: a check that cannot pass, or wording a builder reads through?

**Strongest case against Blocking.** The intent of plan line 76 is "the rename list is still used", and plan line 77 proves that by behaviour. "Two places" points at the two lines of the rename (274 and 276). A sensible builder ticks it.

**Why it stays Blocking.** Line 76 says what the saved search output must show: `_RENAMED_PLUGINS` "still read at the two places in `apply_settings_defaults`". A search for that name after the edit shows installer line 51 (the definition, outside the function), line 274 (the one read inside it) and tests line 168. Line 276 does not contain the name. Whoever compares the output with the check must either record it as not met or pretend a second read exists. The grading rule says a wrong number used in an acceptance check blocks even when nothing else changes. The repair is small ("at its one read in `apply_settings_defaults`", and line 69 with it), but the size of the repair does not set the grade.

**Decision: Blocking** (plan line 76, with line 69).

### c. E-1: does the unstated consequence change a named decision?

The consequence: after Task 3, a later release can no longer withdraw a pinned plugin by dropping its catalog entry, because every user's settings hold the key.

**Strongest case for Blocking.** Plan line 21 is the whole text the coordinator approves. It gives the reason for keeping the entry and not the price. These plugins run code with the user's permissions (guide line 509 says this of Ponytail), so losing one way to withdraw a bad pin is more than a detail, and the coordinator might decide differently.

**Why it stays Medium.** Writing the consequence into line 21 changes no decision, behaviour, check or number in the plan. Whether the coordinator's answer would change is not known and nothing suggests it would. No withdrawal of another pin is planned. A release can still replace a bad pin by shipping the same name at a new commit, since the shipped entry wins (plan line 89). Nothing is lost or exposed by following the plan.

**Decision: Medium** (plan lines 21 and 89). The consequence should still be put in front of the coordinator with the approval request.

### d. C-006: Medium or Note?

**Strongest case for Note or less.** After Task 2 no code path can name a held entry: the install messages are built from wanted and failed plugins only, a held entry is never wanted, and `apply_settings_defaults` lists only keys it added. Plan line 78 is a check that pins all three install messages with nothing appended, and the existing test at tests line 866 already asserts one of them word for word.

**Why Medium.** A Note is a fault of form only. A missing assertion for half of a source acceptance check ("says nothing false about it", source.md line 22) is a gap in substance, however small. It never blocks.

**Decision: Medium, low end** (plan lines 43 and 78).

## Missed by both

Two small faults that neither Round 1 text raised:

1. **Plan line 124 says what to count in a way that does not give the plan's own total.** It asks for "top-level keys without the catalog, `env` names, `modelSettings` models, plugins, marketplaces". The defaults file has 14 top-level keys besides the catalog (10 plain settings plus `env`, `modelSettings`, `enabledPlugins` and `extraKnownMarketplaces`; defaults lines 2-52). Added up literally that is 14 + 3 + 5 + 8 + 1 = 31, not 27. Guide line 666 counts only the 10 plain settings. The number the guide must say is right, so this is a **Note**: line 124 should say "plain top-level keys".
2. **The installer's own description at the top of the file goes stale.** Installer lines 17-20 say the written catalog is the defaults' catalog and "each entry pins a commit, so a plugin changes only when a release changes the pin". After Task 3 the file can also hold kept entries that are not in the defaults, including hand-added ones that need not be pinned. No task says to update these lines, although the file is in scope (plan line 19). **Note.**

Checked and found sound (so no finding):

- **Plan Task 2 line numbers.** Installer 53, 274, 276, 486-504, 555, 591 and 593 are exactly what the plan says.
- **Plan Task 1 line numbers.** Tests 157-159, 173, 178, 341, 357, 778, 793-802, 870 and 905 are exact. Defaults line 41 and lines 80-90 are exact.
- **Other quoted lines.** Guide 451-490, 509-523, 666, 690 and 695; CHANGELOG.md 42-48 and 44-46; installer 513, 529-531 and 714.
- **Plan line 117, "27 entries, of them 8 plugins".** Correct and checkable: 10 plain settings, 3 `env` names, 5 `modelSettings` models, 8 plugins after Task 1, 1 marketplace. Guide line 666 says 28 and 9, which matches the file today.
- **Plan line 76, "no hit left".** `both_on`, `pinned_ua` and `old_ua` occur only in installer lines 489-593 (searched the repository without `.dev`, `.claude-audit`, `.git`, `.venv` and caches; the only other match is the code-index database file).
- **Plan line 140, the closing search.** The hyphen spelling in CHANGELOG.md is only on lines 42 and 44-46, all retitled or removed by plan line 136. In the guide it is only on lines 451-487, 690 and 695, all covered by Task 4. The other hits are release test records under docs/testing/ and the three code files the tasks change.
- **Files the plan does not name.** PROJECT_INDEX.md and tests/unit/test_cli_install.py name the defaults file only, not the plugin. No other file under src, scripts, docker or .github reads the default plugin list.
- **Tests that could break.** I read tests lines 989-1301: none depends on the third pinned plugin. With Task 3, the existing test where the catalog folder is a plain file (tests line 1239) still works as long as an unreadable catalog gives no kept entry, which plan line 89 requires. Three other test files read CHANGELOG.md (tests/docs/test_post_release_docs.py, tests/commands/test_worktrees_command.py, tests/pr_submit/test_conflict_sync_protocol.py) and look for other entries.
- **Plan line 104, format check.** Both Python files pass `ruff format --check` and `ruff check` today (ruff 0.17.7 from the system path; the repository's wrapper script was not used).

Not checked: whether `make lint` (required by plan line 143; it also runs an architecture check) and `make verify-sync` pass today; how Claude Code treats a plugin its marketplace no longer lists (plan line 21).

## Final grades

**Blocking (2)**

1. C-001: Task 1 keeps a test that must fail once the plugin leaves the defaults, yet requires every test to pass. Plan lines 45 and 53.
2. C-002: Task 2's check expects two reads of the rename list inside `apply_settings_defaults`; there is one. Plan line 76 (and line 69).

**Medium (5)**

3. C-003: the Task 3 fixtures do not say a shipped pinned plugin must be on. Plan lines 91-95.
4. C-004: "deleting the key makes the next install drop the kept entry" is untrue when Ponytail and TypeSafe are both off or `claude` is missing. Plan line 115.
5. C-005: Task 1 saves no search for the underscore names it removes. Plan line 37 against line 23.
6. C-006: no test reads the installer's message for a held entry. Plan lines 43 and 78.
7. E-1: the coordinator is not told that a release can no longer withdraw a pin by dropping it. Plan lines 21 and 89.

**Note (4)**

8. C-008: the plan widens the source's "released changelog lines" without saying so. Plan line 140.
9. E-6: "changed tests must fail first" is not true of the guard tests, which pass before the edit by design. Plan line 24.
10. The list of things to count does not add up to 27 as worded. Plan line 124.
11. The installer's top description of the catalog goes stale after Task 3 and no task updates it. Plan line 89.

**Not plan defects:** S-001, C-007, X-001, and the extra points E-2 (no message about two copies), E-3 (entry kept for `false`), E-4 (other spellings in other files) and E-5 (the `Lum1104` assertion that stays).
