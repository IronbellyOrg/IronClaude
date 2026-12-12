# Refactoring Plan: Merge into Base (Variant B)

## Overview
- Base: Variant B (`variant-2-original.md`, reviewer 2, qa lens, opus class)
- Incorporating strengths from: Variant A (`variant-1-original.md`), plus the debate outcome (`debate-transcript.md`) and the invariant probe (`invariant-probe.md`)
- Planned changes: 11
- Risk level: Low (the merged artifact is a reviewer card; no code or plan text is edited by the merge)
- Output shape: the base card's YAML structure is kept (`card:` block with `findings`, `checked`, then a `calibration` note); the merged card is renumbered M1 to M10, most severe first. The base card's own `calibration` block (blind re-grade of the pre-merge card) is dropped from the merged output because it graded a card that no longer exists; the merged card carries `calibration_source` listing the two original calibrations instead.

## Planned Changes

### Change 1: Add the architecture-reference finding (from Variant A F3)
- **Source**: Variant A, F3 (`variant-1-original.md`, lines 63-89), with the debate verdict on C-003 and X-001
- **Target**: Base, new finding M3 inserted after the base's F2 (insert)
- **Rationale**: unique contribution U-001; both advocates agree it is real (A advocate, B rebuttal "Concessions 1"); grade Medium per both advocates (nothing the plan decides rests on lines 892 and 899; the issue criterion does not name the architecture reference)
- **Integration point**: claim: after Task 2 the architecture reference (`docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` lines 892 and 899) still says the freeze lifts only with "the ledger in the matching state" and that every failed check sends the person to their own session, while Task 6 says every other line of the file is unchanged (plan line 158). Fix: five in-line edits (719, 725, 888, 892, 899), e.g. 892 `and the ledger in the matching state.` to `and, except for "Ruling relayed", the ledger in the matching state.`, 899 `and sends them to run` to `and, only when check (1), (5), (6) or (7) failed or the relay does not meet WC-3 clause (c), sends them to run`; change Task 6's heading (plan line 146, "three lines"), "Three edits" (148), "The three lines carry the new wording" (157) and the criterion at line 158 to five lines. Grade medium; category contradiction.
- **Risk**: Low, additive

### Change 2: Merge the remedy of F1 (from the debate, A F1 and B F1)
- **Source**: Variant A F1 and Variant B F1; debate C-001 and invariant probe INV-001
- **Target**: Base F1 (replace consequence and add citations)
- **Rationale**: both blocking; B names the failing assertions (`tests/skills/test_confirmation_channels.py:96`, `:162`), A's remedy is vaguer (A rebuttal concedes it); INV-001 verified the moved edit leaves every test green after Task 1
- **Integration point**: consequence becomes: move the `CHANNELS[2]` edit (plan line 170) from Task 7 into Task 1; Task 1 then has four edits in two files (plan line 32 "File:" and "Three edits" change), its criterion at plan line 53 adds `tests/skills/test_confirmation_channels.py`, and Task 7's bullet is dropped; Task 7's `Depends on: 1-4` can stay. Keep the base citations; add plan lines 34 and 53.
- **Risk**: Low

### Change 3: Merge the remedy of F2 (from the debate, A F2 and B F2)
- **Source**: Variant A F2, Variant B F2; debate C-002; invariant probe INV-004
- **Target**: Base F2 (replace consequence)
- **Rationale**: both blocking under the broken-plan-check rule; both advocates agree; INV-004 adds that `source.md:65` still carries the fallback and that "items 1 and 4" collides with the condition labels (1) to (4)
- **Integration point**: consequence becomes: delete the fallback sentence at plan line 77 (the placement stays after condition (7)); reword the criterion at plan line 83 to "the numbered items 1 and 4 (*Freeze.* and *Placement.*) keep their existing text"; note that `source.md:65` repeats the fallback and the executor must follow the plan
- **Risk**: Low

### Change 4: Correct F4 (from Variant A's critique and B's own concession)
- **Source**: Variant A advocate weakness 3; Variant B rebuttal "Final positions 6"
- **Target**: Base F4 (modify claim, keep grade medium)
- **Rationale**: B conceded the claim "the Constraints mention only the scope limit" is wrong (plan lines 19 and 24)
- **Integration point**: claim: plan lines 19 and 24 already carry the unchanged-text and governed-agent/no-live-run statements as edit constraints, but nothing carries the `Refs #1078` (not `Fixes`) rule or the list of exact new sentences (`source.md:23`, `:160`); owner: a closing note in Task 7 or a Constraints line (the PR itself is opened by `/sc:pr-submit` outside `/sc:implement`)
- **Risk**: Low

### Change 5: Strengthen F5 (from Variant A concession, invariant probe INV-005, INV-007, INV-008)
- **Source**: debate C-006; INV-005, INV-007, INV-008
- **Target**: Base F5 (modify claim and consequence)
- **Rationale**: both advocates verified the three phrases to pin; INV-005 shows Task 1's own criterion at plan line 50 ("a grep for `never counts` finds it") is vacuous for the same reason; INV-008 shows the `RELAY_RECORD` pin is also satisfied by the E5 sub-bullet
- **Integration point**: add to the consequence: pin `from a coordinator that no longer holds that Run, by any other route, or whose ownership cannot be resolved never counts`, `a relay alone is never a reason to ask for a second confirmation` and `a Ruling halt is never asked` (spec list at `source.md:115`); use the same long phrase in Task 1's criterion (plan line 50); pin the `RELAY_RECORD` text on the single `**Recording:**` line (as `_never_counts_line` does, `test_confirmation_channels.py:65-70`); removal cases must target one line because `text.replace(piece, "")` removes every occurrence. Grade medium.
- **Risk**: Low

