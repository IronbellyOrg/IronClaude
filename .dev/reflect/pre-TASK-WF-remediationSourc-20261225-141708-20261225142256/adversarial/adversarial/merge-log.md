# Merge Log

## Metadata

- Base: Variant 1 (`variant-1-original.md`, reviewer-1-card, analyzer)
- Executor: merge-executor (model claude-fable-5-2)
- Plan: `refactor-plan.md` (8 planned changes)
- Changes applied: 8 of 8
- Status: complete
- Timestamp: 2026-12-25T15:25:00Z
- Merged output: `/home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/reflect/pre-TASK-WF-remediationSourc-20261225-141708-20261225142256/adversarial/merged-review.md`

Finding ids in the merged card: M1 = base F1, M2 = base F2, M3 = Variant 2 finding 2 (regraded), M4 = base F3, M5 = base F4, N1 = probe item INV-010.

## Changes Applied

### Change 1: Use Variant 2's repair wording for the fail-first finding

- Status: Applied
- Source: Variant 2, finding 1 (`variant-2-original.md:17`), and its test citation `tests/hooks/test_launch_level_guard_worker.py:90-106`
- Target: Base F1 (`variant-1-original.md:7-10`), now M1
- Before: test citation `:93-96`; repair line "Fix: take the timing list out of "must fail today"."
- After: test citation `:90-106`; repair line "split the swapped rows into rows that newly fail and rows that already pass before and after. The swapped timing rows belong to the second group." The base's mechanism (the leading push) and the grade Blocking (Decision) are kept.
- Provenance tag: `<!-- Source: Base (original, modified) — repair wording and wider test citation taken from Variant 2 (reviewer-2-card), finding 1, per Change #1 -->`
- Validation: PASS. The repair text matches the plan's integration point (`refactor-plan.md:18`).

### Change 2: Link the two blockers and state the size condition per name form

- Status: Applied
- Source: debate point A-001 (`debate-transcript.md:328`), probe items INV-001, INV-002 and INV-005 (`invariant-probe.md:9-13`)
- Target: Base F2 (`variant-1-original.md:12-16`), now M2
- Before: no link between F1 and F2; repair line "Fix: stay under the limit, for example 3,000 repeats (48,019 bytes)."
- After: the sentence "M1 and M2 are repaired together." is added. The repair states: every timing row for the second name is under 65,536 bytes in the name form it uses; 3,000 bare repeats is 48,019 bytes; the path form at 3,000 repeats is 120,019 bytes and the largest path-form count that fits is 1,637; the timing rows are hand-sized new rows and do not come from the name-swap helper; the existing rows under the first name keep their counts; the count "four other" in plan line 138 is corrected or the timing rows keep their own group.
- Provenance tag: `<!-- Source: Base (original, modified) — link to M1 added and repair replaced per Change #2 (debate A-001; invariant probe INV-001, INV-002, INV-005) -->`
- Validation: PASS. Every number was taken from `refactor-plan.md:25` and checked against `invariant-probe.md:59-66`.
- Executor note: the base's block claim for F2 ended "Use a count under the cutoff (3000)." That sentence is the base's "Fix" in short form. It was replaced in the M2 block claim by the same per-form condition, so the block does not disagree with the prose. The plan does not name the block claim as a target for this change. The orchestrator can restore the base sentence if this goes too far.

### Change 3: Add the path-form coverage finding as Medium

