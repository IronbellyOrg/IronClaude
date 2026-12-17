<!-- Produced by /sc:adversarial Step 5 merge-executor -->
<!-- Base: Variant 1 (variant-1-original.md, reviewer 1 card, analyzer lens) -->
<!-- Merge date: 2026-12-13 -->
<!-- Sources: adversarial/variant-1-original.md, adversarial/variant-2-original.md, adversarial/diff-analysis.md, adversarial/debate/round-1-advocate-1.md, round-1-advocate-2.md, round-2-advocate-1.md, round-2-advocate-2.md (finding N-1), adversarial/invariant-probe.md (INV-001 to INV-020), adversarial/refactor-plan.md -->
<!-- Plan executed: adversarial/refactor-plan.md, Planned Changes 1 to 21 -->
persona: merged (analyzer + qa)
model_class: merged

# Reflect Reviewer card: Tier 2 merged review (UC-1, pre-execution)

<!-- Source: Plan change 1 (header); base Variant 1 header, verdict re-stated for the merged set -->
**Verdict: FAIL, 3 blocking findings, 6 Medium, 8 Notes.** (A ninth Medium candidate, F7, was dropped by the evidence validator; see the end of the Findings section.)

## Merged review

Path keys used below (all paths are relative to the repository root):

- P = `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md` (the plan, 21 tasks)
- S = `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md`
- MR = `.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md`
- REF = `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`
- REM = `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`
- TEST = `tests/skills/test_workflow_remediation.py`

### What was checked

<!-- Source: Plan change 2; Variant 1 "What I checked" and Variant 2 "Coverage and limits", with the debate and probe reads -->
- Files read by both cards, the advocates and the probe: the plan, S, MR, REM, REF, the test files, the reviser agent file, `WORKER-CONTRACT.md`, `pragmatic.md` and the coverage matrix.
- All eight first-review blocking findings (S:240-247, called FR1 to FR8 here so they are not confused with the findings of this card) are fixed in the new plan:
  - FR1, the route line is written only for `--route medium`, with a golden byte-equality guard (P:68, P:145-148).
  - FR2, the wording test sits in task 4 and runs after the task that writes the wording (P:79, P:248).
  - FR3, the reviser twin is copied in the same task as its source (P:228, P:232).
  - FR4, both findings fences and the block-less rule are in `medium-ids` (P:158).
  - FR5, a `## Risks` section exists (P:28-34).
  - FR6, `pr-notes.md` has an owner task (P:310).
  - FR7, the four hash pins and the issue 769 yes are named (P:289-300).
  - FR8, the `R<k>` order and several reports are defined (P:158, P:173).
- Route rows R1 to R9 and the five example sequences were hand-evaluated and give the listed routes.
- The `Depends on` lines of all 21 tasks were checked, and so was every `-k` filter in tasks 1 to 21.
- Nothing was run. Every statement about which test a filter selects comes from test names, not from a pytest run.

### What holds

<!-- Source: Plan change 3; Variant 1 "Code and test citations" and "Tier 1 leads", invariant-probe.md "Checks with no finding", INV-015 to INV-019 -->
- Line numbers cited in tasks 5 to 10 match the files: `remediate.py` lines 36, 38, 68, 71-112, 125-136, 150-168, 587, 612-682, 656-664, 702-764, 748 and 1417-1424.
- The eleven S2 file list of task 17 and the four hash-pin lines (`test_agent_frontmatter_policy.py` lines 277, 281, 282 and 290) match the files. The O8 pins (`test_worker_contract.py` lines 4592-4601 and 4632) match as well.
- The plugin twin set is six pairs. There is no twin for `rf-qa`, `reflect-reviewer` or `pragmatic.md`.
- Tier 1 lead G2 (task 10 needs task 9) is refuted: a default `place` already writes `artifacts/prior-findings.md` (REM:748). Tier 1 lead G4 (red-run evidence files) is not a defect.
- Task 7's `-k "test_route"` selects only in-process route tests.
- The invariant probe found no path that drops the `medium_pass` marker (INV-016). OQ-1 is pinned by a test case (INV-017). The issue 769 precondition is stated in the plan (INV-018). The boundary cases have a stated rule each (INV-019).
- No break was found in other test folders that read the edited prose files (INV-015).
- Task 7 applies source section 4.1, which carries the `# R1` to `# R9` row comments that `test_remediation_ref_rows_match_route` reads (S:58-72, MR:333).

