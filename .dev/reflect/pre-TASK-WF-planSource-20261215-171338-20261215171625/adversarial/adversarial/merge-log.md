# Merge Log

## Metadata

- Merge date: 2026-12-15T17:40:56Z
- Executor: merge-executor (sonnet class)
- Base variant: Variant 1 (reviewer 1, analyzer persona, sonnet class), `variant-1-original.md`
- Incorporated variant: Variant 2 (reviewer 2, qa persona, haiku pin), `variant-2-original.md`
- Plan applied: `refactor-plan.md`, Changes 1 to 9 in order, nothing else
- Supporting evidence read: `invariant-probe.md`, `base-selection.md` (head), `debate-transcript.md` (searched for the dependency and placeholder points)
- Merged output: `/home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/reflect/pre-TASK-WF-planSource-20261215-171338-20261215171625/adversarial/merged-output.md`
- Line numbers in the merged card were re-read from the real files (plan lines 26-135 and 145-260, `source.md` lines 72, 85, 183 and 347-350, `net.py` 25-100, `tests/asks/test_asks.py` 540-600, plus the code lines named in each finding), not copied from the variants.

## Changes Applied

### Change 1: Keep the base disclosure and structure
- Status: Applied
- Provenance tag: Variant 1 header and layout (base)
- What changed: Kept variant 1's layout (title, what was checked, findings, `## Findings block`, self-report line). Rewrote the scope-of-evidence text to say the card merges two reviewers, and kept reviewer 1's [INFERRED] list and reviewer 2's unverified items as [INFERRED] and [UNVERIFIED]. Added a paragraph listing what the merge itself re-read.

### Change 2: Re-grade the two Task 12 findings as the only blocking findings
- Status: Applied
- Provenance tag: Variant 1 F1 and F2, Variant 2 F1 and F2 (B1, B2)
- What changed: B1 is the remove-then-create finding (plan lines 196 and 203, `source.md:349`). B2 is the missing-`reuseSession` finding (plan lines 194 and 201, `source.md:347`). Both are MAJOR with blocking true. Variant 2's CRITICAL is lowered to MAJOR.

### Change 3: Add the recovery-path harm and the old-job-id condition to B1
- Status: Applied
- Provenance tag: Variant 2 F1 failure details, INV-003, INV-009
- What changed: B1 now states the recovery harm (next `install-net` run recreates the job through `create_args(workspace)` with `--enabled`, `net.py:87-89` and `:52`, against `source.md:183`) and four "Repair conditions": old job id captured first (`net.py:73-74`), no-`id` row guard, the choice among the three options of `source.md:349` named or gated and not decided, and the old `enabled` value carried. No option is chosen.

### Change 4: Add the test and guard conditions to B2
- Status: Applied
- Provenance tag: INV-001, INV-002, INV-007
- What changed: B2 now carries three "Repair conditions": the existing test `test_a_disabled_job_is_reported_not_switched_on` (`tests/asks/test_asks.py:594-597`) and plan line 204 must be rewritten; the whole-reply guard of plan line 194 must be reconciled with the per-row rule; non-boolean values (`null`, a string) must be named. The fake's create path (`test_asks.py:552`) and the assertion at :563-566 are cited.

### Change 5: Fold the invariant probe's HIGH items into the verdict
- Status: Applied
- Provenance tag: INV-001, INV-002, INV-003
- What changed: Added the section "Invariant probe resolution" with one line for each of INV-001 to INV-011. INV-001, INV-002 and INV-007 are folded into B2; INV-003 and INV-009 into B1; INV-004, INV-006 and INV-010 are Medium items (M6, M7, M3); INV-005, INV-008 and INV-011 are Note items (N1, N5, N5). None dropped, so no unaddressed invariant remains.

