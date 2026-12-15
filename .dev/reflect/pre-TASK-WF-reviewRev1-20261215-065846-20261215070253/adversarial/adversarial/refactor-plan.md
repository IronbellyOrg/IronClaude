# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 (sonnet:analyzer, reviewer-1), `variant-1-original.md`
- Incorporating strengths from: Variant 2 (haiku:qa, reviewer-2), `variant-2-original.md`; and the judge-verified Round 2.5 probe items (`invariant-probe.md`)
- Merged output: `../merged-verdict.md` (its stub already exists with placeholders; fill each placeholder in place)
- Planned changes: 7
- Risk level: Low overall (text transcription of judge rulings; no decision is left to the merge executor)
- Grading rule (from the team lead, applied exactly): Blocking only when correcting the text would change a named decision, recommendation, destination, required behaviour, outcome, acceptance check or quoted number that the deliverable rests on (Decision), or a required deliverable or step named by the task or acceptance criteria is absent in substance (Missing), or following the text or running the code it quotes would lose or expose data, break a safety boundary, or act outside the declared scope (Safety); a task whose own acceptance check cannot pass as written is Blocking (Decision). A real defect in substance that nothing named rests on is Medium. A defect of form only (wording, label, wrong line number on a true statement) is a Note. Reviewer labels (CRITICAL, MAJOR) are information, never the grade. Findings that are false, duplicates of a kept finding, or unsupported are Rejected, with the reason.
- Path shorthand used in the rows: "plan" = `.dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md`; "source.md" = the spec beside it; other paths are from the repo root `/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names`; the implement protocol is `/home/coder/.claude/skills/sc-implement-protocol/`.

## Planned Changes

The merge executor transcribes the rows below verbatim into the table of `../merged-verdict.md` (columns: merged id | source ids (with calibrated confidence) | final grade | grade basis (rule, affected task, evidence re-read) | repair). It does not change a grade, a citation or a repair.

### Change 1: Apply the judge's grades to the seven base findings (base, restructure)
- **Source**: Variant 1 findings-v2 F1 to F7 (V1:43-77), debate scoring matrix (`debate-transcript.md`), judge verification table
- **Target**: merged table rows M1 to M7 (restructure)
- **Rationale**: Round 2 concessions (C-003, C-004, C-006 to Note, conceded by the V1 advocate in `debate/round2-v1.md`); judge re-reads listed in `debate-transcript.md`, section "Judge verification of disputed claims"
- **Integration point**: rows M1 to M7 below
- **Risk**: Low

### Change 2: Lead M1 with Variant 2's assumption-free proof and add its remedy (from Variant 2)
- **Source**: Variant 2 gap 1 and F1 (V2:14-18, :29-34)
- **Target**: row M1 (insert into grade basis and repair)
- **Rationale**: debate point C-001: both advocates grade it Blocking; the V1 advocate conceded the PASS-text proof is the cleanest and alone sufficient (`debate/round2-v1.md`, section 5); the V2 advocate showed the cut-from failure is conditional on timing (plan:116-118)
- **Integration point**: row M1 below
- **Risk**: Low

### Change 3: Merge Variant 2 F2 into base F5 (duplicate)
- **Source**: Variant 2 gap 2 and F2 (V2:19-22, :35-39)
- **Target**: row M5
- **Rationale**: diff points C-002, X-001, A-001: the same defect; grade Note by the judge (V1 advocate Note, V2 advocate Rejected; facts true, defect is form only)
- **Integration point**: row M5 below
- **Risk**: Low

### Change 4: Add Variant 2 F3 as a Rejected row and a tooling note
- **Source**: Variant 2 gap 3 and F3 (V2:24-28, :40-43)
- **Target**: row M8 and section "Tooling note (outside the plan grade)"
- **Rationale**: diff point C-008: both advocates Rejected it as a plan finding (V2 advocate conceded in Round 1)
- **Integration point**: row M8 and the tooling note below
- **Risk**: Low

### Change 5: Correct the base's citation errors inside M1
- **Source**: judge verification (diff point C-009)
- **Target**: row M1 grade basis
- **Rationale**: `tests/identity/test_staging_parity.py` has 217 lines (cite `:589-590` wrong, real `:216-217`); plan:116 lists the extra-name case as a defect case
- **Integration point**: row M1 below (already worded)
- **Risk**: Low