### Findings

#### F1 (Blocking): Task 6 requires CLI tests that stay red until task 8

<!-- Source: Plan change 4; Variant 1 F2 (base) and Variant 2 F1, fix direction from Variant 2 -->
- P:109: Task 6's first acceptance bullet says "the package-validation and chain-count tests of task 2 pass". P:110 adds the old-package case, which has the same problem.
- P:55: those tests are CLI tests (`test_cli_route_validates_the_package`, `test_cli_route_derives_the_cycle_count`). Task 2 calls only `_read_contract_key` directly, and P:106 gives the task 6 helpers no names, so no test can reach them any other way.
- P:119: task 7 states that `_cmd_route` still makes the old call until task 8, so the CLI route tests stay red until then.
- P:132: the `--package` wiring that makes the helpers reachable is written only in task 8. At task 6 these tests still fail with an argparse error.
- P:136-137: task 8's acceptance bullets already hold the same CLI tests.
- Source: Variant 1 F2 and Variant 2 F1 (both Blocking, unpassable-check).
- Fix: delete Task 6 bullets 1 and 2 (P:109, P:110), since task 8 already holds them (P:136-137), or restate them in the plan's own "red until task 8" idiom. Task 6 keeps its `cmp` bullet (P:111).

#### F2 (Blocking): Task 19 checks a file that task 21 writes

