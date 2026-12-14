# Adversarial Debate Transcript

## Metadata

- Depth: standard (Round 1, Round 2, Round 2.5 invariant probe; no Round 3)
- Rounds completed: 2 (plus Round 2.5)
- Convergence achieved: 100% (17 of 17 diff points; both advocates ended Round 2 with no grade disagreement)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (sonnet class, general-purpose agents; analyzer and qa personas)
- Taxonomy coverage: L1 surface (S-001, S-002, C-006, C-008, C-009), L2 structural (S-003, C-001 to C-005, C-007, C-010), L3 state mechanics (A-001, A-003, X-001, and invariant probe INV-001 to INV-020)
- Invariant gate: no HIGH UNADDRESSED item (6 MEDIUM, 10 LOW unaddressed); convergence not blocked

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|------------------|
| S-001 | Variant 1 | 70% | Fuller card body (what checked, per-finding evidence); Variant 2 supplies the only recommendation section |
| S-002 | Variant 1 | 75% | Seven findings against three; the extra four hold up in Round 1 and Round 2 |
| S-003 | Variant 1 | 85% | Variant 2 self-reports a different vendor and no model id; both advocates give it no weight |
| C-001 | Both (grade); Variant 2 (fix) | 95% | Blocking by Decision; Task 19 bullet 3 names a file Task 21 writes (plan:287, :280, :310) |
| C-002 | Both (grade); Variant 1 (scope) | 92% | Blocking; Task 6 bullets 1 and 2 need Task 8's wiring (plan:109, :110, :119, :132) |
| C-003 | Variant 1 | 88% | Not a defect; default `place` writes prior-findings.md (remediate.py:748) |
| C-004 | Variant 1 | 80% | Not a defect |
| C-005 | Variant 1 | 90% | Medium; REF 83 (last sentence), 90, 91 keep the unconditional link-flag repeat |
| C-006 | Variant 1 (fact) | 85% | Note, not Medium; reachable through the MR 4.2 pointer |
| C-007 | Variant 1 | 88% | Medium; Task 21 lacks a dependency on Task 18 |
| C-008 | Variant 1 | 90% | Note |
| C-009 | Variant 1 | 85% | Note; the design check names two files and the plan four |
| C-010 | Variant 2 (noticed) | 80% | Note, and not a plan defect |
| X-001 | Neither card | 78% | Medium; merged with C-005; Source:253 overrides MR:302 for line 83 and the plan under-implements Source:253 |
| A-001 | n/a | 85% | ACCEPT (V1), QUALIFY (V2): both blockers fail under any task order; only C-007 needs the graph reading, which the Depends lines supply |
| A-002 | n/a | 95% | ACCEPT by both |
| A-003 | n/a | 85% | QUALIFY by both: MR binds only where Source agrees or is silent |

## Convergence Assessment

- Points resolved: 17 of 17
- Alignment: 100%
- Threshold: 80%
- Status: CONVERGED (taxonomy levels covered; no HIGH UNADDRESSED invariant)
- Unresolved points: none. One finding was added in Round 2 by Variant 2's advocate (Task 8's `-k` filter selects a pin that stays red until Task 12, N-1) and checked by the orchestrator against `tests/skills/test_workflow_remediation.py:1158`; the invariant probe extended it (INV-001, INV-002).

## Round and probe statements (full text follows)


---

## round-1-advocate-1

### Round 1 advocate statement: Variant 1 (analyzer card, 7 findings)

