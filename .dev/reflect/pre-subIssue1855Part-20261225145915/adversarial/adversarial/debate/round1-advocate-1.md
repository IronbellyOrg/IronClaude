# Round 1, advocate 1 (for Variant 1, the analyzer card)

Short names for the reviewed files (PLAN, SRC, SUB, REQ, DESIGN) are the ones in `diff-analysis.md`.

## Position summary

Variant 1 is the better base: it shares Variant 2's solid blocking finding (the result-file layout is missing), adds a second one that Variant 2 missed (the label readers are never told the claim moment), and finds real smaller faults in the file that will be fingerprinted. It grades two or three side findings too high, and it missed the repeated "one quarter" inside section 6, which I accept as real but grade as a note.

## Steelman of Variant 2

Variant 2 is short, precise and restrained. Its missing-layout finding is right and fully cited (PLAN:129-141, SUB:23, DESIGN:123-125). Its second finding sees something Variant 1 never looked for: Task 4 itself orders a second "one quarter" into section 6 (PLAN:96, PLAN:97), and its own search skips section 6 (PLAN:104). The sub-issue's check says "The pass numbers are stated once" (SUB:26), so a strict checker of sub-issue 1855 could fail the finished file while every task check passes. Repeated numbers also have a cost: the owner may still overrule the quarter before the first fingerprint (PLAN:38), and then every copy must change. Variant 2 also spends no space on wording faults, gives full paths, and opens in plain words, so a person can read it without the brief.

## Strengths claimed

1. **The second blocking finding is real.** The fixed reader case file has eight blocks (PLAN:132) and none holds the claim moment T, its definition, or who the claimer is. Readers see one fixed file and have no tools (REQ:117), yet label questions 2 to 4 ask what was true "at T" (REQ:162-164), and each "wasted" label must quote evidence dated at or before T (REQ:170). T is not obvious from a timeline: it is the last assignment in a two-hour window before the first marked claim comment (REQ:24). The trial cannot catch this, because the six made-up histories are handed T on top of the case blocks (PLAN:151) and a reader is swapped only for failing those or the 5-case trial (REQ:119). Fixing it changes a layout the sub-issue requires to be fixed (SUB:23) and that the collector and the labelling step rest on: blocking under the Decision test.
2. **The fingerprinted file would contradict itself about point 4.** Task 1 writes "point 4 is open" in the opening section (PLAN:35). Task 8 changes only the answer line and says "Make no other change" (PLAN:184). Its check only looks for the string `OPEN (waits for the owner)` (PLAN:190), so the stale sentence passes and is hashed.
3. **Wrong attribution is caught.** Task 3 copies the file list word for word (PLAN:76), including "the owner's answers to section 9" (REQ:181). Four of those answers are Decide's (the automated question-answering pipeline) and one is the coordinator's (PLAN:23, SRC:1).
4. **The pass-number grading is consistent.** A gap in a check does not block when a general rule already binds the task: PLAN:22 binds Task 1, and the Task 4 search (PLAN:104) would flag "fewer than 6" while the file can still be edited.
5. **The fingerprint location is classified, not passed over.** The source asks for the hash in `progress.md` (SRC:1, SUB:30). PLAN:25 departs from that, gives the reason, and the reason holds: the ledger rejects an unknown last line (`~/.claude/skills/sc-implement-protocol/refs/ledger.md:127`). An approver should be told of a departure from the source's wording.
6. **Small facts check out.** The Task 7 title says ten case sets (PLAN:145); the list holds 2+4+2+2+5 = 15 (PLAN:162-166). Part 5.2 of the design points to "4.1" and "4.2" (DESIGN:155). "That criterion" has nothing to point back to once the sentence naming it is replaced (PLAN:116, REQ:292).
7. **Outside facts were verified.** I repeated two: REQ and DESIGN hold no em or en dash, and both reader gateway names exist (`src/superclaude/agents/decide-seat-gpt-6-luna.md:6`, `src/superclaude/agents/handoff-claude-haiku.md:6`).

## Weaknesses identified in Variant 2

1. **The coverage conclusion is wrong.** "The remaining acceptance areas have corresponding tasks". The reader case file has a task (PLAN:132), but the task fixes a layout without T (REQ:162-164). A task existing is not the same as its output being usable. Variant 2 offers no line evidence for this clearance.
2. **The second blocking grade is not shown.** Every mention of the quarter carries the same value, the five pass lines are pinned exactly (PLAN:103), and all the mentions sit in section 6, where PLAN:22 places the rules. No named step reads a different value because of the repeat. "Stated once" cannot mean one literal occurrence: quoted answers and made-up case sets must carry numbers (SUB:21, SUB:25, PLAN:22).
3. **The same finding is incomplete.** It cites only the task text (PLAN:94-104). The source section Task 4 copies already repeats the quarter twice more, in a rule ("If they exceed one quarter", REQ:233) and in "One quarter is a judgement" (REQ:235). Its fix therefore needs rewording of text the task says to copy word for word (PLAN:94, PLAN:102), which Variant 2 does not say.
4. **The third finding is not about the plan.** It is about the review's coverage table, and Variant 2 says it "does not independently require a product change". It is marked MAJOR in the findings block and "Medium" in the prose.
5. **Faults in the delivered file are not seen:** the stale "point 4 is open" (PLAN:35, PLAN:184), "the owner's answers" (PLAN:76, REQ:181), the references to "4.1" and "4.2" (DESIGN:155), and ten against fifteen case sets (PLAN:145, PLAN:162-166).

