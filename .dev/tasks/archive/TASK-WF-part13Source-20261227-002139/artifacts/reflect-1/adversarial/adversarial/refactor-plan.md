# Refactoring Plan: merged verdict for the review of the amended plan of issue 1766, part 13

## Overview

- Base variant: reviewer-1-card (persona analyzer), `variant-1-original.md`
- Incorporated variant: reviewer-2-card (persona qa), `variant-2-original.md`
- Planned changes: 11 (0 blocking findings, 3 Medium, 8 Notes). Rejected: 4. Overall risk: Low (the output is a merged list of findings; nothing is executed)
- Output: `merged-verdict.yaml` in this folder, in the shape of the merged verdict of the earlier review of this part: `.dev/tasks/archive/TASK-WF-part13Source-20261226-230724/artifacts/reflect-1/adversarial/adversarial/merged-verdict.yaml`
- "Plan" below means `.dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/TASK-WF-part13Source-20261227-002139.md`; "source" means `.dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md`; "installer" means `src/superclaude/cli/install_user_setup.py`; "test file" means `tests/cli/test_install_user_setup.py`; "guide" means `docs/getting-started/installation.md`; "defaults file" means `src/superclaude/cli/user_settings_defaults.json`.
- Verdict of the merged list: PASS (no blocking finding, three Medium, eight Notes). Convergence 1.00 on grades (7 of 7 diff points with the same grade from both advocates).
- Nobody ran a test or the installer: every pass and fail prediction comes from reading the code.
- Every plan line number below is a line of the reviewed plan as it is now. In a `recommended_fix`, text between `>>>` and `<<<` is the exact text to put into the plan.
- Open decision that is not a finding: the change to how the installer builds its work list (plan lines 23 and 55) is stated for the coordinator's approval. No finding depends on the answer.

## Planned Changes

### Change 1: keep base F1, narrowed to the clause at guide line 486. Finding id M1

- Source: base F1. Not raised by reviewer-2-card; conceded by its advocate ("I missed the guide gap").
- Grade after the debate: Medium. `blocking: false`, `blocking_flag_correct: true`.
- Claim: "Plan line 111 keeps the guide's existing sentences on what the removal command removes and what it does not touch. One of them calls the update-check file one 'which the pinned copy goes on using' (guide line 486), while the same plan line says the installer no longer adds the pinned copy, so a user who has only the unpinned copy is told about a pinned copy they do not have. Plan line 111 is silent on the paragraph's last sentence (guide lines 488 to 490), which tells the reader to run the command only after the installer has printed the advice line; that line is printed only when both copies are switched on (installer lines 492 to 497)."
- Citations: plan 111; guide 484-490; installer 492-497; source 15.
- Rationale: C-001 (92%); blind calibration 0.82. Both advocates in both rounds: Medium, not Blocking (no decision, command or check of plan lines 117 to 121 changes). The half about guide lines 488 to 490 was narrowed in Round 2: the plan does not order that sentence kept. The repair wording comes from round2-variant-1 and was corrected by round2-variant-2 for the state old id `false`, new id `true`.
- recommended_fix:
  - Plan line 111: replace "with the existing sentences on what it removes and what it does not touch." with >>>with the existing sentences on what it removes and what it does not touch, leaving out the words "which the pinned copy goes on using" (line 486), because a user who has only the unpinned copy has no pinned copy.<<<
  - Plan line 111: replace "Keep the sentence that the installer prints one line of advice when both copies are on and the pinned one is at its pin." with >>>Keep the sentence that the installer prints one line of advice when both copies are on and the pinned one is at its pin, and write the sentence after it (lines 488 to 490 today) as: "If both copies are switched on and you want to keep the pinned one, run the command only after the installer has printed that line, so that the pinned copy is in place first; otherwise you can run it at any time."<<<
- Risk: Low.

### Change 2: add the counting recipe of the guide task. Finding id M2

