# Merge Log (sc:adversarial Step 5)

- Base: variant-3-original.md (V3, refactorer, opus), combined 0.8598 (V1 0.7902, V2 0.5786, ineligible as base)
- Plan: refactor-plan.md (review status auto-approved)
- Output: /home/coder/workspaces/worktrees/IronClaude/issue-788/.dev/reflect/pre-issueSummary-20261203222154/adversarial/merged-reviewer-card.md
- Merge date: 2026-12-04
- Judge: sonnet class, judge_class_collision: true; convergence 100 percent; invariant probe: no HIGH, 3 MEDIUM carried as Notes
- Planned: 7 changes + 3 invariant follow-up Notes (10 items). Applied: 10. Failed: 0. Skipped: 0.

## Per-change log

| # | Change | Status | Provenance tag in output | Before (V3) | After (merged) | Validation |
|---|---|---|---|---|---|---|
| 1 | Spec-unit counts with named units (V2, S-002) | Applied | Variant 2 section merged per Change #1 | Verdict block had no counts | Added `spec_units_audited: 4` (named units in the comment), `fully_covered: 4`, `deviations: 0`, `mechanical_mapping: 3 of 4 (INF-003 under the 0.6 rule)`, and `inferred_rows` label | Block parses as one YAML fence; counts match the four named units; the 3 of 4 mapping stays visible |
| 2 | Stale cheatsheet cite as a Note (V1 F2, C-002) | Applied | Variant 1 section merged per Change #2 | No such finding | N-2: SRC:18 "523-549" ends before the pointer body (HO:534-545, 548-578); softened wording, not "wrong citation" | SRC:18 and HO ranges re-read and match |
| 3 | Classification "no deviation" (V2 + V3, C-003) | Applied | Variant 2 section merged per Change #3 | Sound item "scope stays within the spec" | Sound item "No deviation: the two test functions decompose the two clauses of SRC:11" with PLAN:15, 30, 49 | SRC:11 and PLAN lines re-read; the "authorized expansion" label is not used |
| 4 | INF-003 closed as a matcher miss (V2, C-005) | Applied | Variant 2 section merged per Change #4 | Not addressed | Sound item citing PLAN:20 and PLAN:60 | PLAN:20 and 60 re-read; no new claim about reviewer-briefs/reviewer-2.md beyond the name INF-003 |
| 5 | Recovery path stricter than the coordinator's (V1 note, C-007) | Applied (replace) | Variant 1 section merged per Change #5 | Closing note on a shared directory (risk that file-count checks prove less) | N-3 (WC:429, 431, 432; HO:615; PLAN:30, 35) plus a "What was checked" paragraph; the directory-risk sentence is gone | WC lines re-read; no remaining reference to the directory note except the one-line "not carried" statement |
| 6 | H7 named in the duty list (V1 held 9, S-001) | Applied (replace) | Variant 1 section merged per Change #6 | "plan order matches H6, H8, H9" | "The plan's order walks the duties H6, H7, H8 and H9 (WC:431-434)"; cites of WC 433 and 434 kept | WC:431-434 re-read; H7 at 432 confirmed |
| 7 | A-001 and A-002 recorded | Applied | A-001: Base (original, modified) sound item; A-002: Variant 1 section merged per Change #7 (finding M-2) | Neither stated | A-001 sound item (95 percent); M-2 Medium finding (A-002, 90 percent) with fix: run `uv run pytest tests/issue_pipeline/ -v` before Task 1 | PLAN:41, 60 re-read; A-001 line cites dropped, see below |
| F-M1 | Base weakness repair: V3 F1 regraded Note to Medium as M-1 (plan "Merged result"; replaces V2's overclaim) | Applied | Base (original, modified): regraded per debate C-001/X-001 | V3 F1 (Note) | M-1 Medium, with HO:598, 609-610, 456-462, 109 and the INV-005 one-constant advice added | HO:479-481, 150-152, 639-641, 534-545, 598, 609-610, 615, 109 and AR:49-54 re-read; reasoning holds |
| F-N1 | V3 F2 kept as N-1 (helper placement, C-004) | Applied | Base (original, modified): id renamed, INV-009 constraint added | F2 | N-1 | PLAN:28-35, 47-49 re-read |
| F-N4 to F-N6 | Invariant follow-ups INV-001, INV-002, INV-004 as N-4, N-5, N-6 | Applied | Base (original, modified): new Notes from the invariant probe | None | N-4 (Goal wording), N-5 (lookup is test-side), N-6 (adoption key hard-coded) | See the N-5 check below; the LOW probe items are not turned into findings, as the plan says |

Planned versus applied: planned 7 changes plus 3 follow-up Notes (N-4, N-5, N-6) = 10; applied 10; failed 0. The "Changes NOT being made" list of the plan was honoured: no C-006 note, no "authorized expansion", no "wrong citation" wording, no V2 "would fail if the helper guards allowed another reservation", no V1 "no step passes vacuously", no V2 "No findings" or 0.94 confidence, no LOW invariant items as findings, no Blocking finding, no plan or source edited.

## Citation re-verification (this step)

All cites in the merged card were Read by me in this step: handoff.py 109 (grep line), 145-153, 268-298, 445-495, 530-655; approval_record.py 36-60, 122-131, 240-295; WORKER-CONTRACT.md 425-436; source.md in full; atomic.py 10-41; PLAN in full.

Dropped or changed because they were not re-read here:

- handoff.py 155-210 (`_validate_setup`) and 357-389 (`ho.create` body): cited in the plan's A-001 sound item. Kept the claim as "carried from the three advocates", with no line cite.
- handoff.py 429-438 and 271-273, 292-294: used only in the plan's weakness table to justify dropping C-006; not cited in the card. 271-273 and 292-294 were in fact within the read ranges.
- AT cite widened from "22-32" (V3) to "22-38": the full write path was re-read (lines 22-38).
- N-5: the plan carried "no reader of by-dispatch" as not re-verified. This step ran one Grep over `src/superclaude` `*.py`: only HO:280, 523, 531, 549, 563 match, so no shipped reader in Python. The card says non-Python files were not searched.
- HO:109 (`HandoffError(ApprovalError)`) was added to M-1 after a grep line check, because the plan's fix text depends on it.

## Structural validation

- Headings: one H1; H2 sections Verdict block, Findings, Checked and found sound, What was checked; H3 findings M-1, M-2, N-1 to N-6 in plan order. No level skips.
- Internal references: finding ids M-1, M-2, N-1 to N-6 are unique and match `grade_counts` {Blocking 0, Medium 2, Note 6}; the citation key defines HO, AR, WC, AT, PLAN, SRC and every citation uses one of them; INV-001/002/004/005/007/009 and debate ids (C-001, C-002, C-004, C-007, X-001, A-001, A-002) all appear in the debate transcript or probe.
- Contradiction re-scan: verdict PASS agrees with zero Blocking; M-1 states "all three cards graded this a Note or did not raise it" (V1 Note, V3 Note, V2 none), which matches the cards; N-3 and the sound list agree on the H6 to H9 walk; the sound item "no deviation" and N-4 (Goal wording) do not conflict, because N-4 is wording only. The mean confidence 0.89 is the mean of 0.88, 0.94 and 0.85 (0.8900).
- Provenance: document header comments (base, date, plan) plus a tag on each section. No new content beyond the plan's merged-result block and the re-verification edits above.
- Result: PASS. No failed changes, no escalation to the orchestrator.

## Final result

Verdict: PASS. Findings: Blocking 0, Medium 2 (M-1, M-2), Note 6 (N-1 to N-6).
