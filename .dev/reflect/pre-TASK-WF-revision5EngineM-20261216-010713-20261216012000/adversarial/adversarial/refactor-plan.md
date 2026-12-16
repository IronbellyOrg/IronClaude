# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 (`variant-1-original.md`, reviewer card 1, analyzer)
- Incorporating strengths from: Variant 2 (`variant-2-original.md`, reviewer card 2, qa), the debate (`debate-transcript.md`), the invariant probe and post-probe round (`invariant-probe.md`, `round-probe-advocate-1.md`, `round-probe-advocate-2.md`)
- Output: ONE merged reviewer card at `<output>/merged-output.md` (the caller's `--output` directory, one level above this artifacts folder): a deduplicated, verified finding list keeping card ids prefixed `R1-` / `R2-`, each with its debate verdict and corrected blocking flag, plus a closing summary table.
- Blocking rule applied to every flag (the caller's): blocking only if correcting it would change a required behaviour, an acceptance check (agreed reading: the check as written cannot pass against correct work or would pass a wrong result) or a named decision, or it is a safety/data-loss risk; a real but non-blocking weakness is Medium; wording only is Note.
- Planned changes: 12
- Risk level: Low overall (the merge rewrites a review card, not code)

## Planned Changes

### Change 1: Re-grade and re-word R1-F1 (keep)
- **Source**: Base F1; debate Round 1-2 (both advocates Blocking); INV-005, INV-019 (sufficiency held)
- **Target**: merged finding R1-F1 (replace)
- **Rationale**: agreed 95%; the fix alone suffices; the plan's ban of `--reuse-session` already excludes the longer string, so the fix is to drop the bare "cannot be combined" from Task 9's check
- **Integration point**: finding text + verdict "confirmed", blocking yes, Task 9
- **Risk**: Low

### Change 2: Merge R2-F1 with R1-F6(a) into one G08 finding (from Variant 2)
- **Source**: Variant 2 F1 (blocking grade, `source.md:39`, plan:155 asymmetry, "the new meaning of its exit status"); Base F6 (G08:49-51 locus, the exit parenthetical quote); round2-advocate-2.md New evidence 4 (optional `problem` key; exit 1 under an empty HOME means no scan recorded); INV-020 (per step, not per document)
- **Target**: merged finding R2-F1 + R1-F6(a), stating explicitly that the two cards overlap here
- **Rationale**: C-001 and X-001 won by Variant 2 at 95%; Variant 1's advocate conceded
- **Integration point**: one finding, blocking yes, Task 12, label "coverage gap inherited from source.md:49; the plan owns the fix (plan:15 goal)"
- **Risk**: Low

### Change 3: Keep R1-F6(b) as a separate Note
- **Source**: Base F6 (false G11 / catalogue premises); Round 2 split agreed by both
- **Target**: merged finding R1-F6(b), Note, Task 12; add INV-024's sibling false premise ("the tests that read these guides", plan:159) as a cross-reference under R1-F7, not here
- **Risk**: Low

### Change 4: R1-F2 down to Medium, narrower scope
- **Source**: debate (both advocates); INV-021
- **Target**: merged R1-F2: the check is passable; Task 2's `Files:` line omits `tests/asks/test_asks.py`; name the tests so `-k "send or relay"` (plan:48) selects them
- **Risk**: Low

### Change 5: R1-F4 split into (a) Medium and (b) Blocking
- **Source**: Base F4 (named contract line 165); debate narrowing; INV-014, INV-022, INV-017; post-probe round (both Blocking for the lapse sentence)
- **Target**: merged R1-F4(a) Medium (`_RESTART_RULES` tuple :7153-7162 KeyError at collection, also stops `tests/engine/test_runbook.py` import; `ask-safety-net` phrases :375/:377/:378 and the ident rule) and R1-F4(b) Blocking (WORKER-CONTRACT.md:165 lapse sentence + pin :397, key must stay per :2258-2268; Task 8 must state the new lapse meaning and its check must pin it)
- **Rationale**: the consensus "only the tuple is unflagged" was falsified by the probe; both advocates agreed the lapse sentence passes Task 8's checks with a reversed meaning
- **Risk**: Medium (re-grades a finding upward against the Round 2 consensus; justified by the post-probe round)

### Change 6: R1-F9 up to Medium
- **Source**: Round 2 (both)
- **Target**: merged R1-F9, Medium: the test reads `net.NET_NAME` and `net.STALE_AFTER_S`, so it falls under Task 1's dependents check (plan:39), which lacks plan:36's "once Task N has updated them" clause
- **Risk**: Low

### Change 7: R1-F10 and R1-F11 to Note, "rejected as a plan defect"
- **Source**: Round 2 (both); post-probe split on R1-F10 (A1 Medium, A2 Note)
- **Target**: merged R1-F10 Note (owner note widened with INV-008; the split recorded) and R1-F11 Note (follow-up for the PR, outside source.md:27)
- **Risk**: Low

### Change 8: Narrow R1-F5 and add INV-006 beside it
- **Source**: debate (draft follows plan and source; unreadable-list case unpinned, inherited from source.md:39); INV-006 (first-job-only `find_net`, a draft defect against plan:33)
- **Target**: merged R1-F5 Medium; new probe finding INV-006 Medium, Tasks 1 and 5
- **Risk**: Low

### Change 9: Widen R1-F7 with INV-016 and INV-024
- **Source**: debate; INV-016 (`src/superclaude/cli/sweep/report.py:106-109` "it is not installed"); INV-024 (no test reads the edited guides)
- **Target**: merged R1-F7 Medium, Tasks 10 and 11
- **Risk**: Low

### Change 10: Widen R1-F8 with INV-023
- **Target**: merged R1-F8 Medium, Task 3: the stub removes the live-Orca risk but cannot show "it also runs sweep"; that needs an assertion on the need closure or the stub's arguments
- **Risk**: Low

### Change 11: Add probe-only findings in their own section
- **Source**: post-probe round (both advocates)
- **Target**: new section "Findings raised by the invariant probe (in neither card)": INV-015 Medium (Tasks 10, 11, 12: one shared statement of keys and exit rule), INV-004 Medium (Tasks 8, 10: replace the frozen engine build before `retire-net`), INV-007 Note (G08:90, pre-existing), INV-002 Note (deployment: cron writer vs reader of `last_scan_at`)
- **Risk**: Low

### Change 12: Card header, verdict line and closing table
- **Target**: merged card header (provenance, rule, verdict "FAIL: 3 blocking"), deviation-label note (pre-execution review: gap registry, labels say where a gap starts), closing table (id, blocking yes/no, one-line claim, plan task)
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| S-001 / S-003 | Variant 2's three-section layout and "4 of 5 adherent" count | The count was withdrawn by its own advocate; the merged card keeps per-finding layout but adds the agreed locus (all blocking defects sit in text group D of source.md:49). |
| S-002 | Variant 2's "Drift" taxonomy label | Both advocates: wrong instrument for a pre-execution review and the wrong label; the merged card uses the debate's where-it-starts labels only as a note. |
| R1-F10 post-probe | Advocate 1's Medium | No majority; the merged card keeps the last converged grade (Note) and records the split. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 5 | Medium | A reader might treat R1-F4(b) as unvetted | Cite the post-probe files and the re-read lines in the finding |
| 2 | Low | Overlap not visible | State "merged from R2-F1 and R1-F6(a)" in the finding title |
| others | Low | Wording only | Revert to the base wording |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-16T02:10:00Z