- Source: the debate (round2-variant-2, New evidence); recounted by the fault-finder (INV-007) and by the judge with a key count of the defaults file. Neither card.
- Grade after the debate: Medium. `blocking: false`. The target numbers (27 entries, 8 plugins, plan line 113) are right; the recipe of the acceptance check is not.
- Claim: "Plan line 119 has the count file hold a count of 'top-level keys without the catalog, `env` names, `modelSettings` models, plugins, marketplaces'. The defaults file has 14 top-level keys without the catalog, so the recipe read literally gives 14 + 3 + 5 + 8 + 1 = 31, not the 27 that plan line 113 requires. The 27 counts the 10 top-level keys that hold a single value."
- Citations: plan 113; plan 119; guide 666; defaults file 1-56.
- Rationale: the Variant 2 advocate graded it a Note because the number is right; the judge grades it Medium because a checker who follows the acceptance check as worded gets a count that does not equal the sentence, and the repair is one phrase.
- recommended_fix:
  - Plan line 119: replace "(top-level keys without the catalog, `env` names, `modelSettings` models, plugins, marketplaces)" with >>>(the 10 top-level keys that hold a single value, that is every top-level key except `env`, `modelSettings`, `enabledPlugins`, `extraKnownMarketplaces` and the catalog `ironclaudeMarketplace`; then `env` names, `modelSettings` models, plugins, marketplaces)<<<
- Risk: Low.

### Change 3: add the lost assertion and the missing start value of the replaced settings test. Finding id M3

- Source: the fault-finder (INV-009) and the debate (N-2, both advocates). Neither card.
- Grade after the debate: Medium. `blocking: false`.
- Claim: "The test that plan line 46 replaces asserts that the command list is not empty before it asserts that no command names the new id (test file lines 383 and 384). Plan line 46 does not carry the first assertion over, so the new check 'runs no command that names the new id' also passes when the plugin step ran no command at all. The list of starting values at plan line 46 has no case with both ids `true`, the state that the part 03 default produced for a user with the unpinned copy."
- Citations: plan 46; test file 357-384; installer 450-452.
- Rationale: both advocates graded the missing start value alone a Note (the settings merge has no separate code path for it). The fault-finder added the lost assertion, which weakens what the test can show. Together: Medium.
- recommended_fix:
  - Plan line 46: replace "`{old: True, new: False}` and `{old: False, new: True}`" with >>>`{old: True, new: False}`, `{old: False, new: True}` and `{old: True, new: True}`<<<
  - Plan line 46: replace "`install_plugins` with a fake `claude` runs no command that names the new id." with >>>`install_plugins` with a fake `claude` runs at least one command (the other default plugins are still installed) and no command that names the new id.<<<
- Risk: Low.

### Change 4: keep base F2 as a Note for the approver. Finding id N1

- Source: base F2. Blind calibration 0.92. Both advocates: Note.
- Claim: "The catalog description at defaults file line 58 reads 'Third-party plugins IronClaude installs by default, each pinned to a reviewed commit'. After this part the third catalog entry is not installed by default. Source line 33 allows only line 41 of that file to change, and no task or kept list records the sentence."
- Citations: defaults file 58; source 33; plan 20.
- Disposition: kept as a Note; no change to the plan. It goes to the coordinator as an open point.

### Change 5: keep reviewer-2-card F1 as a Note on the review record. Finding id N2

- Source: reviewer-2-card F1. Blind calibration 0.20 as a defect of the plan. Its advocate: a Note.
- Claim: "The review's own coverage table has no row for the two execution conditions of source lines 42 to 48 (part 10 merged; not in parallel with another part). This is a gap in the review record, not in the plan; part 10 is merged and the ban on parallel work is an order to the coordinator."
- Citations: source 42-48.
- Disposition: kept as a Note; `blocking_flag_correct: true`; the card's label MAJOR is not the grade.

### Change 6: add the Note on the coordinator's answer. Finding id N3

- Source: the blind calibration of reviewer-2-card ("Missed") and the debate (N-3).
- Claim: "Plan line 140 has the closing file name the change to the work list 'with the coordinator's answer to it'; no task or constraint says to wait for that answer. Plan line 23 names the change to the coordinator with the plan and plan line 30 bars commit and push without the coordinator's word."
- Citations: plan 23; plan 30; plan 140.

