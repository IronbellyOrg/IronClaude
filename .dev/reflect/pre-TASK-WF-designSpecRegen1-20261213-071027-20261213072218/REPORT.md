# Reflect report: plan TASK-WF-designSpecRegen1-20261213-071027 against its spec (UC-1, pre-execution)

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.71       # mean of the two blind-calibrated reviewer cards (0.72, 0.70); the Tier 1 card calibrated 0.73
citations_total: 52
citations_revalidated: 52
citations_dropped: 1
citations_inferred: 3
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

**Verdict: the plan is not ready to execute as written. 3 blocking findings, 6 Medium, 8 Notes** (finding_counts: blocking 3, label_high 0, medium 6, note 8). This is the second review of the plan lineage of issue 1319: the first plan (`TASK-WF-designSpec-20261213-055531`, archived) had 8 blocking, 9 Medium and 3 Note findings; all eight of its blocking findings are fixed in this regenerated plan.

- Plan: `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md` (21 tasks, 6 phases). Spec: `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md` (255 lines, the design plus the regeneration notes).
- Tier 2 ran (rule 4: S_domains 4; also coverage_degraded parsed-sparse and calibrated C 0.73 below 0.85). Two reviewers on the `@wonsol` panel (analyzer on the sonnet class, qa on the haiku class), blind calibration by an opus-class agent, adversarial merge through `sc-adversarial-protocol` (convergence 1.00 on 17 diff points, status success: no HIGH invariant stayed unaddressed), then the evidence validator re-read all 52 citations of the findings block: 47 verified, 4 partial, 1 dropped.
- Status partial: the validator dropped one citation, and with it the finding F7 (see "Grounding Gaps"). Zero-drop flag: not applicable.

## Coverage (UC-1)

- Parsed requirements: REQ-1319001 to REQ-1319010, all 10 matched on `Covers:` lines (`coverage_pct` 1.0).
- Inferred requirements (Pass 2): 152 rows, 133 matched, 19 unmatched; `coverage_pct_union` 0.8827; `S_dev_density` 0.1173; `coverage_degraded: parsed-sparse` (inferred rows outnumber parsed rows, so no Tier 1 stop was allowed).
- Unmatched union rows: INF-008, INF-012, INF-016, INF-038, INF-045, INF-062, INF-077, INF-096, INF-110, INF-111, INF-124, INF-126, INF-129, INF-133, INF-136, INF-140, INF-144, INF-145, INF-150. All 19 are wording differences with the plan's tasks, Constraints or Risks sections (the plan covers each; see the Tier 1 card `t1-card.md`); none points at content absent from the plan. The coverage inventory itself skips source line 243 and half of line 247 (finding F14, a limit of this audit).

## Merged review (Tier 2, adversarial merge of two calibrated reviewer cards)

**Verdict: FAIL, 3 blocking findings, 6 Medium, 8 Notes.** (A ninth Medium candidate, F7, was dropped by the evidence validator; see the end of the Findings section.)


Path keys used below (all paths are relative to the repository root):

- P = `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md` (the plan, 21 tasks)
- S = `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md`
- MR = `.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md`
- REF = `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`
- REM = `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`
- TEST = `tests/skills/test_workflow_remediation.py`

### What was checked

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

- P:109: Task 6's first acceptance bullet says "the package-validation and chain-count tests of task 2 pass". P:110 adds the old-package case, which has the same problem.
- P:55: those tests are CLI tests (`test_cli_route_validates_the_package`, `test_cli_route_derives_the_cycle_count`). Task 2 calls only `_read_contract_key` directly, and P:106 gives the task 6 helpers no names, so no test can reach them any other way.
- P:119: task 7 states that `_cmd_route` still makes the old call until task 8, so the CLI route tests stay red until then.
- P:132: the `--package` wiring that makes the helpers reachable is written only in task 8. At task 6 these tests still fail with an argparse error.
- P:136-137: task 8's acceptance bullets already hold the same CLI tests.
- Source: Variant 1 F2 and Variant 2 F1 (both Blocking, unpassable-check).
- Fix: delete Task 6 bullets 1 and 2 (P:109, P:110), since task 8 already holds them (P:136-137), or restate them in the plan's own "red until task 8" idiom. Task 6 keeps its `cmp` bullet (P:111).

#### F2 (Blocking): Task 19 checks a file that task 21 writes

