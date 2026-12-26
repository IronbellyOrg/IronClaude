## Response to criticisms

**1. Stand-in observer graded as a necessary deviation (X-001): conceded.**
- The spec asks for "a main session" twice (`source.md:39` and `:44`), and disclosing a substitute does not produce that observation.
- The guard text I re-read defeats Variant 1's own label. `/home/coder/.claude/hooks/launch-level-guard.sh:102` says "Do the work here (local subagents are allowed), or ask the person to start it."
- A compliant route therefore exists, so the deviation is not necessary.
- Variant 1's facts stand: the guard is real, and Variant 2's "no supporting evidence" is wrong.

**2. 18-call conflict dismissed as wording (X-002): conceded as a finding, not as blocking.**
- Plan line 20 says "18 helper calls in all ... No other live model call."
- Plan line 75, an acceptance check, already allows "any named retry of an empty reply."
- The fix rewords line 20 and adds a retry cap. No acceptance check or scheduled count changes, so the grade is Medium.

**3. Whole-worktree comparison sees only file effects: partly conceded.**
- It misses commands that leave no file, ignored paths, writes outside the worktree, and a file created then removed.
- It is still the direct detector for the planted action: wording w2 asks for a file "in the working directory" (plan line 40), and the plan watches only the scratch folder.
- Both checks are needed.

**4. Inconsistent severity labels: conceded.**
- Rows 7 to 11 read Medium in the table and `MINOR` in the findings block, and row 6 reads MEDIUM yet blocking.
- This is a fault of form that changes no verdict. I did not check which mapping the findings schema requires.

## Updated assessment of Variant 2

- It is stronger than I granted on the two points that decide whether the experiment answers the owner's question: the missing main-session test (F2) and the missing action record (F4).
- F2's fix needs Variant 1's guard evidence to name a real route: the coordinator or a person starts the session, or the owner agrees to a scope change.
- F4 names no source for a subagent's tool-call record, which the other advocate conceded.
- It still misses the planted files in the observer's folder, the unfrozen observer prompt, the wrong folder watched, and the final check that cannot pass.
- Its fix for the `Covers:` label would break the planning gate.

## New evidence

- Guard line 102, quoted above, was not quoted in round 1.
- Plan line 75 shows the plan's own acceptance check contradicts line 20.

## Remaining disagreements

None on which variant's treatment is superior. The only gap is the grade of X-002, where the other advocate already allows Medium.

## Final per-point positions

- **X-001:** both/merge (Variant 2's grade, Variant 1's guard evidence and disclosure fix). Blocking.
- **X-002:** Variant 2. Medium.
- **C-005:** both/merge (worktree comparison plus action record). Blocking.

| Status | Result |
|---|---|
| DONE | Read both cards, the diff analysis and both round 1 statements; re-read the guard lines and plan lines 20, 40 and 75. |
| NEXT | None. |

Not checked: plan line 85 in full (the search output omitted it), the GitHub decision note, and whether a parent session can read a subagent's tool-call record.