Paths in this file are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1319` unless they start with `/`. "Plan" = `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`. "Source" = `.../source.md` in the same folder. "MR" = `.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md`. "REF" = `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`. "Test file" = `tests/skills/test_workflow_remediation.py`.

## Position summary

Both cards find the same two blocking defects (Task 6 and Task 19 acceptance bullets that cannot pass where stated), so the verdict is the same either way. Variant 1 is the better base because it also finds three real, verified Medium defects that Variant 2 misses (REF lines 90 and 91, an undeclared dependency of task 21, the REF line 67 wording) and because it checks its claims against code and test lines. Variant 1 over-grades one finding (F4) and misses one contradiction (X-001), and I concede both below.

## Steelman of Variant 2

The strongest version of Variant 2 is a precision argument. A plan audit should name only the defects that decide the verdict and should not pad the card. Variant 2 does that for the two blockers. It cites the plan's own words for Task 6 (plan:55, :109, :119, :132) and for Task 19 (plan:287, :308, :310), and it cites the spec rule they break (source.md:241: "no acceptance bullet names a result that an earlier task cannot reach"). It gives a fix for each: move the Task 6 CLI acceptance to Task 8, and move the Task 19 notes acceptance to Task 21. It also declines to promote the unproven Task 10 dependency lead (G2) because the plan does not say the fixtures call `place`. Its calibration is high on exactly the two blockers (0.90 and 0.88).

Its third finding is also honest about what it is. The coverage inventory of this review run really does skip source line 243 (the matrix entries go from line 242 at `coverage-matrix.json:1802` to line 244 at :1812) and keeps only the ordering half of line 247 (:1849 ends at "nearest first;"). Variant 2 states plainly that the plan covers the content (Tasks 3, 10, 11, 15), so it claims no missing implementation. A reviewer who checks the inventory the verdict is computed from is checking something nobody else checks.

What Variant 2 gets right, then: the two blockers, their citations, their fixes, its refusal to promote G2, and its candour about the limits of F3.

## Strengths claimed (Variant 1)

1. **Both blocking findings are correct, and Variant 1 ties them to the plan's own rule.** Task 19 bullet 3 (plan:287) requires dispositions "recorded in `./artifacts/pr-notes.md` (task 21)". Task 19 depends only on Task 16 (plan:280). Task 21 depends on Task 19 and writes the file (plan:308, :310). The plan's Constraints forbid this (plan:24). The "(task 21)" tag in the bullet marks the producer; it does not make the bullet pass at Task 19. Task 6 bullet 1 (plan:109) requires "the package-validation and chain-count tests of task 2" to pass. Those are CLI tests (plan:55: `test_cli_route_validates_the_package`, `test_cli_route_derives_the_cycle_count`). `route --package` is not wired until Task 8 (plan:132), and `_cmd_route` at `remediate.py:125-136` still passes the old arguments. Task 7 says outright that the CLI route tests stay red until Task 8 (plan:119).

2. **Variant 1 sees that the Task 6 defect is wider than one bullet.** Bullet 2 of Task 6 (plan:110, "the old-package case ... counts 0 and reads as not first") is the same defect. It is the CLI test `test_cli_old_package_with_regenerations_3_routes_surgical` (plan:55), and Task 6 gives its helpers no names, so no test can call them directly. Task 2 calls only `_read_contract_key` directly (plan:55). Variant 2 cites plan:106-109 only and does not name line 110.

3. **F3 is a real defect that nothing in the plan or the test suite would catch.** REF line 90 says "(on the regenerate route repeat `--supersedes <old-id> --route regenerate --finding-counts '<json>'` in this call)" and line 91 repeats the same for the FAIL call (I read both in `REF:90-91`). MR step 9 (MR:216) and MR section 6 (MR:303, and the table row at MR:282) say these lines change, because on a later placed package the repeated flags overwrite `remediation_route` and `supersedes`. I confirmed the overwrite in `remediate.py:644-652`: `mark` with the three link flags appends `supersedes`, `remediation_route` and `finding_counts` unconditionally. Task 12 (plan:187) lists line 88 and the line 93 trigger but not 90 or 91. The only cover is the phrase "apply MR sections 4.3 and 6". A grep of `tests/` finds only two link-flag mentions in the test file (lines 1168 and 1188), so no pin fails if lines 90 and 91 are left as they are. The text would then tell an executor, on the common path (regenerate, then surgical), to corrupt the chain.

4. **F5 is verified.** Task 18 depends only on Task 4 (plan:267). A grep of the plan finds "Task 18" only at its own heading (plan:263), so no task depends on it. Task 21 lists nine dependencies (plan:308) and none reaches Task 18, yet its first acceptance bullet runs `tests/skills/test_worker_contract.py` (plan:313), whose O8 row Task 4 rewrites and Task 18 satisfies. Numeric order hides this. A dependency-respecting order can put 21 before 18.

5. **G2 is refuted with evidence.** Variant 1 reads `remediate.py:748` (`_write_new(leaf / "artifacts" / "prior-findings.md", rev.read_bytes())`, which I read, and it sits outside any route test), so a default `place` already writes `prior-findings.md` today. The `medium-ids` loop fixture therefore does not need Task 9. Variant 2 reaches the same "not a defect" result only by noting that the plan is silent.

6. **The citations check out.** I re-read these against the files: `_cmd_route` at `remediate.py:125-136`; the chain lookup `tasks_dir = pkg.resolve().parent.parent` at :656; the contract write at :758-763; REF lines 67, 83, 88, 90, 91, 93; the test pins at test file :1152 and :1158-1169; MR:216, :242, :282, :302-303. All match what Variant 1 says.

## Weaknesses identified in Variant 2

1. **It misses three real defects.** C-005 (REF lines 90 and 91), C-007 (Task 21 without Task 18) and C-006 (REF line 67) are all in the plan and all checkable. Variant 2 says "I checked all 21 tasks", yet it does not discuss any dependency graph beyond Tasks 6, 19 and 10. The plan would pass Variant 2's card with the Medium defects intact.

2. **Its only non-blocking finding is about the audit tool, not the plan.** F3 is graded MAJOR in the findings block (`variant-2-original.md`, findings-v2 line F3, severity MAJOR, blocking false). A MAJOR non-blocking finding is a Medium finding, and Medium findings feed the one Medium repair pass. There is no plan text for a reviser to change, because Variant 2 itself says the plan covers the requirement. Counting it as a plan Medium would make `medium-ids` count one the reviser can only reject. It belongs in the report's limits section, not in the plan's findings.

3. **Narrower evidence base.** Variant 2 states "No commands or tests were run, and no files were changed; the failures above are source-grounded predictions". It cites only the plan, the spec and the coverage matrix. It does not cite one line of `remediate.py`, the tests or the REF prose, so it cannot say what the code would do. Variant 1 lists the code and prose lines it matched.

4. **Provenance.** Variant 2's self-reported model ("OpenAI ChatGPT; exact model identifier is not exposed") does not match its pinned class (`model: claude-haiku-5-5`, `variant-2-original.md` header). That is outside my focus areas, but it weakens how much independent weight a Tier 2 panel should give the card.

## Concessions

- **F4 is over-graded.** Task 11 covers "reviser brief lines 59-67" as the file range (plan:173) and says the Medium brief uses "the text of MR section 4.2 word for word". MR:242 is where the `:67` change sits, so an executor who follows that reference will see it. The Medium brief text itself says "one line per listed id" (MR:241). The consequence is one stale generic sentence in REF line 67, so I propose Note, not Medium.
- **F7 is slightly off.** Variant 1 says the check "copies the design's check". The design's check (source.md:207) names two files (`test_implement_severity_static.py`, `test_plan_gate.py`). The plan names four (plan:315), matching the "must pass unedited" list at plan:21. The point that no merge base is stated still stands, as a Note.
- **F5's consequence is formal.** Under the numeric order of the plan a run reaches Task 18 before Task 21, and a skipped Task 18 would show as a red test in Task 21. So Medium, not more.
- **Variant 1 missed X-001** (REF line 83 against MR) and the leftover sentence of line 83, below.
- **Variant 1 relied on MR as authority** for F3 without noting that MR is wrong about line 83. That is a gap in its reasoning about A-003.

## Shared assumptions

- **A-001: ACCEPT.** The diff analysis calls it UNSTATED, but the plan states the model by implication. Its own acceptance bullets announce expected reds between tasks: plan:119 ("the CLI route tests stay red until then"), plan:233 (the body-hash test "fails after this task until task 20"), plan:248 and :261. The plan sets those forward results as negative expectations ("fails until task N"). That is the permitted form. Task 6 and Task 19 state forward results as positive pass conditions, which is the forbidden form (plan:24). Per-task QA is how `/sc:implement` runs a plan, so a bullet that cannot pass where stated stalls or falsely passes the task.
- **A-002: ACCEPT.** The grading rule makes a finding Blocking when correcting it changes "an acceptance check ... the plan rests on". Moving the Task 6 and Task 19 bullets changes two acceptance checks. The content is preserved at Task 8 (plan:136-137) and Task 21 (plan:316), so the repair is cheap, but cheapness is not a grading input.
- **A-003: QUALIFY.** MR is authoritative for replacement wording only where a task names it and where Source agrees or is silent. Plan:19 states the MR rule (so it is STATED, not UNSTATED) and also states that Source is final. Where MR contradicts Source or the live file, Source and the file win. MR:302 says REF line 83 is "unchanged", but Source:253 says lines 83 and 88 hold sentences the new rule makes false and must be rewritten. Source wins there, and the plan follows it.

## Point-by-point table

| id | verified fact | proposed grade | winner |
|---|---|---|---|
| C-001 | Plan:287 (Task 19 bullet 3) names `./artifacts/pr-notes.md (task 21)`; plan:280 Task 19 depends on Task 16 only; plan:308 Task 21 depends on Task 19; plan:310 Task 21 writes the file; plan:24 and source.md:241 forbid this. Cannot pass at Task 19. | Blocking (Decision: it changes a named acceptance check) | Tie. Same finding and fix. V1 cites the plan's rule (plan:24), V2 the spec rule (source.md:241). |
| C-002 | Plan:109 and :110 (Task 6 bullets 1 and 2) require Task 2's CLI tests (plan:55) to pass; `_cmd_route` is still the old call (`remediate.py:125-136`); the `--package` wiring is Task 8 (plan:132); plan:119 says the CLI route tests stay red until Task 8. | Blocking (Decision) | V1 for scope (it also names line 110). Same conclusion as V2. |
| C-003 | `remediate.py:748` default `place` writes `artifacts/prior-findings.md`. Task 10 depends on Tasks 3, 5, 6 (plan:156). Task 3 does not require `--route medium` fixtures (plan:68). | Not a defect | V1 (evidence). V2 reaches the same result on weaker grounds. |
| C-004 | Red-run files are named in plan:45, :58, :71, :82 (Tasks 1 to 4 acceptance). Nothing later needs them listed (t1-card G4). | Not a defect | Neither needs it; V1 recorded the disposition. |
| C-005 | REF:90 and :91 repeat the regenerate link flags; MR:303 and :282 change them; MR:216 explains the overwrite; `remediate.py:644-652` confirms it; Task 12 (plan:187) lists 88 and 93 but not 90 or 91; no test pins them (test file: only :1168 and :1188 touch link flags). | Medium (it is covered by "apply MR section 6", so not Missing; no check catches it, so more than a Note) | V1 (V2 did not raise it) |
| C-006 | REF:67 reads "one line per blocking id"; MR:242 changes it; MR:282 does not list :67; Task 11 (plan:173) covers the line range and cites MR 4.2 for the Medium brief, whose own text says "one line per listed id" (MR:241). | Note | V1 raised a true, small point; its Medium grade is too high. |
| C-007 | Plan:263-267 Task 18 `Depends on: Task 4`; "Task 18" appears nowhere else in the plan; plan:308 Task 21 dependencies omit it; plan:313 Task 21 runs `test_worker_contract.py`. | Medium (an undeclared dependency; numeric order masks it) | V1 (V2 did not raise it) |
| C-008 | Plan:72 says "the two recorded first-review reports named above"; plan:68 names one path, `.dev/reflect/pre-designSpecRev1-20261211172120/REPORT.md` (its findings-v2 block is at REPORT.md:186-188, which I confirmed). | Note | V1 |
| C-009 | Plan:315 `git diff --stat origin/integration -- <four files>` states no merge base. Design check at source.md:207 names two files; plan:21 lists four. | Note | V1 (V1's "copies the design's check" is slightly off) |
| C-010 | `coverage-matrix.json` goes from line 242 (:1802) to line 244 (:1812); line 247 is cut after "nearest first;" (:1849). Source.md:243 and :247 are covered by plan tasks 3, 10, 11, 15 (plan:68, :158, :173, :228). | Not a defect of the plan (a Note about the audit instrument) | Neither. V2's facts are right but the plan has nothing to repair. |
| X-001 | See below. | Plan is consistent; MR is the stale document. Residual: Medium | Neither card |

### X-001 in detail (REF line 83, the pin, source.md:253 and Task 12)

What the files say:

- REF line 83 today says "Link the new package at once, before its review is routed: right after ... run `REM mark ... --supersedes <old-id> --route regenerate ...`, so the counter is on the new package when `route` reads it. It writes `supersedes`, `remediation_route`, `finding_counts` and `regenerations`." It ends: "The final verdict call of section 6 repeats these flags unchanged (the counter comes from the superseded package ...) and, on `escalate`, adds `--review-fail --open-blockers <id,id,...>`." (REF:83, read in full.)
- REF line 88's last sentence says the caller reads `regenerations` and passes it "so the cap can be reached". Line 88 also says the final call "repeats the link flags unchanged" (REF:88).
- The test pin (`test file:1158-1169`) asserts three things about these lines: section 5 holds "Link the new package at once, before its review is routed: right after the new package passes the Wave 3 gate and the old package is archived" (:1162-1165); section 5 holds "so the counter is on the new package when `route` reads it" (:1166); section 6 holds "repeats the link flags unchanged" (:1168).
- MR:302 says "REF section 5 `:83` unchanged (pinned at `test_workflow_remediation.py:1162-1166`)" and replaces `:84`. MR:282 lists the changed REF lines as "3,19,23,28,31,57,66,84,88,93" plus :90 and :91, with no line 83.
- Source:253 says REF lines 83 and 88 "keep sentences the new rule makes false (the counter is read by `route`; the final `mark` always repeats the link flags), and `tests/skills/test_workflow_remediation.py:1158-1169` pins them. The protocol-text task rewrites both lines and the prose-pin task updates that pin." Source:171 separately says the "regenerate link writes `remediation_route` before routing" holds.
- Plan Task 12 (plan:187) says line 83 "no longer says the counter is on the new package 'when `route` reads it' (`route` does not read `regenerations`; it stays for audit)". Task 4 (plan:79) rewrites the pin at "lines 1158-1169 to the rewritten sentences of task 12". Task 12 acceptance (plan:191) requires "the rewritten pins of task 4 for lines 83, 88 and the stop definition" to pass.

What an executor of Task 12 would do: rewrite line 83 so it drops the "when `route` reads it" clause (keeping the "Link the new package at once" clause, because the link must still be written before routing, since `route` reads `remediation_route`; Source:171 says this holds); replace line 84 with the MR:302 text; rewrite line 88's last two sentences and the "repeats the link flags unchanged" sentence per plan:187; change the trigger on line 93; and, if it reads MR section 6 for lines 90 and 91, change those too. If the executor instead followed MR:302 and left line 83 alone, the Task 4 pin (which asserts the rewritten sentences) would stay red, and the Task 12 acceptance at plan:191 would fail. So the tests-first order forces the plan's reading.

Is the plan internally consistent? Yes on this point. Task 4's pin, Task 12's edit and Task 12's acceptance all agree on rewriting line 83. The conflict is between the plan and MR, and the plan follows Source, which plan:19 says is final. Source is also right on the facts: `route` no longer reads `regenerations` (Task 8, plan:132), so the "counter ... when `route` reads it" clause becomes false. MR:302's "unchanged" is the stale statement.

Residual defect (not raised by either card, Medium): Task 12 gives no replacement text for line 83 and names only the "when `route` reads it" clause. The last sentence of line 83, "The final verdict call of section 6 repeats these flags unchanged ... and, on `escalate`, adds `--review-fail ...`", stays false after the rewrite of line 88 (the flags repeat only when the final package is the regenerated package itself, MR:216 and MR:303). The pin text in the test file (`repeats the link flags unchanged`, :1168) covers line 88, not this sentence of line 83 ("repeats these flags unchanged"). So an executor can follow Task 12 to the letter, pass every check, and leave line 83 contradicting line 88. It is the same defect family as C-005, which is another reason to keep V1's F3 and widen it to "REF lines 83 (last sentence), 90 and 91".

## Recommended merge direction

Take Variant 1 as the base. Keep F1 and F2 as Blocking. Keep F3 and F5 as Medium and widen F3 to include the last sentence of REF line 83. Lower F4 to a Note. Keep F6 and F7 as Notes (F7 corrected to say the design names two files and the plan four). From Variant 2, keep only the relocation advice for the two blockers and move its F3 to the report's limits section as a note about the audit inventory.

---

## round-1-advocate-2

### Round 1 advocate statement: Variant 2 (qa persona, 3 findings)

Paths used below: PLAN = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`, SRC = `.../TASK-WF-designSpecRegen1-20261213-071027/source.md`, MR = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md`, REF = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`. Every line number below was read in this session.

