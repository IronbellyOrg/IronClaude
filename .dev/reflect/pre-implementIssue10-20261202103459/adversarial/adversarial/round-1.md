## Round 1: Advocate Statements

Advocates were spawned in parallel with the same inputs (their variant, the other two, diff-analysis.md, the reviewed tasklist and spec). Model: the session default, no `--agents` spec.

### Variant 1 Advocate (reviewer 1, analyzer)

**Position summary.** Variant 1 correctly finds the two defects that block execution (the Task 1 line 42 branch-equality check and the Task 7 line 130 diff check). It also finds the hash drift and gives concrete replacement wording. It misses the "exactly 13" problem, which is its main gap.

**Steelman.**
- Variant 2: a tasklist must never demand a false statement. Task 1 line 39 lets the shadow-runs range change; Task 2 lines 55 and 60 require "still lists the 13 hashes" and "exactly the 13 hashes"; source.md:22 allows an empty log. Worktree removal leaves branch refs intact, so `git branch -a` equality is the wrong proxy for "no worktree changed". Critique: graded three findings Blocking in the text but MEDIUM in the table; raised no hash-drift or Task 6 ordering finding.
- Variant 3: operational completeness. Makefile:48-50 shows lint runs without `--fix`; nine PR states are read once (lines 96, 126 against 114); Task 6 names no `git fetch` before the rebase; "before taken after the fetch" is the most executable fix for line 42. Critique: graded the 13-hash conflict only as a Note although line 60 makes it unpassable when the range changes.

**Strengths claimed.**
1. R1-F1 and R1-F2 are correct and match the tasklist (line 42 names no "before" snapshot while line 35 fetches; line 130 skips untracked files).
2. R1-F3 (header hash at line 55 against gate hash at line 114) is verified; line 126 never reconciles them.
3. R1-F4 is unique: the posting ban is a Constraint (line 21) and only Task 3 (line 72) has an acceptance bullet.
4. R1-F5 and R1-F6 cover the Constraints omission (line 20) and the inventory size (lines 78, 131).
5. Every fix gives replacement wording; R1-F1's "list the commands run; explain differences" fits RP-1 section 6.

**Weaknesses identified in the other variants.**
1. Variant 2 omits C-003, C-006, C-007.
2. R2-F4 (C-010) concerns the review brief, not the plan.
3. Variant 3 grades "exactly 13" as a Note although line 60 says "Exactly the 13 hashes of the range", inconsistent with its own Blocking standard.
4. R3-F3 asks for a fetch in Task 6 although Task 1 already fetches (line 35); lower value.
5. Variant 2's table-against-text severity mismatch (X-002).

**Concessions.** Missed C-004 and X-001 (High impact), C-006, C-007; R1-F1 proposes dropping the check where Variant 3's narrower check keeps more assurance; 0.8 confidence is hard to verify.

**Shared assumptions.** A-001: QUALIFY (line 130 allows the `.dev/tasks` package, so the plan expects staging; the defect is that the step is unstated). A-002: QUALIFY (drift is acceptable for captured evidence if labelled "as of <time>"; not for the hash, PR states or the 13-hash count that Tasks 2, 5 and 7 state as present fact).

**Per-point picks.** S-001: 1 (60). S-002: 1 (65). X-001: 2 (80). X-002: 1 (60). C-001: 3 (60). C-002: tie (70). C-003: 1 (60). C-004: 2 (85). C-005: 1 (55). C-006: 3 (80). C-007: 3 (75). C-008: tie (70). C-009: 1 (60). C-010: 1 (60).

### Variant 2 Advocate (reviewer 2, qa)

**Position summary.** Variant 2 finds the same two unpassable checks (tasklist:42, :130) and the only two defects that come from checking the spec's wording: worktree removal can leave every branch ref intact, and the spec allows an empty range, so a fixed count of 13 can be false (source.md:22). It concedes loose grading, missed drift findings and the wrong card shape.

**Steelman.**
- Variant 1 is the most careful on state drift: R1-F3 (header hash :55 against gate hash :114, Task 7 never reconciles), R1-F4 (only Task 3 has a posting-ban bullet, :72), R1-F6 (inventory paste against the 150-line budget); its "no delete or move command was run, differences explained" fix is simple. Weakness: never checks the spec for what the plan can contradict; silent on "13"; lacks the worktree-versus-branch point.
- Variant 3 is strongest on sequence: R3-F3 (Task 6 names no `git fetch`), R3-F5 (nine PR states read once in Task 1, reused by Tasks 5 and 7), noticed the "13" mismatch (R3-F6); most concrete fix for :42. Weakness: grades "13" only as a Note; keeps branch-ref equality as the proxy for the worktree check.

**Strengths claimed.**
1. R2-F1 alone says why :42 is the wrong test: `git branch -a` lists branches, not worktrees, and source.md:15 says "worktree removal is not branch deletion". Variants 1 and 3 repair the equality check; Variant 2 replaces it.
2. R2-F3 and X-001 are the highest-impact point: Task 1 allows the range to differ (:39), the spec allows it to be empty (source.md:22), Task 2 requires "still lists the 13 hashes" (:55) and "Exactly the 13 hashes" (:60).
3. R2-F2 matches the others on :130 and offers an alternative: inspect untracked paths against the allowed exceptions.
4. R2-F4 and the coverage check audited the matrix against source.md:30 and correctly decided a prohibition needs no task (C-005).

**Weaknesses identified in the other variants.**
1. Variants 1 and 3 keep `git branch -a` as the proxy, leaving the worktree half of the ban unchecked.
2. Variant 1 is silent on "13"; Variant 3 grades it Note although :60 is impossible to pass when the range moves.
3. R1-F4 asks for a no-posting scan in Task 7 although the ban is already a Constraint (:21) and no task contains a posting command (low value).
4. Variant 1 weights its Medium findings like its Blocking ones; R1-F6 is speculative ("likely exceeds" without counting worktrees).

