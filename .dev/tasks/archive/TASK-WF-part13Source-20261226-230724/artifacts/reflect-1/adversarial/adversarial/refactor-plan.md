# Refactoring Plan: merged verdict for the review of the plan of issue 1766, part 13

## Overview

- Base variant: reviewer-1-card (persona analyzer), `variant-1-original.md`
- Incorporated variant: reviewer-2-card (persona qa), `variant-2-original.md`
- Planned changes: 12 (2 blocking findings, 6 Medium, 4 Notes). Rejected: 6. Overall risk: Low (the output is a merged list of findings; nothing is executed)
- Output: `merged-verdict.yaml` in this folder, in the shape of the merged verdict of the part 05 review: `.dev/tasks/archive/TASK-WF-part05Source-20261226-102847/artifacts/reflect-1/adversarial/adversarial/merged-verdict.yaml`
- "Plan" below means `.dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/TASK-WF-part13Source-20261226-230724.md`; "source" means `.dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/source.md`; "installer" means `src/superclaude/cli/install_user_setup.py`; "test file" means `tests/cli/test_install_user_setup.py`.
- Verdict of the merged list: FAIL (two blocking findings, six Medium, four Notes). Convergence 0.92 on grades (11 of 12 diff points with the same answer from both advocates; both name the same two blocking findings).
- Nobody ran a test or the installer: every pass and fail prediction in the fixes below comes from reading the code.
- Every plan line number below is a line of the reviewed plan as it is now. In a `recommended_fix`, text between `>>>` and `<<<` is the exact text to put into the plan.
- Open decision that is not a finding: Task 3 itself (plan line 21) waits for the coordinator's answer. The findings M1, M2 and M5 apply only if Task 3 stays; B1, B2, M3, M4 and M6 apply either way.

## Planned Changes

### Change 1: keep base F1 (Task 1 keeps a test that must fail, yet requires every test to pass), merged with reviewer-2-card F1. Finding id B1

- Source: base F1 and reviewer-2-card F1 (the same finding; reviewer-2-card adds the removed constant).
- Grade after the debate: Blocking (Decision). Affected check: the acceptance criterion at plan line 53 (every test passes after Task 1), against the decision at plan line 45. `blocking_flag_correct: true`.
- Claim: "Plan line 45 leaves `test_both_copies_on_prints_how_to_remove_the_unpinned_one` untouched in Task 1, and plan line 53 requires every test of the file to pass after Task 1. With the plugin out of the defaults the advice line is printed although the pinned copy is recorded at another commit, so the assertion at test file line 944 fails; the test also reads the constant `UNDERSTAND_ANYTHING_SHA` at test file line 956, which plan line 41 removes."
- Citations: plan 41-45; plan 53; test file 942-956; installer 460; installer 478-497.
- Rationale: C-001 (97%), raised by both cards; blind calibration 0.97 for each. Both advocates in both rounds: Blocking. Round 2, both: moving the removal into Task 1 also moves the name search of plan line 65 there (plan line 23 requires the search before the removal) and changes plan lines 71 and 76. The fault-finder checked that the repair breaks no other test (INV-011) and that the untested advice block causes no error until Task 2 removes it (INV-002).
- recommended_fix:
  - Plan line 37: append >>> Save in the same file, before any edit, `git grep -n -F 'test_both_copies_on_prints_how_to_remove_the_unpinned_one' -- . ':!.dev' ':!.claude-audit'`.<<<
  - Plan line 45 becomes: >>>- Remove `test_both_copies_on_prints_how_to_remove_the_unpinned_one` (line 905) in this task: once the plugin is out of the defaults its assertion that no advice is printed fails, and it reads the constant removed above. The installer code it tested is removed in Task 2.<<<
  - Plan line 65: replace "the same for `pinned_ua`, `old_ua`, `_RENAMED_PLUGINS` and `test_both_copies_on_prints_how_to_remove_the_unpinned_one`." with >>>the same for `pinned_ua`, `old_ua` and `_RENAMED_PLUGINS`.<<<
  - Plan line 71: delete the bullet (the test is removed in Task 1).
  - Plan line 76: replace "holds the five search outputs made before the edit, and ./artifacts/t2-refs-after.md shows that `both_on`, `pinned_ua`, `old_ua` and the removed test name have no hit left," with >>>holds the four search outputs made before the edit, and ./artifacts/t2-refs-after.md shows that `both_on`, `pinned_ua` and `old_ua` have no hit left,<<<