## Position summary

Variant 2 reaches the same two blocking verdicts as Variant 1 (task 6 and task 19 acceptance bullets that cannot pass where they stand), gives the fix direction for each, and raises no false positive. It is narrower: it misses the REF stale-text findings (C-005 to C-007), and its one extra finding (C-010) is about the review's own inventory, not about the plan. Variant 1 should be the base card. Variant 2's contribution is the fix directions for both blockers, the "(task 21)" parenthetical answered in advance, and the coverage-inventory gap.

## Steelman of Variant 1

The strongest version of Variant 1:

- It covers more of the plan. Seven findings against three, and the extra four are real. It also hand-evaluated rows R1 to R9 and the five scenarios, and rechecked the eight first-review blockers one by one (variant-1 lines 15 to 27). Variant 2 has no equivalent proof that the earlier blockers are fixed.
- It found the one defect that could damage data. REF line 90 and line 91 still say to repeat `--supersedes <old-id> --route regenerate --finding-counts '<json>'` in the final `mark`. MR step 9 (MR:216) says that on a later placed package those flags overwrite `remediation_route` and `supersedes`. The regenerate-then-surgical path is the common path after this change, so a literal reader of REF:90 would corrupt the chain link. Task 12 (PLAN:187) lists line 88 and line 93 but not 90 or 91.
- Its evidence for the task 6 blocker is the sharpest. Task 2 calls only `_read_contract_key` directly (PLAN:55), and task 6 gives its helpers no names (PLAN:106). So the task 2 package and chain tests can only reach the helpers through `route --package`, which task 8 wires (PLAN:132).
- It refuted lead G2 with code. `place` already writes `artifacts/prior-findings.md` on the default route (`remediate.py:748`, which I re-read), so the `medium-ids` loop fixture does not need task 9. Variant 2 only said the plan does not require it.
- It found the missing dependency edge from task 21 to task 18 (PLAN:308, PLAN:267). I checked: nothing task 21 depends on reaches task 18, and task 18 depends only on task 4.