**Concessions.** Inconsistent grading (S-002, X-002: MEDIUM in the table, Blocking in the text); wrong card shape (S-001) and 0.95 confidence is high given the gaps; missed C-003, C-006, C-007; R2-F3 Blocking is arguably over-graded because Tasks 1 and 2 give an escape hatch ("flag as open discrepancy", :60); R2-F4 concerns the review brief, out of scope.

**Shared assumptions.** A-001: QUALIFY (the package is untracked at session start and `.dev/tasks` is always staged, but that rule does not cover the new record; a step in the plan is still needed). A-002: QUALIFY (Task 6 re-reads 951 and 953, but the other nine PR states and the hash can go stale; remote refs can move legitimately after the fetch).

**Per-point picks.** S-001: tie (50). S-002: 1 (70). X-001: 2 (65). X-002: 1 (60). C-001: 2 (70). C-002: tie (80). C-003: 3 (70). C-004: 2 (75). C-005: 2 (65). C-006: 3 (75). C-007: 3 (75). C-008: tie (60). C-009: 1 (55). C-010: 2 (50).

### Variant 3 Advocate (reviewer 3, refactorer)

**Position summary.** Variant 3 finds both Blocking defects all three cards agree on (C-001, C-002), finds the stale-state gaps (C-003, C-006, C-007) and gives a concrete fix for each; it misses the empty-range argument for "13 hashes" and undergrades it.

**Steelman.**
- Variant 1 gives the best evidence for why :42 fails (RP-1 section 6) and guards the posting ban; its "list the commands run" fix matches source.md:15's intent. Weakness: no 13-hash conflict.
- Variant 2 finds what the others missed: source.md:22 allows an empty range, yet :55 and :60 require exactly 13; worktree removal leaves branch refs intact. Weaknesses: misses C-003, C-006, C-007; card needed normalization; MEDIUM table label against Blocking text; treats the posting ban as covered by Constraints.

**Strengths claimed.**
1. R3-F1 names the exact defect at :130 and gives two fixes (`git add` then `git diff --cached`, or `git status --short --untracked-files=all`).
2. R3-F2 identifies that "before" is undefined relative to the fetch at :35 and gives a testable narrowing.
3. R3-F5 is unique: Task 1 reads the nine states once (:41); Tasks 5 (:96) and 7 (:126) write "waiting for pull request N" from that stale reading; Task 6 (:114) re-reads only 951 and 953.
4. R3-F3 is unique: :114 says "after rebasing onto `origin/integration`" and later says to re-read 951 and 953 "first"; no `git fetch` is named, so the order is ambiguous.
5. R3-F3 and R3-F4 share the stale-state theme: fixing both gives the order `gh pr view`, `git fetch`, rebase, five commands, with Task 7 reconciling the hashes.
6. R3-F6 notices the 13-against-captured-range tension (:39, :60) and proposes the right wording.
7. The coverage check shows the ban analysis was done end to end (Makefile:48-50: `ruff check .` without `--fix`).

**Weaknesses identified in the other variants.**
1. Variant 1 never raises C-004, C-006 or C-007.
2. R1-F4 is low value: Task 3 already has a no-post bullet (:72) and Constraints (:21) cover the rest.
3. R1-F6 is speculative (assumes about 25 or more worktrees, not counted).
4. Variant 2 raises only three plan findings, R2-F4 concerns the brief (C-010), inconsistent marks (X-002), weaker format discipline (S-001, S-002).
5. R2-F1's "record worktree inventories separately" adds little: Task 4 already pastes the inventory (:78).

**Concessions.** Rating the 13-hash assertion a Note is too low: Task 1 allows the range to differ (:39), the spec permits an empty range (source.md:22), Task 2 demands exactly 13 (:60) and "still lists the 13 hashes" (:55), a real conflict; Variant 2's Blocking is more defensible. Missed U-001 and U-002. 0.8 confidence; RP-1 section 4 and `.dev/issues/1011/` not checked.

**Shared assumptions.** A-001: QUALIFY (the record is untracked at Task 7, no task stages it; the plan should say so explicitly). A-002: QUALIFY (a short window is plausible, but the plan's own spec notes a shared repository, the fetch and a possible merge of 951 or 953 make drift likely; the plan should name and reconcile it).

**Per-point picks.** S-001: 3 (60). S-002: 3 (60). X-001: 2 (75). X-002: 3 (65). C-001: 3 (65). C-002: 3 (70). C-003: 3 (65). C-004: 2 (80). C-005: tie (55). C-006: 3 (75). C-007: 3 (70). C-008: tie (70). C-009: 1 (55). C-010: tie (60).

### Round 1 omission check

No advocate omitted A-001 or A-002. No `[OMISSION]` flags.

### Round 1 convergence

Agreed (two or more advocates pick the same winner, or all say tie): S-002 (1), X-001 (2), X-002 (1), C-001 (3), C-002 (tie), C-003 (3), C-004 (2), C-006 (3), C-007 (3), C-008 (tie), C-009 (1), A-001 and A-002 (QUALIFY, unanimous). Unresolved: S-001 (1, tie, 3), C-005 (1, 2, tie), C-010 (1, 2, tie). Agreed 13 of 16 = 0.8125. Taxonomy coverage: L1 (S-002, X-002, C-008, C-009), L2 (C-007), L3 (C-001, C-002, C-003, C-004, C-006, X-001, A-001, A-002) all covered.
