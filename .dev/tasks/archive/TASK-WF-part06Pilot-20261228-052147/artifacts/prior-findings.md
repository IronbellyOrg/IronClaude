# Pre-execution review: part 06 pilot cases

Paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1671/`. F is `.dev/eval-workspaces/exp-find-then-disprove/`. PLAN is `.dev/tasks/to-do/TASK-WF-part06Pilot-20261228-051859/TASK-WF-part06Pilot-20261228-051859.md`.

## Blocking

**1. Blocking (Decision): the case checker will refuse the plan's own file layout.**
- The plan puts `review-packet.md`, `defects.jsonl` and `rulings.jsonl` inside `F/cases/` (PLAN:44, PLAN:58).
- The checker allows only `case-list.jsonl`, `pilot/` and `scored/` there. Anything else is refused as an extra file (`F/ftd/casecheck.py:321-323`).
- So the new test (PLAN:30) and `check_cases.py exits 0` (PLAN:62) can never pass.
- **Smallest fix:** put the three files in another folder, such as `F/review/`.

**2. Blocking (Missing): the second reader is not told what to confirm.**
- The reader must confirm that a planted defect is real, visible in the change and earns a "yes" to one of today's four review questions. For a clean case, every remaining criterion must be met with no blocking defect (`F/SPEC.md:127`).
- The packet holds only the id, task text, change, planted place and wrong result (PLAN:44). The coordinator is sent only its path (PLAN:58).
- A fresh session therefore gets no four questions, no confirm or reject standard and no reply format.
- **Smallest fix:** the packet program writes a fixed header with:
  - the four questions, taken from `src/superclaude/skills/sc-implement-protocol/refs/qa.md:322-351`;
  - the two standards above;
  - the reply line `id, verdict (confirmed or rejected), reason, made_by, date`.

  Its test checks that the header is there.

**3. Blocking (Missing): replacement reasons never reach the case list.**
- The specification says the case list records why a candidate was replaced (`F/SPEC.md:131`, `F/SPEC.md:241`).
- The draw puts that reason in its record's `note` field (`F/ftd/draw.py:76`, `F/ftd/draw.py:88-89`).
- Task 3 never says to copy it (PLAN:58-61). The field is optional (`F/ftd/formats.py:178`), so no check catches its absence.
- **Smallest fix:** add to Task 3 "each record's `note` is the draw record's `note`", and check that in the test.

## Medium

4. **A ruling can end up covering text the reader never saw.** Nothing stops a case file changing after the reader confirms it, for example when the size check first runs in Task 3, and the hashes are taken after the ruling. Fix: regenerate the packet after the rulings and require the same bytes as the one sent. A changed case goes back to the reader.
5. **The reader can open more than the packet.** A session in this checkout can read `draw.jsonl` (seed, and which cases are planted) and the defects file. Fix: the message to the coordinator says to give the reader a copy of the packet outside the repository, or to tell it to read only that file.
6. **The test wording invites a fixed order.** "ids p1 to p3, uses pilot, pilot, spare-pilot" (PLAN:30) reads as if p3 is the spare, but the seed decides that (`F/ftd/draw.py:37-39`). Fix: assert the set of pairs (pilot, clean), (pilot, planted), (spare-pilot, planted).
7. **The protection test is stricter than the requirement.** It scans all accepted-place lines, including three untouched lines on each side (PLAN:30). An ordinary nearby word on the list would fail it even when the defect is fine. Fix: scan the wrong result and the planted lines only, or state that such a match means choosing another line.
8. **Parts 07 to 09 may land first.**
   - Writing the case list with only p1 to p3 (PLAN:58) would then drop their records.
   - The full 33-case check, due from whichever part lands last (`.dev/issues/1671/sub-issues/06-pilot-cases.md:25`), is missing.
   - Fix: keep any existing records, and run `check_cases.py --full` if the scored cases are present.
9. **The model-name limit was changed without saying so.** The source says no model name in "code, tests or frozen files" (`source.md:21`), and the plan says "documents" (PLAN:23). The case list is a frozen file and must name the reader's model. State this as an explicit exception.
10. **Pull request text is not covered.** The plan omits the "Refs ... (part 06)" line with no closing word (`source.md:21`), the trimming removals (`F/TRIMMING.md:25`), both line counts (`F/SPEC.md:218`) and where `make test` passed. Add one line to Task 3.

## Notes

- Task 2's list of what to record for a defect (PLAN:44) leaves out the security or data-loss flag. The record format already requires it (`F/ftd/formats.py:154`).
- The trailing-space pre-commit hook would alter blank lines in `change.diff` (`.pre-commit-config.yaml:9-16`). I found no installed hook and no workflow that runs it.

I found nothing built without a reason. I ran no commands. I did not check the draw's candidate plans or snapshots, the word list's contents, or whether hosted checks run `make test`.

Verdict: FAIL