- Status: Applied
- Source: Variant 2, finding 2 (`variant-2-original.md:19` and block line `:31`); grade reason from debate point C-003 (`debate-transcript.md:324`); repair condition from probe item INV-008 (`invariant-probe.md:16`)
- Target: new finding M3, after M2
- Before: the base has no finding on worktree path-form coverage.
- After: M3, graded Medium. It carries Variant 2's defect and evidence text, the grade reason (requirements line 55 controls what Task 2 writes; requirements line 104 is the behaviour and the Task 5 edit delivers it; worktree guard lines 86, 141, 145) and the repair with distinct keys per form or a stated row count. In the block: `"severity":"MAJOR","blocking":false`, claim starts "Medium:", citations copied from Variant 2's second block line.
- Provenance tag: `<!-- Source: Variant 2 (reviewer-2-card), finding 2 — merged per Change #3 -->` and, before the repair line, `<!-- Source: Invariant probe, INV-008 — merged per Change #3 -->`
- Validation: PASS. The grade change against Variant 2 (Blocking (Missing) to Medium) follows the plan's "Changes NOT Being Made" table, row C-003.
- Executor note: Variant 2's prose cites plan lines 94-95 and its block cites 93-96. The prose of M3 keeps 94-95 and the block keeps 93-96. The first range lies inside the second, so they do not conflict.

### Change 4: Complete the stale-line list of the document finding

- Status: Applied
- Source: probe item INV-004 (`invariant-probe.md:12` and `:84-89`)
- Target: Base F4 (`variant-1-original.md:20`), now M5
- Before: the finding lists line 84, heading 1494 and row 1698.
- After: M5 lists lines 84, 1494, 1698, 2021 and 2033, says the requirements name rows 1696 and 2044 only, keeps the grade Medium and keeps the repair "fix them or record a follow-up". The block claim names the two added lines.
- Provenance tag: `<!-- Source: Base (original, modified) — renumbered from F4 to M5; "Fix" label renamed "Repair" -->` and, before the added evidence line, `<!-- Source: Invariant probe, INV-004 — merged per Change #4 -->`
- Validation: PASS. The two quotations for lines 2021 and 2033 are copied from `invariant-probe.md:89`. The technical reference itself was not opened by the executor.

### Change 5: Correct the verdict line

- Status: Applied
- Source: debate point X-001, Round 2 (`debate-transcript.md:175`, `:283`, `:327`)
- Target: Base first prose line (`variant-1-original.md:5`)
- Before: "Reviewer 1 card (analyzer): FAIL, 2 blocking and 2 medium findings. Both blockers are in Task 1's timing rows. My attempt to send this as a message was blocked by the launch guard, so it is returned here only."
- After: "Verdict: FAIL, 2 blocking findings (M1, M2, both in Task 1 and repaired together), 3 Medium findings (M3 in Task 2, M4 in Task 6, M5 in Task 7) and 1 note (N1)."
- Provenance tag: `<!-- Source: Base (original, modified) — verdict line replaced per Change #5 (debate X-001) -->`
- Validation: PASS. The counts match the six findings in the card.
- Executor note: the whole base line was replaced, as the plan says. This drops the base's sentence about the blocked message, which described reviewer 1's delivery and not the plan under review.

### Change 6: One name per grade

- Status: Applied
- Source: `refactor-plan.md:49-54` (base weakness, criterion CORR-3)
- Target: Base prose and Findings block
- Before: the base calls F3 and F4 "Medium" in prose and "MAJOR" in the block, with no grade word in the block claims.
- After: the prose uses only Blocking (Decision), Medium and Note. The block keeps its own scale (`severity` with `blocking`). Every block claim starts with the prose grade word: M1 and M2 "Blocking (Decision):", M3, M4 and M5 "Medium:", N1 "Note:".
- Provenance tag: `<!-- Source: Base (original, modified) — ids renumbered; grade word added to each claim per Change #6; ... -->` (the tag before the Findings block)
- Validation: PASS. Six claims checked, six start with their prose grade word.

### Change 7: Add the second size limit as a note

- Status: Applied
- Source: probe item INV-010 (`invariant-probe.md:18` and `:140-145`)
- Target: new note N1, after M5
- Before: the base has no note on the 8,192-byte limit.
- After: N1, Note (follow-up candidate). It says the send-or-ask check runs only at or under 8,192 bytes (guard line 649), that its own timing test (`tests/hooks/test_launch_level_guard_worker.py:81-87`) is not re-run under the second name, that the requirements ask for one timing row only, and that no repair is demanded. In the block: `"severity":"MINOR","blocking":false`, one citation, plan line 68, role `plan`.
- Provenance tag: `<!-- Source: Invariant probe, INV-010 — merged per Change #7 -->`
- Validation: PASS.

