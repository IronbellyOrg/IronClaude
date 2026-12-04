## Round 2: Rebuttals

Sequential, in input order: Variant 1, then Variant 2 (given Variant 1's rebuttal), then Variant 3 (given both).

### Variant 1 Advocate rebuttal

**Responses to criticisms.**
- Missed C-004/X-001, C-006, C-007: conceded; C-007 now rated stronger. Line 114 says "after rebasing onto `origin/integration`" and "first" re-read 951 and 953 but names no `git fetch`; Task 1's fetch (line 35) is earlier and can be stale. No task re-reads the nine PR states (C-006).
- R1-F1 drops a check and loses assurance: partly conceded; dropping it also leaves the worktree half unchecked (Variant 2's point).
- R1-F4 (C-005) low value: conceded; a prohibition needs no task, line 21 states the ban, Task 3 has a bullet at line 72, nothing in the plan posts.
- R1-F6 (C-009) speculative: conceded as a Note; line 131 allows the length to be explained.

**Updated assessment.**
- X-001/C-004: Medium. Line 39 says to name new or gone hashes; line 60 says to flag uncovered hashes as an open discrepancy; line 55 ("still lists the 13") has no escape of its own and "exactly the 13" cannot be passed on an empty range; source.md:22 allows an empty range, but 13 held at ef96fe409 and the plan never deletes shadow-runs, so not Blocking. More than Variant 3's Note because lines 55 and 60 contradict line 39. Variant 1 should have found it (its own assumption comment named the "13-hash count").
- C-001 (line 42): hybrid: pass criterion "list the commands run, none a delete or move, explain differences" plus the `git branch -a` snapshot taken after the fetch; branch equality alone does not show that no worktree changed.
- C-002 (line 130): `git add` the record, then `git diff --cached --name-only origin/integration`; `git status --short --untracked-files=all` is worse because `.dev/issues/1011/` and the reflect output folder are untracked and would trip a "nothing else" check.

**New evidence.** Untracked `.dev/issues/1011/` and `.dev/reflect/...` count against the `--untracked-files=all` fix; line 99's acceptance reads PR states only from the Task 1 file, making C-006 drift permanent unless a task re-reads them.

**Updated picks.** S-001 tie (60), S-002 tie (65), X-001 2 (70), X-002 1 (65), C-001 3 (60), C-002 tie (75), C-003 tie (60), C-004 2 (75), C-005 2 (60), C-006 3 (75), C-007 3 (80), C-008 tie (70), C-009 1 (55), C-010 tie (60).

### Variant 2 Advocate rebuttal

**Responses to criticisms.** Conceded: X-002 labelling error, S-001 card shape, 0.95 confidence not accounting for gaps, C-003, C-006, C-007 missed, R2-F4 concerns the brief (C-010 to a tie). Held: R1-F4 is low value (source.md:30 is a prohibition; none of tasklist lines 35, 55, 78, 96 contains a posting command; line 72 is enough). Conceded: its own line-130 alternative is weaker than Variant 1's (untracked folders would trip it unless listed); `git add` then `git diff --cached` is cleaner.

**Updated assessment.** X-001/C-004 drops from Blocking to Medium, leaning High: against Blocking, line 60's "Exactly the 13 hashes of the range" can be read as "whatever the range holds", its escape hatch covers uncovered hashes, line 39 lets the executor name new or gone hashes, the accuracy check found 13 at the current commit; for a Medium that is not a Note, line 55 fixes a count and source.md:22 makes an empty range valid, so lines 55 and 60 would force a false record sentence. Fix: reword to "the hashes the captured range lists, count stated". C-001: moves to Variant 3's "snapshot after the fetch" and adds that the wording should compare snapshots taken after the fetch. The hybrid for line 42 covers the worktree-versus-branch point (source.md:15) in part (it tests actions, the right proxy) but still lacks a before-and-after `orca worktree list` comparison: line 40 shows the four removed worktrees absent but no task takes a baseline of that list.

**New evidence.** Line 40 has no baseline for the worktree list; line 120 ("no file under `.claude/` appears in `git status --short` as staged") is a sound narrow status-based check and a precedent.

**Updated picks.** S-001 tie (50), S-002 1 (70), X-001 2 (70), X-002 1 (60), C-001 3 (60), C-002 tie (80), C-003 3 (70), C-004 2 (70), C-005 2 (60), C-006 3 (75), C-007 3 (70), C-008 tie (60), C-009 1 (55), C-010 tie (55).

### Variant 3 Advocate rebuttal

**Responses to criticisms.** R1-F4 conceded as low value; R2-F1 conceded (equal branch refs do not show no worktree changed; line 42 needs an `orca worktree list` snapshot as well); Variant 1's objection to `--untracked-files=all` conceded and that fix dropped in favour of `git add` then `git diff --cached`; R3-F3 stands, narrowed: Task 6 needs its own `git fetch origin` immediately before the rebase (a merge of 951 or 953 would not show in a ref fetched before Task 1), a Medium sequencing gap; R1-F3 not contested.

**Updated assessment.** X-001/C-004: Medium leaning High; R3-F6 moves from Note to Medium with Variant 2's fix (the advocate states it did not re-read source.md:22 and relies on Variant 2's citation). R3-F1 (line 130) stays Blocking: `git diff --name-only origin/integration` omits untracked files and no task stages the record. R3-F2 (line 42) stays Blocking: no "before" snapshot exists, the fetch at line 35 moves remote refs legitimately, and the check tests branches, not worktrees.

**Final wording proposed.**
- Line 42: "No worktree or branch was changed by the capture: after `git fetch origin`, take `git branch -a` and `orca worktree list` once, and again at the end of Task 1. The file lists every command run, none a delete, move or worktree command, and explains any difference between the two snapshots (a remote ref moved by another session is explained, not failed)."
- Line 130: "After `git add` of the record (and `git add .dev/tasks`), `git diff --cached --name-only origin/integration` lists `.dev/research/review-panel-unify/rp-14-closeout-record.md` and, apart from the `.dev/tasks` package, nothing else. Staging is not committing."

**Updated picks (as reported; the advocate's labels C-001 and C-002 were swapped relative to the diff analysis and are read by content).** S-001 tie (55); line-130 point (C-002) Variant 3 (70); line-42 point (C-001) tie (75), the hybrid; C-004 and X-001 Variant 2 (80); C-005 Variant 2 (60); C-010 Variant 1 (55); C-003, C-006, C-007 Variant 3 (70); X-002 Variant 1 (65); C-008 tie (70); C-009 Variant 1 (55). S-002 and the remaining points were not restated and are read as unchanged from Round 1 (S-002: Variant 3).

### Round 2 omission check

A-001 and A-002 were answered in Round 1 by all three advocates (QUALIFY each). Round 2 did not revisit them; no `[OMISSION]` flags.

### Round 2 convergence

Final picks: S-001 tie (3 of 3). S-002: tie, 1, 3 (unresolved). X-001: 2 (3 of 3). X-002: 1 (3 of 3). C-001: 3, 3, tie (agreed 3). C-002: tie, tie, 3 (agreed tie). C-003: tie, 3, 3 (agreed 3). C-004: 2 (3 of 3). C-005: 2 (3 of 3). C-006: 3 (3 of 3). C-007: 3 (3 of 3). C-008: tie (3 of 3). C-009: 1 (3 of 3). C-010: tie, tie, 1 (agreed tie). A-001, A-002: QUALIFY (3 of 3). Agreed 15 of 16 = 0.9375; unresolved: S-002. Round 1 was 0.8125, so the threshold of 0.80 held for two consecutive rounds.

Taxonomy coverage after Round 2: L1 (S-001, X-002, C-008, C-009, C-010 agreed), L2 (C-005, C-007 agreed), L3 (C-001, C-002, C-003, C-004, C-006, X-001, A-001, A-002 agreed): all levels covered.
