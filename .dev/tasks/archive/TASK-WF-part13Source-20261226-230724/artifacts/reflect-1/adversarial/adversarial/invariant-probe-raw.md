# Invariant probe (Round 2.5), raw

ID: INV-001
CATEGORY: state_variables
ASSUMPTION: The kept catalog entry survives for as long as the user's settings name the plugin.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: src/superclaude/cli/install_user_setup.py lines 409-424 read a missing or invalid catalog file as empty and rewrite it with no backup. So a deleted or damaged file loses the kept entry for good while the settings still name it, which the planned guide sentence "stays while your settings name it" (plan line 115) does not say.

ID: INV-002
CATEGORY: state_variables
ASSUMPTION: Nothing left between Task 1 and Task 2 (the dead rename-map entry and the untested two-copies advice block) does harm.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: src/superclaude/cli/install_user_setup.py lines 262-276 look the map up only for shipped default ids, and line 490 indexes the map directly. Task 2 (plan lines 69-70) removes line 53 and the block at lines 486-504 together, so no lookup error is left behind.

ID: INV-003
CATEGORY: guard_conditions
ASSUMPTION: The guards at installer lines 450-452, 460 and 509 are read correctly by the grades for the fixture gap and the guide sentence.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: src/superclaude/cli/install_user_setup.py lines 451-452 return early without `claude`, line 460 builds the wanted list from shipped defaults only, and line 509 writes the catalog only when a shipped pinned plugin is wanted. Unreadable settings give an empty wanted list (lines 457-460), so the kept entry is not dropped then either.

ID: INV-004
CATEGORY: guard_conditions
ASSUMPTION: A later release can still replace a bad pin of a plugin dropped from the defaults by shipping a catalog entry of the same name.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Plan line 41 adds a test that requires shipped catalog entries and `ironclaude` default ids to match in both directions, so a catalog entry without a default is not allowed. With installer lines 460 and 478-485 (no update for a plugin outside the defaults), variant 1's fallback does not work; the Medium grade for the lost withdrawal stands, but the approval text should not offer that fallback.

ID: INV-005
CATEGORY: guard_conditions
ASSUMPTION: Reading only the user's `settings.json` is enough to protect every copy a user has.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Plan line 89 keeps an entry only when the user-level settings hold the key, and installer lines 465-466 note that project-level copies exist; a copy switched on only in a project's settings loses its catalog entry. The group affected is very small, because only unreleased builds shipped the pinned id (plan line 136) and those builds write the user-level key.

ID: INV-006
CATEGORY: count_divergence
ASSUMPTION: The defaults file after Task 1 holds 27 entries and 8 plugins, while the counting recipe of plan line 124 read literally gives 31.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: src/superclaude/cli/user_settings_defaults.json lines 2-52 give 10 plain keys, 3 env names, 5 model names, 9 plugins today and 1 marketplace (27 after Task 1); counting all 14 top-level keys besides the catalog gives 31. docs/getting-started/installation.md line 666 says "10 top-level keys" and 28.

ID: INV-007
CATEGORY: count_divergence
ASSUMPTION: The rename map is read once inside `apply_settings_defaults`, not twice.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: A text search outside `.dev`, `.claude-audit` and `.claude` finds `_RENAMED_PLUGINS` only at src/superclaude/cli/install_user_setup.py lines 51, 274 and 490 and at tests/cli/test_install_user_setup.py line 168. The Blocking grade for plan line 76 holds.

ID: INV-008
CATEGORY: count_divergence
ASSUMPTION: The repair for the missing name searches in Task 1 covers one constant and three test functions.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Once the two-copies test removal moves into Task 1, Task 1 replaces or removes four test functions (tests/cli/test_install_user_setup.py lines 178, 357, 870, 905) plus the constant at line 173. Both Round 2 texts already move the search of plan line 65 for the fourth name into Task 1, so the total comes out right.

