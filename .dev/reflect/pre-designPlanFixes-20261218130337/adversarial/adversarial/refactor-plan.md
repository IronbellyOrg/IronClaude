# Refactoring Plan: Merge into Base (Variant 2)

## Overview
- Base: Variant 2 (reviewer-2 card, haiku:qa), `variant-2-original.md`
- Incorporating strengths from: Variant 1 (reviewer-1 card, sonnet:analyzer), `variant-1-original.md`
- Output shape required by the caller: ONE deduplicated list of findings. Each entry: id, which card finding(s) it merges, final grade (Blocking (Decision|Missing|Safety), Medium or Note), one-line claim, evidence file:line (real lines, checked by Reading), debate evidence for the grade. Plus a list of dropped findings with the reason, and a statement of the citation lines that were corrected.
- Planned changes: 8 (7 merged findings + the dropped list and header)
- Risk level: Low (the merged review is a new document; no input is edited)

All texts below are the final wording decided from the debate. The merge-executor assembles them, adds provenance tags, re-reads each cited file:line to confirm it, and logs any mismatch (it fixes only a wrong line number, never a claim).

## Planned Changes

### Change 1: Header, verdict and counts (from Base, Variant 2 structure)
- **Source**: Variant 2 summary and outcome line
- **Target**: top of `merged-review.md`
- **Rationale**: Variant 2 states an outcome (COMP-4) and what was not run; Variant 1 has neither.
- **Integration point**: Verdict FAIL (three Blocking (Decision) findings remain). Counts: Blocking 3 (Decision 3, Missing 0, Safety 0), Medium 3, Note 1, total 7, dropped 2. Convergence 0.80 (12 of 15 points agreed, threshold 0.80), status CONVERGED at the threshold. Base variant: variant-2. One unresolved grade split (MR-4) settled by the orchestrator with the rule. Statement: "Citation lines corrected: Variant 1 cites plan lines 29 above the real plan; its 170 is real 141, 215 is 186, 93 is 64, 199 is 170, 114 is 85, 81 is 52. Variant 2's plan lines were real." Statement that the debate did not run any test; mechanisms were read from files.
- **Risk**: Low