- Risk: Low.

### Change 2: keep base F2 (Task 2's check counts two reads of the rename list where the code has one) as blocking. Finding id B2

- Source: base F2. Not raised by reviewer-2-card; conceded by its advocate.
- Grade after the debate: Blocking (Decision). Affected check: the acceptance criterion at plan line 76 (a quoted number in a check of saved search output). `blocking_flag_correct: true`.
- Claim: "Plan line 76 requires the saved search to show `_RENAMED_PLUGINS` still read at the two places in `apply_settings_defaults`, and plan line 69 says lines 274 and 276 read the map. Inside `apply_settings_defaults` only installer line 274 reads it; line 276 reads `current.get(old_id)`. The name stands in the installer at lines 51, 274 and 490 only, and line 490 is removed by Task 2, so the saved search cannot show two reads."
- Citations: plan 69; plan 76; installer 51; installer 274-276; installer 490.
- Rationale: C-002 (95%); blind calibration 0.90. Both advocates in both rounds: Blocking; tested in Round 2 against the reading "wording a builder reads through" and kept, because the check says what a saved search must show and it cannot show it. The fault-finder recounted (INV-007).
- recommended_fix:
  - Plan line 69: replace "The map keeps its `ponytail` entry, and lines 274 and 276 that read the map stay." with >>>The map keeps its `ponytail` entry, and line 274, the one place in `apply_settings_defaults` that reads the map, stays.<<<
  - Plan line 76: replace "that `_RENAMED_PLUGINS` is still read at the two places in `apply_settings_defaults` and by `test_defaults_ship_typesafe_pinned`." with >>>that `_RENAMED_PLUGINS` is still read at its one place in `apply_settings_defaults` (line 274 before the edit) and by `test_defaults_ship_typesafe_pinned`.<<<
- Risk: Low.

### Change 3: keep base F3 (the start state of the Task 3 tests), merged with reviewer-2-card F2, with probe item INV-009 in the fix. Finding id M1

- Source: base F3 and reviewer-2-card F2 (the same finding; the base card adds the install records).
- Grade after the debate: Medium (label of reviewer-2-card; the base card said MINOR). `blocking_flag_correct: true` for both cards (neither marked it blocking).
- Claim: "Plan lines 91 to 97 do not say that the Task 3 tests switch on a shipped pinned plugin. The installer writes the catalog only when one is wanted (installer line 509), so with only `legacy-tool@ironclaude` in the settings the two keep tests of plan lines 93 and 94 pass before the edit, against plan line 100, and a second run that runs no command (plan line 93) also needs the install record and the registered marketplace."
- Citations: plan 91-97; plan 100-101; installer 509-513; installer 525-531; test file 968-986.
- Rationale: C-003 (90%); blind calibration 0.95 and 0.90. Tested for Blocking in Round 2 by both advocates and by the fault-finder (INV-013): plan lines 93 to 95 do not say the settings hold nothing else, so plan line 100 can be met without changing a check, and with a bare setup the tests of plan lines 95 and 96 fail after the edit, which plan line 101 catches. INV-012: switching on `ponytail@ironclaude` clashes with no rule (plan line 96 already names it). INV-009: no test exercises a catalog file that is not valid JSON or not an object.
- recommended_fix:
  - Plan line 91 becomes: >>>Write the tests first; all use a temporary home, a fake `claude` and the made-up id `legacy-tool@ironclaude`. Every one of them also switches on `ponytail@ironclaude` and writes its install record and the registered marketplace, as the helper `_pinned_home` does, so that the installer rewrites the catalog and a second run has nothing to install:<<<
  - Plan line 97: append >>> The same holds for an on-disk catalog file that is not valid JSON and for one whose top level is a list.<<<
