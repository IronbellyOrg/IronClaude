# Reflection report (UC-1, pre-execution, Tier 2), review 2 of 3

- Mode: pre. Spec: `.dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/source.md`. Tasklist: `.dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/TASK-WF-designPlanFixes-20261218-125911.md`.
- Tier reached: 2 (parse-density guard: 58 inferred requirement rows, 0 parsed; `coverage_degraded: parsed-sparse`). Engine: panel (sonnet t5a-1 analyzer, haiku t5b-1 qa), calibrator opus, merge by `sc-adversarial-protocol` (convergence 0.80, status partial).
- Verdict: FAIL. Blocking 3 (Missing 0, Decision 3, Safety 0), Medium 3, Note 1. `finding_counts: {blocking: 3, label_high: 0, medium: 3, note: 1}`.
- Coverage: `coverage_pct` null; `coverage_pct_union` 0.9483 (55 of 58 inferred rows matched; INF-007, INF-008 and INF-031 unmapped by arithmetic only); `S_dev_density` 0.0517.
- Degraded notes: executor class unresolved; single vendor ensemble; the haiku reviewer's self-report named a different vendor (`identity_mismatch_suspected: true`); codegraph does not index the shell and markdown files under review.
- Evidence validator: ran (agent). 45 citations of MR-1 to MR-7 were all founded. Two dropped items were re-checked: D-1 and D-2 each carry one overreaching citation (see the corrections section); both drops stand.
- No test was run by the review; every mechanism was read from files.

<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 2 (reviewer-2 card, haiku:qa) -->
<!-- Merge date: 2026-12-18 -->

# Merged review of the plan TASK-WF-designPlanFixes-20261218-125911

<!-- Source: Variant 2 (summary and outcome line), Refactor plan Change 1 -->
- **Verdict**: FAIL (three Blocking (Decision) findings remain).
- **Counts**: Blocking 3 (Decision 3, Missing 0, Safety 0), Medium 3, Note 1, total 7; dropped 2.
- **Convergence**: 0.80 (12 of 15 points agreed, threshold 0.80). Status CONVERGED, exactly at the threshold.
- **Base variant**: variant-2 (reviewer-2 card, haiku:qa). Findings from variant-1 (reviewer-1 card, sonnet:analyzer) were merged in.
- **Unresolved grade split**: MR-4 (advocates ended split, Medium against Blocking (Decision)); the orchestrator applied the grading rule and set Medium.
- **Citation lines corrected**: Variant 1 cites plan lines 29 above the real plan; its 170 is real 141, its 215 is real 186, its 93 is 64, its 199 is 170, its 114 is 85, its 81 is 52. Variant 2's plan lines were real.
- **No test was run by the debate**: every mechanism was read from files, not observed in a run.
- **Citation prefixes used below**: `plan:N` is line N of `.dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/TASK-WF-designPlanFixes-20261218-125911.md`; `spec:N` is line N of `.dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/source.md`. Every other path is repo-relative.

## Merged findings

<!-- Source: Variant 1 F1 (unique to Variant 1), Refactor plan Change 2 -->
### MR-1