### Change 6: Medium findings (labelled MAJOR, not blocking)
- Status: Applied
- Provenance tag: Variant 1 F4, F5, F6, F7, F11, Variant 2 F3, INV-004, INV-006
- What changed: M1 (Task 11, no outcome without a create-disabled option), M2 (Task 10 policy claim against `bind_run` and `discover_project_run`, which also holds variant 1's F11), M3 (state-file failure behaviour, the first-seen write before a corrupt state file, merging variant 1 F6 and variant 2 F3 and grading the latter Medium), M4 (Task 9 and Task 10 omit Task 8), M5 (handle-less terminal list), M6 (`CALLS` table keys), M7 (`--migrate --dry-run`). Each has claim, evidence and consequence.

### Change 7: Notes (form or process only)
- Status: Applied
- Provenance tag: Variant 1 F3 (reduced), F8, F10, Variant 2 F4, INV-005, INV-008, INV-011
- What changed: N1 (removal template id pattern and the flag-form refused entry), N2 (scope Task 5's no-write assertion), N3 (Task 14 baseline method), N4 (coverage matrix rows, marked [UNVERIFIED]), N5 (`net-status` healthy for a fresh-session job and Task 15 wording), N6 (reviewer 2 identity mismatch, provenance only). Variant 1 F9 is not a note: it is dropped under Change 8.

### Change 8: Drop three claims the repository contradicts
- Status: Applied
- Provenance tag: Variant 1 F3 mechanism (X-002), Variant 1 F5 Task 16 half (X-003), Variant 1 F9 (C-009)
- What changed: The section "Dropped claims" lists the three with the contradicting evidence: `tests/engine/callsites.py:183-200` (only an unknown word matches any placeholder), plan line 250 (Task 8 is a dependency of Task 16), and plan line 260 with `${HOME}` and `~` not being absolute paths. The true remainder of each is kept (N1, M4).

### Change 9: One severity scheme and counts
- Status: Applied
- Provenance tag: S-003, X-004
- What changed: One `findings-v2` block with 15 lines: B1 and B2 MAJOR with blocking true; M1 to M7 MAJOR with blocking false; N1 to N6 MINOR with blocking false. Counts line in the card: blocking 2, medium 7, note 6, label_high 0. The block was parsed as JSON lines: 15 objects, every claim at most 300 characters, every object has 1 to 8 citations, every category is in the allowed set.

## Changes Not Made (per plan)

- S-001 table form of variant 2: not adopted, the prose form of the base is kept.
- C-003 as a finding: kept as Note N1.
- C-012 as blocking: not adopted, it is Medium M3.
- C-013 as a finding: kept as Note N4.
- C-014 "44 of 48 adherent": not used.
- X-005 as a plan finding: kept as Note N6 only.

## Post-Merge Validation

### Structural integrity (heading hierarchy)
- Result: Pass. One `#` title; `##` sections in the planned order (What the merged card checked, Blocking findings, Medium findings, Notes, Dropped claims, Invariant probe resolution, Findings block); `###` items B1, B2, M1 to M7, N1 to N6 directly under their `##` section. No skipped level, no orphaned subsection. One fenced block in the whole file, labelled `findings-v2`, followed by the `reviewer_model_self_report` line as the last line. The three provenance comment lines are lines 1 to 3, and every section and finding has a `<!-- Source: ... -->` tag.

### Internal references
- Result: Pass. Every B, M, N and INV id used in prose resolves to a heading or list line: B1 and B2 (repair conditions cite INV-001, INV-002, INV-003 and INV-007 by name), M1 to M7, N1 to N6, INV-001 to INV-011. N1 points to B1 and N5 to B1; "Dropped claims" points to N1 and M4, both present. Each of the 15 ids in the findings block appears as a heading in the prose, and the counts line (2, 7, 6, 0) matches the block.
- Plan line citations: each plan or spec line cited in a finding was read in this run. One detail: the plan wording for M4 depends on `SKILL.md:100`, which says the executor ignores the MDTM `depends-on` field; the plan's "Depends on:" lines are prose, and I cited only the line that was read.

### New contradictions introduced
- Result: None found. Re-scan points checked: (a) B2 asks that plan line 204 be rewritten while M7 and N5 refer to the repaired migration; both treat the repair as undecided, so they do not conflict. (b) B1 leaves the choice among the three options of `source.md:349` open and N1 and N5 speak of "the repaired order" without naming one. (c) M3 says Medium, not blocking, while variant 2 called the same point blocking: the card states the grade once and explains it. (d) M4 says Task 16 is not affected, and "Dropped claims" item 2 says the same. (e) No `src/superclaude/` hardcoding instruction, no em dash and no en dash in the file (checked by a character search).
- Residual open items kept visible, not hidden: the real `orca automations list` reply shape, name uniqueness, the remove argv, and a create-disabled option are all [UNVERIFIED] and named as such in the card.

## Summary

- Planned changes: 9
- Applied: 9
- Failed: 0
- Skipped: 0
- Not-made items (from the plan table): 6, all as the plan says
- Finding counts in the merged card: blocking 2, medium 7, note 6, label_high 0
