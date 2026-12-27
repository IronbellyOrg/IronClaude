# Round 2: advocate for variant 2

Short names (all under `/home/coder/workspaces/worktrees/IronClaude/issue-1766`): "plan" and "source" are the plan file and `source.md` in `.dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/`; "installer" is `src/superclaude/cli/install_user_setup.py`; "tests" is `tests/cli/test_install_user_setup.py`; "defaults" is `src/superclaude/cli/user_settings_defaults.json`; "guide" is `docs/getting-started/installation.md`. No test or installer was run and git was not used. The only programs run on the code were `ruff check --no-cache` and `ruff format --check --no-cache` (the style checker, read-only).

## Positions

**S-001 (card layout).** HOLD. A matter of form, not a plan defect. The other advocate and I agree.

**C-001 (the kept two-copies test cannot pass after Task 1).** HOLD, Blocking (plan lines 45 and 53). The moved removal also moves the name search of plan line 65 and changes lines 71 and 76, as both texts now say.

**C-002 (wrong read count in Task 2's check).** CONCEDE that my card missed it. HOLD, Blocking (plan line 76, with line 69).

**C-003 (the two "keep" tests can pass before the edit).** HOLD, Medium.

**C-004 (the guide sentence about dropping the kept entry is not always true).** CONCEDE that my card missed it. HOLD, Medium (installer lines 451-452 and 509).

**C-005 (Task 1 saves no search for the underscore names it removes).** CONCEDE both the miss and the other advocate's correction of my Round 1 claim about plan line 140: lines 52 and 102 search the shorter word `understand` in the three code files, so no comparable blind spot remains there. One saved search per removed name (plan line 23) is the better repair. Medium stands.

**C-006 (no test reads the installer's message).** CONCEDE that my card missed it. HOLD, Medium, but my Round 1 reason "there is only code reading" was wrong: see grade test d.

**C-007 (the review's own coverage table lacks a row).** CONCEDE, as in Round 1. The criticism that my card's finding is about the review record and not the plan is right.

**C-008 (changelog check against the required new entry).** CHANGE from Note to no plan defect. Source line 16 demands the entry and plan line 140 names it as an allowed hit, so there is no plan text to correct. My card's "literal source compliance is impossible" is about the source's wording, not the plan.

**X-001 (number of blockers and labels).** CONCEDE the count: two blockers, not the one my card reported. HOLD that splitting the rest into Medium and Note is the better labelling.

**A-001 (Task 3 findings assume Task 3 is approved).** CHANGE: still qualified, and I accept that plan line 15 ("keeps loading") must be added to the lines I listed (115, 119, 137, 144).

**A-002 (the repair of C-001 is safe).** HOLD. The other advocate now agrees. The constant at tests line 173 is read only at lines 193, 896 and 956.

## Grade tests

### a. C-003: keep-test fixtures

**Strongest argument against "Medium".** The other advocate's way out needs the builder to add something the plan never says. Plan lines 91-95 spell out the fixture (the made-up id, the on-disk catalog, the settings value), and built from that, both keep tests pass on today's code, so the check of plan line 100 ("shows the two keep tests failing") fails.

**Decision: Medium** (plan lines 91-95). The plan lists what the fixture holds, not that it holds nothing else, so line 100 can be met with no change to the plan. A bare fixture cannot slip through: the tests of lines 95 and 96 then fail even after the edit (nothing is wanted, so installer line 509 skips the write), which breaks line 101. Correcting the text adds setup detail and changes no decision, behaviour, check or number.

### b. C-002: "two places"

**Strongest argument against "Blocking".** Nothing a builder does depends on the count. Plan line 77 proves the rename still works, and changing "two" to "one" changes no line of code.

**Decision: Blocking** (plan line 76, with line 69). The rule names acceptance checks and quoted numbers. This check says what a saved search must show, and it cannot show it: inside `apply_settings_defaults` the name `_RENAMED_PLUGINS` stands only on installer line 274. Line 276 reads `current.get(old_id)`. A reviewer comparing output with the check must mark it unmet. The one-word repair does not lower the grade.

### c. E-1: a release can no longer withdraw a pin by dropping it

**Strongest argument against "Medium".** Plan line 21 is the named decision put up for approval, and it leaves out what is given up. The loss is also larger than the other advocate says. Their fallback, "A release can still replace a bad pin by shipping the same name at a new commit", works only while the plugin stays a default. The installer updates only names in `wanted`, which comes from the defaults' `enabledPlugins` (installer line 460; `stale` at lines 478-485; update commands at lines 550-553). For a plugin dropped from the defaults, a replacement catalog entry is written but the installer never updates the installed copy. The second fallback, deleting the key, is subject to C-004.

**Decision: Medium** (plan lines 21 and 89). Writing the consequence into line 21 changes no decision, behaviour, check or number. Following this plan loses and exposes nothing: the one entry it keeps today is the same pinned commit, and a user can still set the key to `false`. A later release that must retire a bad pin can keep it as a default at a safe commit or ship removal code. The approval request should say so. Related fact: line 89 has no "is it installed" condition, so the entry is kept even where the key is set and no copy exists.

### d. C-006: no test reads the message for a held entry

**Strongest argument against "Medium".** Both Round 1 texts said half of source check 2 rests on reading code. That overstates it. Plan line 78 is an acceptance check that fixes all three `install_plugins` messages with nothing appended, plan line 76 saves a search showing the advice code is gone, and `apply_settings_defaults` names only keys it added (installer lines 277 and 304), so a held key cannot be named. What is left is an optional extra assertion, which points to Note.

**Decision: Medium, the weakest one** (plan lines 43 and 78). Source line 22 is covered for this release, but no test would catch a message about a held entry added later. A missing test assertion is not wording or form, so it is not a Note.

## Missed by both

### The other advocate's items

1. **Plan line 124 counting recipe does not add to 27: CONFIRMED.** Defaults has 14 top-level keys besides the catalog (10 plain ones on lines 2-11, then `env` line 12, `modelSettings` line 17, `enabledPlugins` line 34, `extraKnownMarketplaces` line 45), so 14+3+5+8+1 = 31. It stays a Note and not a literal-reading blocker like C-002: no number is quoted, and "top-level keys" is the guide's own term for the 10 plain ones (guide line 666).
2. **Installer description goes stale after Task 3: CONFIRMED.** Installer lines 17-20 say the written catalog is the defaults' catalog and every entry pins a commit. Plan lines 89 and 119 add kept entries; no task edits these lines. Note.
3. **Task 2 line numbers: CONFIRMED.** Installer line 53 (the map entry), 274, 276, 486-504 (comment and block), 555, 591, 593.
4. **Task 1 line numbers: CONFIRMED.** Tests lines 157-159, 173, 178, 341, 357, 778, 793-802, 870, 905; defaults line 41 and lines 80-90.
5. **Other quoted lines: CONFIRMED.** Guide 451-490, 509-523, 666, 690, 695; CHANGELOG.md 42-48 with the plugin bullets on 44-46; installer 513, 529-531, 714.
6. **"27 entries, of them 8 plugins": CONFIRMED.** 10+3+5+8+1 = 27. Guide line 666 says 28 and 9 today, matching defaults lines 35-43 (nine plugins).
7. **`both_on`, `pinned_ua`, `old_ua` only in installer lines 489-593: CONFIRMED** by a search outside `.dev` and `.claude-audit`. The removed test name appears only at tests line 905.
8. **Closing search of plan line 140: CONFIRMED.** Hyphen hits in CHANGELOG.md are lines 42 and 44-46; in the guide, lines 451-487, 690 and 695.
9. **Files the plan does not name: CONFIRMED.** PROJECT_INDEX.md line 83 and tests/unit/test_cli_install.py line 92 name the defaults file only.
10. **Tests that could break: CONFIRMED.** Tests lines 989-1301 use Ponytail, TypeSafe and Playwright only. In the test at line 1239 the catalog folder is a plain file, so reading under it fails and yields no kept entry. CHANGELOG.md is read by tests/docs/test_post_release_docs.py line 20, tests/commands/test_worktrees_command.py line 282 and tests/pr_submit/test_conflict_sync_protocol.py line 115, each for other entries.
11. **Format check: CONFIRMED.** ruff 0.17.7: "All checks passed!" and "2 files already formatted".

### Still missed

**N-1. The part 03 pin test is left out of the evidence for the pin.** Source line 24 says the browser download pin is unchanged, "shown by their tests". Plan line 142 runs `-k "odd_orca_output or playwright_browser"`. That does not match `test_playwright_installer_is_version_pinned` (tests line 1418), the test that asserts the download names one fixed version. Part 03 added it for that purpose (`.dev/tasks/done/TASK-WF-plan03PinnedPlug-20261225-195735/TASK-WF-plan03PinnedPlug-20261225-195735.md` line 73). Plan line 22 also omits it. The selected test `test_playwright_browser_installs_chromium_when_none` builds its expected value from `_PLAYWRIGHT_VERSION` (tests line 1407), so it would pass even if the value were `latest`. Medium, not Blocking: plan line 141 runs the whole file, so the pin test must still pass, and line 142's diff check shows the pin line unchanged. Repair: add `or version_pinned` to the filter and name the test on line 22.

Also checked, no finding: no file under `tests/` reads the installation guide, and no other file outside `.dev`, `.claude-audit` and `.claude` states the old plugin counts.

Not checked: `make lint` and `make verify-sync`; how Claude Code treats a plugin its marketplace no longer lists (plan line 21); whether the Coder project's upstream monitor (named in the comment at tests line 157) watches this plugin.

## Final grades

**Blocking (2)**

1. C-001: Task 1 keeps a test that must fail once the plugin leaves the defaults, and requires every test to pass. Plan lines 45 and 53.
2. C-002: Task 2's check expects two reads of the rename list inside `apply_settings_defaults`; there is one. Plan line 76 (and line 69).

**Medium (6)**

3. C-003: the Task 3 fixtures do not say a shipped pinned plugin must be on, with its install record. Plan lines 91-95.
4. C-004: the planned guide sentence is untrue when Ponytail and TypeSafe are both off or `claude` is missing. Plan line 115.
5. C-005: Task 1 saves no search for the underscore names it removes. Plan line 37 against line 23.
6. C-006: no test reads the installer's message for a held entry. Plan lines 43 and 78.
7. E-1: the approver is not told that dropping a catalog entry no longer withdraws a pin. Plan lines 21 and 89.
8. N-1: the evidence run for the browser download pin leaves out the version pin test. Plan line 142 (and line 22).

**Note (3)**

9. E-6: "changed tests must fail first" is not true of the guard tests, which pass before the edit by design. Plan line 24.
10. The counting recipe is loose and literally adds to 31, not 27. Plan line 124.
11. The installer's description of the catalog goes stale and no task updates it. Plan line 89.

**Not plan defects:** S-001, C-007, C-008, X-001, E-2 (no message about two copies), E-3 (entry kept for `false`), E-4 (other spellings in other files), E-5 (the `Lum1104` assertion that stays).
