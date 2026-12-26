# Round 2: Variant 1 Rebuttal

**Response to criticisms**

1. **"Variant 1 has no finding on worktree path-form coverage."** Conceded, as in Round 1. The card's line "loses no refusal I could trace" (`variant-1-original.md:25`) is about the script, not about what the tests prove.

2. **"The verdict line 'Both blockers are in Task 1's timing rows' leaves Task 2 clean."** Partly conceded. The line is right about blockers if the path-form gap is Medium, which I still hold. It is wrong by silence about Task 2, so the merged review should name Task 2 as carrying one Medium finding.

3. **"The fail-first repair alone leaves weak tests, and the card never links the two repairs."** Conceded on the link.
   - The card states the facts in its second finding ("Swapped old rows of 108,019 and 69,019 bytes are also skipped. The path form skips all four", `variant-1-original.md:15`).
   - It never says the two repairs must be made together. Both advocates reached that under A-001, and the merged review should say it in one sentence.

4. **"The stale-document finding goes past the requirements."** Agreed, and the card already says so. It reads "as the spec asks" and offers "record a follow-up" (`variant-1-original.md:20`). Medium stands.

5. **"The fail-first repair rests on an unverified claim that no other swapped row is refused today."** Conceded.
   - I read the two other lists the plan re-runs (`tests/hooks/test_launch_level_guard_worker.py:113-187` and `:286-306`).
   - Several rows carry shell features beside the Orca call, for example `"X=to; " + HEARTBEAT + " --$X dispatch:ctx_o"` (line 138) and the backtick row (line 140).
   - I cannot tell by reading whether the guard already refuses those under an unknown program name.
   - Variant 2's wording ("separate rows that newly fail from rows that already pass") is the one to use.

**Updated assessment**

Variant 2's defence of the path-form finding was fair. It named the two readings itself and said the grade depends on which line controls. My answer follows.

**Line 55 controls what Task 2 must write. Line 104 controls what the guards must do after the fix.**

- **Subject of each line.**
  - Line 55 sits under "Tests, written first", "Fail first", and names the test file and its rows.
  - Line 104 sits under "Acceptance" and its subject is "Both guards refuse": that is script behaviour.
- **Lines 54 and 55 are adjacent and differ.**
  - Line 54 (launch guard) says "every call ... in three shapes: bare ..., with a path ..., and behind a wrapper".
  - Line 55 (worktree guard) says one bare command, "its path form", one `sudo` form, "and a name-swapped re-run of the existing blocked list".
  - If line 104 demanded a path form of every worktree row in the tests, it would contradict line 55. Read as behaviour, both lines hold, and a reading that keeps both true beats one that sets them against each other.
- **The plan delivers the behaviour of line 104.**
  - The plan's goal restates it ("bare or at the end of a path", plan line 15).
  - The Task 5 edit compares the name after the path is stripped, at one site for every row shape (`src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:86`, `:141`, `:145`).
- **The plan matches line 55 item for item** (plan lines 86-87).

Under the grading rule, the finding is Medium:

- **Not Missing:** every deliverable line 55 names is in the plan, so nothing named is absent in substance.
- **Not Decision:** adding path rows changes no acceptance sentence, number or decision. Plan lines 94-95 and 156 stay word for word.
- **Not Safety:** the gap weakens proof and opens no boundary.

It is still a real weakness, and I do not argue it down to a Note.

- Line 104 does say "in the tests' lists".
- The comparison of line 106 does not close the gap (see New evidence).
- The repair is one sentence: Task 2 uses the same two-form helper Task 1 defines at plan line 44.
- The merged review should carry it as Medium with that repair.

**New evidence**

1. **The existing proof standard for paths is one row in thirty.** `BLOCKED` holds a single path row under `orca` (`tests/hooks/test_require_orca_worktree_agent.py:63`). The plan gives `orca-ide` two: that row swapped, plus `/opt/Orca/resources/bin/orca-ide worktree create --name x` (plan line 86).

2. **The swap keeps a leading path.** The spec's reference swap pattern is `(?<![A-Za-z0-9_.-])orca(?![A-Za-z0-9_-])` (`.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/probe3.py:19`). A slash before the word is allowed, so `/usr/local/bin/orca` becomes `/usr/local/bin/orca-ide`.

3. **The spec's own measurements used one worktree path row.**
   - `probe3.py:75` in the same folder.
   - `.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/tier1-observation.md:127`. Its reading at line 135 says the second name is refused "bare and as a path" on that basis.
   - Line 104's phrase comes from that evidence, which supports reading it as a property shown by sample rows.

4. **Against my own side: the comparison of spec line 106 does not cover path forms.** Its method (`probe3.py:35-43`) builds only name swaps. So "both name forms" there means the two names, and Task 5's comparison (plan line 151) is no backstop. This is why I hold Medium, not Note.

5. **The path form cannot take a different branch in the worktree guard.** Every check before the name comparison is blind to a leading slash:
   - the assignment test (guard line 119),
   - the wrapper option test (lines 121-130),
   - the keyword tests (lines 134-138),
   - the empty-brackets test (line 140).

**Per-point positions (final for this round)**

- S-001: both.
- S-002: both.
- C-001: both. Blocking (Decision). Use Variant 2's repair wording.
- C-002: Variant 1. Blocking (Decision). It must be repaired together with C-001, with counts under 65,536 bytes for each name form.
- C-003: Variant 2 for raising it, Variant 1's side for the grade. Medium. Repair: Task 2 reuses Task 1's two-form helper.
- C-004: Variant 1. Medium.
- C-005: Variant 1. Medium (or a follow-up).
- X-001: Variant 1. Blockers are C-001 and C-002. C-003 is carried as Medium and named against Task 2 in the verdict.
- A-001: both. QUALIFY, unchanged: the kept timing rows do a job only under 65,536 bytes.

Not checked: nothing was run. Whether any swapped row outside the timing list is refused today is still unverified, and I did not open the draft patch `.dev/issues/1853/task1-1816-tests.patch`. Whether this review flow repairs Medium findings before implementation is also unverified. If it does not, a Medium grade leaves the path rows unwritten.