- Risk: Low.

### Change 4: keep base F4 (the guide sentence on dropping the kept entry is not always true). Finding id M2

- Source: base F4. Not raised by reviewer-2-card; conceded by its advocate.
- Grade after the debate: Medium. `blocking_flag_correct: true`.
- Claim: "Plan line 115 has the guide say that deleting the `understand-anything@ironclaude` key from `enabledPlugins` makes the next install drop the kept catalog entry. The catalog is rewritten only when a shipped pinned plugin is wanted (installer line 509) and the plugin step returns early when the `claude` program is not found (installer lines 451-452), so in both cases the entry stays."
- Citations: plan 115; installer 451-452; installer 509.
- Rationale: C-004 (90%); blind calibration 0.93. Both advocates: Medium; no acceptance check reads the sentence (plan lines 122-125) and a leftover entry that no settings key names installs nothing.
- recommended_fix:
  - Plan line 115: replace "It also says that deleting the `understand-anything@ironclaude` key from `enabledPlugins` makes the next install drop the kept catalog entry." with >>>It also says that once the `understand-anything@ironclaude` key is deleted from `enabledPlugins`, the next install that rewrites the catalog drops the kept entry, and that the catalog is rewritten only when Ponytail or TypeSafe is switched on and the `claude` program is found.<<<
- Risk: Low.

### Change 5: keep base F5 (Task 1 saves no search for the underscore names it removes), with the repair changed. Finding id M3

- Source: base F5. Not raised by reviewer-2-card; conceded by its advocate.
- Grade after the debate: Medium. `blocking_flag_correct: true`.
- Claim: "Plan line 23 requires a saved reference search for the name of each removed line, function or test. Task 1 removes the constant `UNDERSTAND_ANYTHING_SHA` and three tests and saves only the search of plan line 37, the fixed text `understand-anything`, which cannot match any of those underscore names."
- Citations: plan 23; plan 37; plan 41-44; test file 173-193.
- Rationale: C-005 (90%); blind calibration 0.90. The base card's repair pattern `understand[-_]anything` finds nothing with the fixed-text option of plan lines 23 and 37 (conceded by its advocate in Round 2); the repair is one saved search per removed name, as Task 2 does at plan line 65. The closing search of plan line 140 needs no change: plan lines 52 and 102 search `understand` in the three code files.
- recommended_fix:
  - Plan line 37: append >>> Save there as well, each as its own section, the same search with `-F` and without `-i` for each name this task removes: `UNDERSTAND_ANYTHING_SHA`, `test_defaults_ship_understand_anything_pinned`, `test_understand_anything_opt_out_survives_the_move` and `test_plugins_move_understand_anything_to_its_pin`.<<<
- Risk: Low.

### Change 6: keep base F6 (no test reads the installer's message for a held entry). Finding id M4

- Source: base F6. Not raised by reviewer-2-card; conceded by its advocate.
- Grade after the debate: Medium, the weakest (blind calibration 0.45). `blocking_flag_correct: true`.
- Claim: "Source line 22 asks that an install over settings that already hold the entry leaves it as it is and says nothing false about it. The tests of plan lines 43 and 93 check values, files and commands and never the text the installer returns, so a later message about a held entry would pass them."
- Citations: source 22; plan 43; plan 78; plan 93.
- Rationale: C-006 (80%). Both advocates in Round 2: Medium at the low end. For this change the behaviour is right by construction (plan line 78 fixes the three texts of `install_plugins`, and no code path names an id the defaults do not ship); what is missing is a test that would catch a later message.
- recommended_fix:
  - Plan line 43: append >>> The texts that `apply_settings_defaults` and `install_plugins` return do not hold `legacy-tool`.<<<
- Risk: Low.