### Change 8: State what was not run and name the requirement ids

- Status: Applied
- Source: Variant 2 (`variant-2-original.md:25`) and its block `refs` (`:30-31`)
- Target: Base "Checked and sound" (`variant-1-original.md:22-27`) and the Findings block `refs`
- Before: the base heading line reads "Checked and sound (by reading; nothing run):". Base F1 `refs` is `["REQ-1853007"]`.
- After: the heading is `## Checked and sound`, the list opens with "These points were checked by reading:" and is followed by "No commands or tests were run. Runtime results remain unverified." M1 `refs` is `["REQ-1853007","REQ-1853008"]`. M3 `refs` is `["REQ-1853001","REQ-1853007"]`.
- Provenance tag: `<!-- Source: Base (original, modified) — closing sentence added from Variant 2 (reviewer-2-card) per Change #8 -->`
- Validation: PASS. Variant 2's "Checked and found sound" paragraph was not carried over, as the plan's "Changes NOT Being Made" table requires (row C-002).

## Post-Merge Validation

The merged card was re-read once after writing.

### Structural Integrity

- Result: PASS
- Heading levels: one H1 (`# Merged review card`), three H2 (`## Findings`, `## Checked and sound`, `## Findings block`), six H3 under `## Findings` (M1, M2, M3, M4, M5, N1). No level is skipped.
- Section order: verdict, findings in the order M1, M2, M3, M4, M5, N1, checked list, findings block. This is the order the plan and the task give.
- Provenance: the three provenance comment lines open the file. A `Source` comment stands before the verdict, each of the six findings, the checked list and the findings block. Two more stand before the lines that come from the probe (INV-008 in M3, INV-004 in M5).
- The base's header lines (persona, model_class, model) and its last line (reviewer_model_self_report) are not in the merged card.
- Findings block: one fenced `findings-v2` block, six lines, one JSON object per line, in the base's field layout.

### Internal References

- Total: 8
- Resolved: 8
- Broken: 0
- The references are: six finding ids in the verdict line (M1, M2, M3, M4, M5, N1), one reference to M1 in the prose of M2, and one reference to M1 in the block claim of M2.
- Finding ids, prose against block: the prose uses M1, M2, M3, M4, M5 and N1. The block holds M1, M2, M3, M4, M5 and N1. No id is in one and not in the other.

### Contradiction Re-Scan

- New contradictions: 0
- Checked pairs:
  - Verdict counts (2 blocking, 3 Medium, 1 note) against the block (2 with `blocking` true, 3 MAJOR with `blocking` false, 1 MINOR). They agree.
  - M2 repair (3,000 fits the bare form only; path form at most 1,637) against the M2 block claim. They agree after the executor note under Change 2.
  - M3 grade (Medium) against its block line (`blocking` false). They agree.
  - Checked item "Apart from the timing list, I found no swapped row already refused today" against the M1 repair. They do not conflict: the repair asks for a split and names the timing rows as the already-passing group. The Variant 1 advocate called this item unverified in Round 2 (`debate-transcript.md:183-187`), and probe item INV-009 supports it by reading only. The plan does not change the item, so it stays as the base wrote it.
- Carried over unchanged and worth knowing: the base says "spec line" and the merged text from Variant 2, the debate and the probe says "requirements line". Both mean the same file (`source.md`). The plan asks for no change here, so none was made.

## Summary

- Planned: 8
- Applied: 8
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
- Not done: nothing was run and no file outside the two outputs was opened or changed. The line numbers and quotations of the source files (plan, requirements, guards, tests, technical reference) come from the two cards, the debate transcript and the probe. The executor did not re-read those source files.