### Change 6: Add the E6 routing finding (from the invariant probe INV-003)
- **Source**: invariant-probe.md INV-003 (MEDIUM, UNADDRESSED)
- **Target**: Base, new finding M7 after F5 (insert)
- **Rationale**: the fault-finder showed E6 rewrites the item-3 failure sentence for every failure (`WORKER-CONTRACT.md:354`), so a person-typed or chat-recorded Ruling line that fails condition (2), (3) or (4) on the "Ruling written" path now gets "tell the person, keep the freeze" with no route out; the proposed architecture line 899 copies the same wording
- **Integration point**: claim and evidence as in INV-003; suggested direction (not a decision): scope E6's narrowing to the "Ruling relayed" path, or add (2) to (4) to the own-session list for "Ruling written"; grade medium (it is a design question the owner or the spec author decides); category other
- **Risk**: Medium, the finding challenges a spec decision (REQ-14) rather than a plan transcription error

### Change 7: Fold the baseline clause into F3 (from the invariant probe INV-014) and record the judge's grade
- **Source**: debate C-004 and the judge note; INV-014
- **Target**: Base F3 (modify consequence; grade stays medium)
- **Rationale**: the advocates split on the grade (A Medium, B Blocking (Missing)); the judge ruled Medium because the workflow template makes final verification executor-owned; INV-014: the wider run needs a baseline clause because `tests/skills` may already be red at HEAD or after the rebase
- **Integration point**: consequence: add `uv run pytest tests/skills -q` to Task 7's last criterion with "no failure that was not already red before Task 1"
- **Risk**: Low

### Change 8: Replace the overclaim in `checked` (from Variant A X-001)
- **Source**: debate X-001
- **Target**: Base `checked` (modify)
- **Rationale**: B's statement "The issue criterion is met in substance once F1 and F2 are fixed" is an overclaim (B never read lines 892 and 899, both advocates agree)
- **Integration point**: replace with "The issue criterion is met in substance once the blocking findings (M1, M2) are fixed and the medium findings are handled; architecture reference lines 892 and 899 were checked only after the debate"; add what was not checked (no tests were run by either reviewer; the wider `tests/skills` run and the Makefile drift checks were not read in full)
- **Risk**: Low

### Change 9: Add the pin-test robustness note (from the invariant probe INV-009, INV-010)
- **Source**: INV-009 (LOW), INV-010 (LOW)
- **Target**: Base, new finding M9 (note)
- **Rationale**: `"Ruling relayed"` and `relay record refused:` each occur twice after the edits so a removal case that deletes both passes while deleting one copy leaves the pin satisfied; the relay-example test needs a non-empty assert and a check on the quoted span, not the whole line
- **Integration point**: grade note; category other
- **Risk**: Low

### Change 10: Add the latent-constraints note (from the invariant probe INV-011, INV-013)
- **Source**: INV-011, INV-013 (LOW), INV-004's baseline remark
- **Target**: Base, new finding M10 (note)
- **Rationale**: `tests/skills/test_implement_severity_static.py:296` and `:439-453` allow-list every line containing `halt`, `E-HALT-QA` or `Ruling` in the protocol files, so adding those words to ledger line 68 would fail; `src/superclaude/commands/implement.md` has no unattended section at HEAD, so E5's "no `--unattended`" would become a brief-guard refusal if a rebase brings one in
- **Integration point**: grade note; category other
- **Risk**: Low

### Change 11: Renumber, regrade summary and provenance
- **Source**: debate transcript, base-selection.md
- **Target**: whole merged card
- **Rationale**: the merged card lists M1 and M2 blocking, M3 to M7 medium, M8 to M10 note (M8 is the base F6 coverage note); verdict FAIL; counts `{blocking: 2, label_high: 0, medium: 5, note: 3}`; `convergence_score` 0.917; provenance comments per section
- **Integration point**: header comments `<!-- Provenance ... -->`, per-finding `<!-- Source: ... -->` tags
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| S-001 | Variant A's all-blocking grading (F3 blocking) | The debate (both advocates) put F3 at Medium; B's spread names the grading basis |
| C-001, C-002 | Variant A's separate F1 and F2 entries | Duplicates of B's F1 and F2; only the remedy detail is merged (Changes 2 and 3) |
| S-002 | Variant A's folded `>-` scalars | Form only; the base format is kept |
| C-007 | none | B's F6 (note) stays as is, renumbered M8 |
| C-004 | B's own advocate's Blocking (Missing) grade | The judge ruled Medium (template makes final verification executor-owned) |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | A real finding missing from the verdict | Re-insert M3 from Variant A F3 |
| 2, 3 | Low | Blocking remedies vague | Restore base F1 and F2 consequence text |
| 4 | Low | Wrong claim stays in the card | Restore base F4 claim |
| 5 | Low | Weak pins not named | Restore base F5 consequence |
| 6 | Medium | Challenges a spec decision | Drop M7; the finding stays in `invariant-probe.md` |
| 7 to 10 | Low | Notes missing | Remove the added entries |
| 11 | Low | Cosmetic | Restore base numbering |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-12T03:00:00Z