## Strengths claimed for Variant 2

1. **Both blocking findings are correct, and each comes with the fix.** F1 cites PLAN:55, 106 to 109, 119 and 132. Line 119 is the plan's own statement that the CLI route tests stay red until task 8, and task 7 scopes its own acceptance to `-k "test_route"` (PLAN:122) to avoid exactly this. So the task 6 slip is a scoping slip with a one-line cure, which Variant 2 states: move the CLI acceptance to task 8 (variant-2 line 55). Task 8 already carries the same tests in its own acceptance (PLAN:136).
2. **F2 answers the strongest objection before it is made.** The bullet at PLAN:287 says "(task 21)", which looks like an acknowledgement of the later producer. Variant 2 says that this names the producer but does not make the check pass when task 19 completes (variant-2 lines 29 to 31). It ties the finding to SRC:241, which forbids any acceptance bullet that names a result an earlier task cannot reach. The only exception in the spec is for twin copies (SRC:242: "or its acceptance names the later task that does"), and that exception does not extend to a notes file. The fix is free, because task 21's own acceptance already says `./artifacts/pr-notes.md` exists and holds every listed item (PLAN:316), so the task 19 bullet duplicates it.
3. **F3 is accurate.** The matrix jumps from INF-139 at line 242 to INF-140 at line 244 (coverage-matrix.json:1793 to 1813), so source line 243 has no row. INF-143 at line 247 ends at "nearest first;" (coverage-matrix.json:1849) and drops "the Medium brief names every report path that holds a listed id" from SRC:247. Variant 2 says this is not missing plan work and not one of the 19 unmatched rows, and it names the plan tasks that cover the behaviour (3, 10, 11, 15).
4. **It is disciplined about what to leave out.** It chose not to promote the task 10 dependency lead (variant-2 line 53), and G2 is refuted (C-003). It has no false positive, and its calibration (0.90 and 0.88 on the blockers) matches how clear those two defects are.

## Weaknesses identified in Variant 1

1. **F3 is labelled `missing-requirement` while the body concedes it is covered.** Variant 1 writes "Task 12 says 'apply MR sections 4.3 and 6', so the edit is covered by reference" (variant-1 line 35). MR:303 does name `:90` and `:91`, and MR:282 lists them as Changed. The defect is the absent enumeration and the absent pin, not a missing requirement. It is still a real Medium (see C-005).
2. **F4 is weaker than graded.** Task 11's file scope is stated as "reviser brief lines 59-67" (PLAN:173), so REF:67 is inside the named scope. The same task requires the Medium brief to use "the text of MR section 4.2 word for word", and MR 4.2 contains the `:67` bullet (MR:242). The Medium brief text itself says "one line per listed id" (MR:241). REF:67 as it stands, "one line per blocking id", stays true for the blocking pass. The finding that "the ref would otherwise say 'one line per blocking id' for a Medium brief" overstates it: the Medium brief text carries its own line. I grade it a Note.
3. **F5 relies on an execution model Variant 1 does not state.** It holds only if tasks run by dependency graph and not in numeric order. In numeric order task 18 runs before task 21 and the check passes. F1 and F2, by contrast, fail under both models. Variant 1 uses the numeric-order model for its blockers and the graph model for F5 without saying so (see A-001).
4. **Variant 1 treats MR as binding for lines 90 and 91 but never notices that MR contradicts the spec on line 83.** MR:302 says REF `:83` is "unchanged (pinned...)", while SRC:253 and PLAN:187 rewrite line 83 (X-001). Using MR section 6 as authority in one place and missing its conflict with the spec in another is inconsistent.
5. **F2 gives no fix direction.** The card ends without a recommendation section (variant-1 lines 45 to 57), so the executor-facing correction for the blockers is left to the reader.

## Concessions

- Variant 2 raised only 3 findings and missed C-005, C-006, C-007, C-008 and C-009, and it never looked at the line 83 conflict (X-001). C-005 and C-007 are real Medium findings that Variant 1 alone found.
- Variant 2's self-report ("OpenAI ChatGPT; model id not exposed") does not match its pinned class (`claude-haiku-5-5`) (diff-analysis S-003). That is a provenance flaw, but I verified each of its findings against the files, so it does not change any grade.
- Its F3 is graded Medium in its own card. Under the stated grading rule it is a Note: the defect sits in the review's artifact, not in the plan, and nothing the plan rests on changes (C-010 below).
- Variant 2 offers no hand evaluation of the routing rows and no proof that the eight earlier blockers are fixed. Variant 1's U-005 is the stronger coverage statement.

## Shared assumptions