### Change 6: Add the judge-verified invariant-probe rows (from Round 2.5)
- **Source**: `invariant-probe.md` (INV-002, INV-003, INV-004, INV-005, INV-006, INV-007, INV-017; INV-001 is folded into M1's repair)
- **Target**: a second table, "Invariant-probe findings verified by the judge (not raised by either card)", rows P1 to P7
- **Rationale**: the probe gate blocked convergence on INV-001 and INV-002; the judge re-read each kept item (column "Judge check" of `invariant-probe.md`)
- **Integration point**: after the card table
- **Risk**: Low (each row says it comes from the probe, not from a reviewer)

### Change 7: Fill the remaining placeholders
- **Target**: Verdict, Convergence, Grading rule applied, Tooling note, Counts, provenance header (base and merge date)
- **Content**: the "Exact text" blocks below
- **Risk**: Low

### Exact text: Verdict
**FAIL.** Two Blocking findings remain: M1 (Task 5's own acceptance check cannot pass as written; both reviewers) and P1 (Task 12's own acceptance check cannot pass as written; found by the invariant probe and verified by the judge). Reviewer-1's second blocking finding (Task 9, M2) and reviewer-2's second blocking finding (the P2 read command, M5) do not meet the Blocking rule and are Notes.

### Exact text: Convergence
Convergence score 0.71 (10 of 14 diff points agreed after Round 2; threshold 0.80; depth standard, so no Round 3). Status NOT_CONVERGED; the invariant-probe gate also blocked on 2 HIGH unaddressed items (INV-001, INV-002). Unresolved debate points: C-001 (winner only; both grade it Blocking), C-002 and X-001 (Note against Rejected), C-009 (winner only). The judge decided every unresolved point and both HIGH items on the real files (`adversarial/debate-transcript.md`, section "Judge verification of disputed claims").

### Exact text: Grading rule applied
Copy the grading rule from this plan's Overview verbatim, then add: "Labels in the source cards (CRITICAL, MAJOR, MINOR) were not used as grades. A row tagged safety-conditional names an outward or data effect that happens only in some branches; the judge found the Safety clause not met and graded it Medium, and the tag is kept so a later gate can re-check it."

### Exact rows: card findings (table 1)

| merged id | source ids (calibrated confidence) | final grade | grade basis (rule; affected task; evidence re-read) | repair |
|---|---|---|---|---|
| M1 | reviewer-1:F1 (0.80); reviewer-2:F1 (0.88) | Blocking | Decision: Task 5's own acceptance check cannot pass as written. plan:116 lists as a preservation case (must pass before and after, plan:26, plan:123) "equal sets (expected `PASS`, and the PASS text says how many job names of the `Tests` workflow were equal on both heads ...)"; the unchanged `ci_checks` prints `f"{len(got)} checks, the same names as the latest merged pull request; every workflow ran"` (`scripts/staging_parity.py:652-655`), so this case fails in the saved before-run under any fixture. Conditional extras: the missing-job preservation case fails before if its test drives only the new jobs answer (the old code reads only check-runs, `scripts/staging_parity.py:576-581, 611, 636`; the fake gives one check-runs answer for every sha, `tests/identity/conftest.py:155-156`); the moved cut-from case (`tests/identity/test_staging_parity.py:216-217`) fails before only if its override is moved before the saved run (plan:118 puts the move after "Save the run", plan:116); if both answers are driven, the empty-proof and unreadable-jobs defect cases pass before (`scripts/staging_parity.py:612-613, 639, 650-651`; probe INV-001). Card errors (Notes): reviewer-1 cites `test_staging_parity.py:589-590` (the file has 217 lines; real place :216-217) and its findings-v2 claim calls the extra-name case a preservation case (plan:116 lists it as a defect case). | In Task 5, move the new-PASS-text assertion to a defect case, state one rule for driving the fake (jobs answer only, or both answers) and relabel every case whose before-run result that rule flips, keep each moved case in its old check-runs form until the before-run is saved, and write and run the P2 pin before the runbook edit. |
| M2 | reviewer-1:F2 (0.60) | Note | Form (wording ambiguity); Task 9. The mechanism is real: `WRITE_VERB_RE` matches `gh pr` (`tests/skills/test_worker_contract.py:3137-3140`) and an unregistered hit fails (`:3194-3201`); `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:376` has no token and no registry entry today. But the fixed words of plan:187 ("use the words `the local checkout may be rebased at level 0; the pull request head is not`"), the Task 8 pin (plan:165) and the spec (source.md:203) name only the command-free clause, so Task 9's acceptance (plan:191) can pass as written; copying the parenthetical "(`gh pr create --head` pushes nothing)" would fail loudly. Rejected parts: "acceptance fails as written", and the Task 10 risk (plan:201-203 carries no such parenthetical). | — |
| M3 | reviewer-1:F3 (0.90) | Note | Form (wrong locator on a true instruction); Task 13. plan:264 names "the Options row for `--resume` and the Activation line for `--frozen-head`"; the retype text is in the `--frozen-head` Options row (`src/superclaude/commands/pr-submit.md:58`), the `--resume` row (`:62`) and the Activation line (`:117`) hold none, and `docs/user-guide/commands.md:635` is a paragraph, not a row; plan:256 and plan:270 still force the right removal. | — |
| M4 | reviewer-1:F4 (0.75) | Medium | Real defect in substance that nothing named rests on; Tasks 16 and 18 (CR-10 design half). `docs/designs/sc-release-testing.md` is tracked (`git ls-files`; commit 711fdeb0c) and holds D19.2 at `:540` ("waits for CI and reports ... No rebase clamp is needed"), the same text as line 540 of `origin/clayphi/release-testing-skill:.dev/designs/20261210-release-testing/design.md`; the plan never names `docs/designs/` (Task 16, plan:307, checks old text only against the other branch) while Task 18's OWNER-GATED status needs "why code cannot" (plan:335). Not Blocking: the spec defers the edit "when the design is next edited" (source.md:202, :231). | In Task 16 and the CR-10 ledger row of Task 18, name `docs/designs/sc-release-testing.md:540` as a second copy of D19.2 and either patch it with the same new text or state why it is left (for example, that the published copy follows the source design). |
| M5 | reviewer-1:F5 (0.70); reviewer-2:F2 (0.45) | Note | Form (clarity of a row the task edits); Task 5. P2's read (`docs/developer-guide/branch-protection.md:136`) prints every check-run and P3 (`:137`) shares "the same read"; this pre-exists, the spec's CR-05 fix (source.md:197, :224) does not ask for the command to change, plan:126 can pass on the sentence plan:120 writes, and P2 still lists the six `Tests` names to look for. Rejected parts: reviewer-2's Blocking grade (no named decision or check rests on it) and reviewer-1's word "contradicts" (the read is a superset, not a contradiction). | — |
| M6 | reviewer-1:F6 (0.85) | Note | Form (incomplete label); Task 18. "Depends on: Task 17" (plan:331), whose chain (plan:319, :245, :301) never reaches Tasks 1-7 or 14; the declared executor ignores `depends-on` fields and runs tasks in source order (`sc-implement-protocol/SKILL.md:89, 97, 115`), so Task 18 runs last and its acceptance (plan:340) is unaffected. Rejected part: "breaks any scheduler that follows the Depends on lines" (no such scheduler is declared). | — |
| M7 | reviewer-1:F7 (0.80) | Note | Form; Task 13. `test_tn50_core_pure_no_gh_git_tokens` covers state-machine.md, loop-guard.md, auggie-fallback.md, fsm.py, ci.py and more (`tests/pr_submit/test_static_grep.py:37-51, 136-147`), and nothing the plan tells the executor to write carries a `gh` or `git` token; plan:262 asks the state-machine paragraph to say "adds no state or event type" while `test_static_grep.py:958` pins "adds no new state" (today's text at `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md:95`); plan:269 catches a miss. | — |
| M8 | reviewer-2:F3 (0.85) | Rejected | Not a defect of the plan. The fact is true (`.dev/reflect/pre-TASK-WF-reviewRev1-20261215-065846-20261215070253/artifacts/coverage-matrix.yaml:1-17`: 28 inferred rows; none for B1-B4, M5-M9 or "Revision"), but the matrix is the review tool's artifact, not part of the plan, and the plan carries every Revision 1 repair: B1 plan:216-220, B2 plan:187, B3 plan:158 and :201, B4 plan:26 and each task's preservation list, M5 plan:234, M6 plan:253-254, M7 plan:114, M8 plan:183, M9 plan:270, constraints wording plan:19, retained decisions plan:19 and :25. Recorded as a tooling note. | — |

### Exact rows: invariant-probe findings verified by the judge (table 2; not raised by either card)

| merged id | source ids (calibrated confidence) | final grade | grade basis (rule; affected task; evidence re-read) | repair |
|---|---|---|---|---|
| P1 | invariant-probe:INV-002 (probe severity HIGH; no reviewer confidence) | Blocking | Decision: Task 12's own acceptance check cannot pass as written. plan:241 requires, at Task 12, that "Task 17 states in its comparison that no live run of a frozen pull request exists, and `grep` of `./artifacts/` and the pull request body text finds no sentence that calls the reference-model tests a live run"; Task 17 writes its comparison later (plan:317-327) and no task writes a pull request body (plan:23). The declared executor checks each criterion at its task (`sc-implement-protocol/SKILL.md:146-147`), an unobservable criterion is `cannot-verify`, "not a pass" (`sc-implement-protocol/refs/qa.md:121`), and the next task starts only when the task is complete or an operator rules (`SKILL.md:156`). | Move that criterion to Task 17 (for the comparison) and to the executor's final checks or the pull request step (for the body text), or drop "the pull request body text". |
| P2 | invariant-probe:INV-003 (probe severity MEDIUM) | Medium (safety-conditional) | Real defect in substance that nothing named rests on; Task 6. plan:137 says to weaken a check in `installed_hooks` temporarily and leave the script unchanged but names no restore method, while Tasks 4 and 5 leave uncommitted edits in the same `scripts/staging_parity.py` (plan:99, :118; the executor commits only with `--commit-tasks`, `sc-implement-protocol/SKILL.md:18`); a whole-file restore such as `git checkout` would discard them and Task 6's own checks would still pass. Not Blocking: the text does not direct a whole-file restore, and the final full-suite run (plan:27) would expose lost edits. | In Task 6, run the mutation on a copy of the script (as Task 7 does with a changed copy of the hook text, plan:146) or revert only the hunk the mutation added. |
| P3 | invariant-probe:INV-004 (probe severity MEDIUM) | Medium (spec-scoped) | Real defect in substance that nothing named rests on; Task 12. The typed flag also forces the conflict tier to 0 in `parse_args` (`src/superclaude/pr_submit/fsm.py:160-163`), but `RunConfig` holds no conflict tier or draft guard (`fsm.py:975-1020`) and Task 12 changes only `_effective_ordinal` and `_proposal` (plan:234; `fsm.py:1023-1032`), so the model of a resumed run with a recorded freeze clamps only the ordinal; Task 12's defect case still asks for zero "draft calls" (plan:236) though `RunConfig` has no draft seam (`tests/pr_submit/test_autonomy_gates.py:226-228`). Not Blocking: the spec's M5 (source.md:289) scopes the model change to those two functions, and Task 13's skill text carries the full freeze. | In Task 12, drop "draft calls" from the defect case (or name the merge-guard test that covers it), and record the conflict-tier and guard clamps on resume as a stated gap in Task 17's comparison. |
| P4 | invariant-probe:INV-007 (probe severity MEDIUM) | Medium (safety-conditional) | Real defect in substance that nothing named rests on; Constraint 23 and Task 14. plan:23 says the only GitHub writes the tasks make are the Task 14 issue and the Task 15 comment, but the `/sc:issue --create` path Task 14 runs (plan:280) can also POST the Complexity field and dependency links (`src/superclaude/skills/sc-issue-protocol/refs/create.md:115-116`), post a create-review comment when all flags are given at standard depth and Wave 2 disagrees (`:118`), or, on a Duplicate stop or a "comment on #M instead" outcome, create no issue and comment elsewhere (`:109`), which also fails Task 14's "The issue exists" (plan:285). Not Blocking: the extra writes are branch-dependent and attach to the issue being filed or to a linked project issue. | In Constraint 23 and Task 14, name the writes `/sc:issue --create` may add while filing, and say that a Duplicate or "comment instead" outcome stops Task 14 for the owner instead of posting elsewhere. |
| P5 | invariant-probe:INV-005 (probe severity MEDIUM) | Note | Form (placement ambiguity); Task 13. The preservation case of plan:258 is today one assertion (`tests/pr_submit/test_merge_guard_protocol.py:1087`) in the same function whose commands.md pin (`:1081`) Task 13 replaces first (plan:249, :269); kept inside that function it shows failing in `t13-before.log`, but plan:249 says "add checks", so a separate test passes before and after. | — |
| P6 | invariant-probe:INV-006 (probe severity MEDIUM) | Note | Form (wording); Task 12. A preservation test of plan:236 that passes `recorded_frozen_head=False` explicitly raises `TypeError` before the fix (`RunConfig` has no such field, `src/superclaude/pr_submit/fsm.py:975-1020`); relying on the default satisfies "whose recorded input is false", so the case can pass before and after. | — |
| P7 | invariant-probe:INV-017 (probe severity MEDIUM) | Note | Form (missing caution); Task 5. plan:114's option of overriding the runs answer keyed on the head sha also feeds "every workflow ran" (`scripts/staging_parity.py:643-651`); a proof-sha override that lists only the `Tests` run makes the case FAIL for an unrelated reason, so the override must keep all three workflow runs (`tests/identity/conftest.py:157-158`); the failure is loud. | — |

Below table 2 add one line: "Seven LOW probe items (INV-008, INV-009, INV-010, INV-013, INV-014, INV-019, INV-020) are recorded in `adversarial/invariant-probe.md` and were not graded: the judge did not re-read them."

### Exact text: Tooling note (outside the plan grade)
The review tool's coverage matrix (`.dev/reflect/pre-TASK-WF-reviewRev1-20261215-065846-20261215070253/artifacts/coverage-matrix.yaml`) holds 28 rows inferred from source.md:193-232 and none from the Revision 1 section (source.md:278-302), so its coverage figure (`coverage_pct_union: 0.8571`) does not measure the Revision 1 requirements. This is a defect of the review tooling, not of the plan (see M8); it is a follow-up candidate for the reflect tool and does not count toward this verdict.

### Exact text: Counts
Line before the counts: "From the cards: blocking 1, medium 1, note 5, rejected 1. From the invariant probe: blocking 1, medium 3, note 3."
Final line of the file, exactly: `blocking 2, label_high 0, medium 4, note 8, rejected 1`

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base or Base Approach | Rationale for not carrying it |
|------------|---------------------------|-------------------------------|
| C-002 / X-001 | Variant 2: P2 read command is Blocking (Decision) | The spec does not ask for the command to change (source.md:197, :224) and plan:126 can pass; the V2 advocate withdrew it in Round 1. Graded Note in M5. |
| C-002 / A-001 | Variant 2 advocate (Round 2): Rejected | The facts are true (`branch-protection.md:136-137`) and plan:120 opens the row; a true clarity defect is a Note, not Rejected. |
| C-003 | Base: Task 9 parenthetical is Blocking | Fixed words (plan:187), the Task 8 pin (plan:165) and the spec (source.md:203) exclude the parenthetical; V1 advocate conceded. Note in M2. |
| C-004 | Base: MAJOR (Medium) for the Task 13 locator | plan:256 and :270 force the right removal; V1 advocate conceded. Note in M3. |
| C-006 | Base: MAJOR (Medium) for Task 18 Depends-on; V2 advocate (Round 1): Rejected | Declared executor ignores `depends-on` (`sc-implement-protocol/SKILL.md:97`), so no consequence (not Medium); the incomplete label itself is true (not Rejected). Note in M6. |
| C-008 | Variant 2: matrix gap is a MAJOR plan defect | The matrix is the review tool's artifact; the plan carries every Revision 1 repair. Rejected in M8, kept as a tooling note. |
| C-001 | Base: the moved cut-from case fails before "with no fixture choice" (`debate/round2-v1.md`) | plan:118 puts the move after "Save the run" (plan:116); carried only as a conditional in M1. |
| INV-007 | Session-wide Safety reading: Blocking | The out-of-scope writes are branch-dependent and attach to the issue being filed or a linked project issue; graded Medium and tagged safety-conditional so a later gate can re-check it. |
| INV-008 to INV-020 (LOW, unaddressed) | Fault-finder LOW items | Not re-read by the judge; recorded in `invariant-probe.md`, not graded. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | A grade transcribed wrong would misstate the verdict | Re-copy the row from this plan |
| 2 | Low | M1 basis loses the unconditional proof | Re-copy row M1 |
| 3 | Low | Duplicate rows for one defect | Keep only row M5 |
| 4 | Low | Tooling note mistaken for a plan finding | Keep M8 Rejected and the note outside the counts |
| 5 | Low | Base's wrong cite survives | Re-copy row M1 |
| 6 | Low | Probe rows read as reviewer findings | Keep table 2 separate with its heading |
| 7 | Low | Counts line wrong | Recount: card table 1 Blocking, 1 Medium, 5 Note, 1 Rejected; probe table 1 Blocking, 3 Medium, 3 Note |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-15T08:20:00Z