- **Merges**: Variant 1 F1.
- **Grade**: Blocking (Decision).
- **Category**: missing-requirement.
- **Claim**: Task 8 changes SKILL.md line 44, but `tests/skills/test_worker_contract.py` classifies that line by its exact stripped text, so the new line is unclassified and the old entry stale; the test file is in no task and not in the section 8 allowed set, and only Task 11's full suite runs it.
- **Condition and fix**: this holds only if the exception sentence stays on line 44. A separate physical line with no write verb avoids it (`gh workflow run` is not in the audit regex). The audit scans every file under `src/superclaude/{skills,commands,agents}`, so the new script's header, the new promote.md section and the command text must add no line matching `gh api`, `gh pr` or the git write verbs (probe INV-002). The base passes this test, so the Task 11 base comparison cannot excuse the failure. The text must say where the sentence goes, or the owner must add the test file to the allowed set, and the audit test must be added to Task 8's acceptance.
- **Evidence**: plan:141 (Task 8 adds the sentence at line 44), plan:146 (Task 8 acceptance runs three other files), plan:186 (Task 11 gate); spec:110, spec:202; `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:44`; `tests/skills/test_worker_contract.py:3234-3245` (audit roots and write-verb regex), `:3275-3296` (scan keyed on the stripped line), `:3299-3305` (unclassified check), `:4827-4831` (the entry for SKILL.md line 44), `:5221-5222` and `:5225-5229` (the two tests).
- **Debate evidence**: diff point C-001, level 3. Mechanism confirmed by both advocates and by the probe (INV-001, INV-002); the two tests carry no skip mark. Round 1: Variant 1 advocate Blocking (Decision, also Missing) 85%; Variant 2 advocate Blocking (Missing) 91%, conditional on the same line. Round 2: both Blocking (Decision) with the same-line condition (the spec names no absent deliverable; the fix changes Task 8's instruction and acceptance). Safety is not in play: the plan text does not itself act outside scope, an executor would have to improvise. Confidence 90%.

<!-- Source: Variant 2 F1 (base finding, regraded and re-cited), Refactor plan Change 3 -->
### MR-2

- **Merges**: Variant 2 F1.
- **Grade**: Blocking (Decision). The card said Blocking (Missing); both advocates ended at Decision.
- **Category**: contradiction.
- **Claim**: Task 4's tests pin the interim state ("the interim line, and no `workflow run` call yet") while Task 5 removes the interim line and requires the whole test file to pass; Task 5 only adds tests and never retires or revises the Task 4 ones, so its acceptance cannot pass as written.
- **Evidence**: plan:83 (the interim body stays until Task 5), plan:85 (the pinned test expectation), plan:97 (Task 5 replaces the interim line), plan:99 (Task 5's test paragraph only adds), plan:102 (whole file passes), plan:105 (interim line gone); spec:213, spec:218.
- **Debate evidence**: diff point C-005, level 3. Unique to Variant 2 (Variant 1's summary says every task depends only on lower numbers and missed it). Round 1: Variant 1 advocate called it real, Blocking (Decision) 70%; Variant 2 advocate Blocking (Missing) 98%. Round 2: Variant 2 advocate conceded Decision (the spec names no separate deliverable of replacement assertions; the fix changes a named test expectation and a named acceptance check, spec:213-225). Confidence 95%.

<!-- Source: Variant 2 F3 (base finding, narrowed), Refactor plan Change 4 -->
### MR-3

- **Merges**: Variant 2 F3.
- **Grade**: Blocking (Decision).
- **Category**: contradiction.
- **Claim**: Task 11's gate reads "all pass, or every full-suite failure is also present on a clean checkout", so the base comparison can excuse a failing `make lint` or `make verify-sync`; the spec limits the base comparison to full-suite failures, so the "or" must attach only to the full-suite item.
- **Detail**: a new focused-test failure cannot escape (it also fails the full suite and is absent on the base); the Variant 2 advocate withdrew the claim that it escapes. Caveat from probe INV-010 (unverified, lint was not run): the spec has no rule for a lint or verify-sync failure that also exists on the base.
- **Evidence**: plan:186 (Variant 1 cited 215 for the same bullet); spec:198, spec:217.
- **Debate evidence**: diff points C-006 and X-002, level 3. Unique to Variant 2. Round 1: Variant 1 advocate Blocking (Decision) for lint and sync only, 55%; Variant 2 advocate Blocking (Decision) 99%. Round 2: both agree on the narrowed text. Confidence 95%.

<!-- Source: Variant 1 F4 (Minor) merged with Variant 2 F2 (Blocking (Decision)); both variants, Refactor plan Change 5 -->
### MR-4

- **Merges**: Variant 1 F4 and Variant 2 F2 (the only point both cards share).
- **Grade**: Medium. The grade is UNRESOLVED in the debate (Variant 1 card Minor, Variant 2 card Blocking (Decision)); the orchestrator applied the rule.
- **Category**: unpassable-check.
- **Claim**: Task 4's test that hides `timeout` builds a PATH folder from a listed set (bash, jq, sed, awk, tr, date, sleep) that omits `dirname` (the SELF_DIR line), `cut` (`clip`) and the fake `gh`, so the list as written cannot load `common.sh`.
- **Why Medium**: the governing clause "the tools the script needs" is correct and the list is parenthetical; correcting it is a mechanical addition that changes no named decision, behavior, required output or acceptance check (the test still has to show normal lines with `timeout` hidden), and the executor's own red run exposes it. Spec section 10 itself gives no list (spec:236).
- **Evidence**: plan:85 (Variant 1 cited 114; Variant 2 cited 85-88); `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:190` (`clip` uses `tr` and `cut`); `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:54` (`dirname` in SELF_DIR); `tests/skills/test_release_testing_protocol.py:532` (pins that SELF_DIR form for every script); `tests/skills/release_testing_fakes.py:430-437` (PATH starts with `bin_dir`, where the fake `gh` lives); spec:236.
- **Debate evidence**: diff points C-004, X-001 and shared assumption A-002. Same defect in both cards, different grade. Round 1: Variant 1 advocate Medium 70%; Variant 2 advocate Blocking (Decision) 98%. Round 2: Variant 1 advocate held Medium 70% (the list is an example under a correct clause, no existing test builds such a folder); Variant 2 advocate held Blocking (Decision) 90% (the parenthetical is not introduced as an example; the setup changes). Advocates split, no majority; UNRESOLVED in the debate. The orchestrator applied the rule and graded Medium. Probe INV-007 adds the fake `gh` to the omissions. Confidence 50% (split).

<!-- Source: Variant 1 F3 (unique to Variant 1), Refactor plan Change 6 -->
### MR-5

- **Merges**: Variant 1 F3.
- **Grade**: Medium.
- **Category**: other.
- **Claim**: From Task 3 (the script exists) to Task 10, `tests/skills/test_release_testing_e2e_install.py` asserts exactly four installed scripts and fails, and no acceptance check of Tasks 3 to 9 runs it, so the tree is red for six tasks until Task 10.
- **Evidence**: plan:60-64 (Task 3 creates the script), plan:75 (Task 3 acceptance runs three other files), plan:170 and plan:173 (Task 10; Variant 1 cited 199); spec:195; `tests/skills/test_release_testing_e2e_install.py:817-832`; `src/superclaude/cli/install_skill.py:52` (`shutil.copytree` copies the whole folder).
- **Debate evidence**: diff point C-003, level 2. Round 1: both advocates Medium (Variant 1 75%, Variant 2 98%); confirmed in Round 2. The spec places the install-test change without naming a task, so no named decision or acceptance check is wrong; the weakness is the red window. The test skips only when git, bash or jq is missing (`tests/skills/test_release_testing_e2e_install.py:30-33`), all present here. Confidence 95%.

<!-- Source: Variant 1 F5 (prose "Note (form only)"), split by grade; Refactor plan Change 7 -->
### MR-6

- **Merges**: Variant 1 F5 (the Files-table half).
- **Grade**: Medium.
- **Category**: other.
- **Claim**: SKILL.md line 40, the Files-table row of `common.sh`, says "the helpers the three scripts share"; Task 3 adds a fourth script that loads `common.sh` and edits the same table, and Task 7 rewords lines 17 and 71 only, so no task rewords line 40 and the row becomes false. A comment at `common.sh:9` ("the flags of the three scripts") has the same count. No test pins either.
- **Evidence**: `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:40`; plan:68 (Task 3 edits the Files table), plan:125 (Task 7 rewords lines 17 and 71), plan:134 (Task 7 acceptance names lines 17 and 71 only); `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:9`.
- **Debate evidence**: diff point C-008. Round 1: Variant 1 advocate Medium for line 40 (60%), Variant 2 advocate Note; Round 2: Variant 2 advocate conceded Medium (a false factual description, but no named decision or acceptance check depends on it). Confidence 90%.

<!-- Source: Variant 1 F5 (prose "Note (form only)"), split by grade; Refactor plan Change 7 -->
### MR-7

- **Merges**: Variant 1 F5 (the NOT_OUTPUT range half).
- **Grade**: Note.
- **Category**: other.
- **Claim**: Task 2 says the `NOT_OUTPUT` set spans lines 81 to 93 of the protocol test; it runs to line 102. The spec says 81-93 too, so this is form only.
- **Evidence**: plan:52 (Variant 1 cited 81); `tests/skills/test_release_testing_protocol.py:81-102`; spec:221.
- **Debate evidence**: diff point C-008. Note in both rounds, from both advocates.

## Dropped findings

<!-- Source: Variant 1 F2 (dropped), Refactor plan Change 8 -->
### D-1

- **Finding**: Variant 1 F2 (Blocking (Decision) in the card): Task 11's baseline is made with `git worktree add` under a `mktemp -d` path, and the card says the method must change.
- **Reason dropped (not real)**: the owner's brief for this work, as relayed in the invocation (it is not in the task package on disk), asks for exactly this method for the baseline comparison. Spec section 7 says only "a clean checkout" (spec:198). The same method has precedent: `.dev/issues/1385/progress.md:49` records a throwaway worktree under `mktemp -d` for the same comparison. The project `CLAUDE.md` ban on raw `git worktree add` is about project worktrees and has a stated exception for internal temporary checkouts. The Variant 1 advocate conceded in Round 2 (65%). The cleanup, fetch and detach steps that advocate then proposed are not required by the spec or by `CLAUDE.md` and were not adopted.

<!-- Source: Variant 2 F4 (dropped), Refactor plan Change 8 -->
### D-2

- **Finding**: Variant 2 F4 (Medium in the card): the coverage extraction omits requirements (script layout, `gh` operation limits, the complete allowed-file boundary).
- **Reason dropped (not a plan defect)**: it concerns the review's own input record (`artifacts/inferred-rows.json`), not the plan. The plan covers script layout (plan:64), the `gh` operation limits (plan:76, plan:111) and the file boundary (plan:24). The Variant 2 advocate withdrew it in Round 2 (99%).

## Observations (not findings)

<!-- Source: Variant 2 structure (header and outcome); invariant probe, Refactor plan Change 8 -->
- Probe INV-011 reports `docs/user-guide/commands.md:837` and `:847` and `docs/testing/release/G01-routing-help.md:188` as possibly stale. They are outside the spec's section 5 list and no test pins them. The debate orchestrator did not check them, and this merge did not either.
- Probe INV-004, INV-005 and INV-008 are LOW notes (see `invariant-probe.md`): the new script's shape checks first run at Task 8; the line numbers the plan cites move once Tasks 2 and 3 add rows to SKILL.md; any backticked `scripts/build-template.sh run ...` span in the seven text files is run as a command line after Task 8.

## Counts

<!-- Source: Variant 2 (header counts), Refactor plan Change 1 -->
| Grade | Count | Findings |
|---|---|---|
| Blocking (Decision) | 3 | MR-1, MR-2, MR-3 |
| Blocking (Missing) | 0 | none |
| Blocking (Safety) | 0 | none |
| Medium | 3 | MR-4, MR-5, MR-6 |
| Note | 1 | MR-7 |
| Total findings | 7 | |
| Dropped | 2 | D-1, D-2 |

Blocking total: 3 (Decision 3, Missing 0, Safety 0). Verdict: FAIL.

## Evidence-validator corrections (applied after the merge)

- MR-1, MR-2, MR-3, MR-6, MR-7: founded, no change.
- MR-4: founded. Wording precision: the missing `dirname` is what stops `common.sh` from loading (the `SELF_DIR` line); the missing `cut` only affects `clip` when a line is printed. The fix is the same: name `dirname`, `cut` and the fake `gh` in the PATH folder.
- MR-5: founded. Count precision: the install test is red from Task 3 (script created) through Task 9, seven tasks; Tasks 4 to 9 are the six that follow the creating task.
- D-1 (dropped): the drop stands, on the owner's brief (it asks for a clean `origin/integration` checkout made with `git worktree add` under a `mktemp -d` path, and says not to remove anything by hand) and the precedent in `.dev/issues/1385/progress.md:49`. The validator found that the reason's sentence about the project CLAUDE.md exception ("creates and removes its own checkout", four named cases) is overstated, so that sentence is withdrawn; the plan still has no removal step, which the brief wants.
- D-2 (dropped): the drop stands (the omission is in the review's own input record). The citation `plan:24` was overstated: it lists files not edited and is not the complete allowed set (that is `spec:202`).

## Final counts after the validator

- Blocking 3 (Decision 3: MR-1, MR-2, MR-3), Medium 3 (MR-4, MR-5, MR-6), Note 1 (MR-7).
- Route (`remediate.py route --blocking 3 --label-high 0 --medium 3 --fix-cycles 0`): to be printed by the script next.

## Findings block

```findings-v1
{"id": "MR-1", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "anchor": "In `SKILL.md`: at the origin-only rule (line 44) add the one exception sentence", "refs": ["tests/skills/test_worker_contract.py:4827-4831"], "claim": "Changing SKILL.md line 44 breaks the worker-contract audit that keys on that exact line."}
{"id": "MR-2", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "the interim line of Task 3 is gone", "refs": ["Task 4", "Task 5"], "claim": "Task 4 tests pin the interim line that Task 5 removes."}
{"id": "MR-3", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "so no failure is blamed on this change that the base also has", "refs": ["Task 11"], "claim": "The base comparison could excuse a failing lint or verify-sync."}
{"id": "MR-4", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "to the tools the script needs (`bash`, `jq`, `sed`, `awk`, `tr`, `date`, `sleep`)", "refs": ["Task 4", "scripts/promote.sh:54", "scripts/common.sh:190"], "claim": "The PATH folder tool list omits dirname, cut and the fake gh, so common.sh cannot load."}
{"id": "MR-5", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "the installed `scripts/` folder must list `build-template.sh`, `common.sh`, `file-tests.sh`, `promote.sh`, `record.sh`", "refs": ["Task 3", "Task 10", "tests/skills/test_release_testing_e2e_install.py:817-832"], "claim": "The install test is red from Task 3, where the script is created, until Task 10, and no acceptance check of Tasks 3 to 9 runs it."}
{"id": "MR-6", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Add a row for `scripts/build-template.sh` to the Files table of `SKILL.md`", "refs": ["Task 3", "SKILL.md:40", "scripts/common.sh:9"], "claim": "SKILL.md line 40 and the common.sh comment say the three scripts, and no task rewords them."}
{"id": "MR-7", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "add `CODER_REPO`, `CODER_WORKFLOW` and `CODER_REF` to `NOT_OUTPUT` (lines 81 to 93)", "refs": ["Task 2"], "claim": "NOT_OUTPUT spans lines 81 to 102, not 81 to 93 (form only)."}
```