<!-- Source: Plan change 5; Variant 1 F1 (base) and Variant 2 F2, task 21 range correction from INV-008 -->
- P:287: Task 19's third acceptance bullet requires every other old-wording copy to have a recorded disposition in `./artifacts/pr-notes.md`, tagged "(task 21)".
- P:310: task 21 is the task that writes `./artifacts/pr-notes.md`.
- P:280: task 19 depends on task 16 only, so the file does not exist when task 19 finishes.
- P:24: the plan's own Constraints forbid an acceptance bullet that names a result an earlier task cannot reach. The "(task 21)" tag names the producer. It does not make the bullet pass.
- P:316: task 21's last acceptance bullet already checks that `pr-notes.md` holds every listed item.
- Source: Variant 1 F1 and Variant 2 F2 (both Blocking, unpassable-check); the range correction in the fix comes from INV-008.
- Fix: delete the bullet from task 19 (task 21's last bullet already holds the check) and make task 21's disposition list name the changed range correctly: tasks 11 to 17, plus the two docs files that task 19 itself changes (`docs/designs/surgical-remediation.md` and `docs/developer-guide/review-severity-rule.md`).

#### F3 (Blocking): Task 8's `-k` filter selects a test that stays red until task 12

<!-- Source: Plan change 6; Round 2 advocate 2 finding N-1 (verified against the test names), extended by INV-001 and INV-002 -->
- P:137: task 8's third acceptance bullet runs `-k "test_route or cli or reader or package"` and says it passes.
- TEST:1158: the test `test_remediation_ref_links_a_regenerated_package_before_its_review_is_routed` has "package" in its name, so the filter selects it.
- P:79: task 4 rewrites that pin (lines 1158-1169) to the new sentences of task 12, so it fails on the old ref text.
- P:187: task 12 is the task that rewrites those sentences in REF. Task 8 depends on tasks 5, 6 and 7 only (P:130), so the pin is still red when task 8's bullet runs.
- Source: Round 2 advocate 2 (N-1), checked against the test names; extended by INV-001 and INV-002.
- Fix: select task 8's tests by name or node id (the CLI, reader and package-validation tests of task 2 and the route tests of task 1) instead of by substring, and keep the TEST:1158 pin out of the list.

#### F4 (Medium): Task 12 leaves the last sentence of REF line 83 false and does not list lines 90 and 91

<!-- Source: Plan change 7; Variant 1 F3 (base, regraded and relabelled), advocates' X-001, INV-007 -->
- REF:83: its last sentence says "The final verdict call of section 6 repeats these flags unchanged". REF:90 and REF:91 also say the regenerate link flags are repeated in the final `mark`. On a later placed package that call overwrites `remediation_route` and `supersedes` (REM:644-652; MR:216; S:136).
- P:187: task 12 lists line 88, only part of line 83 (the "when `route` reads it" clause) and line 93. It does not list line 83's last sentence, line 90 or line 91.
- TEST:1162-1166 pin the first sentence of line 83 and its "when `route` reads it" clause, and TEST:1168 pins the section 6 sentence "repeats the link flags unchanged". No pin reads the last sentence of REF:83 or lines 90 and 91, so task 12's acceptance (P:191) passes with them left false.
- Lines 90 and 91 are reached only through task 12's "apply MR sections 4.3 and 6" pointer (MR:303 rewrites them). That is the same kind of cover as for F11, but here an unconditional repeat of the link flags is harmful, so the missing enumeration is graded Medium and not Note.
- MR:302 says REF line 83 is "unchanged", while S:253 and P:187 rewrite it. MR:216 lists lines 83, 88, 90 and 91 as the repeat sites, and MR:282 omits line 83. So "apply MR section 6" is an unreliable pointer for this line, and S:253 is the final word (P:19).
- Source: Variant 1 F3, advocates' X-001, INV-007. The category is a contradiction, not a missing requirement.
- Fix: in task 12 list lines 83 (both clauses), 88, 90, 91 and 93, and give this wording for the sentences: "the link flags are repeated only when the final package is the regenerated package itself". State that S:253 overrides MR:302 for line 83. Add one pin in task 4 for the new wording.

#### F5 (Medium): Task 21 has no dependency on task 18

<!-- Source: Plan change 8; Variant 1 F5 -->
- P:308: task 21 lists nine dependencies (tasks 8, 9, 10, 12, 13, 14, 15, 19 and 20). None of them reaches task 18.
- P:267: task 18 depends on task 4 only, and no other task depends on task 18.
- P:313: task 21's first acceptance bullet runs `tests/skills/test_worker_contract.py`, which needs the O8 edit of task 18.
- Source: Variant 1 F5.
- Fix: add Task 18 to task 21's `Depends on` line.

#### F6 (Medium): Tasks 2 and 3 leave test names and fixture builds open, so task 8's `-k` run can pick up red tests

<!-- Source: Plan change 9; INV-001 and INV-002 -->
- P:68: task 3 leaves its `medium-ids` refusal test, its failure-injection tests and its id-order tests unnamed. A name that holds "cli" or "package" is selected by task 8's filter (P:137) while it stays red until task 9 or task 10.
- P:55: task 2 does not say how the lineage fixtures are built. A fixture that needs `place --route medium` would be red inside task 8's run, because task 8 does not depend on task 9 (P:130, P:143).
- REM:702: `place` has no route parameter today, so only task 9 can add it.
- Source: INV-001 and INV-002.
- Fix: name those tests in tasks 2 and 3, and state in task 2 that its fixtures write the contract text by hand.

#### F8 (Medium): A block-less first-review report copied to `prior-findings.md` has no contract beside it

<!-- Source: Plan change 11; INV-005 -->
- P:158: `medium-ids` reads `finding_counts.medium` from the `return-contract.yaml` next to a block-less report. S:243 is the source of this rule.
- REM:748: `place` copies only the report bytes to `artifacts/prior-findings.md`, one level below the package contract, so a repaired Tier 1 first-review report has no sibling contract.
- Result: the count reads as unreadable, never zero, so a clean quick-depth plan routes `medium` after a surgical cycle and the pass then skips with an `unresolved` line. This contradicts REQ-1319007 for quick-depth runs.
- REM:761: the package contract that `place` writes does hold `finding_counts`, but the plan never says to use it.
- Source: INV-005.
- Fix: state in task 10 that for a report found at `artifacts/prior-findings.md` the count is read from `finding_counts` of the package contract, and add a task 3 fixture for it.

#### F9 (Medium): The chain walk reads `supersedes` without the checks the strict reader gives other keys

<!-- Source: Plan change 12; INV-004 -->
- P:106: task 6's chain counter follows `supersedes` read from contract text and opens the ancestor in `archive/` and then `to-do/`, the lookup of REM:656-664.
- P:94: task 5's strict reader covers three keys only (`regenerations`, `medium_pass`, `remediation_route`), not `supersedes`.
- REM:650: `supersedes` is validated with `_check_id` at write time only. A hand-edited value (path parts, an empty value, a repeated line) is read unchecked and has no test.
- Source: INV-004.
- Fix: apply the id rule and the at-most-once rule to `supersedes` in task 5 or task 6, and add one refusal case to task 2.

#### F10 (Medium): `docs/user-guide/flags.md` line 93 becomes false and is in no task

<!-- Source: Plan change 13; INV-010 -->
- `docs/user-guide/flags.md:93` says "Only blocking findings are repaired, in at most 2 fix cycles." After this change that sentence is false.
- P:213: task 14 edits `docs/user-guide/commands.md` line 829 but not `flags.md`.
- P:310: the `pr-notes.md` item list names no disposition for `flags.md`, and MR:285-290 lists no row for it, so task 19's and task 21's checks pass with the line left stale.
- S:204: the design marks the other docs files (`commands.md`, the design record and the severity guide) as outside the issue's allowed list, so adding `flags.md` also needs the owner's scope decision.
- Source: INV-010.
- Fix: add the file to task 14, or record it in `pr-notes.md` as left for the owner's scope decision.

#### F11 (Note): REF line 67 still says "one line per blocking id"

<!-- Source: Plan change 14; Variant 1 F4 (base), graded down from Medium by both advocates -->
- REF:67: the Output line says "one line per blocking id".
- MR:242: the design changes it to "one line per id in the brief" for the Medium brief. MR:282's list of changed REF lines omits line 67.
- P:173: task 11's stated scope is "reviser brief lines 59-67" and it applies MR section 4.2 word for word for the Medium brief (MR:242 holds the line 67 change), so the edit is covered by reference.
- Source: Variant 1 F4, graded down to Note by both advocates.
- Fix: optional. Name REF line 67 in task 11.

#### F12 (Note): Task 3's acceptance names two reports while its body names one

<!-- Source: Plan change 15; Variant 1 F6 -->
- P:72: the acceptance bullet says "the two recorded first-review reports named above".
- P:68: the task body names one path, `.dev/reflect/pre-designSpecRev1-20261211172120/REPORT.md` (its findings block is at lines 186-188).
- S:236: the regeneration notes name the other report, `.dev/reflect/pre-TASK-WF-designSpec-20261213-055531-20261213060206/REPORT.md`.
- Source: Variant 1 F6.
- Fix: name the second report in task 3, or say "the recorded report".

#### F13 (Note): Task 21's `git diff --stat origin/integration` has no merge base

<!-- Source: Plan change 16; Variant 1 F7 and Tier 1 G3 -->
- P:315: the bullet runs `git diff --stat origin/integration -- <four test files>` and expects it to be empty. It states no merge base, so a moved `origin/integration` can show other authors' changes.
- S:207: the design's own check names two files, while P:21 and P:315 name four.
- Source: Variant 1 F7 and Tier 1 G3.
- Fix: state the merge base in the bullet.

#### F14 (Note): The coverage inventory of this review has no row for S:243 and drops half of S:247

<!-- Source: Plan change 17; Variant 2 F3, graded down from Medium -->
- `.dev/reflect/pre-TASK-WF-designSpecRegen1-20261213-071027-20261213072218/artifacts/coverage-matrix.json:1793-1813`: the rows jump from source line 242 to source line 244, so S:243 (both findings fences, the citation fallback key, the block-less rule) has no row.
- `.dev/reflect/pre-TASK-WF-designSpecRegen1-20261213-071027-20261213072218/artifacts/coverage-matrix.json:1840-1849`: the row for S:247 keeps the `R<k>` order and drops the half that says the Medium brief names every report path that holds a listed id.
- P:68, P:158, P:173 and P:228: the plan covers both rules in tasks 3, 10, 11 and 15. The gap limits this audit's inventory and is not a plan defect.
- Source: Variant 2 F3, graded down to Note.
- Fix: none for the plan.

#### F15 (Note): "lines 637-700" cuts the last counter test

<!-- Source: Plan change 18; INV-009; the plan's fourth cited site (P:148) was checked and does not hold, see merge-log.md -->
- P:55, P:60 and P:97: each cites "the counter tests of `mark` and `place` at lines 637-700" as unedited.
- TEST:699-707: the last of those tests, `test_place_refuses_a_malformed_old_counter_before_writing_anything`, starts at line 699 and ends at line 707.
- TEST:637: the first counter test starts at line 637, so the range should end at 707.
- Source: INV-009.
- Fix: say 637-707 at all three sites.

#### F16 (Note): Task 15 does not list `workflow-reviser.md` line 14

<!-- Source: Plan change 19; INV-011 -->
- `src/superclaude/agents/workflow-reviser.md:14`: "Delegated by `sc-workflow-protocol` Wave 4R (surgical route)". It names only the surgical route, although the same agent now serves the Medium route.
- P:228: task 15 edits lines 3, 15, 19, 30 and 35 of that file and does not list line 14.
- No test pins line 14, so nothing catches the leftover.
- Source: INV-011.
- Fix: add line 14 to task 15.

#### F17 (Note): S3 "never run a fourth review" sits beside the new S2 sentence that allows a final review

<!-- Source: Plan change 20; INV-012 -->
- `src/superclaude/output-styles/pragmatic.md:320`: S3 says "never run a fourth review". Task 16 leaves it untouched, and task 17 copies S2 into eleven files that also carry S3 verbatim.
- P:243: the new S2 sentence allows one final review "outside the cap of 2 fix cycles", and S:138 says the longest chain is four reviews.
- The qualifier "outside the cap of 2 fix cycles" avoids a literal conflict. S3 is pinned, so a change is a design choice and not a plan edit.
- Source: INV-012.
- Fix: record the point in `pr-notes.md`.

#### F18 (Note): Task 6 is silent on an unreadable unrelated archived contract, and skips can hide in the red-run and green-run evidence

<!-- Source: Plan change 21; INV-013 and INV-014 -->
- P:106: task 6's rule refuses a contract that would read as a first review while some `archive/*/return-contract.yaml` names its id in `superseded_by`. It does not say what happens when an unrelated archived contract is a symlink or malformed, or when `archive/` is missing.
- REM:1417-1424: `main` catches only `RemediateError` and `OSError`, so an unhandled error there would end in a traceback.
- TEST:216-222: the `repo` fixture calls `pytest.skip` when the kernel lacks `renameat2`. A run can be green with every place, archive and chain test skipped, and the red-run files (P:45, P:58, P:71, P:82) cannot tell red from skipped.
- Source: INV-013 and INV-014.
- Fix: state the refusal for an unreadable archived contract in task 6, and ask for the pytest summary line (passed, skipped) in the red-run files.

#### F7 (Dropped): task 7 never asks for `R<n>` row comments

<!-- Source: INV-003; dropped by the evidence validator -->
- The probe claimed that task 7 never tells the executor to write `R<n>` comments in `route()`. P:119 tells the executor to apply source section 4.1, and S:58-72 is the `route()` code with `# R1` to `# R9` on every row; MR:333 describes the test that reads them. The claim is refuted and the finding is not in the findings block.

### Changes not made

<!-- Source: Plan "Changes NOT Being Made" -->
- Task 10 does not need a dependency on task 9 (Tier 1 lead G2, Variant 2's F3 lead). It is refuted: the default `place` writes `prior-findings.md` today (REM:748).
- Red-run evidence files (Tier 1 G4) are not a defect.
- Variant 2's Medium grade for its inventory finding is not kept. It is a Note (F14), because nothing the plan rests on changes.
- Variant 1's Medium grade for REF line 67 is not kept. It is a Note (F11), because the MR section 4.2 pointer of task 11 reaches it.
- INV-006, INV-007 and INV-008 are not separate findings. They are folded into the fixes of F1, F4 and F2.
- INV-015 (no break found in other test folders) and INV-016 to INV-019 (addressed) are listed under "What holds".
- INV-020 (sufficiency) restates INV-001 to INV-005. It is carried by F3, F6, F7 and F8.
- Variant 2's `reviewer_model_self_report` (OpenAI ChatGPT, model id not exposed) is a process note of this report and not a finding.
- INV-003 (task 7 never asks for `R<n>` comments) was dropped after the validator showed that source section 4.1 carries the comments (F7 above).

## Findings block

<!-- Source: artifacts/findings-lines.jsonl, built by artifacts/build_findings.py; every quote was checked verbatim against its cited lines; F7 is absent (dropped by the validator) -->

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 6 acceptance says task 2's package-validation, chain-count and old-package tests pass, but those are CLI tests wired by --package only in task 8, and task 7 says the CLI route tests stay red until then.","refs":["REQ-1319002","REQ-1319008"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":109,"line_end":109,"quote":"The package-validation and chain-count tests of task 2 pass"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":110,"line_end":110,"quote":"counts 0 and reads as not first"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":55,"line_end":55,"quote":"`test_cli_route_validates_the_package`"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":119,"line_end":119,"quote":"so the CLI route tests stay red until then"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":132,"line_end":132,"quote":"`_cmd_route` validates the package (task 6)"}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 19 acceptance requires dispositions recorded in ./artifacts/pr-notes.md, a file task 21 writes; task 19 depends only on task 16, so the bullet cannot pass where stated and breaks the plan's own no-forward-result rule.","refs":["REQ-1319010"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":287,"line_end":287,"quote":"has a recorded disposition in `./artifacts/pr-notes.md` (task 21)"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":280,"line_end":280,"quote":"Depends on: Task 16"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":310,"line_end":310,"quote":"Write `./artifacts/pr-notes.md` with plain bullets"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":24,"line_end":24,"quote":"no acceptance bullet may name a result that an earlier task cannot reach"}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 8 acceptance runs pytest -k \"test_route or cli or reader or package\", which selects the pin test_remediation_ref_links_a_regenerated_package_before_its_review_is_routed; task 4 rewrites that pin to task 12's text, so it is red until task 12.","refs":["REQ-1319002","REQ-1319008"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":137,"line_end":137,"quote":"-k \"test_route or cli or reader or package\""},{"role":"spec","path":"tests/skills/test_workflow_remediation.py","line_start":1158,"line_end":1158,"quote":"def test_remediation_ref_links_a_regenerated_package_before_its_review_is_routed"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":79,"line_end":79,"quote":"the pin of the old counter and link-flag sentences at lines 1158-1169"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":185,"line_end":185,"quote":"Depends on: Task 11"}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 12 names only a clause of REF line 83, so its last sentence (flags repeated unchanged) stays false, and merged-requirements.md:302 says line 83 is unchanged; lines 90 and 91 are reached only through the 'MR section 6' pointer, are not listed, and no pin reads them.","refs":["REQ-1319006"],"citations":[{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/refs/remediation.md","line_start":83,"line_end":83,"quote":"so the counter is on the new package when `route` reads it"},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/refs/remediation.md","line_start":90,"line_end":90,"quote":"(on the regenerate route repeat `--supersedes <old-id> --route regenerate --finding-counts '<json>'` in this call)"},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/refs/remediation.md","line_start":91,"line_end":91,"quote":"(on the regenerate route this same call also repeats"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":187,"line_end":187,"quote":"the sentence at line 88 that the final verdict call"},{"role":"spec","path":".dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md","line_start":302,"line_end":302,"quote":"`:83` unchanged (pinned at `test_workflow_remediation.py:1162-1166`)"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md","line_start":253,"line_end":253,"quote":"keep sentences the new rule makes false"}]}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 21 has no dependency on task 18 (nor any chain reaching it), yet its acceptance runs tests/skills/test_worker_contract.py, which needs the O8 edit of task 18.","refs":["REQ-1319002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":308,"line_end":308,"quote":"Depends on: Task 8, Task 9"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":267,"line_end":267,"quote":"Depends on: Task 4"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":313,"line_end":313,"quote":"tests/skills/test_worker_contract.py"}]}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 3 leaves its medium-ids refusal, failure-injection and id-order tests unnamed, and task 2 does not say how its lineage fixtures are built; a name holding cli or package, or a fixture needing task 9's place --route medium, would be red inside task 8's -k run.","refs":["REQ-1319003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":68,"line_end":68,"quote":"Add failure-injection tests with temporary checkouts"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":137,"line_end":137,"quote":"-k \"test_route or cli or reader or package\""},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":55,"line_end":55,"quote":"`test_cli_route_derives_the_cycle_count`"}]}
{"id":"F8","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"A block-less first-review report that place copied to artifacts/prior-findings.md has no return-contract.yaml beside it, so medium-ids counts it unreadable and a clean quick-depth plan routes medium after a surgical cycle; the package contract holds finding_counts but the rule does not use it.","refs":["REQ-1319003","REQ-1319007"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":158,"line_end":158,"quote":"takes its Medium count from `finding_counts.medium` of the `return-contract.yaml` next to the report"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md","line_start":243,"line_end":243,"quote":"counts its Medium findings from the `finding_counts.medium` of the `return-contract.yaml` that sits next to the report"},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py","line_start":748,"line_end":748,"quote":"prior-findings.md"}]}
{"id":"F9","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The chain walk of task 6 follows the supersedes value from contract text into archive/ and to-do/, but the strict reader of task 5 covers only regenerations, medium_pass and remediation_route; a hand-edited supersedes (path parts, empty, repeated) is unchecked on read and untested.","refs":["REQ-1319002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":106,"line_end":106,"quote":"follows `supersedes` (each ancestor looked up in the sibling `archive/` and then `to-do/`"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":94,"line_end":94,"quote":"applies a fixed value rule per key"},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py","line_start":656,"line_end":664,"quote":"tasks_dir = pkg.resolve().parent.parent"}]}
{"id":"F10","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"docs/user-guide/flags.md:93 states the old rule ('Only blocking findings are repaired, in at most 2 fix cycles') and is in no task, no disposition list and no pr-notes item; it becomes false after the change and no acceptance bullet would catch it.","refs":["REQ-1319010"],"citations":[{"role":"spec","path":"docs/user-guide/flags.md","line_start":93,"line_end":93,"quote":"Only blocking findings are repaired, in at most 2 fix cycles."},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":287,"line_end":287,"quote":"has a recorded disposition in `./artifacts/pr-notes.md` (task 21)"}]}
{"id":"F11","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 11 does not list the REF line 67 output change to one line per id in the brief; REF keeps one line per blocking id, which stays true for the blocking pass and is reachable only through the MR 4.2 pointer.","refs":["REQ-1319003"],"citations":[{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/refs/remediation.md","line_start":67,"line_end":67,"quote":"one line per blocking id"},{"role":"spec","path":".dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md","line_start":242,"line_end":242,"quote":"one line per id in the brief"}]}
{"id":"F12","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 3 acceptance cites 'the two recorded first-review reports named above' but the task body names one report path.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":72,"line_end":72,"quote":"the two recorded first-review reports named above"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":68,"line_end":68,"quote":"for example the findings block at"}]}
{"id":"F13","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 21 diffs four test files against origin/integration with no merge base, so the check can show other authors' changes if origin/integration has moved on.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":315,"line_end":315,"quote":"git diff --stat origin/integration"}]}
{"id":"F14","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The coverage inventory of this review has no row for source.md:243 (findings-v1 and findings-v2 fences, block-less rule) and drops the every-report-path half of :247; the plan covers both in tasks 3, 10, 11 and 15, so this limits the audit and is no plan defect.","refs":["REQ-1319003","REQ-1319007"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md","line_start":243,"line_end":243,"quote":"accept the `findings-v1` and the `findings-v2` fence"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md","line_start":247,"line_end":247,"quote":"the Medium brief names every report path that holds a listed id"}]}
{"id":"F15","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Tasks 2 and 5 call the counter tests of mark and place 'lines 637-700', which cuts the last test at line 699 (it ends at 707).","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":55,"line_end":55,"quote":"at lines 637-700"},{"role":"spec","path":"tests/skills/test_workflow_remediation.py","line_start":699,"line_end":707,"quote":"test_place_refuses_a_malformed_old_counter_before_writing_anything"}]}
{"id":"F16","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 15 edits lines 3, 15, 19, 30 and 35 of workflow-reviser.md but not line 14, which names only the surgical route as the delegating route although the agent now serves the Medium pass too; no test pins that line.","refs":["REQ-1319003"],"citations":[{"role":"spec","path":"src/superclaude/agents/workflow-reviser.md","line_start":14,"line_end":14,"quote":"Wave 4R (surgical route)"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":228,"line_end":228,"quote":"Line 15 Triggers names `pass_kind`"}]}
{"id":"F17","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"S3 stays unchanged ('never run a fourth review') and is copied beside S2 in eleven files, while the design allows a fourth review (the final one); only the qualifier in the new S2 sentence avoids a literal conflict, which is a design choice and not a plan edit.","refs":["REQ-1319009"],"citations":[{"role":"spec","path":"src/superclaude/output-styles/pragmatic.md","line_start":320,"line_end":320,"quote":"never run a fourth review"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":243,"line_end":243,"quote":"then runs one final review outside the cap of 2 fix cycles"}]}
{"id":"F18","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Edge guards left open: task 6's archive scan says nothing about an unrelated archived contract that is a symlink or malformed (main catches only RemediateError and OSError), and the repo fixture skips on kernels without renameat2, so green runs can hide skipped place and chain tests.","refs":["REQ-1319002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md","line_start":106,"line_end":106,"quote":"names this id in `superseded_by` refuses `E-REMEDIATE-CONTRACT`"},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py","line_start":1417,"line_end":1424,"quote":"RemediateError"},{"role":"spec","path":"tests/skills/test_workflow_remediation.py","line_start":216,"line_end":222,"quote":"pytest.skip(\"kernel lacks renameat2 RENAME_NOREPLACE\")"}]}
```