### Change 7: add the Note on the real program honouring the pin. Finding id N4

- Source: the fault-finder (INV-014, UNADDRESSED, MEDIUM in its own grading).
- Claim: "That Claude Code installs a catalog entry at its pinned commit rests on its documentation; the tests use a fake `claude` (plan line 47). Plan line 110 has the guide say the plugin 'is then installed at the pinned commit'. The pin and the install commands are not changed by this part, and the real-install check of part 03 lapses by source line 17."
- Citations: plan 47; plan 110; source 17; installer 545-549.
- Disposition: Note, not a defect of the plan; goes to the coordinator as an open point.

### Change 8: add the Note on the install order. Finding id N5

- Source: the debate (N-1) and the fault-finder (INV-011).
- Claim: "Plan line 55 puts catalog ids after the default ids, so this plugin is the last of the install commands and the first of the catalog installs to be cut when the shared time budget runs out (installer lines 558 to 562); it is then reported by name and a later run retries it. The guide sentence of plan line 110 ('run `superclaude install`; the plugin is then installed') can therefore need a second run."
- Citations: plan 55; plan 110; installer 558-562.

### Change 9: add the Note on the module description. Finding id N6

- Source: the fault-finder (INV-012).
- Claim: "Installer lines 15 and 16 say 'Plugins listed in the defaults are installed with the `claude` CLI'. Plan line 84 rewords lines 17 to 20 only. Wording: the catalog also sits in the defaults file."
- Citations: installer 15-16; plan 84.

### Change 10: add the Note on the missing baseline run. Finding id N7

- Source: the fault-finder (INV-015).
- Claim: "Plan lines 59 and 60 name the tests that must fail after each step. No saved run shows the test file passing before the first edit, so a failure that was there before could not be told apart from the predicted ones."
- Citations: plan 59-60.

### Change 11: add the Note on older installer behaviour. Finding id N8

- Source: the fault-finder (INV-002, INV-005).
- Claim: "Two older behaviours of the installer are not changed by this part: a marketplace update that failed is not repeated on the next run when no installed plugin is at an old commit (installer lines 529 to 531), and the advice line is printed only when the install record holds the pinned commit (installer lines 478 to 497). The plan keeps the advice as it is (plan line 89)."
- Citations: installer 478-497; installer 529-531; plan 89.

## Changes NOT Being Made

- R1: the second half of base F1 as its own finding ("so both mislead" for guide lines 488 to 490). Anchor: plan line 111. Reason: the plan does not order that sentence kept; conceded in round2-variant-1. The sentence gets its wording inside M1.
- R2: grading reviewer-2-card F1 as Medium. Anchor: source lines 42 to 48. Reason: not a defect of the plan; conceded by its advocate; blind calibration 0.20.
- R3: findings for the extra points E-1 to E-5. Reason: both advocates in both rounds: the work-list change is stated for approval, the three rerun cases are covered, no other spelling is unrecorded, the Ponytail sentence is older and outside this part, and nothing still follows the replaced source text.
- R4: the fallback "write 'no answer yet'" for plan line 140 (round2-variant-1). Reason: it would not meet the criterion as worded (round2-variant-2); N3 records the point without a repair.

## Probe follow-ups

- INV-001, INV-003, INV-004, INV-006, INV-008, INV-010, INV-013: returned as ADDRESSED; no change (INV-004 and INV-008 support the ACCEPT of A-001).
- INV-007: returned as ADDRESSED; supports M2.
- INV-011: returned as ADDRESSED; lands in N5.
- INV-002, INV-005: taken by the judge into N8.
- INV-009: taken by the judge into M3.
- INV-012: taken by the judge into N6.
- INV-014: taken by the judge into N4.
- INV-015: taken by the judge into N7.

## Risk Summary

Every change is additive to a list of findings: Low. Rollback: the two original cards stay in this folder.

## Review Status

Auto-approved (non-interactive), 2026-12-27.