## Concessions

- Variant 1 missed the repeated quarter inside section 6 completely. It only looked at the "fewer than 6" leak into the opening section.
- Its new-cutoff-rule finding is overstated. REQ:159 says "Readers judge from the history up to the collection date", so "neither the requirements nor the design has this rule" is wrong in part. What is new is the clock time and applying the cutoff to the presumed-good test (PLAN:78). The branch-list remark is not a fault in the instruction, which does not claim to filter branch lists. Grade: note.
- The broken "4.1" and "4.2" references are a wrong label on a true statement: a note under the grading rule, not MAJOR.
- The missing-T gap is inherited from REQ:117 and DESIGN:115, and Task 6 copies that layout faithfully. A labelling session could pass T beside the case file, but no text tells it to.
- The "fewer than 6" finding corrects itself (Task 4's check would fail and the file is still editable): a note. The finding about the early-stop number appearing twice is very weak, since PLAN:121 catches a miss.
- Variant 1 is harder to read: it uses short names defined only in its brief and has no plain-words opening.
- Variant 1 did not check whether the hash could be carried inside an allowed task record, so that `progress.md` holds the hash itself. I did not check that either.

## Shared assumptions

**A-001 (the result-file layout belongs in plan.md before the first fingerprint): ACCEPT.** SUB:23 names "the layouts of the saved records" and "design sections 4 and 5.2". The design's section 4 is headed "Saved records" (DESIGN:61) and part 4.6 sits under it (DESIGN:123-125). The design's own deliverable table repeats "sections 4 and 5.2" (DESIGN:195). REQ:181 does not list a result layout, but it does not list the hash files either, and the plan still copies those (PLAN:133). So the plan itself reads beyond REQ:181 and then drops one part without saying why. Adding it costs one copied paragraph.

**A-002 (a check that passes without X is a gap the executor will fall into): QUALIFY.** It holds when the task body is silent too, as with part 4.6: the body lists parts 4.1 to 4.5 (PLAN:131-133) and the check follows it (PLAN:138-141). It does not hold as a general rule. Where a binding rule covers the point (PLAN:22), or the task reads the source sections itself (PLAN:20), a weak check alone does not predict a wrong output and should not block.

## Position per diff point

| Point | Better variant | Reason in one line |
|---|---|---|
| S-001 | variant-2 | Full paths and a plain-words opening make it readable without the brief. |
| S-002 | variant-1 | Ten findings catch faults in the delivered file that three findings leave in. |
| C-001 | variant-1 | Variant 2 found an instance Variant 1 missed, but Variant 1 graded the repetition issue correctly. |
| C-002 | variant-1 | The gaps it names are on disk (PLAN:132, PLAN:76, DESIGN:155); "has corresponding tasks" does not answer them. |
| C-003 | both-equal | Variant 1 checked ledger rules and model names; Variant 2 checked quotes, task order and all examples. |
| C-004 | variant-1 | It classifies the departure from the source's wording; Variant 2 is silent on it. |
| X-001 | variant-1 | A repeat of the same value inside the rules section changes no decision or number. |
| X-002 | variant-1 | The reader case layout has no T (PLAN:132) although three label questions need it (REQ:162-164). |
| A-001 | both-equal | Both make the same finding with the same three citations, and it is right. |
| A-002 | variant-1 | Variant 1 did not treat a weak check alone as blocking; Variant 2's second blocker rests on it. |

## Position per unique contribution

| Item | Keep in the merged verdict | Grade | Reason in one line |
|---|---|---|---|
| U-001 | yes | blocking | Readers cannot answer three label questions from the frozen case file (PLAN:132, REQ:117, REQ:162-164). |
| U-002 | yes | medium | The plan file would call Decide's and the coordinator's answers the owner's (PLAN:76, REQ:181). |
| U-003 | yes | note | The cutoff partly rests on REQ:159; only the clock time and the extra filter are undeclared (PLAN:78). |
| U-004 | yes | note | Wrong part numbers on a true statement (DESIGN:155); the check at PLAN:138 should allow the two corrections. |
| U-005 | yes | medium | The hashed file would say point 4 is open after it is answered (PLAN:35, PLAN:184). |
| U-006 | yes | note | Wrong count, dangling "that criterion" and a doubled number are faults of form (PLAN:145, PLAN:116, REQ:292). |
| U-007 | yes | note | Real repeat (PLAN:96-97, also REQ:233), same value each time; worth one rewording line, not a blocker. |
| U-008 | no | note | It concerns the review's coverage table, not the plan, and its one concrete effect is already the layout finding. |
| U-009 | yes | note | The ledger evidence supports the declared departure (PLAN:25, ledger.md:127); tell the approver. |