- P:287: Task 19's third acceptance bullet requires every other old-wording copy to have a recorded disposition in `./artifacts/pr-notes.md`, tagged "(task 21)".
- P:310: task 21 is the task that writes `./artifacts/pr-notes.md`.
- P:280: task 19 depends on task 16 only, so the file does not exist when task 19 finishes.
- P:24: the plan's own Constraints forbid an acceptance bullet that names a result an earlier task cannot reach. The "(task 21)" tag names the producer. It does not make the bullet pass.
- P:316: task 21's last acceptance bullet already checks that `pr-notes.md` holds every listed item.
- Source: Variant 1 F1 and Variant 2 F2 (both Blocking, unpassable-check); the range correction in the fix comes from INV-008.
- Fix: delete the bullet from task 19 (task 21's last bullet already holds the check) and make task 21's disposition list name the changed range correctly: tasks 11 to 17, plus the two docs files that task 19 itself changes (`docs/designs/surgical-remediation.md` and `docs/developer-guide/review-severity-rule.md`).

#### F3 (Blocking): Task 8's `-k` filter selects a test that stays red until task 12

- P:137: task 8's third acceptance bullet runs `-k "test_route or cli or reader or package"` and says it passes.
- TEST:1158: the test `test_remediation_ref_links_a_regenerated_package_before_its_review_is_routed` has "package" in its name, so the filter selects it.
- P:79: task 4 rewrites that pin (lines 1158-1169) to the new sentences of task 12, so it fails on the old ref text.
- P:187: task 12 is the task that rewrites those sentences in REF. Task 8 depends on tasks 5, 6 and 7 only (P:130), so the pin is still red when task 8's bullet runs.
- Source: Round 2 advocate 2 (N-1), checked against the test names; extended by INV-001 and INV-002.
- Fix: select task 8's tests by name or node id (the CLI, reader and package-validation tests of task 2 and the route tests of task 1) instead of by substring, and keep the TEST:1158 pin out of the list.

#### F4 (Medium): Task 12 leaves the last sentence of REF line 83 false and does not list lines 90 and 91

- REF:83: its last sentence says "The final verdict call of section 6 repeats these flags unchanged". REF:90 and REF:91 also say the regenerate link flags are repeated in the final `mark`. On a later placed package that call overwrites `remediation_route` and `supersedes` (REM:644-652; MR:216; S:136).
- P:187: task 12 lists line 88, only part of line 83 (the "when `route` reads it" clause) and line 93. It does not list line 83's last sentence, line 90 or line 91.
- TEST:1162-1166 pin the first sentence of line 83 and its "when `route` reads it" clause, and TEST:1168 pins the section 6 sentence "repeats the link flags unchanged". No pin reads the last sentence of REF:83 or lines 90 and 91, so task 12's acceptance (P:191) passes with them left false.
- Lines 90 and 91 are reached only through task 12's "apply MR sections 4.3 and 6" pointer (MR:303 rewrites them). That is the same kind of cover as for F11, but here an unconditional repeat of the link flags is harmful, so the missing enumeration is graded Medium and not Note.
- MR:302 says REF line 83 is "unchanged", while S:253 and P:187 rewrite it. MR:216 lists lines 83, 88, 90 and 91 as the repeat sites, and MR:282 omits line 83. So "apply MR section 6" is an unreliable pointer for this line, and S:253 is the final word (P:19).
- Source: Variant 1 F3, advocates' X-001, INV-007. The category is a contradiction, not a missing requirement.
- Fix: in task 12 list lines 83 (both clauses), 88, 90, 91 and 93, and give this wording for the sentences: "the link flags are repeated only when the final package is the regenerated package itself". State that S:253 overrides MR:302 for line 83. Add one pin in task 4 for the new wording.

#### F5 (Medium): Task 21 has no dependency on task 18

- P:308: task 21 lists nine dependencies (tasks 8, 9, 10, 12, 13, 14, 15, 19 and 20). None of them reaches task 18.
- P:267: task 18 depends on task 4 only, and no other task depends on task 18.
- P:313: task 21's first acceptance bullet runs `tests/skills/test_worker_contract.py`, which needs the O8 edit of task 18.
- Source: Variant 1 F5.
- Fix: add Task 18 to task 21's `Depends on` line.

#### F6 (Medium): Tasks 2 and 3 leave test names and fixture builds open, so task 8's `-k` run can pick up red tests

- [INFERRED] P:68: task 3 leaves its `medium-ids` refusal test, its failure-injection tests and its id-order tests unnamed. A name that holds "cli" or "package" is selected by task 8's filter (P:137) while it stays red until task 9 or task 10.
- P:55: task 2 does not say how the lineage fixtures are built. A fixture that needs `place --route medium` would be red inside task 8's run, because task 8 does not depend on task 9 (P:130, P:143).
- REM:702: `place` has no route parameter today, so only task 9 can add it.
- Source: INV-001 and INV-002.
- Fix: name those tests in tasks 2 and 3, and state in task 2 that its fixtures write the contract text by hand.

#### F8 (Medium): A block-less first-review report copied to `prior-findings.md` has no contract beside it

- P:158: `medium-ids` reads `finding_counts.medium` from the `return-contract.yaml` next to a block-less report. S:243 is the source of this rule.
- REM:748: `place` copies only the report bytes to `artifacts/prior-findings.md`, one level below the package contract, so a repaired Tier 1 first-review report has no sibling contract.
- [INFERRED] Result: the count reads as unreadable, never zero, so a clean quick-depth plan routes `medium` after a surgical cycle and the pass then skips with an `unresolved` line. This contradicts REQ-1319007 for quick-depth runs.
- REM:761: the package contract that `place` writes does hold `finding_counts`, but the plan never says to use it.
- Source: INV-005.
- Fix: state in task 10 that for a report found at `artifacts/prior-findings.md` the count is read from `finding_counts` of the package contract, and add a task 3 fixture for it.

#### F9 (Medium): The chain walk reads `supersedes` without the checks the strict reader gives other keys

- P:106: task 6's chain counter follows `supersedes` read from contract text and opens the ancestor in `archive/` and then `to-do/`, the lookup of REM:656-664.
- P:94: task 5's strict reader covers three keys only (`regenerations`, `medium_pass`, `remediation_route`), not `supersedes`.
- REM:650: `supersedes` is validated with `_check_id` at write time only. A hand-edited value (path parts, an empty value, a repeated line) is read unchecked and has no test.
- Source: INV-004.
- Fix: apply the id rule and the at-most-once rule to `supersedes` in task 5 or task 6, and add one refusal case to task 2.

#### F10 (Medium): `docs/user-guide/flags.md` line 93 becomes false and is in no task

- `docs/user-guide/flags.md:93` says "Only blocking findings are repaired, in at most 2 fix cycles." After this change that sentence is false.
- P:213: task 14 edits `docs/user-guide/commands.md` line 829 but not `flags.md`.
- P:310: the `pr-notes.md` item list names no disposition for `flags.md`, and MR:285-290 lists no row for it, so task 19's and task 21's checks pass with the line left stale.
- S:204: the design marks the other docs files (`commands.md`, the design record and the severity guide) as outside the issue's allowed list, so adding `flags.md` also needs the owner's scope decision.
- Source: INV-010.
- Fix: add the file to task 14, or record it in `pr-notes.md` as left for the owner's scope decision.

#### F11 (Note): REF line 67 still says "one line per blocking id"

- REF:67: the Output line says "one line per blocking id".
- MR:242: the design changes it to "one line per id in the brief" for the Medium brief. MR:282's list of changed REF lines omits line 67.
- P:173: task 11's stated scope is "reviser brief lines 59-67" and it applies MR section 4.2 word for word for the Medium brief (MR:242 holds the line 67 change), so the edit is covered by reference.
- Source: Variant 1 F4, graded down to Note by both advocates.
- Fix: optional. Name REF line 67 in task 11.

#### F12 (Note): Task 3's acceptance names two reports while its body names one

- P:72: the acceptance bullet says "the two recorded first-review reports named above".
- P:68: the task body names one path, `.dev/reflect/pre-designSpecRev1-20261211172120/REPORT.md` (its findings block is at lines 186-188).
- S:236: the regeneration notes name the other report, `.dev/reflect/pre-TASK-WF-designSpec-20261213-055531-20261213060206/REPORT.md`.
- Source: Variant 1 F6.
- Fix: name the second report in task 3, or say "the recorded report".

#### F13 (Note): Task 21's `git diff --stat origin/integration` has no merge base

- P:315: the bullet runs `git diff --stat origin/integration -- <four test files>` and expects it to be empty. It states no merge base, so a moved `origin/integration` can show other authors' changes.
- S:207: the design's own check names two files, while P:21 and P:315 name four.
- Source: Variant 1 F7 and Tier 1 G3.
- Fix: state the merge base in the bullet.

#### F14 (Note): The coverage inventory of this review has no row for S:243 and drops half of S:247

- `.dev/reflect/pre-TASK-WF-designSpecRegen1-20261213-071027-20261213072218/artifacts/coverage-matrix.json:1793-1813`: the rows jump from source line 242 to source line 244, so S:243 (both findings fences, the citation fallback key, the block-less rule) has no row.
- `.dev/reflect/pre-TASK-WF-designSpecRegen1-20261213-071027-20261213072218/artifacts/coverage-matrix.json:1840-1849`: the row for S:247 keeps the `R<k>` order and drops the half that says the Medium brief names every report path that holds a listed id.
- P:68, P:158, P:173 and P:228: the plan covers both rules in tasks 3, 10, 11 and 15. The gap limits this audit's inventory and is not a plan defect.
- Source: Variant 2 F3, graded down to Note.
- Fix: none for the plan.

#### F15 (Note): "lines 637-700" cuts the last counter test

- P:55, P:60 and P:97: each cites "the counter tests of `mark` and `place` at lines 637-700" as unedited.
- TEST:699-707: the last of those tests, `test_place_refuses_a_malformed_old_counter_before_writing_anything`, starts at line 699 and ends at line 707.
- TEST:637: the first counter test starts at line 637, so the range should end at 707.
- Source: INV-009.
- Fix: say 637-707 at all three sites.

#### F16 (Note): Task 15 does not list `workflow-reviser.md` line 14

- `src/superclaude/agents/workflow-reviser.md:14`: "Delegated by `sc-workflow-protocol` Wave 4R (surgical route)". It names only the surgical route, although the same agent now serves the Medium route.
- P:228: task 15 edits lines 3, 15, 19, 30 and 35 of that file and does not list line 14.
- No test pins line 14, so nothing catches the leftover.
- Source: INV-011.
- Fix: add line 14 to task 15.

#### F17 (Note): S3 "never run a fourth review" sits beside the new S2 sentence that allows a final review

- [INFERRED] `src/superclaude/output-styles/pragmatic.md:320`: S3 says "never run a fourth review". Task 16 leaves it untouched, and task 17 copies S2 into eleven files that also carry S3 verbatim.
- P:243: the new S2 sentence allows one final review "outside the cap of 2 fix cycles", and S:138 says the longest chain is four reviews.
- The qualifier "outside the cap of 2 fix cycles" avoids a literal conflict. S3 is pinned, so a change is a design choice and not a plan edit.
- Source: INV-012.
- Fix: record the point in `pr-notes.md`.

#### F18 (Note): Task 6 is silent on an unreadable unrelated archived contract, and skips can hide in the red-run and green-run evidence

- P:106: task 6's rule refuses a contract that would read as a first review while some `archive/*/return-contract.yaml` names its id in `superseded_by`. It does not say what happens when an unrelated archived contract is a symlink or malformed, or when `archive/` is missing.
- REM:1417-1424: `main` catches only `RemediateError` and `OSError`, so an unhandled error there would end in a traceback.
- TEST:216-222: the `repo` fixture calls `pytest.skip` when the kernel lacks `renameat2`. A run can be green with every place, archive and chain test skipped, and the red-run files (P:45, P:58, P:71, P:82) cannot tell red from skipped.
- Source: INV-013 and INV-014.
- Fix: state the refusal for an unreadable archived contract in task 6, and ask for the pytest summary line (passed, skipped) in the red-run files.

#### F7 (Dropped): task 7 never asks for `R<n>` row comments

- The probe claimed that task 7 never tells the executor to write `R<n>` comments in `route()`. P:119 tells the executor to apply source section 4.1, and S:58-72 is the `route()` code with `# R1` to `# R9` on every row; MR:333 describes the test that reads them. The claim is refuted and the finding is not in the findings block.

### Changes not made

- Task 10 does not need a dependency on task 9 (Tier 1 lead G2, Variant 2's F3 lead). It is refuted: the default `place` writes `prior-findings.md` today (REM:748).
- Red-run evidence files (Tier 1 G4) are not a defect.
- Variant 2's Medium grade for its inventory finding is not kept. It is a Note (F14), because nothing the plan rests on changes.
- Variant 1's Medium grade for REF line 67 is not kept. It is a Note (F11), because the MR section 4.2 pointer of task 11 reaches it.
- INV-006, INV-007 and INV-008 are not separate findings. They are folded into the fixes of F1, F4 and F2.
- INV-015 (no break found in other test folders) and INV-016 to INV-019 (addressed) are listed under "What holds".
- INV-020 (sufficiency) restates INV-001 to INV-005. It is carried by F3, F6, F7 and F8.
- Variant 2's `reviewer_model_self_report` (OpenAI ChatGPT, model id not exposed) is a process note of this report and not a finding.
- INV-003 (task 7 never asks for `R<n>` comments) was dropped after the validator showed that source section 4.1 carries the comments (F7 above).

## Grounding Gaps

- F7 (dropped by the evidence validator). Original claim: "Task 11 acceptance needs `test_remediation_ref_rows_match_route` to pass, which compares the `R<n>` ids of the ref table with row comments in `route()`, but task 7 never tells the executor to write those comments or in what format." Why dropped: P:119 tells the executor to apply source section 4.1, and `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:58-72` is the `route()` code with `# R1` to `# R9` on every row; `.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md:333` describes the test that reads them. The two other citations of F7 (P:79, P:176) were valid but supported only the dropped claim.

## Validator notes

- 52 citations: 47 VERIFIED, 4 PARTIAL (F3 `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md:185` shows only the `Depends on` line; F4 `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md:187` omits lines 90 and 91 of the ref but points at the MR section that covers them; F14 `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:243` and `:247` show source text only, the matrix claim rests on prose lines), 1 DROPPED (F7 `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md:119`). Artifact: `artifacts/evidence-validation.md`.
- The validator re-checked F3, F1, F2, F4 and F10 from the primary files and confirmed all five; F3 (the `-k` filter selecting the pin at `tests/skills/test_workflow_remediation.py:1158`) holds fully.
- Overreach corrected in the text above: F4 (now centred on the last sentence of REF line 83; lines 90 and 91 are covered only by the MR pointer and no pin), F15 ("Tasks 2 and 5"), F11 (MR section 4.2 and not section 6); F6, F8 (result bullet) and F17 (first bullet) are tagged [INFERRED].

## Process notes (not findings)

- Executor class not resolved (no `--executor-model`, no `EXECUTOR_MODEL_CLASS`): the anti-self-confirmation guarantee is weakened; the plan's author ran in the same gateway tier as the sonnet-class reviewer.
- Vendor diversity single (all aliases are gateway tiers of one vendor), identity source `requested-pinned`. Reviewer 1 self-reported `claude-gw-tier1b`; reviewer 2 (pinned `claude-haiku-5-5`) self-reported "OpenAI ChatGPT; exact model identifier is not exposed", so `identity_mismatch_suspected: true` and no claim of verified independence; both advocates gave that self-report no weight.
- The panel resolved 2 of 3 requested reviewers (`--env anthropic-only`), which meets the floor of 2. Both findings blocks parsed complete on the first try (`findings_block_compliance_rate` 1.0, no re-ask).
- One finding (F3) was found in Round 2 of the debate by the qa advocate and checked by the orchestrator against the test names; the invariant probe (20 items, 0 HIGH unaddressed) extended it (F6) and produced F8, F9, F10 and four Notes (F15 to F18); one probe item (INV-003) was refuted by the validator (F7).
- Dispatch and collection attempts were recorded in the panel manifest after the reviewers returned.

## Inferred requirements (Pass 2)

Rows are quote-pinned: each quote was sliced verbatim from the cited spec line by `artifacts/coverage_pass.py`. The first 135 rows are those of the first review (source.md lines 1-232 are byte-equal to the first source); rows 136 to 152 were added for the regeneration notes (lines 233-255). No row was dropped by the validator step (the validator's scope was the report's citations; the quote check is deterministic).

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | A regeneration can only follow the first review of a package lineage; every later review with blockers is repaired surgically, whatever the counts. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:11 | task 4 (containment 0.75) |
| INF-002 | The cap of three regenerations is removed. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:11 | task 1 (containment 0.75) |
| INF-003 | A plan with no blocker and at least one Medium finding gets one Medium-only surgical pass on a copy, then exactly one final review, both outside the cap of 2 fix cycles and 3 reviews. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:12 | task 11 (containment 0.95) |
| INF-004 | A first review with zero blockers and ten or more Medium findings regenerates. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:13 | task 1 (containment 0.75) |
| INF-005 | The shared wording "a Medium finding never triggers a fix pass" changes for the workflow plan review only; `/sc:implement` keeps its own severity model. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:14 | task 16 (containment 0.88) |
| INF-006 | Out of scope: any change to `gate`, `mark`, the `/sc:implement` severity model, `document_review_loop_prompts.md`, and `tests/skills/test_plan_gate.py`. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:16 | task 21 (containment 0.78) |
| INF-007 | The pre-existing gap that `gate` passes a placed package that was never re-reviewed goes to a follow-up issue (section 11). | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:16 | task 21 (containment 0.67) |
| INF-008 | This document is the component design; MR holds the long replacement prose for the protocol, command and doc files, which the plan must apply word for word where this document says "MR n". | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:5 | UNMATCHED (best ratio 0.47, task 11) |
| INF-009 | generalised into one strict contract-key reader \| `mark` (`:659`), `place` (`:736`) \| | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:33 | task 5 (containment 0.90) |
| INF-010 | new parameter `route` (`surgical` default, or `medium`); writes `remediation_route: <route>` and `medium_pass: used`; carries lineage keys | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:34 | task 9 (containment 1.00) |
| INF-011 | `medium-ids` (new subcommand, read-only) \| loop-wide Medium finding set | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:35 | task 10 (containment 0.78) |
| INF-012 | verdict writer; publish gate \| none \| `/sc:implement`, `/sc:pr-submit`, the launch guard \| | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:36 | UNMATCHED (best ratio 0.45, task 21) |
| INF-013 | protocol text \| rewritten (MR 6) \| the coordinator model, `/sc:workflow` users \| | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:37 | task 7 (containment 0.70) |
| INF-014 | text for two passes; tools unchanged \| Wave 4R (Agent tool) \| | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:38 | task 15 (containment 0.89) |
| INF-015 | shared severity rule \| one exception clause \| every reviewer; pinned by three test files \| | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:39 | task 17 (containment 0.64) |
| INF-016 | new text, same prefix \| governed workers \| | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:40 | UNMATCHED (best ratio 0.40, task 3) |
| INF-017 | FORCED_ROUTES = ("none", "surgical", "regenerate")   # argparse choices of --forced and its validation | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:47 | task 2 (containment 0.75) |
| INF-018 | ROUTES = FORCED_ROUTES + ("medium",)                 # every route a package can take | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:48 | task 2 (containment 0.83) |
| INF-019 | PRINTED_ROUTES = ROUTES + ("escalate",)              # every value route can print | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:49 | task 7 (containment 0.83) |
| INF-020 | MAX_FIX_CYCLES = 2                                   # replaces REGEN_CAP (3) | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:50 | task 7 (containment 0.75) |
| INF-021 | def route(blocking, label_high, medium, *, first_review, fix_cycles=0, | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:52 | task 1 (containment 0.91) |
| INF-022 | Return (route, forced). Rows R1-R9, first match wins. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:54 | task 7 (containment 0.89) |
| INF-023 | # validation: counts and fix_cycles non-negative ints (bool refused); first_review, | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:55 | task 7 (containment 0.91) |
| INF-024 | medium_pass_used, owner_order bools; fix_cycles <= MAX_FIX_CYCLES; forced in FORCED_ROUTES | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:56 | task 7 (containment 1.00) |
| INF-025 | first_review together with fix_cycles > 0 or medium_pass_used -> ValueError | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:57 | task 7 (containment 1.00) |
| INF-026 | if blocking and fix_cycles >= MAX_FIX_CYCLES: return "escalate", False | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:58 | task 7 (containment 0.86) |
| INF-027 | if forced == "regenerate" and not first_review: forced = None | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:59 | task 1 (containment 1.00) |
| INF-028 | if forced is not None and owner_order and not (forced == "surgical" and blocking == 0): | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:60 | task 1 (containment 1.00) |
| INF-029 | if forced == "surgical" and blocking == 0:                                      # R4 | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:62 | task 7 (containment 1.00) |
| INF-030 | return ("medium" if medium >= 1 and not medium_pass_used else "none"), False | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:63 | task 1 (containment 0.86) |
| INF-031 | if first_review and blocking > 6: return "regenerate", False | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:64 | task 10 (containment 1.00) |
| INF-032 | if forced is not None: return forced, True                                      # R6 | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:65 | task 7 (containment 0.80) |
| INF-033 | if medium == 0: return "none", False | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:67 | task 10 (containment 1.00) |
| INF-034 | if first_review and medium >= 10: return "regenerate", False | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:68 | task 10 (containment 1.00) |
| INF-035 | return ("none" if medium_pass_used else "medium"), False | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:69 | task 1 (containment 0.83) |
| INF-036 | if first_review and (blocking >= 4 or label_high >= 6 or medium >= 10): | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:70 | task 7 (containment 1.00) |
| INF-037 | return "surgical", False                                                        # R9 | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:72 | task 1 (containment 0.75) |
| INF-038 | `first_review` is required and keyword-only so an old positional call fails loudly. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:75 | UNMATCHED (best ratio 0.44, task 1) |
| INF-039 | Whenever a row changes a forced route the printed `forced` is false (the existing clamp rule, `refs/remediation.md:31`). | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:75 | task 11 (containment 0.64) |
| INF-040 | Truth table of 22 rows: MR 1.2; it is the oracle for the row test. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:75 | task 7 (containment 0.80) |
| INF-041 | remediate.py route --blocking <B> --label-high <H> --medium <M> --package <dir> --fix-cycles <n> [--owner-order] [--forced none\|surgical\|regenerate] | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:80 | task 2 (containment 0.76) |
| INF-042 | remediate.py medium-ids --package <dir> --review <REPORT.md> [--review <REPORT.md> ...] | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:81 | task 10 (containment 1.00) |
| INF-043 | remediate.py place ... --route surgical\|medium      # default surgical | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:82 | task 3 (containment 1.00) |
| INF-044 | `route` prints `{"route": <PRINTED_ROUTES value>, "forced": <bool>}` (the shape at `:135`) and writes nothing. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:85 | task 10 (containment 0.64) |
| INF-045 | `--regenerated-already` and `--regenerations` are removed (`:1322`, `:1324-1329`). | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:85 | UNMATCHED (best ratio 0.57, task 2) |
| INF-046 | `--forced medium` is an argparse error (exit 2). | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:85 | task 8 (containment 1.00) |
| INF-047 | The checkout root is derived from the package path the way `mark` derives `tasks_dir` (`pkg.resolve().parent.parent`, `:656`) | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:86 | task 6 (containment 0.86) |
| INF-048 | then the existing `_tasks(root)` and `_check_tree(root, tasks)` checks (`:150-168`) run on that. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:86 | task 6 (containment 0.89) |
| INF-049 | `--medium`: the review card's own Medium count at a first review with blockers; the `medium` printed by `medium-ids` whenever B == 0. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:87 | task 1 (containment 0.67) |
| INF-050 | `medium-ids` prints `{"medium": n, "ids": [...], "stale": [...], "unreadable": k}`. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:88 | task 10 (containment 1.00) |
| INF-051 | `place --route medium`: only valid when the old package's contract has no `medium_pass: used`; it writes the contract with the same single `_write_new` as today (`:758-763`). | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:89 | task 9 (containment 0.82) |
| INF-052 | Exit codes: 0 ok; 1 refusal with `E-REMEDIATE-*` on stderr; 2 argparse error. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:90 | task 8 (containment 0.75) |
| INF-053 | `place` (`surgical`, `medium`); link `mark` (`regenerate`) \| `route` (first review = key absent), chain walk \| adds `medium` \| | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:96 | task 3 (containment 0.79) |
| INF-054 | `place --route medium`; carried by later `place` calls through `LINEAGE_KEYS = ("regenerations", "medium_pass")` | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:97 | task 9 (containment 0.80) |
| INF-055 | `route` stops reading it \| | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:98 | task 3 (containment 0.67) |
| INF-056 | meaning documented: a regeneration counts as one; the Medium pass counts none \| | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:99 | task 3 (containment 0.75) |
| INF-057 | `refs/return-contract.md:20,24,27,33,47` and the Wave 5 keep-list (`SKILL.md:109`, seven keys today) gain the new key and meaning (MR 2.2). | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:102 | task 13 (containment 0.79) |
| INF-058 | One strict reader replaces `_read_regenerations`: a key at most once, `medium_pass` only `used`, `remediation_route` only a `ROUTES` value, `regenerations` an integer; anything else refuses `E-REMEDIATE-CONTRACT` before anything is written. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:102 | task 5 (containment 0.91) |
| INF-059 | Refuse `E-REMEDIATE-SOURCE` unless: `--package` is a real non-symlink directory; its name matches `ID_RE` (`:38`); its parent is `.dev/tasks/to-do` of this checkout; | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:106 | task 6 (containment 0.95) |
| INF-060 | it holds a regular non-symlink `<name>.md` (a fresh package has its plan from Wave 3 before Wave 4 routes it, so no contract is required | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:106 | task 6 (containment 0.80) |
| INF-061 | only when a `slug` key exists, the slug equals the name (`place` writes a contract with no `slug`, `:758-763`). A package under `archive/` or with `superseded_by` also refuses `E-REMEDIATE-SOURCE`. A contract that would read as a first review while some `archive/*/return-contract.yaml` names this id in `superseded_by` refuses `E-REMEDIATE-CONTRACT` (an `archive` that was never linked). `first_review` together with `fix_cycles > 0` refuses (in `route()` as `ValueError`, in the CLI as exit 1). Residual risk accepted: a well-formed path to a different live package passes, the same trust `mark --package` already needs. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:106 | task 6 (containment 0.65) |
| INF-062 | A package under `archive/` or with `superseded_by` also refuses `E-REMEDIATE-SOURCE`. A contract that would read as a first review while some `archive/*/return-contract.yaml` names this id in `superseded_by` refuses `E-REMEDIATE-CONTRACT` (an `archive` that was never linked). `first_review` together with `fix_cycles > 0` refuses (in `route()` as `ValueError`, in the CLI as exit 1). Residual risk accepted: a well-formed path to a different live package passes, the same trust `mark --package` already needs. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:106 | UNMATCHED (best ratio 0.56, task 6) |
| INF-063 | A contract that would read as a first review while some `archive/*/return-contract.yaml` names this id in `superseded_by` refuses `E-REMEDIATE-CONTRACT` (an `archive` that was never linked). | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:106 | task 6 (containment 0.93) |
| INF-064 | `first_review` together with `fix_cycles > 0` refuses (in `route()` as `ValueError`, in the CLI as exit 1). | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:106 | task 8 (containment 0.92) |
| INF-065 | Cycle count (CLI, `E-REMEDIATE-ARGS` when `--fix-cycles` differs): start at the package under review and follow `supersedes`, looking each ancestor up in the sibling `archive/` and then `to-do/` (the lookup `mark` already uses, `:656-664`); | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:110 | task 6 (containment 0.67) |
| INF-066 | add 1 for each package whose `remediation_route` is `surgical` or `regenerate`, 0 for `medium`; stop at the loop start, the first package with no `remediation_route` or one carrying `reviewed_plan_sha256` (it adds nothing). | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:110 | task 6 (containment 0.95) |
| INF-067 | A missing ancestor, a cycle, or a count above 2 refuses `E-REMEDIATE-STATE`; it never defaults to zero. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:110 | task 6 (containment 1.00) |
| INF-068 | A new `--revise` of a finished package therefore starts at 0. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:110 | task 21 (containment 0.86) |
| INF-069 | `medium-ids`: sources are every `--review` report plus `artifacts/prior-findings.md` of the package and of each archived ancestor (`place` saves the repaired report there, `:748`); | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:112 | task 10 (containment 0.76) |
| INF-070 | the walk stops at a package with no `remediation_route`, one with `reviewed_plan_sha256`, or a `regenerate` link (the regenerate source already lists those findings as text the new plan must not repeat, `refs/remediation.md:80`). | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:112 | task 10 (containment 0.81) |
| INF-071 | A Medium row is a findings-block line (`document_review_loop_prompts.md:57-67`) graded `Medium:` or, on the panel path, MAJOR with `blocking` false. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:112 | task 10 (containment 1.00) |
| INF-072 | Ids print as `R<k>:<id>`. A repeated source row counts once; two lines with the same `anchor` and the same `category` keep the latest report's id. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:112 | task 10 (containment 0.94) |
| INF-073 | Each report's stated Medium count is reconciled with its parsed rows; a gap, a missing findings block, or a placed ancestor without `prior-findings.md` adds to `unreadable` (never zero); an empty block is zero. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:112 | task 10 (containment 0.95) |
| INF-074 | `stale` lists ids whose `anchor` is no longer in the live `<id>.md`; they stay in `ids` and in the brief. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:112 | task 10 (containment 0.91) |
| INF-075 | Blocking brief: first line `pass_kind: blocking`, then today's REVISE prompt; `{{IDS}}` = blocking ids only. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:116 | task 11 (containment 1.00) |
| INF-076 | Medium brief: first line `pass_kind: medium`, then the text of MR 4.2 word for word (it must not use the REVISE prompt, which says to leave Medium findings alone, `document_review_loop_prompts.md:54`), plus the `stale` sentence when `medium-ids` printed stale ids. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:117 | task 11 (containment 0.76) |
| INF-077 | After the reviser returns and before `archive`: the `fixmap-v1` ids must equal the brief's ids (no extra, missing or duplicate); otherwise `release` and escalate. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:118 | UNMATCHED (best ratio 0.47, task 11) |
| INF-078 | Final-review brief (exactly one review): candidate = the placed plan, baseline = the archived pre-pass plan, coordinator-supplied `diff -w`; surface = the changed hunks and the dependencies they touch; no prior blocking list; | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:119 | task 12 (containment 1.00) |
| INF-079 | the repaired Medium ids and the fix map are "context only; do not mark them resolved or open"; first report line `review: final, outside the 3-review cap`; a later blocker re-review takes N from the chain cycle count plus 1. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:119 | task 12 (containment 1.00) |
| INF-080 | Reviser agent: one agent, tools `Read, Edit, Grep, Glob` unchanged (`workflow-reviser.md:5`); | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:120 | task 15 (containment 1.00) |
| INF-081 | description, Triggers, Role, Method 2 and Output change to `pass_kind` (MR 4.1); a brief naming both grades makes it edit nothing and reject every id with the reason `mixed brief`; plugin twin byte copy (pinned by `tests/agents/test_workflow_reviser_readonly.py:52-55`). | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:120 | task 15 (containment 0.83) |
| INF-082 | a brief naming both grades makes it edit nothing and reject every id with the reason `mixed brief`; plugin twin byte copy | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:120 | task 15 (containment 0.86) |
| INF-083 | `mark --package <pkg> --review-digest` (with `--fix-cycles C` after any repair) | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:129 | task 12 (containment 0.78) |
| INF-084 | `refs/remediation.md` section 5 as today, link `mark`; C += 1; review the new package | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:130 | task 11 (containment 0.85) |
| INF-085 | `reserve`, `prepare`, reviser with the blocking brief, fix-map check, Wave 3 gate on the copy, `archive`, `place --route surgical`; C += 1; re-review (header `review: N of 3`, N = C + 1) | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:131 | task 12 (containment 0.86) |
| INF-086 | `mark --review-fail --open-blockers <ids> --fix-cycles 2 --review-digest`; a session with a user reports; a worker applies the stop definition | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:132 | task 12 (containment 0.88) |
| INF-087 | no readable id: skip, one `unresolved` line, `medium_pass` unset; else `reserve`, `prepare`, reviser with the Medium brief, fix-map check, Wave 3 gate on the copy, `archive`, `place --route medium`; C unchanged; every id rejected: `release`, no placement, no final review | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:133 | task 11 (containment 0.77) |
| INF-088 | read-only `reflect-reviewer` with the final-review brief; `incomplete`: retry once with identical inputs; a second `incomplete` or an ambiguous interruption: stop `partial`, one `unresolved` line, no digest, no handoff, marker kept, never mark FAIL with invented ids, never a second Medium repair | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:134 | task 12 (containment 0.93) |
| INF-089 | `surgical` goes to step 4 with the remaining budget and can never print `medium` again (U carries); Medium findings of any later review are reported, not repaired | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:135 | task 12 (containment 0.65) |
| INF-090 | `mark --package <final pkg> --fix-cycles C --review-digest`; the link flags `--supersedes --route regenerate --finding-counts` repeat only when the final package is the regenerated package itself (they would overwrite `remediation_route` and `supersedes` of a placed package, `:644-652`) | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:136 | task 12 (containment 0.76) |
| INF-091 | Reviews counted against the cap: first review, then at most two re-reviews (a regeneration is one cycle); the final review is outside it, so the longest chain is four reviews. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:138 | task 12 (containment 0.69) |
| INF-092 | `[B5 first, B7, B0M2, final B0M1]` gives regenerate, surgical, medium, none; | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:138 | task 3 (containment 0.64) |
| INF-093 | `[B0M3, final B1, re-review B0M4]` gives medium, surgical, none (no second Medium pass); | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:138 | task 3 (containment 0.67) |
| INF-094 | `[B2, B2, B1]` gives surgical, surgical, escalate; | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:138 | task 7 (containment 0.60) |
| INF-095 | `[B0M10, B0M10, B0M10]` gives regenerate, medium, none; | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:138 | task 1 (containment 0.80) |
| INF-096 | `[B1, B1, B0M3, final B1]` gives surgical, surgical, medium, escalate. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:138 | UNMATCHED (best ratio 0.57, task 3) |
| INF-097 | package path invalid (4.4), archived or superseded \| refuse, nothing written \| | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:144 | task 2 (containment 0.67) |
| INF-098 | malformed or duplicated `medium_pass`, `remediation_route` or `regenerations`; unlinked replacement \| refuse before any write \| | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:145 | task 2 (containment 0.82) |
| INF-099 | `--fix-cycles` differs from the chain count \| refuse \| | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:146 | task 2 (containment 0.83) |
| INF-100 | missing ancestor, cycle in the chain, count above 2 \| refuse; never default to zero \| | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:147 | task 6 (containment 0.82) |
| INF-101 | same `release` and `restore` undo as the surgical route (`refs/remediation.md:53`) \| | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:148 | task 3 (containment 0.67) |
| INF-102 | `release`; `medium_pass` unset; the run report lists the declined ids \| | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:149 | task 3 (containment 0.67) |
| INF-103 | `partial` stop, marker kept; `gate` still passes the unreviewed placed package (case A22), so the follow-up issue owns the fix | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:150 | task 12 (containment 0.62) |
| INF-104 | Pins to keep green: S2 opening and the substrings "never starts a fix pass", "Medium and Note findings are not rechecked in later rounds", "Only blocking findings produce FAIL." (`tests/skills/test_implement_severity_static.py:508-511`); | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:154 | task 16 (containment 0.79) |
| INF-105 | S2 verbatim in 11 files (`tests/skills/test_review_severity_rule.py:181-204`); the Medium bullet strings (`tests/skills/test_review_severity_mapping.py:123-133`); S3 and S4 untouched. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:154 | task 4 (containment 0.64) |
| INF-106 | Everything else is recorded and never blocks, never starts a fix pass and never appears in a reviser brief, except that the `/sc:workflow` plan review repairs its Medium findings in one separate Medium pass after no blocking finding is open, and then runs one final review outside the cap of 2 fix cycles. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:156 | task 16 (containment 1.00) |
| INF-107 | Medium bullet (`:323`): MR 5.2 word for word (only the repair-prohibition clause changes; the consent tail stays). | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:157 | task 16 (containment 0.93) |
| INF-108 | O8 (`core/WORKER-CONTRACT.md:325`): MR 6 word for word; prefix `- 2026-12-03 (O8):` and key phrase "no plan is pushed with any open blocker" stay | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:158 | task 18 (containment 1.00) |
| INF-109 | the limits tuple at `:4592-4601` is replaced by the three new phrases. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:158 | task 4 (containment 0.62) |
| INF-110 | Scan hazards: no "after 3 fix cycles"; no "if findings remain" without "blocking" on the line (`test_review_severity_rule.py:310-315`, `:409-416`). | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:159 | UNMATCHED (best ratio 0.58, task 16) |
| INF-111 | No consumer breaks that the plan does not already list: the stale pins in `test_workflow_remediation.py` (`:20-185`, `:1091-1200`) and the O8 limits are updated in the same change. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:177 | UNMATCHED (best ratio 0.53, task 4) |
| INF-112 | All new route tests pass `first_review` and `fix_cycles` by keyword; tests that fail on today's code are marked (F). | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:181 | task 4 (containment 0.73) |
| INF-113 | `test_route_rows` (F): the 22 rows of MR 1.2, ids R1 to R9. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:182 | task 1 (containment 0.91) |
| INF-114 | `test_route_issue_cases` (F): B 7 after a regeneration gives `surgical`; M 10 after a regeneration gives `medium`; B 0 M 3 gives `medium`; B 0 M 0 gives `none`; first B 0 M 10 gives `regenerate`; U with B 0 M 4 gives `none`; first B 0 H 6 M 0 gives `none`. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:183 | task 7 (containment 0.73) |
| INF-115 | `test_route_rejects_inconsistent_state` (F), `test_cli_route_reads_lineage_from_the_package` (F), `test_cli_route_validates_the_package` (F), `test_cli_route_derives_the_cycle_count` (F), `test_cli_old_package_with_regenerations_3_routes_surgical` (F). | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:184 | task 2 (containment 0.84) |
| INF-116 | `test_place_medium_route_writes_route_and_marker`, `test_place_surgical_route_carries_the_marker`, `test_place_refuses_a_malformed_marker_before_writing` (F); `--route surgical` output byte-equal to today's. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:185 | task 3 (containment 0.88) |
| INF-117 | `test_medium_ids_*` (F): first B 2/M 5 then scoped B 0/M 0 selects 5 ids; a rewritten anchor lands in `stale` and still gets a fix-map line; same anchor and category collapses; a regenerate link cuts the walk; a missing findings block is `unreadable`, never zero. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:186 | task 3 (containment 0.73) |
| INF-118 | `test_route_scenarios` (F): walks the five sequences of section 5; invariants: `regenerate` only at step 1 of a loop, `medium` at most once. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:187 | task 1 (containment 0.88) |
| INF-119 | Failure injection (F for the Medium cases): interruption after `reserve`, after `archive`, after `place`; a repeated `place` on a filled leaf; legacy contracts without the keys; a malformed key; an all-ids-rejected pass runs `release` with no placement and no final review. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:188 | task 3 (containment 0.92) |
| INF-120 | `test_remediation_ref_rows_match_route`, `test_remediation_ref_final_review_retry_then_partial`, `test_workflow_wording_states_the_medium_pass` (F), `test_remediate_script_plugin_twin_is_byte_equal` (guard), `test_agent_names_both_passes_and_rejects_a_mixed_brief` (F), the O8 row update. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:189 | task 4 (containment 0.94) |
| INF-121 | Updated, not deleted: every existing `route` caller and CLI test (`test_workflow_remediation.py:20-185`), the prose pins (`:1091-1134`, clamp pin `:1102-1106`, stop pin `:1152` still counting 2), the chain test (`:1172-1200`); `test_the_regeneration_cap_is_three` (`:116-117`) is deleted. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:190 | task 4 (containment 0.70) |
| INF-122 | Must pass unedited: `test_implement_severity_static.py`, `test_review_severity_rule.py`, `test_review_severity_mapping.py`, `tests/skills/test_plan_gate.py`. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:191 | task 4 (containment 1.00) |
| INF-123 | Edit only under `src/`, `tests/`, `docs/` and the plugin twins; never stage `.claude/` or `.dev/issues/`. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:195 | task 21 (containment 0.64) |
| INF-124 | Files marked "no" are outside the issue's allowed list (`.dev/issues/1319/issue-body.md:51`) and need the owner's clearance (section 11, OQ-4). | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:195 | UNMATCHED (best ratio 0.40, task 11) |
| INF-125 | Order: tests first (red), then `remediate.py`, REF/SKILL/return-contract/command, the reviser, O8, S2 and the Medium bullet with the 11 copies, docs, plugin twins. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:207 | task 4 (containment 0.81) |
| INF-126 | No Makefile target writes `plugins/` (grep of the Makefile), so twins are refreshed by byte copy and checked with `cmp`. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:207 | UNMATCHED (best ratio 0.55, task 21) |
| INF-127 | Verification: `uv run pytest tests/skills/test_workflow_remediation.py tests/agents/test_workflow_reviser_readonly.py tests/skills/test_worker_contract.py tests/skills/test_review_severity_rule.py tests/skills/test_review_severity_mapping.py tests/skills/test_implement_severity_static.py tests/skills/test_plan_gate.py tests/commands/test_workflow_command.py -q` | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:207 | task 21 (containment 1.00) |
| INF-128 | then `uv run pytest tests/skills tests/agents -q`, `make lint`, `make sync-dev`, `make verify-sync`, and an empty `git diff --stat origin/integration -- tests/skills/test_implement_severity_static.py tests/skills/test_plan_gate.py`. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:207 | task 21 (containment 1.00) |
| INF-129 | Risks that the plan must carry: `medium-ids` parses review reports (highest risk; rollback is to drop the subcommand and skip the pass visibly); the chain count and package checks can refuse a legacy package that routes today (visible and fixable, nothing written); a well-formed wrong path passes the package check; an interrupted final review leaves a placed, unreviewed package that `gate` passes. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:211 | UNMATCHED (best ratio 0.35, task 3) |
| INF-130 | B == 0 with H >= 6 at a first review: no new trigger (row 4 gives `none`), because today's HIGH trigger needs a blocker (`refs/remediation.md:19-21`) and the owner added only M >= 10 for zero blockers. Named in the pull request. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:213 | task 21 (containment 0.66) |
| INF-131 | The Medium pass once per package history (this design) or once per run. Named in the pull request. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:214 | task 21 (containment 0.90) |
| INF-132 | What `--revise` of an already repaired package may do: it never regenerates, starts a new loop at 0 when finished, and gets no second Medium pass. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:215 | task 21 (containment 1.00) |
| INF-133 | Scope clearance in chat before `/sc:implement`: every file marked "no" in section 10, the new `medium-ids` subcommand, and the updated wording pins. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:216 | UNMATCHED (best ratio 0.50, task 10) |
| INF-134 | Follow-up issue, filed from `~/.claude/ISSUE-BACKLOG.md`, draft title "A placed repair package that was never re-reviewed passes the plan gate". | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:217 | task 21 (containment 1.00) |
| INF-135 | Issue 905 (opt-in Medium repair) overlaps; the coordinator closes or narrows it after this merges. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:218 | task 21 (containment 0.70) |
| INF-136 | Where a note below adds detail the design does not state, the plan names it as a clarification that the owner confirms in the same chat clearance as OQ-4 (call that confirmation OQ-6 in the plan). | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:236 | UNMATCHED (best ratio 0.39, task 11) |
| INF-137 | New plan: the route line is written only for `--route medium`; a golden copy of today's `place` output is captured by a test written before the code changes. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:240 | task 3 (containment 0.75) |
| INF-138 | New plan: every test that asserts new wording lives in, or is run only after, the task that writes that wording; no acceptance bullet names a result that an earlier task cannot reach. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:241 | task 4 (containment 0.62) |
| INF-139 | New plan: the task that edits `src/superclaude/agents/workflow-reviser.md` also copies the plugin twin in the same task. The same rule holds for every other file that has a pinned twin (the skill files and `commands/workflow.md` are pinned together by `tests/commands/test_workflow_command.py:93-103`): the task that edits one refreshes its twin, or its acceptance names the later task that does. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:242 | task 21 (containment 0.75) |
| INF-140 | New plan: a `## Risks` section before the first phase states the four risks (the report parser and its rollback, legacy-package refusals, a well-formed wrong path passing, an interrupted final review leaving an unreviewed package that `gate` passes) plus the agent body-hash pins of F7. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:244 | UNMATCHED (best ratio 0.41, task 11) |
| INF-141 | New plan: the closing task writes `./artifacts/pr-notes.md` in the package, holding the dispositions of the old wording copies, OQ-1, OQ-2, OQ-6 and the OQ-5 follow-up draft (title and body), which the pull-request step copies. The executor files no issue and posts nothing. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:245 | task 21 (containment 0.91) |
| INF-142 | New plan: those pins are named, the four hashes are recomputed with the test's own rule (`hashlib.sha256` of the text after the closing `---` of the frontmatter), and the issue 769 owner's yes is a precondition listed next to the OQ-4 scope clearance (part of the OQ-6 confirmation). The plan states that the pins must not be refreshed without that yes. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:246 | task 20 (containment 0.72) |
| INF-143 | New plan (no change to the printed JSON shape): the order of k is defined and documented as the `--review` reports in the order given, then `artifacts/prior-findings.md` of the package, then that file of each archived ancestor nearest first; | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:247 | task 10 (containment 0.87) |
| INF-144 | The new plan opens with a phase that writes every new or rewritten test and records that it fails on the unchanged code (`./artifacts/` evidence), before any production change. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:251 | UNMATCHED (best ratio 0.53, task 3) |
| INF-145 | goes into the acceptance bullets of the last task, because the quality gate allows no verification-only task. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:252 | UNMATCHED (best ratio 0.50, task 21) |
| INF-146 | The failure-injection tests include the all-ids-rejected case (`release`, no placement, no final review). | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:252 | task 3 (containment 0.82) |
| INF-147 | The protocol-text task rewrites both lines and the prose-pin task updates that pin. `src/superclaude/commands/workflow.md` lines 44, 100 and `SKILL.md` line 101 also hold the old rule and are rewritten. The `mark once` step of the surgical route in `refs/remediation.md` section 2 must agree with the Medium route, where the one `mark` follows the final review. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:253 | task 11 (containment 0.70) |
| INF-148 | The `mark once` step of the surgical route in `refs/remediation.md` section 2 must agree with the Medium route, where the one `mark` follows the final review. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:253 | task 11 (containment 1.00) |
| INF-149 | so the reconcile rule is stated as: a report with no stated count is not a gap; the walk rule says whether the stop package's own `prior-findings.md` is read, and a package that never had one does not add to `unreadable`. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:254 | task 3 (containment 0.85) |
| INF-150 | Task text says how a `ValueError` from `route()` becomes an `E-REMEDIATE-*` exit 1 (`main` catches only `RemediateError` and `OSError`, `remediate.py:1417-1424`); the contract-free `route` example uses `--fix-cycles 0`; the check for removed flags is scoped to the routing text; every task has a `Covers:` line or a stated reason it has none. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:255 | UNMATCHED (best ratio 0.59, task 2) |
| INF-151 | the contract-free `route` example uses `--fix-cycles 0`; the check for removed flags is scoped to the routing text; every task has a `Covers:` line or a stated reason it has none. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:255 | task 2 (containment 0.70) |
| INF-152 | every task has a `Covers:` line or a stated reason it has none. | .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md:255 | task 3 (containment 0.83) |

## Inferred-claim audit

- `citations_inferred: 3`
- Inferred-fraction: `3 / 52` = 0.06

## Recommendations

### Recommendation R-001: Resolve F1 (P0)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`
- **Change:** delete Task 6 bullets 1 and 2 (P:109, P:110), since task 8 already holds them (P:136-137), or restate them in the plan's own "red until task 8" idiom. Task 6 keeps its `cmp` bullet (P:111).
- **Verifier:** re-read the changed plan lines and re-run the plan review: F1 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F1)
- **Priority:** P0

### Recommendation R-002: Resolve F2 (P0)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`
- **Change:** delete the bullet from task 19 (task 21's last bullet already holds the check) and make task 21's disposition list name the changed range correctly: tasks 11 to 17, plus the two docs files that task 19 itself changes (`docs/designs/surgical-remediation.md` and `docs/developer-guide/review-severity-rule.md`).
- **Verifier:** re-read the changed plan lines and re-run the plan review: F2 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F2)
- **Priority:** P0

### Recommendation R-003: Resolve F3 (P0)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`
- **Change:** select task 8's tests by name or node id (the CLI, reader and package-validation tests of task 2 and the route tests of task 1) instead of by substring, and keep the TEST:1158 pin out of the list.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F3 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F3)
- **Priority:** P0

### Recommendation R-004: Resolve F4 (P1)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`
- **Change:** in task 12 list lines 83 (both clauses), 88, 90, 91 and 93, and give this wording for the sentences: "the link flags are repeated only when the final package is the regenerated package itself". State that S:253 overrides MR:302 for line 83. Add one pin in task 4 for the new wording.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F4 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F4)
- **Priority:** P1

### Recommendation R-005: Resolve F5 (P1)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`
- **Change:** add Task 18 to task 21's `Depends on` line.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F5 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F5)
- **Priority:** P1

### Recommendation R-006: Resolve F6 (P1)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`
- **Change:** name those tests in tasks 2 and 3, and state in task 2 that its fixtures write the contract text by hand.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F6 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F6)
- **Priority:** P1

### Recommendation R-007: Resolve F8 (P1)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`
- **Change:** state in task 10 that for a report found at `artifacts/prior-findings.md` the count is read from `finding_counts` of the package contract, and add a task 3 fixture for it.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F8 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F8)
- **Priority:** P1

