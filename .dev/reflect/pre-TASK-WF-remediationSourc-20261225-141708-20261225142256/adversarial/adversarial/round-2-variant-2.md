# Round 2: Variant 2 Rebuttal

**Response to criticisms**

1. **"Variant 2 misses the size cutoff (C-002)."** Conceded, as in Round 1. Nothing new to add.

2. **"Variant 2's path-form finding is over-graded."** Conceded on the grade: it is Medium, not Blocking. The finding itself stands.
   - I read the worktree guard to test whether a path form can take a different route from a bare form. It cannot.
   - The name comparison runs on the last part of the path only (`src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:141` and `:145`, with the helper at `:86`).
   - Every check before it is blind to a leading slash: lines 119, 121-130, 134-138 and 140. Variant 1's new evidence item 5 is correct.
   - So the two path rows the plan already has (the swapped `abs-path` row at `tests/hooks/test_require_orca_worktree_agent.py:63`, and the `/opt/Orca/...` row at plan line 86) exercise the same code as path forms of the other 24 rows would.
   - The requirement is therefore thinly proven, not "absent in substance", which is what Blocking (Missing) needs.

3. **"Variant 2 misses the Task 6 dependency and the stale document lines."** Conceded.

4. **"Its 'found sound' paragraph covers timing by silence."** Conceded. That paragraph is wrong about timing and the merged review should not carry it.

5. **"Its header records a model mismatch."** Conceded as a fact (`variant-2-original.md:3-4`). It changes no finding.

**Updated assessment**

Which line controls: requirements line 55 controls what tests Task 2 must write; line 104 controls what must be true when the work is done.

- Line 55 sits under "Tests, written first" and lists four things for the worktree guard. Plan lines 86-87 match it item for item.
- Line 54, right above it, asks for "three shapes" of every launch guard call. Line 55 does not. The author wrote the two guards differently on purpose, and the code explains why: the launch guard matches the name in raw text, the worktree guard strips the path first.
- Line 104 is an acceptance sentence whose subject is "Both guards refuse". The plan delivers that behaviour through the one-line edit of Task 5.

Variant 1's defence is right on the grade. Three points against Variant 1 remain:

- **The gap is real and unproven by anything in the plan.** Line 104 does say "every call ... in the tests' lists". For the worktree guard, 2 of 26 swappable rows show the path form, and Variant 1 itself showed the old-against-new comparison builds no path forms (`probe3.py:35-43`).
- **Variant 1's verdict line stays wrong by silence.** "Both blockers are in Task 1's timing rows" is true of blockers, but the merged verdict must name Task 2 as carrying a Medium finding. Variant 1 agreed.
- **Variant 1's fail-first repair rests on a claim it has now withdrawn.** Its advocate conceded it cannot tell whether other swapped rows are already refused today. Variant 2's wording ("separate rows that newly fail from rows that already pass") is the one to use.

**New evidence**

1. **The review's own coverage table ties line 104 to Task 1 only.** `.dev/reflect/pre-TASK-WF-remediationSourc-20261225-141708-20261225142256/artifacts/coverage-matrix.md:48` maps requirements line 104 to task `[1]`, and line 34 maps line 55 to task `[2]`. Task 1 changes only launch guard tests (plan line 42). So the "covered" mark for line 104 rests on nothing for the worktree guard. This supports the finding as real; it does not raise the grade.

2. **The troubleshoot run measured one worktree path row and concluded "bare and as a path".** `.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/tier1-observation.md:127` and `:135`. I read both; Variant 1's citation is accurate. Line 104's phrase comes from a one-row sample.

3. **The plan correctly leaves four rows out of the swap.** The four rows whose command word starts with `$` (test file lines 95-98) are refused today by the `$` rule at guard line 145, so a swapped copy would not "fail today". Plan line 82 excludes them. Task 2 therefore has no hidden copy of the Task 1 fail-first defect.

4. **A note for whoever writes the repair.** Reusing Task 1's helper on the existing `abs-path` row would produce a doubled path (`/usr/local/bin//opt/Orca/...`). From guard line 86 it should still be refused, but that is my reading, not a run.

**Per-point positions (final for this round)**

- S-001: both.
- S-002: both.
- C-001: both. Blocking (Decision). Use Variant 2's repair wording.
- C-002: Variant 1. Blocking (Decision). Repair together with C-001, with every row under 65,536 bytes in each name form.
- C-003: Variant 2 for the finding, Variant 1 for the grade. Medium. Repair: Task 2 reuses Task 1's two-form helper over the swappable `BLOCKED` rows.
- C-004: Variant 1. Medium.
- C-005: Variant 1. Medium (or a follow-up).
- X-001: Variant 1. Blockers are C-001 and C-002. C-003 is Medium and the verdict names Task 2.
- A-001: both. QUALIFY, unchanged: the kept timing rows do a job only under 65,536 bytes.

Not checked: nothing was run, so "cannot take a different route" is from reading the guard. I did not verify whether this review flow repairs Medium findings before implementation; if it does not, the path rows stay unwritten.