ID: INV-009
CATEGORY: collection_boundaries
ASSUMPTION: Task 3's behaviour and tests cover every empty or odd input.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Plan line 89 covers a missing, unreadable or non-object catalog file, and installer lines 458-459 turn a missing or non-object `enabledPlugins` into an empty map (nothing wanted, no write). The tests of plan lines 93-97 do not exercise an invalid JSON file, a non-object file or a non-object `enabledPlugins`; a missing file is covered only by the fresh-home test (plan line 42).

ID: INV-010
CATEGORY: collection_boundaries
ASSUMPTION: Copying on-disk entries forward cannot leave the catalog in a bad state.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Plan line 89 has no de-duplication and no check beyond a text name, so two entries of the same kept name, or one with no `source`, are carried forward on every run; today the next run rewrites the file from the shipped catalog (installer line 513, guide line 515). This needs a hand edit of the file, and whether Claude Code rejects such a catalog was not checked.

ID: INV-011
CATEGORY: interaction_effects
ASSUMPTION: Moving the two-copies test removal into Task 1 breaks no other test and no other check.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The constant at tests/cli/test_install_user_setup.py line 173 is read only at lines 193, 896 and 956, and Task 2's "removed test name has no hit left" (plan line 76) stays true. The assertion at test line 952 would also fail after Task 1 (nothing is wanted, so no command can fail), which the same repair removes.

ID: INV-012
CATEGORY: interaction_effects
ASSUMPTION: Turning on a shipped plugin in the Task 3 fixtures (the repair of the fixture gap) does not clash with the "names no plugin" rules or with the red run.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Plan lines 26 and 102 are about the dropped plugin and the new product code, and plan line 96 already names `ponytail` in a test. With the install record and registered marketplace added, the run after the edit writes identical content and runs no command (installer lines 529-531), while the run before the edit still drops the `legacy-tool` entry, so the required failing run remains.

ID: INV-013
CATEGORY: sufficiency_challenge
ASSUMPTION: Medium, not Blocking, is enough for the Task 3 fixture gap although plan line 100 is an acceptance check.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Plan lines 93-95 do not say the settings hold nothing else, and with a bare fixture the tests of lines 95-96 fail even after the edit, so line 101 forces the fix without changing any plan check. The existing assertion at tests/cli/test_install_user_setup.py line 354 also fails if a builder instead makes the catalog write unconditional.

ID: INV-014
CATEGORY: sufficiency_challenge
ASSUMPTION: The version pin test really is missed by the filter of plan line 142, and Medium is the right grade.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The name `test_playwright_installer_is_version_pinned` (tests line 1418) contains neither `odd_orca_output` nor `playwright_browser`, and the selected test at line 1407 builds its expectation from the constant. Plan line 141 still runs the whole file, so no outcome changes; the diff check of line 142 also omits `_install_chromium`, where the version is used (installer line 632), which the same pin test covers.

ID: INV-015
CATEGORY: sufficiency_challenge
ASSUMPTION: Source lines 9 and 22 are met by the plan, and it is clear how much of that depends on Task 3.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Source line 22 is about the settings entry, which installer lines 271-277 preserve with or without Task 3 because they only add missing keys. Task 3 serves source line 9 and the "keeps loading" goal (plan line 15), which rests on the unverified documentation claim of plan line 21, as both texts say under the shared assumption about Task 3.

ID: INV-016
CATEGORY: sufficiency_challenge
ASSUMPTION: Nothing the source requires (source lines 13-17 and 21-25) is missing in substance, and the closing search can pass.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Plan Tasks 1, 2, 4 and 5 and plan lines 137 and 144 cover the five deliverables and five checks, with the incomplete name searches of Task 1 already recorded. A search including hidden files, outside `.dev` and `.claude-audit`, finds the name only in CHANGELOG.md (lines 42-46, all retitled or removed), the guide, the three code files and `docs/testing/`.