### Recommendation R-008: Resolve F9 (P1)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`
- **Change:** apply the id rule and the at-most-once rule to `supersedes` in task 5 or task 6, and add one refusal case to task 2.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F9 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F9)
- **Priority:** P1

### Recommendation R-009: Resolve F10 (P1)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`
- **Change:** add the file to task 14, or record it in `pr-notes.md` as left for the owner's scope decision.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F10 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F10)
- **Priority:** P1

### Recommendation R-010: Resolve F11 (P2)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`
- **Change:** optional. Name REF line 67 in task 11.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F11 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F11)
- **Priority:** P2

### Recommendation R-011: Resolve F12 (P2)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`
- **Change:** name the second report in task 3, or say "the recorded report".
- **Verifier:** re-read the changed plan lines and re-run the plan review: F12 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F12)
- **Priority:** P2

### Recommendation R-012: Resolve F13 (P2)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`
- **Change:** state the merge base in the bullet.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F13 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F13)
- **Priority:** P2

### Recommendation R-013: Resolve F14 (P2)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`
- **Change:** none for the plan.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F14 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F14)
- **Priority:** P2

### Recommendation R-014: Resolve F15 (P2)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`
- **Change:** say 637-707 at all three sites.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F15 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F15)
- **Priority:** P2

### Recommendation R-015: Resolve F16 (P2)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`
- **Change:** add line 14 to task 15.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F16 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F16)
- **Priority:** P2

### Recommendation R-016: Resolve F17 (P2)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`
- **Change:** record the point in `pr-notes.md`.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F17 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F17)
- **Priority:** P2

### Recommendation R-017: Resolve F18 (P2)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`
- **Change:** state the refusal for an unreadable archived contract in task 6, and ask for the pytest summary line (passed, skipped) in the red-run files.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F18 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F18)
- **Priority:** P2

## Findings block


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