### Change 7: add the debate's point E-1 (what Task 3 gives up is not in the text the coordinator approves), with probe items INV-001, INV-004, INV-005 and INV-010 in the fix. Finding id M5

- Source: the cut-off first reply of reviewer 1 (`reviewer-briefs/raw-records.md`, not a card), taken into the debate as extra point E-1. Raised by neither card.
- Grade after the debate: Medium (both advocates in both rounds; tested for Blocking in Round 2).
- Claim: "Plan line 89 keeps an on-disk catalog entry while the user's settings hold its key, and the installer adds the key of every shipped default (installer lines 271-277). So once a release has shipped a pinned plugin, a later release can no longer withdraw it by dropping its catalog entry: the entry stays, at the old commit, with every user who has the key. Plan line 21, the text the coordinator approves, gives the reason for keeping the entry and not this consequence."
- Citations: plan 21; plan 89; plan 41; installer 271-277; installer 460; installer 478-485.
- Rationale: E-1; both advocates: Medium, because stating the consequence changes no behaviour, check or number of the plan, and following the plan loses nothing today (the one entry kept is the same pinned commit). INV-004: the fallback "ship the same name at a new commit" named in Round 2 does not work for a plugin dropped from the defaults, because plan line 41 requires catalog entries and default ids to match and the installer updates only wanted plugins; the text below does not offer it. INV-001, INV-005 and INV-010 (all LOW) are limits of the kept entry and go into the same sentence.
- recommended_fix:
  - Plan line 21: append >>> What this gives up: once a release has shipped a pinned plugin, a later release can no longer withdraw it by dropping its catalog entry, because every user's settings hold its key and the entry is then kept at the old commit; such a release has to ship removal code, or keep the plugin as a default at a safe commit. Limits: only the user's own `settings.json` is read, a deleted or damaged catalog file loses the kept entry, and a kept entry is copied forward as it is, unchecked.<<<
- Risk: Low. The coordinator's answer on Task 3 may change once this is stated; that is the purpose of stating it.

### Change 8: add the debate's point N-1 (the version pin test is outside the part 03 evidence filter). Finding id M6

- Source: Round 2 (Variant 2 advocate). Raised by neither card; confirmed by the judge against the test names and by the fault-finder (INV-014).
- Grade after the debate: Medium.
- Claim: "Source line 24 says the pin of the browser download is unchanged, shown by its tests. Plan line 142 runs `-k \"odd_orca_output or playwright_browser\"`, which does not select `test_playwright_installer_is_version_pinned` (test file line 1418), the test that asserts the download names one fixed version; plan lines 22 and 53 do not name it either. The selected test `test_playwright_browser_installs_chromium_when_none` builds its expected value from `_PLAYWRIGHT_VERSION` (test file line 1407), so it would pass with any value."
- Citations: source 24; plan 22; plan 142; test file 1386-1436.
- Rationale: N-1. Medium, not Blocking: plan line 141 runs the whole file, so the pin test must still pass, and the diff check of plan line 142 shows the pin line unchanged. The coordinator's order for this part says the part 03 tests must still pass "and the plan names them", so the test is named.
- recommended_fix:
  - Plan line 22: replace "Their tests `test_playwright_browser_installs_chromium_when_none` and `test_odd_orca_output_is_not_a_crash`" with >>>Their tests `test_playwright_installer_is_version_pinned`, `test_playwright_browser_installs_chromium_when_none` and `test_odd_orca_output_is_not_a_crash`<<<
  - Plan line 142: replace `-k "odd_orca_output or playwright_browser"` with >>>-k "odd_orca_output or playwright_browser or version_pinned"<<<
- Risk: Low.

### Change 9: Note on the changelog check (reviewer-2-card F4). Finding id N1

- Source: reviewer-2-card F4; the base card calls the same point a harmless note.
- Claim: "Among changelog lines, source line 23 allows the plugin's name only in released ones, while source line 16 requires a new Unreleased entry that names the change; plan line 140 already lists the new part 13 entry as an allowed hit."
- Citations: source 16; source 23; plan 140.
- recommended_fix: None in the plan. The pull request text says that the closing search allows the new Unreleased entry, which source line 16 requires.

