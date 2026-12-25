# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2, plus Round 2.5 (invariant probe)
- Convergence threshold: 75%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2

V1 = variant-1-original.md (reviewer 1, analyzer seat, served by claude-sonnet-5-6). V2 = variant-2-original.md (reviewer 2, qa seat, requested as haiku, served by gpt-6.1-sol). The advocate for V1 ran on claude-sonnet-5-6; the advocate for V2 was requested as haiku and was served by gpt-6.1-sol in both rounds. Statements are the advocates' own words, saved as returned (r1-adv1.txt, r1-adv2.txt, r2-adv1.txt, r2-adv2.txt in this folder).

## Round 1: Advocate Statements

### Variant 1 Advocate (sonnet:analyzer)

## Position summary

Variant 1 (the analyzer card) is the better review. It finds the one fault that can leave a saved snapshot archive broken without anyone knowing, and it grades the other two disputed points closer to what the files support.

File names used below, all under `/home/coder/workspaces/worktrees/IronClaude/issue-1670`:
- **plan:** `.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md`
- **sub-issue:** `.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md`
- **spec:** `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md`
- **census script and census data:** `case-census.py` and `case-census.json` in the spec folder's `enrichment/`

## Steelman of the opposing variant

The sub-issue names a starting list of snapshot ids (line 26), and the plan never reads it. The plan's selection rule (line 40) also has three conditions that the spec's rule (lines 175-181) lacks. A frozen experiment must not quietly change which cases it draws from. Variant 2 is right that the plan should follow the source or say where it departs, and right to open with a clear verdict.

## Strengths claimed

1. **It tests whether the completeness proof proves anything.** Plan line 74 reads the folder snapshot into git's staging area and writes it back. From my knowledge of git's source, not run, this checks that folder objects exist but never looks for file contents. The spec requires each archive to be "proven complete" (line 232).
2. **Nothing later restores a real archive.** The plan's task for the real run (lines 130-132) compares ids, hash, size and git status only. Acceptance check 3 (sub-issue line 32), "each restores to exactly its recorded tree id", rests wholly on that proof.
3. **It rules on the earlier reviewer's points** with reasons and spec lines. Replacing bad cases does belong to a later part (spec lines 166 and 462).

## Weaknesses in the opposing variant

1. **It passed the snapshot records without examining the proof method.** "Tasks specify all three snapshot roles, hashes, sizes and checks" lists what is there, not whether the check can fail.
2. **Its eligibility consequence does not happen on the saved data.** No row has `review2` false. Every row with `ac_block` or `complete` false (census data lines 465, 532, 1095, 2012, 2415, 2435-2446) also has a halt, so the spec's own rule already drops it.
3. **The three conditions are not invented.** The census script's own usability filter requires exactly those three (lines 114-115).
4. **"Missing" is too strong for the starting list.** The sub-issue says to recount and report the real number (line 23), and a missing snapshot is named with a non-zero exit (plan line 89).

## Concessions

- The proof claim is unrun. A round-trip test that checks files out (plan line 79) would also catch a packer that always drops file contents. It would not catch an omission that only real data triggers.
- Variant 1's "nothing would report it" overstates: the save step names a snapshot that has disappeared.
- Variant 1 gives no overall verdict and says nothing about two cases sharing one archive.
- The plan should report any case dropped by its extra conditions.

## Position per diff point