### Change 2: MR-1 from Variant 1 F1 (unique to Variant 1)
- **Source**: Variant 1, F1 (`findings_prose.F1` and findings-v2 F1)
- **Target**: new entry MR-1, Blocking (Decision), category missing-requirement
- **Claim (one line)**: Task 8 changes SKILL.md line 44, but `tests/skills/test_worker_contract.py` classifies that line by its exact stripped text, so the new line is unclassified and the old entry stale; the test file is in no task and not in the section 8 allowed set, and only Task 11's full suite runs it.
- **Detail to carry**: holds if the exception sentence stays on line 44; a separate physical line with no write verb avoids it (`gh workflow run` is not in the audit regex); the audit scans every file under `src/superclaude/{skills,commands,agents}` (so the new script's header, the new promote.md section and the command text must add no line matching `gh api`, `gh pr` or the git write verbs; probe INV-002); the base passes this test, so the Task 11 base comparison cannot excuse the failure. What must change in the text: say where the sentence goes, or have the owner add the test file to the allowed set, and add the audit test to Task 8's acceptance.
- **Evidence (real lines)**: plan `.dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/TASK-WF-designPlanFixes-20261218-125911.md:141` (V1 cited 170), `:146` (Task 8 acceptance runs three other files), `:186` (V1 cited 215, the Task 11 gate); spec `.dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/source.md:110`, `:202`; `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:44`; `tests/skills/test_worker_contract.py:3233-3246` (audit roots, regex), `:3275-3296` (scan keyed on the stripped line), `:3299-3305`, `:4827-4831` (the entry), `:5221`, `:5225-5229`.
- **Debate evidence**: C-001, diff point L3. Mechanism confirmed by both advocates and by the probe (INV-001, INV-002); the two tests carry no skip mark. Round 1: V1 advocate Blocking (Decision, also Missing) 85%; V2 advocate Blocking (Missing) 91%, conditional on the same line. Round 2: both Blocking (Decision) with the same-line condition (V2 advocate: the spec names no deliverable that is absent, the fix changes Task 8's instruction and acceptance). Safety not in play: the plan text does not itself act outside scope; an executor would have to improvise. Confidence 90%.
- **Risk**: Low

### Change 3: MR-2 from Variant 2 F1 (base finding, regraded and re-cited)
- **Source**: Variant 2, F1
- **Target**: entry MR-2, Blocking (Decision) (the card said Missing), category contradiction
- **Claim (one line)**: Task 4's tests pin the interim state ("the interim line, and no `workflow run` call yet") while Task 5 removes the interim line and requires the whole test file to pass; Task 5 only adds tests and never retires or revises the Task 4 ones, so its acceptance cannot pass as written.
- **Evidence (real lines)**: plan `:83` (interim body stays until Task 5), `:85` (the pinned test expectation), `:97` (Task 5 replaces the interim line), `:99` (Task 5's test paragraph only adds), `:102` (whole file passes), `:105` (interim line gone); spec `source.md:213`, `:218`.
- **Debate evidence**: C-005, L3. Unique to Variant 2 (Variant 1's summary says every task depends only on lower numbers and missed it). Round 1: V1 advocate called it real, Blocking (Decision) 70%; V2 advocate Blocking (Missing) 98%. Round 2: V2 advocate conceded Decision (the spec names no separate deliverable of replacement assertions; the fix changes a named test expectation and a named acceptance check, `source.md:213-225`). Confidence 95%.
- **Risk**: Low

### Change 4: MR-3 from Variant 2 F3 (base finding, narrowed)
- **Source**: Variant 2, F3
- **Target**: entry MR-3, Blocking (Decision), category contradiction
- **Claim (one line)**: Task 11's gate reads "all pass, or every full-suite failure is also present on a clean checkout", so the base comparison can excuse a failing `make lint` or `make verify-sync`; the spec limits the base comparison to full-suite failures, so the "or" must attach only to the full-suite item.
- **Detail to carry**: a new focused-test failure cannot escape (it also fails the full suite and is absent on the base); Variant 2's advocate withdrew the claim that it escapes. Caveat from probe INV-010 (unverified, lint was not run): the spec has no rule for a lint or verify-sync failure that also exists on the base.
- **Evidence (real lines)**: plan `:186` (V1 cited 215 for the same bullet); spec `source.md:198`, `:217`.
- **Debate evidence**: C-006 and X-002, L3. Unique to Variant 2. Round 1: V1 advocate Blocking (Decision) for lint and sync only, 55%; V2 advocate Blocking (Decision) 99%. Round 2: both agree on the narrowed text. Confidence 95%.
- **Risk**: Low

### Change 5: MR-4 merging Variant 1 F4 and Variant 2 F2 (the only point both cards share)
- **Source**: Variant 1 F4 (Minor) and Variant 2 F2 (Blocking (Decision))
- **Target**: entry MR-4, Medium, category unpassable-check
- **Claim (one line)**: Task 4's test that hides `timeout` builds a PATH folder from a listed set (bash, jq, sed, awk, tr, date, sleep) that omits `dirname` (the SELF_DIR line), `cut` (`clip`) and the fake `gh`, so the list as written cannot load `common.sh`.
- **Why Medium**: the governing clause "the tools the script needs" is correct and the list is parenthetical; correcting it is a mechanical addition that changes no named decision, behavior, required output or acceptance check (the test still has to show normal lines with `timeout` hidden), and the executor's own red run exposes it. Spec section 10 itself gives no list (`source.md:236`).
- **Evidence (real lines)**: plan `:85` (V1 cited 114; V2 cited 85-88); `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:190` (`clip` uses `tr` and `cut`); `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:54` (`dirname` in SELF_DIR); `tests/skills/test_release_testing_protocol.py:532` (pins that SELF_DIR form for every script); `tests/skills/release_testing_fakes.py:430-437` (the fake `gh` lives in `bin_dir`, first on PATH); spec `source.md:236`.
- **Debate evidence**: C-004, X-001, A-002. Same defect, both cards, different grade. Round 1: V1 advocate Medium 70%; V2 advocate Blocking (Decision) 98%. Round 2: V1 advocate held Medium 70% (list is an example under a correct clause, no existing test builds such a folder); V2 advocate held Blocking (Decision) 90% (the parenthetical is not introduced as an example; the setup changes). Advocates split, no majority; UNRESOLVED in the debate. The orchestrator applied the rule and graded Medium. Probe INV-007 adds the fake `gh` to the omissions. Confidence 50% (split).
- **Risk**: Medium (grade settled by the orchestrator, flagged in the contract)

### Change 6: MR-5 from Variant 1 F3 (unique to Variant 1)
- **Source**: Variant 1, F3
- **Target**: entry MR-5, Medium, category other
- **Claim (one line)**: From Task 3 (the script exists) to Task 10, `tests/skills/test_release_testing_e2e_install.py` asserts exactly four installed scripts and fails, and no acceptance check of Tasks 3 to 9 runs it, so the tree is red for six tasks until Task 10.
- **Evidence (real lines)**: plan `:60-64` (Task 3 creates the script), `:75` (Task 3 acceptance runs three other files), `:170` and `:173` (Task 10, V1 cited 199); spec `source.md:195`; `tests/skills/test_release_testing_e2e_install.py:817-832`; `src/superclaude/cli/install_skill.py:52` (`shutil.copytree` copies the whole folder).
- **Debate evidence**: C-003, L2. Round 1 both advocates Medium (V1 75%, V2 98%); confirmed Round 2. The spec places the install-test change without naming a task, so no named decision or acceptance check is wrong; the weakness is the red window. The test skips only when git, bash or jq is missing (`:30-33`), all present here. Confidence 95%.
- **Risk**: Low

### Change 7: MR-6 and MR-7 from Variant 1 F5 (split by grade)
- **Source**: Variant 1, F5 (prose "Note (form only)")
- **Target**: MR-6 Medium and MR-7 Note, both category other
- **MR-6 claim**: SKILL.md line 40, the Files-table row of `common.sh`, says "the helpers the three scripts share"; Task 3 adds a fourth script that loads `common.sh` and edits the same table, and Task 7 rewords lines 17 and 71 only, so no task rewords line 40 and the row becomes false. A comment at `common.sh:9` has the same phrase. No test pins either. Evidence: `SKILL.md:40`; plan `:68`, `:125`, `:134`; `common.sh:9`. Debate: C-008, Round 1 V1 advocate Medium for line 40 (60%), V2 advocate Note; Round 2 V2 advocate conceded Medium (a false factual description, but no named decision or acceptance check depends on it). Confidence 90%.
- **MR-7 claim**: Task 2 says the `NOT_OUTPUT` set spans lines 81 to 93 of the protocol test; it runs to line 102. The spec says 81-93 too, so this is form only. Evidence: plan `:52` (V1 cited 81); `tests/skills/test_release_testing_protocol.py:81-102`; spec `source.md:221`. Debate: Note in both rounds, both advocates.
- **Risk**: Low

### Change 8: Dropped findings list and observations
- **D-1 = Variant 1 F2** (Task 11 baseline made with `git worktree add` under `mktemp -d`; the card says the method must change). Dropped, not real. Reason: the owner's brief for this work, as relayed in the invocation (it is not in the task package on disk), asks for exactly this method for the baseline comparison; spec section 7 says only "a clean checkout" (`source.md:198`); the same method has precedent (`.dev/issues/1385/progress.md:49`, a throwaway worktree under `mktemp -d` for the same comparison); the project `CLAUDE.md` ban on raw `git worktree add` is about project worktrees and has a stated exception for internal temporary checkouts; Variant 1's advocate conceded in Round 2 (65%). The cleanup, fetch and detach steps its advocate then proposed are not required by the spec or by `CLAUDE.md` and were not adopted.
- **D-2 = Variant 2 F4** (coverage extraction omits requirements). Dropped, not a plan defect. Reason: it concerns the review's own input record (`artifacts/inferred-rows.json`), not the plan; the plan covers script layout (plan `:64`), the `gh` operation limits (`:76`, `:111`) and the file boundary (`:24`); Variant 2's advocate withdrew it in Round 2 (99%).
- **Observations, not findings**: probe INV-011 reports `docs/user-guide/commands.md:837` and `:847` and `docs/testing/release/G01-routing-help.md:188` as possibly stale; they are outside the spec's section 5 list and no test pins them (not checked by the orchestrator). Probe INV-004, INV-005, INV-008 are LOW notes (see `invariant-probe.md`).

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| S-001 | Variant 1's labels (Minor, Note (form only)) | Grades are taken from the invocation's rule, not from card labels; "Minor" is not a grade of the rule. |
| S-002 | Variant 1's plan line numbers | They are 29 lines above the real plan; every merged citation uses the real line (corrections listed in the header). |
| C-001 subtype | Blocking (Missing) (Variant 2 advocate, Round 1) | Both advocates ended at Decision: the spec names no absent deliverable, the fix changes a named instruction and acceptance check. |
| C-005 subtype | Blocking (Missing) (Variant 2 card and advocate, Round 1) | Conceded by the Variant 2 advocate in Round 2 for the same reason. |
| C-004 grade | Blocking (Decision) (Variant 2) | Not adopted: the correction is mechanical and changes no named decision, behavior, output or check; the debate stayed split, the orchestrator applied the rule. |
| C-002 | Change of the baseline method (Variant 1 F2) | Not real, see D-1. |
| C-007 | Coverage-extraction finding (Variant 2 F4) | Not a plan defect, see D-2. |
| Category label | Variant 2's "Drift" on every deviation | The cards audit a plan before execution; the finding categories of the findings-v2 block (missing-requirement, unpassable-check, contradiction, other) describe these gaps; none is an unauthorized departure. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | Wrong counts in the header | Recount from the entries |
| 2-4 | Low | A claim mis-stated | Re-read the cited lines and fix the wording |
| 5 | Medium | Grade of MR-4 contested | The split is recorded in `merge-log.md` and `merged-verdict.yaml`; the owner can regrade |
| 6-7 | Low | Wrong grade of a minor item | Edit the entry |
| 8 | Low | A real finding lost | The dropped list names the reason; the original cards are kept as `variant-1-original.md` and `variant-2-original.md` |

## Review Status
- [x] Auto-approved (default, no `--interactive`)
- Approved by: auto
- Approval timestamp: 2026-12-18T13:55:00Z