- **A-001 (tasks run one at a time in the listed order, and each task's acceptance is checked right after it): QUALIFY.** Conditions: (a) C-001 and C-002 are Blocking under this model and also under a dependency-graph model, because task 19 depends only on 16 and task 6 only on 5, so neither bullet can pass in either model. (b) C-007 is a defect only under the graph model, because in numeric order task 18 precedes task 21. The plan states the "earlier task" rule (PLAN:24) but never states which model applies. The plan should say so, and the task 21 dependency on 18 should be added either way.
- **A-002 (an acceptance check that cannot pass where stated is Blocking under the Decision criterion): ACCEPT.** Correcting either bullet changes a named acceptance check, and SRC:241 treats this exact pattern as a prohibited defect. The "(task 21)" parenthetical at PLAN:287 does not remove it, because the spec's carve-out is for twins only (SRC:242). I add one limit: the grade follows the bullet, not the task. Task 19's other two bullets are fine.
- **A-003 (MR is the authority for wording the plan says to apply word for word, so a plan edit that departs from it is a defect): QUALIFY.** Conditions: it holds only where a task names the MR section (PLAN:19), and only where SRC does not say otherwise. SRC is "final" (PLAN:19) and its regeneration notes (SRC:253) were written after the first review of the earlier plan, so on line 83 SRC wins and MR:302 is the stale side. On lines 90 and 91 MR:303 and SRC:136 agree, so MR binds and the plan's omission is the defect.

## Point-by-point table

| id | verified fact | proposed grade | winner |
|---|---|---|---|
| C-001 | PLAN:287 requires dispositions "recorded in `./artifacts/pr-notes.md` (task 21)". Task 21 writes the file (PLAN:310) and depends on task 19 (PLAN:308). Task 19 depends only on task 16 (PLAN:280). PLAN:24 and SRC:241 forbid acceptance that names a later result. The SRC:242 carve-out covers twins only. Task 21's own bullet (PLAN:316) already holds the check. | Blocking (Decision) | Both agree on the grade. Variant 2's recommendation (move the bullet to task 21) is right and Variant 1 gives none. |
| C-002 | PLAN:109 says "the package-validation and chain-count tests of task 2 pass". Those are CLI tests (PLAN:55). Task 2 reaches helpers only through `_read_contract_key` (PLAN:55), and task 6 names no helper. `_cmd_route` validates the package only in task 8 (PLAN:132), and PLAN:119 says CLI route tests stay red until then. PLAN:110 (old-package bullet) has the same fault. | Blocking (Decision) | Both agree on the grade. Variant 1 has the stronger proof (helpers unnamed, line 110 too). Variant 2 has the fix. |
| C-003 | `place` with the default route already writes `prior-findings.md` (`remediate.py:748`). Task 3 never says its fixtures use `--route medium` (PLAN:68). | Not a defect | Variant 1 (code evidence). Variant 2 reaches the same conclusion on weaker grounds. |
| C-004 | The red-run files are written by tasks 1 to 4 (PLAN:45, 58, 71, 82) and nothing reads them back. Lead G4 only asked whether they are "kept". | Not a defect | Variant 1 (Variant 2 silent, no harm). |
| C-005 | REF:90 and REF:91 still say to repeat the regenerate link flags in the final `mark`. MR:303 changes both lines, MR:216 gives the reason, and SRC:136 states the rule. Task 12 names "MR sections 4.3 and 6" (PLAN:187) but lists only lines 88 and 93, so no enumerated edit and no pin covers 90 or 91. Task 4 pins lines 1158 to 1169 only. After the change these two sentences are false for a placed package and a literal reading overwrites `remediation_route` and `supersedes`. | Medium | Variant 1. It is not Blocking: the phrase "apply MR section 6 word for word" reaches MR:303, so the edit is required, but it is easy to miss. Fix: list lines 90 and 91 in task 12 and add one pin. |
| C-006 | REF:67 reads "one line per blocking id". MR:242 changes it. Task 11's scope covers "reviser brief lines 59-67" (PLAN:173) and requires MR 4.2 word for word. The Medium brief text carries "one line per listed id" (MR:241). The REF:67 sentence stays true for the blocking pass. | Note | Neither is exact. Variant 1 is right on the fact, but Medium over-grades it. Variant 2's silence costs little. |
| C-007 | Task 21 depends on 8, 9, 10, 12, 13, 14, 15, 19, 20 (PLAN:308). Tasks 17, 16 and 4 are reached through 20, 19 and 12, but task 18 (depends on task 4 only, PLAN:267) is not reached. Task 21's bullet runs `tests/skills/test_worker_contract.py` (PLAN:313), which needs task 18's O8 edit. | Medium | Variant 1. The defect shows only under a dependency-graph order (A-001). Fix: add task 18 to task 21's `Depends on`. |
| C-008 | PLAN:72 says "the two recorded first-review reports named above". Task 3 names one report path (PLAN:68). SRC:236 and SRC:243 name two reports in the regeneration notes. | Note | Variant 1. A dangling phrase on a true intent. |
| C-009 | PLAN:315 gives `git diff --stat origin/integration -- <four files>` with no merge base. SRC:252 copies it from the design. | Note | Variant 1. The check is inherited from the design, which the plan may not reopen (PLAN:19). |
| C-010 | The matrix has no row for source line 243 (INF-139 at 242, INF-140 at 244; coverage-matrix.json:1793 to 1813). INF-143 drops the report-path half of line 247 (coverage-matrix.json:1840 to 1849). The plan covers the behaviour in tasks 3, 10, 11 and 15. | Note (an inventory gap in the review artifact, not a plan defect) | Variant 2 for noticing it. Its Medium grade is too high under the rubric, since no named decision, check or number of the plan changes. |
| X-001 | MR:302 says REF `:83` is "unchanged (pinned at ...1162-1166)". SRC:253 says lines 83 and 88 "keep sentences the new rule makes false" and that the protocol task "rewrites both lines". PLAN:187 rewrites line 83 and PLAN:79 has task 4 rewrite the pin at lines 1158 to 1169, which the red run then fails until task 12. (The brief says MR line 301; the sentence is at 302.) The plan gives no replacement wording for line 83, only that it "no longer says the counter is on the new package when `route` reads it". It also leaves the same line's last sentence ("repeats these flags unchanged ... the counter comes from the superseded package") untouched, although SRC:136 and MR:303 limit repeating to the regenerated package itself. | Medium | Neither card raised it. The plan's treatment (rewrite) is right and MR:302 is the stale side. An executor of task 12 should rewrite line 83, because task 12's acceptance (PLAN:191) requires the rewritten pin for line 83 to pass. They should drop the counter clause and bring the last sentence of line 83 in line with step 9. The plan should say that SRC:253 overrides MR:302 and give the wording. |

---

## round-2-advocate-1

### Round 2 advocate statement: Variant 1 (analyzer card, 7 findings), rebuttal

Paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1319` unless they start with `/`. Short names as in Round 1: "Plan" = `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`; "Source" = `source.md` in that folder; "MR" = `.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md`; "REF" = `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`; "Test file" = `tests/skills/test_workflow_remediation.py`. Every line cited below was read in this round (REF 57-68 and 78-95, Plan 1-40, 75-86, 100-142, 165-195, 262-317, Source 134-137 and 253, MR 214-217, 238-243, 280-283, 300-303, Test file 1150-1180, and the Depends-on lines of the whole Plan).

## Response to criticisms

**Weakness 1: "F3 is labelled `missing-requirement` while the body concedes it is covered."**
Conceded on the label. The card's own text says "Task 12 says 'apply MR sections 4.3 and 6', so the edit is covered by reference" (`variant-1-original.md` F3), so the category `missing-requirement` is wrong. The right category is a covered-by-reference edit with no enumeration and no pin. I do not concede the grade. My Round 1 table already graded C-005 Medium on the ground "covered by reference, so not Missing; no check catches it, so more than a Note", and the other advocate reaches the same grade. New counter-evidence that the by-reference cover is weak: the same pointer is wrong at another place. Task 12 says "apply MR sections 4.3 and 6", and MR section 6 says "REF section 5 `:83` unchanged" (MR:302), while Plan:187 and Source:253 rewrite line 83. A literal executor of "MR section 6 word for word" would therefore leave line 83 alone. So the pointer cannot be trusted to carry lines 90 and 91 either, and MR:282 lists `:90`, `:91` but not `:83`, which shows MR's own line list is not reliable. An enumerated edit is what protects those lines.

**Weakness 2: "F4 is weaker than graded."**
Conceded in Round 1 and again here: Note. Two more facts support the other advocate. Plan:173 gives the file range "reviser brief lines 59-67" and requires the Medium brief to use "the text of MR section 4.2 word for word"; MR:242 (`:67` Output: "one line per id in the brief") sits in MR 4.2 next to the brief text (MR:241) and the fix-map check (MR:243), and Task 11 names that check. REF:67 as it stands ("one line per blocking id", read at REF:67) stays true for the blocking pass. One precision I keep: Plan:173 says "apply MR section 6", and MR section 6 does not list `:67` (MR:282 lists 3, 19, 23, 28, 31, 57, 66, 84, 88, 93, 90, 91). So `:67` is reachable only through the 4.2 pointer. That makes it a stale-wording Note, not a defect nothing reaches.

**Weakness 3: "F5 relies on an execution model Variant 1 does not state."**
Partly conceded, partly rebutted.
- Conceded: the card did not say which model it used, and under strict numeric order (18 before 21) the bullet passes. I should have stated the model.
- Rebutted with evidence from the plan's own Depends-on lines (I read all 19 of them). They form a graph and not a chain: Task 4 has no Depends line, Task 5 depends on Task 2 (Plan:92), Task 7 depends on Task 1 only (Plan:117), Task 3 on Task 2 (Plan:66), Task 10 on 3, 5, 6 (Plan:156), Task 18 on Task 4 only (Plan:267). If the plan meant numeric order, none of those lines would be needed. A plan that declares a graph has to be read as a graph: Task 7 could run before Tasks 5 and 6, and Task 18 could run after Task 21. In that reading Task 21 (Plan:308, nine dependencies, none reaching Task 18: 8, 9, 10, 12, 13, 14, 15, 19, 20 lead to 11, 16, 17, 14, 4, and not 18) runs `tests/skills/test_worker_contract.py` (Plan:313) before the O8 text it needs exists.
- The grade stays Medium (a missing edge, one added word cures it, no named check changes). I agree with the other advocate's fix (add Task 18 to Task 21's Depends on). I do not think the plan needs a sentence stating the execution model: the Depends lines already are the model.

**Weakness 4: "Variant 1 uses MR as authority for lines 90 and 91 but misses that MR contradicts the spec on line 83."**
Conceded as a miss in the card (it was in my Round 1 concessions). The consistency charge does not hold, and this round shows why. MR is not uniformly stale: on lines 90 and 91 MR:303, MR:216 and Source step 9 (Source:136) all say the same thing, so MR binds there. On line 83 MR disagrees with itself: MR:302 says line 83 is "unchanged", but MR:216 lists `REF:83,88,90,91` as the four lines that carry the repeat rule, and MR:282 omits 83. Source:253 (final per Plan:19) says line 83 is rewritten. So the rule "MR binds where it agrees with Source" (my A-003 QUALIFY) is applied the same way on both lines. I accept the other advocate's A-003 qualification, which says the same.

**Weakness 5: "F2 gives no fix direction."**
Conceded for the card. I accept the other advocate's two fixes and add one precision on Task 6.
- Task 19 bullet 3 (Plan:287): drop it, or reword it to "the dispositions are written in task 21". Task 21's last bullet (Plan:316) already requires `pr-notes.md` to hold every listed item, and Plan:310 lists the dispositions as the first item.
- Task 6 bullets 1 and 2 (Plan:109-110): remove them and let Task 8 carry them. Task 8's bullet 2 (Plan:136) already holds the CLI, no-write and inconsistent-state tests "including the old-package case with `regenerations: 3`", and its bullet 3 (Plan:137) runs `-k "test_route or cli or reader or package"`. Nothing is lost. The alternative (name the helpers so Task 2 can call them directly) is larger and rewrites Task 2. Task 6 keeps its `cmp` bullet (Plan:111) and can add "the module imports and `-k test_route` is not made worse", which Task 7 shows is passable (Plan:122).

**Their grading proposals.**
- C-005 Medium: agreed. C-006 Note: agreed (my own Round 1 table already said Note). C-007 Medium: agreed grade, see Weakness 3 for the model point. C-010 Note: agreed, no plan fix. X-001 Medium: agreed grade, I differ on the shape of the finding (below).
- Their C-001/C-002 "winner" notes: accepted. Their statement that the brief's "MR line 301" is at line 302: confirmed, MR:302.

## Updated assessment per point

| id | grade | fix |
|---|---|---|
| C-005 | Medium (widened, see X-001) | In Task 12 (Plan:187) name REF lines 90 and 91 beside line 88, and give the wording: the link flags repeat only when the final package is the regenerated package itself (MR:303, Source:136). Add one Task 4 pin that fails if a sentence of section 5 or 6 still tells the caller to repeat `--supersedes <old-id> --route regenerate --finding-counts` unconditionally. Relabel the category: not `missing-requirement`. |
| C-006 | Note | None required. Optionally add "REF line 67" to Task 11's file list. |
| C-007 | Medium | Add Task 18 to Task 21's `Depends on` (Plan:308). |
| C-010 | Note, and not a plan defect | No plan change. Put it in the report's limits section as an audit-instrument note (coverage inventory skips Source:243 and half of Source:247; the plan covers both in Tasks 3, 10, 11, 15). |
| X-001 | Medium, merged with C-005 as one finding on "unconditional repeat of the link flags" (REF 83 last sentence, 90, 91) | See below. |

### X-001: decision

Is "REF line 83 is rewritten by task 12 but with no replacement wording and its last sentence stays false" the right defect statement? Yes, with two precisions.

What I read:
- REF:83 has two parts the new rule touches. Part one: "so the counter is on the new package when `route` reads it". Part two, the last sentence: "The final verdict call of section 6 repeats these flags unchanged (the counter comes from the superseded package, so a repeat writes the same value) and, on `escalate`, adds `--review-fail --open-blockers <id,id,...>`."
- Plan:187 (Task 12) names only part one for line 83: it "no longer says the counter is on the new package 'when `route` reads it' (`route` does not read `regenerations`; it stays for audit)". It gives verbatim text for line 84 and for the line 93 trigger, and an exact replacement description for line 88. For line 83 it gives no replacement wording. Task 12 says nothing about the last sentence of line 83, or about lines 90 and 91.
- Plan:79 (Task 4) rewrites the pin at Test file 1158-1169 "to the rewritten sentences of task 12". For line 83 there is no sentence to pin, so the Task 4 pin can only become an absence check on the part-one clause (Test file:1166). The part-two sentence is not pinned either way: the only pin on the repeat idea, Test file:1168 ("repeats the link flags unchanged"), reads section 6 only, so it covers line 88 and not line 83 (whose words are "repeats these flags unchanged").
- Source:136 (step 9): the link flags repeat "only when the final package is the regenerated package itself (they would overwrite `remediation_route` and `supersedes` of a placed package, `:644-652`)". After that rule, the part-two sentence of line 83 is false for any later placed package. Source:253 says lines 83 and 88 keep sentences "the new rule makes false (the counter is read by `route`; the final `mark` always repeats the link flags)" and that the protocol-text task "rewrites both lines". The second false sentence ("always repeats") is literally the part-two sentence of line 83.
- Precision 1: Task 12 does give the intent for part one ("`route` does not read `regenerations`; it stays for audit"). So "no replacement wording" is true in the sense that there is no sentence to copy, unlike lines 84 and 93, not in the sense that nothing is said.
- Precision 2: the defect is not only line 83. The unconditional "repeat" appears on four REF lines, 83, 88, 90 and 91, and MR:216 itself lists exactly `REF:83,88,90,91`. Task 12 reaches 88 fully, 83 in part, and 90 and 91 not at all. That is one defect, with one repair: enumerate all four lines in Task 12 and pin the new condition once.

Grade, by the grading rule:
- Blocking only if correcting it changes a named decision, acceptance check or number the plan rests on, or a required deliverable is absent, or there is a safety harm. None applies:
  - No named check changes. Task 12's acceptance (Plan:191) says "the rewritten pins of task 4 for lines 83, 88 and the stop definition pass". That passes whether or not the part-two sentence is fixed, because no pin reads it. Adding wording adds a check; it does not alter one the plan rests on.
  - No deliverable is absent. Source:253 requires lines 83 and 88 to be rewritten, and Task 12 rewrites both.
  - The harm is in protocol text read by a later worker, and it is the same exposure as C-005 (REF 90 and 91). Both advocates grade C-005 Medium. The same grade has to follow for the same exposure.
- Not a Note: this is more than wording. A literal reader of line 83 or 90 or 91 on a later placed package writes the regenerate link flags over `remediation_route` and `supersedes` (`remediate.py:644-652`, MR:216), and no test fails.
- So Medium. Neither card needs to be Blocking on it, and no plan task, number or check needs to change except the one added enumeration and pin.

MR vs Source on line 83: the plan follows Source (Plan:19), MR:302 is the stale statement, and it contradicts MR:216 and MR:282. That is not a plan defect. An optional one-line note in Task 12 ("Source:253 overrides MR:302 for line 83") is harmless but not needed, since Task 12 already says line 83 changes.

## Remaining disagreements

- Grades: none. Both advocates now grade C-001 and C-002 Blocking, C-003 and C-004 not defects, C-005 Medium, C-006 Note, C-007 Medium, C-008 and C-009 Note, C-010 Note and not a plan defect, X-001 Medium.
- Fix: three small differences.
  1. X-001 shape. The other advocate keeps X-001 as its own finding and asks the plan to say that Source overrides MR. I propose one merged finding with C-005 (REF 83 last sentence, 90, 91) because the repair is one enumeration and one pin. If the panel keeps two findings, both stay Medium. With ten Medium findings needed to trigger a regeneration at a first review, one or two more Mediums cannot change a route, so this is about report clarity only.
  2. C-007 basis. They say it is a defect only under a graph order and ask the plan to state the model. I say the plan's Depends lines already declare a graph (evidence above), so no extra sentence is needed. Same grade, same one-word fix.
  3. C-005 label. They accept that `missing-requirement` is the wrong label. I agree. The merged finding should use another category.

## New evidence

1. MR:216 lists the four REF lines that carry the repeat rule as `REF:83,88,90,91`, while MR:282 omits 83 and MR:302 says 83 is "unchanged". So MR is internally inconsistent on line 83, which makes the Source the only consistent authority and shows that "apply MR section 6" is an unreliable pointer for line lists. Not in Round 1.
2. Source:136 (step 9) is the spec-level statement of the rule for lines 83 (last sentence), 88, 90 and 91; Round 1 cited MR for it and not Source.
3. The pin at Test file:1168 asserts "repeats the link flags unchanged" in section 6 only (`sec6`, split at Test file:1167). Line 83 sits in section 5 and uses different words ("repeats these flags unchanged"), so no pin reads it. Confirmed by reading the test, not inferred.
4. Task 12 gives verbatim text for line 84 and the line 93 trigger but only a negative constraint for line 83; Task 4's pin for line 83 therefore has no wording to pin (Plan:79, :187).
5. The Depends-on lines of the whole plan are a graph, not a chain (Task 4 has none; Task 7 depends on Task 1 only; Task 18 on Task 4 only). This answers the execution-model objection to C-007.
6. Task 8's acceptance (Plan:136-137) already holds every Task 6 check that cannot pass at Task 6, so relocating Task 6 bullets 1 and 2 loses nothing; and Task 21's last bullet (Plan:316) already holds the Task 19 `pr-notes.md` check.
7. `-k "test_route"` (Plan:122) does not select the CLI tests such as `test_cli_route_validates_the_package` (the string "test_route" is not in "test_cli_route_..."), which is how Task 7 avoids the same trap that Task 6 falls into. I read this from the test names in Plan:55; I did not run pytest.

---

## round-2-advocate-2

### Round 2 advocate statement: Variant 2 (qa persona, 3 findings), rebuttal

Paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1319` unless they start with `/`. Short names: "Plan" = `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`; "Source" = `source.md` in that folder; "MR" = `.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md`; "REF" = `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`; "Test file" = `tests/skills/test_workflow_remediation.py`; "Matrix" = `.dev/reflect/pre-TASK-WF-designSpecRegen1-20261213-071027-20261213072218/artifacts/coverage-matrix.json`. Read in this round: Plan 1-317 (all Depends-on lines by grep), Source 134-137 and 232-255, MR 212-217, 236-243, 278-305, REF 56-95, Test file 10-190 and 1136-1201, `remediate.py` 120-140 and a grep for `prior-findings.md`, Matrix 1788-1815 and 1836-1851. No test was run.

## Response to criticisms

Criticisms from the other advocate's Round 1 (weaknesses of Variant 2) and Round 2.

**1. "Variant 2 misses C-005, C-006, C-007 and says it checked all 21 tasks."**
Conceded for C-005 and C-007. I re-checked both. REF:90 and REF:91 still tell the caller to repeat `--supersedes <old-id> --route regenerate --finding-counts '<json>'` in the final `mark`, and Plan:187 lists lines 83 (one clause), 88 and 93 only. The closure of Task 21's `Depends on` (Plan:308) is tasks 1 to 17, 19 and 20 and never reaches Task 18 (Plan:267, `Depends on: Task 4`). My "checked all 21 tasks" line overclaimed: I checked the acceptance bullets and the requirement coverage, not the dependency closure and not the REF line lists. C-006 is a Note, so my silence on it cost nothing. What I do not concede: both cards reach the same verdict (FAIL) on the same two blockers, so the missed Medium findings change the repair list, not the verdict.

**2. "F3 is about the audit tool, not the plan; MAJOR non-blocking counts as Medium and the reviser can only reject it."**
Conceded on the grade. The facts hold and I re-read them: Matrix row INF-139 is at source line 242 (Matrix:1793-1803) and the next row INF-140 at line 244 (Matrix:1806-1813), so source line 243 has no row; INF-143 quotes source line 247 only up to "nearest first;" (Matrix:1840-1849). The plan does cover the content: Task 3 (Plan:68, three report shapes and the `R<k>` order), Task 10 (Plan:158, both fences, anchor or citation key, block-less report), Task 11 (Plan:173, the Medium brief names every report path), Task 15 (Plan:228, several reports). So there is nothing for a reviser to change, and a Medium grade would inflate the Medium list with an item that can only be rejected. It belongs in the report's limits section as a Note. I hold one point: the limits section should carry it, because a reader of "coverage matrix: no gaps" would otherwise trust a matrix that skips a requirement line.

**3. "Narrower evidence: Variant 2 cites no code or REF line."**
Conceded in part. Both blockers prove from Plan text alone (Plan:119 is the plan's own statement that the CLI route tests stay red until Task 8). The code only adds scope. I read `_cmd_route` now: `remediate.py:125-136` still passes the seven old positional values (`regenerated_already`, `forced`, `regenerations`, `owner_order`), which is the old call Plan:119 says stays until Task 8. I concede the other advocate's scope point: bullet 2 of Task 6 (Plan:110, the `regenerations: 3` old-package case) fails for the same reason as bullet 1, and my card cited lines 106 to 109 only.

**4. "Provenance: the self-report (OpenAI ChatGPT) does not match the pin (`claude-haiku-5-5`)."**
Conceded as a fact (diff-analysis S-003). It changes no grade: both advocates re-read and confirmed F1 and F2, and the card's own calibration put F3 at 0.55, which matches the Note grade. The report should list S-003 as a limit and give the self-report no weight.

**5. Round 2, Task 6 fix.** The other advocate prefers striking Task 6 bullets 1 and 2 and letting Task 8 carry them (Plan:136-137) over naming the helpers. Agreed. I add that the plan already has an idiom for a forward result: "stays red until task N" (Plan:119, :233, :248, :261). Restating the two bullets in that idiom is an equal fix.

**6. Round 2, C-007 basis.** I asked for a sentence stating the execution model; the other advocate says the Depends lines already are the model. Conceded, with evidence I read: Task 4 has no Depends line (the Depends lines are at Plan:53, 66, 92, 104, 117, 130, 143, 156, 171, 185, 198, 211, 226, 241, 254, 267, 280, 293, 308, none between 75 and 86), Task 7 depends on Task 1 only (Plan:117), Task 18 on Task 4 only (Plan:267). A plan with these lines is a graph. I withdraw the request for a model sentence. The grade stays Medium.

**7. Round 2, X-001 merged with C-005.** Partly accepted, see "Remaining disagreements".

## Updated assessment per point

| id | grade | fix | whose treatment is right |
|---|---|---|---|
| C-001 | Blocking | Strike Task 19 bullet 3 (Plan:287) or restate it in the "until task 21" idiom; Task 21's last bullet (Plan:316) already holds the check | Tie on the grade. V2 gave the fix; V1 tied it to Plan:24. Source:242 allows "names the later task" for twin copies only, so the "(task 21)" tag does not rescue it |
| C-002 | Blocking | Strike Task 6 bullets 1 and 2 (Plan:109-110) and let Task 8 carry them (Plan:136-137), or restate them as "red until task 8" | V1 on scope (line 110 too), V2 on the fix |
| C-003 | Not a defect | None. `remediate.py:748` writes `artifacts/prior-findings.md` on a default `place` (grep confirms line 748) | V1 (code evidence) |
| C-004 | Not a defect | None | V1 recorded it; V2 silent, no harm |
| C-005 | Medium | In Task 12 name REF 90 and 91, and the last sentence of 83, beside 88; give the wording "repeat the link flags only when the final package is the regenerated package itself" (Source:136, MR:303); add one pin; drop the `missing-requirement` label | V1 found it; V2 missed it |
| C-006 | Note | None needed; optionally name REF:67 in Task 11 (MR:242 is in MR 4.2, which Task 11 cites for the Medium brief) | Neither exact: V1 right on the fact, over-graded; V2 silent, harmless |
| C-007 | Medium | Add Task 18 to Task 21's `Depends on` (Plan:308) | V1. I withdraw my "state the model" condition |
| C-008 | Note | Name the second report in Task 3 (Source:236 gives `.dev/reflect/pre-TASK-WF-designSpec-20261213-055531-20261213060206/REPORT.md`) or say "the recorded report" | V1 |
| C-009 | Note | State the merge base in the `git diff --stat` check (Plan:315) | V1. I did not re-read Source:207, so I take the other advocate's correction (design names two files, plan four) on trust |
| C-010 | Note, not a plan defect | No plan change; put in the report's limits section | V2 noticed it; V1 is right on the grade; my own Medium grade is withdrawn |
| X-001 | Medium | Task 12 must give wording for the last sentence of REF:83 and say that Source:253 overrides MR:302 for line 83; fold into the C-005 repair | Neither card. The plan is right to rewrite line 83 and MR:302 is the stale side; the plan under-implements Source:253 |
| N-1 (new) | Blocking by the A-002 rule (confidence about 0.75) | Change Task 8's filter (Plan:137) so it does not select the Task 4 pin at Test file:1158, for example `-k "test_route or test_cli or reader"` plus the package tests by name | New, see "New evidence" 1 |

## Remaining disagreements

- Grades C-001 to C-010: none. Both advocates now agree on every grade above.
- X-001 shape. I accept one merged repair with C-005 (one enumeration, one pin), but not the claim that the precedence sentence is optional. Plan:19 says MR "must be applied word for word where a task names it"; Task 12 names "MR sections 4.3 and 6" (Plan:187); MR section 6 says REF `:83` is "unchanged" (MR:302); the same task text says line 83 changes. The task therefore tells the executor two things about line 83, and the plan has no precedence rule. One sentence in Task 12 removes the conflict. If the panel keeps two findings, both are Medium; if it merges them, the merged finding must carry both fixes.
- N-1 grade. I expect the other advocate to ask whether it is Blocking or Medium, because it depends on the Task 4 executor not renaming the test. By the A-002 rule both of us accepted (an acceptance check that cannot pass where stated is Blocking), it is Blocking. If the panel wants a milder reading, Medium is the floor.
- C-010 placement. We agree on no plan change. The leftover is only whether the report should mention it; I say yes, in the limits section.

## Task 7 filter check

Question: does `-k "test_route"` (Plan:122) select only the route unit tests, or also CLI tests that stay red until Task 8?

Answer: it selects only the route unit tests. Reasoning, from the names:

- pytest `-k` is a case-insensitive substring match on the test name and its parent names (directory, module, class). The only module is `test_workflow_remediation.py`; neither it nor `tests` or `skills` contains "test_route".
- Task 1 names four new tests (Plan:42): `test_route_rows`, `test_route_issue_cases`, `test_route_rejects_inconsistent_state`, `test_route_scenarios`. All contain "test_route". All call `route()` in process (the scenario driver is a plain function).
- Existing route unit tests in the file also match: `test_route` (Test file:47), `test_route_rejects_bad_counts` (:52), `test_route_more_than_six_blockers_are_bounded` (:112), `test_route_rejects_a_bad_regeneration_counter` (:121), `test_route_rejects_a_non_bool_owner_order` (:127). All call `rm.route(...)` in process.
- Task 2's CLI tests (Plan:55) are `test_cli_route_reads_lineage_from_the_package`, `test_cli_route_validates_the_package`, `test_cli_route_derives_the_cycle_count`, `test_cli_old_package_with_regenerations_3_routes_surgical`, plus the rewritten `test_cli_*` tests at Test file:132-182. The string "test_route" needs "test_" directly before "route"; in `test_cli_route_...` the "test_" is followed by "cli_". So none of them is selected. The grep of all names containing "route" in the Test file (and of the plan for `test_route`, `test_cli_route`) found no other match.

So Task 7's first bullet can pass at Task 7, which is why it differs from Task 6's bullets. Two caveats. First, the five existing tests above call the old signature (for example `rm.route(bad, 0, 0)` at :54 gives a `TypeError` for the missing keyword-only `first_review`, not the `ValueError` the test expects); Task 1 says "rewrite the route unit tests" without naming them, so a missed rewrite shows up red at Task 7. The filter guards itself there. Second, this rests on names; I did not run pytest.

## New evidence

1. **Task 8's filter has the Task 6 problem (N-1).** Plan:137 runs `-k "test_route or cli or reader or package"` and says it passes at Task 8. The existing pin `test_remediation_ref_links_a_regenerated_package_before_its_review_is_routed` (Test file:1158) contains "package", so that filter selects it. Task 4 rewrites exactly this pin (lines 1158-1169) "to the rewritten sentences of task 12" (Plan:79), so it stays red until Task 12. Task 12 depends on Task 11 (Plan:185), and Task 11 depends on Task 8 (Plan:171), so Task 12 comes after Task 8 in every order. The Task 2 red-run filter (Plan:58) selects the same test, but there it passes on unchanged code, so only Task 8's bullet is hit. The fix is one filter change or one rename. Unverified risk beside it: Task 3 leaves its medium-ids refusal test and failure-injection tests unnamed (Plan:68); a name with "cli" or "package" would also be pulled into Task 8's filter before Task 10 makes it green. The plan should name those tests.
2. **Both blockers fail under every ordering.** Task 8 depends on Task 6 (Plan:130) and Task 21 depends on Task 19 (Plan:308), so the later task is downstream of the bullet's own task in every valid order. Only C-007 depends on the execution model. This makes A-001 irrelevant to C-001 and C-002.
3. **Source:253 names two false sentences, and line 83 holds both.** It says lines 83 and 88 "keep sentences the new rule makes false (the counter is read by `route`; the final `mark` always repeats the link flags)" and that the protocol-text task "rewrites both lines". REF:83 holds the first in its clause "so the counter is on the new package when `route` reads it" and the second in its last sentence "The final verdict call of section 6 repeats these flags unchanged"; REF:88 holds both too ("repeats the link flags unchanged", "so the cap can be reached"). Task 12 rewrites both sentences of line 88 but only the first of line 83 (Plan:187). So the plan under-implements Source:253 on line 83.
4. **MR contradicts itself on line 83.** MR:216 lists `REF:83,88,90,91` as the lines that carry the repeat rule, MR:282 lists the changed lines as `3,19,23,28,31,57,66,84,88,93` plus `:90`, `:91` (no 83), and MR:302 says `:83` is "unchanged". I read all three. So "apply MR section 6" is not a safe pointer for line lists, which also weakens the "covered by reference" defence for C-005.
5. **The unit pin does not read line 83's last sentence.** Test file:1168 asserts "repeats the link flags unchanged" in section 6 only (`sec6`, split at :1167). Line 83 sits in section 5 and says "repeats these flags unchanged". No pin reads it, and Task 12's acceptance (Plan:191) passes with that sentence left false. The old chain test at :1189-1199 repeats the link flags on the regenerated package itself, which the new rule still allows, so it does not conflict.
6. **The bad plan bullets are rare.** I re-scanned the acceptance bullets of Tasks 5 to 21 against their Depends lines. Besides Task 6, Task 19, Task 8's filter (N-1) and the Task 21 gap (C-007), I found no bullet that names a result an upstream task cannot reach. Tasks 7, 15, 16 and 17 use the "red until task N" idiom correctly (Plan:119, :233, :248, :261).

---

## Round 2.5: invariant probe

See `invariant-probe.md` in this folder (20 findings; 0 HIGH unaddressed).