### Change 10: Note on "changed tests must fail first". Finding id N2

- Source: first-pass card F6 (`reflection-card.yaml`), extra point E-6; both advocates: Note.
- Claim: "Plan line 24 says changed tests must fail before the product edit of the same task, but the `legacy-tool` test of plan line 43 and the guard tests of plan lines 95 to 97 pass before the edit by design; plan lines 51 and 100 already say which tests must fail."
- Citations: plan 24; plan 43; plan 51; plan 100.
- recommended_fix: Wording only, not repaired by the review route: plan line 24 should say "the tests an acceptance check names as failing" where it now says "Changed tests".

### Change 11: Note on the counting recipe. Finding id N3

- Source: Round 2 (Variant 1 advocate), confirmed by the Variant 2 advocate and the fault-finder (INV-006).
- Claim: "Plan line 124 lists \"top-level keys without the catalog\" among the things to count; the defaults file has 14 such keys, so the list read literally adds to 31, while the 27 of plan line 117 counts the 10 plain settings (10 + 3 + 5 + 8 + 1)."
- Citations: plan 117; plan 124.
- recommended_fix: Wording only: plan line 124 should say "plain top-level settings" where it now says "top-level keys without the catalog".

### Change 12: Note on the installer's own description. Finding id N4

- Source: Round 2 (Variant 1 advocate), confirmed by the Variant 2 advocate.
- Claim: "Installer lines 17 to 20 say the written catalog is the catalog of the defaults and that each entry pins a commit. After Task 3 the file can also hold kept entries that are not in the defaults, and no task updates those lines."
- Citations: installer 17-20; plan 89.
- recommended_fix: None by the review route. The executor can update the description when it builds Task 3; the file is in scope (plan line 19).

## Changes Not Being Made

- R1: reviewer-2-card F3 (the review's coverage matrix has no row for the source's ban on parallel work) as a finding on the plan. Anchor: source lines 31-33, `artifacts/coverage-matrix.json`. Both advocates: true of this review's own record, no text of the plan changes; withdrawn by the card's own advocate. Blind calibration 0.55. It is recorded in the report as a remark on the coverage record.
- R2: the base card's repair pattern `understand[-_]anything` (base F5). Anchor: plan line 37. It finds nothing with the fixed-text option; replaced by one search per removed name (M3).
- R3: grading the Task 3 start state as Blocking (argued against in Round 2 by both advocates and by the fault-finder, INV-013). Anchor: plan line 100. The check can be met without a change to any check.
- R4: the fallback "a release can still replace a bad pin by shipping the same name at a new commit" (Variant 1 advocate, Round 2). Anchor: plan lines 41 and 89. The fault-finder (INV-004) shows it does not work for a plugin dropped from the defaults; not offered in M5.
- R5: findings for the extra points E-2 (no message about two copies), E-3 (the entry is kept for the value `false`), E-4 (other spellings in other files) and E-5 (the `Lum1104` assertion at test file line 774). Both advocates in both rounds: not defects of the plan.
- R6: a test for every odd input the fault-finder lists under INV-009 and a check or de-duplication of kept entries (INV-010). One test case is added in M1; the rest is stated as a limit in M5.

## Probe items

- INV-001, INV-004, INV-005, INV-010: M5. INV-009: M1. INV-012: supports M1 (no change).
- INV-002, INV-011: support B1. INV-007: supports B2. INV-013: supports the grade of M1. INV-014: supports M6. INV-006: N3.
- INV-003, INV-008, INV-015 and INV-016 were returned as ADDRESSED and need no change.

## Follow-up list for the coordinator (outside this plan)

- A later release that wants to retire a pinned plugin needs removal code (M5).
- A copy of the plugin switched on only in a project's settings is not protected by Task 3 (limit in M5).
- The review's coverage matrix has no row for the source's ban on parallel work (R1).