- **S-001 (how the verdict is presented):** Variant 2.
- **C-001 (earlier reviewer's four points):** Variant 1.
- **C-002 (shared archive files):** Variant 2. Sharing is not a defect.
- **X-001 (starting list never read):** Variant 1. **Medium.** A reserve found only by the live count would have no protection until it is saved.
- **X-002 (extra eligibility conditions):** Variant 1. **Medium**, only because drops are not reported. Today they change no case.
- **X-003 (completeness proof):** Variant 1. **Blocking (Decision):** fixing it changes the acceptance check protecting the only lasting copy. It is also a data-loss risk that stays open until tested. Fix: look up every listed object id in the new repository, or check the files out.

## Shared assumptions

- **A-001 (listed snapshots are still protected): QUALIFY.** It holds while the coordinator's protective pointers under `refs/keep/exp-1670/` exist and no new eligible case has appeared since they were written. Neither card checked, and neither did I.
- **A-002 (blocking grades from reading alone): QUALIFY.** It holds for a safety claim if the grade is marked unverified and the fix is harmless either way. Here the new test, an archive lacking one file, settles it: if it passes against the unchanged proof, the finding falls.

Not checked: I ran nothing, did not recount the cases live (finding 2 uses the saved 2026-12-25 data), and did not open the snapshot list.


### Variant 2 Advocate (haiku:qa, served by gpt-6.1-sol)

## Position summary

Variant 2, the quality-focused card, is stronger on selection correctness and explicit coverage: **FAIL** is justified by the missing starting input and the altered eligibility rule. Variant 1, the analysis-focused card, contributes a serious archive-safety concern that must remain open pending verification.

## Steelman of the opposing variant

Variant 1 correctly distinguishes operational necessities from defects. Later work genuinely needs the second review and original criteria; replacements belong to the later validity check; the coordinator may perform a refused export. Its strongest contribution is questioning whether the archive check proves that file contents survive, rather than merely reproducing a snapshot identifier.

## Strengths claimed

1. **Variant 2 identifies an omitted named input.** The sub-issue says, “The starting list of snapshot ids is” the supplied list, not a newly reconstructed pool: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md:26`. The plan instead reads live ledgers and draws without reconciling that input: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md:38-55`. This meets **Missing**, independently of whether today’s results happen to agree.

2. **Variant 2 separates eligibility from later validity.** The specification gives four eligibility conditions, then separately requires invalid cases to be replaced “with the reason recorded”: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md:165-185`. Adding completion, second-review and criteria-block requirements before drawing changes the named selection behavior.

3. **Variant 2 avoids requiring duplicate storage.** The plan expressly permits shared archive files while recording all three roles per case: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md:89`. Identical snapshots need not occupy separate physical files.

## Weaknesses identified in the opposing variant

1. **“Later parts need those inputs” does not authorize changing selection.** Variant 1 uses exactly that justification: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildSubIssue188-20261225154726/adversarial/adversarial/variant-1-original.md:20`. Missing replay material needs an explicit outcome, not silent exclusion before the ordered draw and recorded replacement process.

2. **The archive mechanism is asserted, not established.** Variant 1 admits, “This comes from my knowledge of git’s source. I did not run it”: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildSubIssue188-20261225154726/adversarial/adversarial/variant-1-original.md:27`. Its safety concern warrants investigation, but its precise account of Git’s behavior is unverified evidence, not a demonstrated failure.

## Concessions

Variant 2’s archive PASS is too broad: specifying hashes and snapshot roles does not establish completeness. Variant 1 deserves credit for identifying that gap and addressing four disputed first-pass objections that Variant 2 leaves unanswered. A separate coverage-table row for the starting list is optional; actually using that input is not.

## Position per diff point

- **Verdict presentation (S-001): V2.** Its overall verdict and requirement-level results are clearer.
- **Treatment of four earlier objections (C-001): V1.** Its explicit, source-grounded dispositions improve coverage.
- **Shared archive storage (C-002): V2.** Sharing identical snapshot contents is not a defect.
- **Omitted starting list (X-001): V2, Blocking (Missing).** A named source input is absent in substance.
- **Extra eligibility restrictions (X-002): V2, Blocking (Decision).** They change selection before the specified validity-and-replacement process.
- **Archive completeness proof (X-003): V1, Blocking (Safety), open pending verification.** Potential permanent snapshot loss cannot be dismissed, but the claimed mechanism remains unverified.

## Shared assumptions

- **Continued snapshot protection (A-001): QUALIFY.** Protection holds only while the relevant references and objects still exist. A historical statement is not current evidence; selected identifiers need reconciliation and save-time checking.
- **Blocking grades without execution (A-002): QUALIFY.** Direct textual contradictions can justify blocking without execution. A tool-behavior claim requires authoritative evidence or a reproducing check; an unresolved safety claim stays open meanwhile.

No commands or tests were run. The archive failure mechanism remains the outstanding verification risk.


## Round 2: Rebuttals

### Variant 1 Rebuttal (sonnet:analyzer)

## 1. Response to criticisms

**"Later steps need those inputs" does not justify changing which cases are picked.** I concede the card's reason was too thin and was not checked. The conclusion holds, for better reasons (paths are relative to the worktree; "census" means the script's table of past tasks and its saved output, in the specification folder's `enrichment/`):

- The script's "usable" filter requires exactly the three disputed inputs: a completion record, the second review and an acceptance-criteria block (`case-census.py:114-115`).
- The starting list appears to have been built with them. Task 14 of `TASK-WF-designSpec-20261217-230952` has code, a completion record and a second review but no criteria block (`case-census.json:437-465`). It is not on `snapshot-list.tsv`. Task 5 of `TASK-WF-designSpecRev1-20261212-082034` is the same (lines 2390-2415).
- The completion record adds no restriction at all. The changed-files list comes only from that record (`case-census.py:58-62`, plan line 38), so without it "source code changed" already fails.
- A case with no criteria block cannot be replayed: the specification requires the block (line 278), and the plan raises an error without it (line 103).

So the opponent's two remedies conflict: dropping the conditions can admit cases that are not on the starting list and have no protecting ref.

**The archive mechanism is asserted, not shown.** Conceded. Nobody ran it.

## 2. The opposing variant after its defence

It now concedes that its pass on the snapshot records was too broad, so it missed the most serious defect. Its "not a newly reconstructed pool" (on the starting list) is not in the source: sub-issue line 23 requires a recount.

## 3. New evidence

- The design lists what `cases.py` reads: past ledgers, the protecting refs and the archives (`design-spec.md:44`). The starting list is not there.
- Against my own finding: as I recall git's manual, `write-tree` normally checks that referenced objects exist. The card's claim is that reading one tree first caches the folder ids and skips that check. I have not verified either here. A test with an archive missing one file settles it.

## 4. Final positions

- **S-001, how the verdict is shown:** Variant 2.
- **C-001, the earlier reviewer's four points:** Variant 1.
- **C-002, shared archive files:** Variant 2.
- **X-001, starting list never read:** Variant 1, **Medium**. No source step says to read or compare it.
- **X-002, three extra conditions:** Variant 1, **Medium**, with a changed reason. The plan governs a live recount, so "today's data is unaffected" cannot lower the grade. It is Medium because the source's usable pool already carries these conditions; what is left is that dropped cases go unreported.
- **X-003, completeness proof:** Variant 1, **Blocking**, open until tested. I now accept **Safety** alongside Decision.
- **A-001, listed snapshots are still protected:** QUALIFY. It holds while the refs exist; the save step already names a missing snapshot (plan line 89).
- **A-002, blocking grades from reading alone:** QUALIFY. A claim about tool behaviour stays marked unverified until reproduced.

Not checked: I ran nothing and did not recount the 42 listed cases against the script's filter, so the origin of the list is my inference. The specification never defines "usable".


### Variant 2 Rebuttal (haiku:qa, served by gpt-6.1-sol)

| Status | Result |
|---|---|
| DONE | Checked the rebuttal against the source files. |
| NEXT | Merge the positions below. |

## 1. Response to criticisms

**Archive checking:** I concede that Variant 2, the quality-focused card, passed the snapshot records without establishing that the completeness check works. The unresolved safety finding remains blocking.

**Starting list:** I change my position to Medium. The sub-issue requires a live recount and identifies a starting list, but does not expressly require reading or comparing that list. My earlier claim that reconstruction was forbidden was too strong. Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md:22-26`.

**Completion record:** I concede that this condition adds no restriction under the planned reader. Recorded changed files already come from the completion record. Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.py:58-62`.

**Second review and criteria block:** Their historical use is verified, but that does not settle the selection contract. The script’s historical usability filter includes them at `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.py:114-128`. The specification’s explicit eligibility rule does not, and separately requires recorded replacement of invalid cases: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md:165-185`.

## 2. Updated assessment of the opposing variant after its defence

Variant 1, the analysis-focused card, wins the starting-list grade and correctly exposes the archive risk. Its revised eligibility defence still fails: needing inputs later does not authorize silently excluding cases before the draw.

Correcting the plan’s added conditions changes the required selection behaviour and potentially the eligible counts and draw. That is Blocking (Decision) for future runs governed by this plan, even if today’s data produces no difference. The affected instruction is `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md:40`.

## 3. New evidence not presented in Round 1

The opponent’s first example does not establish why the starting list excluded it. That row already has a halt, a ruling and no source-code change, independently disqualifying it under the explicit rule. Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.json:437-465`. Its absence therefore cannot prove that the added conditions define the required pool.

## 4. Final position per diff point

- Verdict presentation (S-001): Variant 2.
- Earlier objections answered (C-001): Variant 1.
- Shared archive storage (C-002): Variant 2.
- Starting-list reconciliation (X-001): Variant 1, Medium. Changed position.
- Added eligibility conditions (X-002): Variant 2, Blocking (Decision), narrowed to second-review and criteria-block conditions.
- Archive completeness (X-003): Variant 1, Blocking (Safety and Decision), mechanism unverified.
- Continued snapshot protection (A-001): QUALIFY. Historical protection is not current proof.
- Grades without execution (A-002): QUALIFY. Textual contradictions can suffice; tool behaviour remains unverified.

No commands or tests were run. The archive failure mechanism remains unverified.


### Orchestrator fact check during Round 2

- Read `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.py` lines 114-115: the "usable" filter of the script that built the starting list does require the start and accepted snapshots, the second review, the criteria block and the completion record. The V1 advocate's new evidence holds.
- The git behaviour behind X-003 (reading a tree into the index and writing it back does not look up file objects) was not run by anyone. The launch guard of this session refuses the commands needed for a throwaway test. The claim stays unverified by a run.

## Round 2.5: Invariant Probe

One independent fault-finder (claude-sonnet-5-6, not an advocate). Full result: `invariant-probe.md`. 12 items: 3 ADDRESSED (all LOW), 9 UNADDRESSED (0 HIGH, 6 MEDIUM, 3 LOW). No item overturns an agreed grade. Convergence is not blocked.

## Scoring Matrix

Winner = the card whose position both advocates backed after Round 2. Level: L1 surface, L2 structure, L3 state, guards and boundaries.

| Point | Level | Winner (consensus position) | Agreement | Confidence | Evidence summary |
|---|---|---|---|---|---|
| S-001 | L1 | V2: state the verdict plainly on the card | 2 of 2 | 85% | Both Round 1 statements |
| C-001 | L2 | V1: four first-pass points are rejected with reasons (pack format, replacements belong to part 6, and three more) | 2 of 2 | 85% | V2 advocate conceded in Round 1 |
| C-002 | L2 | V2: two cases sharing one archive file is not a defect | 2 of 2 | 90% | Plan line 89; both advocates |
| X-001 | L3 | V1: the unread starting list is Medium, not blocking. The repair compares the drawn ids with the list | 2 of 2 (V2 advocate changed position in Round 2) | 80% | Sub-issue lines 22-26 name the list but do not order a comparison; probe INV-011 adds that the list is the only id record independent of the new census code |
| X-002 | L3 | UNRESOLVED. V1 advocate: Medium, the starting list was built with the same conditions and today's count is unchanged. V2 advocate: Blocking (Decision), narrowed to the second-review and criteria-block conditions, because the specification's selection rule does not have them | 1 of 2 each | 50% | Specification lines 175-181; plan line 40; census script lines 114-115; probe INV-006 (26 cases with or without) |
| X-003 | L3 | V1: the archive completeness proof is Blocking (Safety). Mechanism not verified by a run | 2 of 2 | 75% | Plan lines 74-82 and 131; specification line 232; V2 advocate conceded its PASS on this was too broad |
| A-001 | L3 | QUALIFY: the list and the protecting refs described the same ids when made; that is not proof for the day of the real save | 2 of 2 | 80% | Probe INV-001 found 115 refs and all 26 eligible cases on the list today |
| A-002 | L3 | QUALIFY: a contradiction between two texts can be graded without a run; a claim about tool behaviour stays open until tested | 2 of 2 | 85% | Both Round 2 statements |

Points won: V1 3 (C-001, X-001, X-003). V2 2 (S-001, C-002). Unresolved 1 (X-002). Qualified, no winner: A-001, A-002.

## Convergence Assessment

- Points resolved: 7 of 8 (all by both advocates)
- Points unresolved: 1 (X-002: the grade of the extra eligibility conditions)
- Agreement score: 7 / 8 = 0.875, above the 0.75 threshold
- Taxonomy gate: passed (L1 1, L2 2, L3 5)
- Invariant gate: passed. Round 2.5 found no HIGH-severity UNADDRESSED item
- Final status: CONVERGED
- Round 3: skipped, depth=standard
- Handling of X-002: the grade stays Blocking (Decision) in the merged card. A disputed blocking grade is not lowered by the orchestrator, and correcting plan line 40 changes the required behaviour of the selection function. Both advocates accept the same repair: the selection function keeps only the specification's conditions, and the starting list is compared in the `prepare` command.
- Handling of the probe: the six MEDIUM items go into `refactor-plan.md`. Four sharpen an existing finding (INV-004, INV-009, INV-010, INV-011) and two are added as new Medium findings (INV-002, INV-012).
- Limit of this debate: the V2 advocate and the V2 card were both served by gpt-6.1-sol although haiku was requested. No claim of verified independence is made for that seat.
