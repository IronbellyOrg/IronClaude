# Merge Execution Log

## Metadata
- **Base**: Variant A (variant-1-original, reviewer 1, analyzer, haiku class)
- **Executor**: merge-executor
- **Changes applied**: 10 of 10
- **Status**: Success (one quote note under Post-Merge Validation, no failed or skipped change)
- **Timestamp**: 2026-12-22T20:50:00Z
- **Output**: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/reflect/pre-TASK-WF-designSpec-20261222-194941-20261222195347/adversarial/merged-output.md
- **Plan**: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/reflect/pre-TASK-WF-designSpec-20261222-194941-20261222195347/adversarial/adversarial/refactor-plan.md

How the merge was built: the base is a reviewer card (YAML of 11 findings), and the output is a new register of 21 findings, so each change below says what the base held and what the register holds. Every citation object was copied from a card or from an invariant probe row; the executor wrote none.

## Changes Applied

### Change 1: Final grades per the debate (M-01 to M-14)
- **Status**: Applied
- **Source**: Variant A R1-1 to R1-11, Variant B R2-1 to R2-12, grades from rounds/consensus-after-round2.md
- **Target**: `findings` entries M-01 to M-14
- **Before**: Base card with 11 findings (R1-1 to R1-11), grades Blocking(Decision) or Blocking(Missing), no merged ids.
- **After**: One entry per id with the consensus grade: Blocking(Decision) for M-01, M-02, M-10; Blocking(Missing) for M-03 to M-09 and M-11; Medium for M-12, M-13, M-14. Each entry has sources, verbatim citations (aliases PLAN, SRC and REQ expanded to the full repo-relative paths), affected_action and one fix.
- **Provenance tag**: `# Source:` comment before each entry (for example M-01: Base (original) R1-3, Variant B R2-2, Tier 1 F3)
- **Validation**: Grades compared with the consensus table by script: no mismatch.

### Change 2: Task order fix text (M-01)
- **Status**: Applied
- **Source**: Variant A R1-3
- **Target**: M-01 `fix`
- **Before**: Variant A fix: move the producer tasks before guard activation. Variant B fix: move Tasks 9 and 10 after Task 13 "or make Task 9 depend on Task 13".
- **After**: Move old Tasks 9 and 10 after old Task 13 and renumber (old 11, 12, 13 become 9, 10, 11; old 9, 10 become 12, 13); the guard task depends on the last producer task. Variant B's alternative is not carried; the fix says why (the plan gate allows a Depends on line to name only a lower task number).
- **Provenance tag**: `# Source: Base (original) R1-3, Variant B R2-2, Tier 1 F3`
- **Validation**: Renumbering map matches R-A in the consensus register and INV-007 in the probe.

### Change 3: Backup handoff fix (M-05)
- **Status**: Applied
- **Source**: Variant A R1-4 and Variant B R2-5
- **Target**: M-05 `fix` and RC-1
- **Before**: Variant A: worker-handoff and coordinator changes with checks for local-only, pending, failed and verified backup. Variant B: the same plus the reader rule.
- **After**: The fix holds the four backup states and the reader rule ("a reader whose raw bytes are gone returns `unavailable`, never `pass`"), and names constraint RC-1 (a `- Start state:` bullet in Task 7).
- **Provenance tag**: `# Source: Base (original) R1-4, Variant B R2-5; Invariant probe INV-004 (constraint RC-1)`
- **Validation**: The `unavailable` rule is taken from the consensus register row M-05 and the scoring matrix row C-005 (requirements line 273); neither card's citation object quotes it, so no citation was added for it.

### Change 4: Task 1 scope (M-04)
- **Status**: Applied
- **Source**: Variant A R1-2 and Variant B R2-1
- **Target**: M-04 `fix`
- **Before**: Variant A: enumerate every calibration output with an insufficient-samples stop. Variant B: derive and print all limits, check them in the limits file, Task 2 copies them.
- **After**: The script derives and prints every limit (summary caps, E2 margin, E3, E5, generic), an acceptance line checks that all appear in the limits file, each output has a derived number or an insufficient-samples stop, E3 and E5 name their sample source, and Task 2 copies the numbers into its table. INV-010 added to the sources.
- **Provenance tag**: `# Source: Base (original) R1-2, Variant B R2-1; Invariant probe INV-010 (folded)`
- **Validation**: All five outputs named in plan Change 4 are present in the fix text.

### Change 5: Incorporate Variant B's unique findings
- **Status**: Applied
- **Source**: Variant B R2-11, R2-12, R2-9 and the coverage_audit leads
- **Target**: M-11, M-14, M-13, M-17
- **Before**: Absent from the base card.
- **After**: M-11 Blocking(Missing); M-14 Medium with the INV-003 base-directory note; M-13 Medium, conditional, with the INV-009 note (the history set is empty today); M-17 Note holding the five small leads.
- **Provenance tag**: `# Source: Variant B R2-11`, `Variant B R2-12, Tier 1 F12; Invariant probe INV-003 (folded)`, `Variant B R2-9, Tier 1 F11; Invariant probe INV-009 (folded)`, `Variant B coverage_audit leads`
- **Validation**: Grades match the consensus register.

### Change 6: Incorporate the invariant probe's accepted items
- **Status**: Applied
- **Source**: invariant-probe.md INV-002, INV-014, INV-015, INV-013 and the disposition table
- **Target**: M-18, M-19, M-20, M-21 and the `repair_constraints` section (RC-1, RC-2, RC-3)
- **Before**: Absent from the base card.
- **After**: M-18 (INV-014) Blocking(Missing); M-19 (INV-015) Blocking(Decision); M-20 (INV-002) Blocking(Decision); M-21 (INV-013) Medium. RC-1 from INV-004, RC-2 from INV-005, RC-3 from INV-007, each with the constraint text of the disposition table. Claims for M-18 to M-21 come from the Assumption text of the probe rows; citations come from the Evidence column, with aliases expanded (PLAN, SRC, REQ, MW to managed-workspace.md, CSTEP to commit-step.md, both under src/superclaude/skills/sc-implement-protocol/refs/).
- **Provenance tag**: `# Source: Invariant probe INV-014` and the three others
- **Validation**: Where a probe evidence quote held an ellipsis (INV-014 plan line 105, INV-015 plan line 31) the quote was split at the ellipsis or cut before it, so each quote is an unbroken text of the file. The probe evidence for INV-015 includes a `git ls-files | stat` result that is not a file citation; it is in the claim as figures only and has no citation object.

### Change 7: Slice-gate fix text (M-07)
- **Status**: Applied
- **Source**: Variant A R1-8 with Variant B's correction and INV-011
- **Target**: M-07 `fix`
- **Before**: Variant A: map tasks to slices, three checks before each slice commit, no one-commit-per-task rule. Variant B: add two checks to the per-task rule at plan line 19.
- **After**: Map tasks to slices in the Constraints; the three checks at each slice end; a slice commit only when the operator allows per-slice commits (`--commit-tasks`), otherwise one commit after all slices; no one commit per task. Variant B's per-task edit is listed under merge_notes.not_carried.
- **Provenance tag**: `# Source: Base (original) R1-8, Variant B R2-7, Tier 1 F9; Invariant probe INV-011 (folded)`
- **Validation**: Text matches the plan Change 7 rule.

### Change 8: Tier 1 finding dispositions
- **Status**: Applied
- **Source**: both cards' `t1_findings_verdicts`
- **Target**: `t1_dispositions` (F1 to F12)
- **Before**: Two separate verdict lists with splits on F6, F7, F9.
- **After**: F1 Blocking(Decision) M-02; F2 Blocking(Missing) M-03; F3 Blocking(Decision) M-01; F4 Note M-15; F5 Blocking(Missing) M-06; F6 Medium M-12; F7 Blocking(Missing) M-09; F8 Note M-16; F9 Blocking(Missing) M-07; F10 Note, clean (scope: only the claims both cards checked); F11 Medium M-13; F12 Medium M-14.
- **Provenance tag**: `t1_dispositions` has no per-row tag; the plan's Change 8 is the source.
- **Validation**: Every merged_id exists; every disposition grade equals the grade of its finding (script check, no mismatch). F10 carries grade Note because both cards graded it Note; its merged_id is "clean".

### Change 9: Provenance and identity record
- **Status**: Applied
- **Source**: both cards' header lines, reviewer-cards/calibration.yaml, rounds/bs-part2.md, rounds/convergence.md, invariant-probe.md
- **Target**: `provenance`
- **Before**: Two card headers; Variant A's reviewer_model_self_report disagrees with its pin.
- **After**: Reviewer 1 (analyzer, haiku, claude-gw-tier2, self-report "OpenAI ChatGPT...", identity_mismatch_suspected, C 0.77); reviewer 2 (qa, opus, claude-gw-tier1a, matching self-report, C 0.85); base Variant A with scores 0.940625 and 0.966667 (Variant A first), tiebreaker level 1; convergence 0.909; invariant gate BLOCKED_BY_INVARIANTS with INV-002, INV-004, INV-014, INV-015 listed.
- **Provenance tag**: `provenance` is a header block with the HTML comments at the top of the file.
- **Validation**: C values read from reviewer-cards/calibration.yaml (0.77 sits with the R1-* findings, 0.85 with the R2-* findings); scores read from rounds/bs-part2.md. The plan names the two C values without saying which reviewer holds which; the calibration file settles it.

### Change 10: Merge notes
- **Status**: Applied
- **Source**: plan Change 10, rounds/scoring-matrix.md, the plan's "Changes NOT Being Made" table
- **Target**: `merge_notes`
- **Before**: Absent.
- **After**: The two open advocate disagreements (C-008 and C-011 on the carriage-return rule, settled Medium; C-007 wording), Variant B's one-line dissent (also set on M-12), the three limits both advocates stated (source review only; nothing run; future limits unknown), the "no grade changed" rule, the probe-sourced risk, the alternatives not carried, the three citation-free findings, and the list of probe fold-ins.
- **Provenance tag**: none (a notes section)
- **Validation**: The dissent text was checked against rounds/r2-advocate-B.md (item 9, lines 31 and 112): Variant B keeps Medium for the Task 3 phrase and Blocking(Missing) for the byte rule.

## Post-Merge Validation

### Structural integrity
- The file holds one fenced yaml block (script count: 1 block, 2 fences). It parses with PyYAML and has the five top-level keys in this order: provenance, findings, repair_constraints, t1_dispositions, merge_notes.
- The three provenance HTML comments are the first three lines; a `# Source:` comment sits before each of the 21 findings.
- 21 findings with unique ids M-01 to M-21 in order.
- Every grade is one of Blocking(Decision), Blocking(Missing), Blocking(Safety), Medium, Note; none is outside the set (no Blocking(Safety) is used).
- Every finding has the fields id, grade, claim, sources, citations, affected_action, fix, dissent.
- Every citation object (61 in all) has exactly path, line_start, line_end and quote; each finding has 1 to 4, except M-15, M-16 and M-17.
- M-15, M-16 and M-17 have `citations: []` and a `citation_note`, because their sources (Tier 1 verdicts F4 and F8, and Variant B's coverage_audit lines) are text with file and line references but no quoted citation objects.
- dissent is empty on 20 findings and set only on M-12.

### Quote check against the files on disk
- 60 of 61 quotes are found on their cited line range by exact text match (all aliases expanded; the verify_refs.out paths resolve).
- One note, not a failure: the first citation of M-18 (tests/cli/test_cli_registration.py lines 32 to 33) is the probe's quote, "adding, removing or renaming a top-level command must force a deliberate test update". On disk the sentence wraps over two comment lines ("...must force" / "# a deliberate test update..."), so a plain text match on the line range fails. The line range is right and the text is the probe's, kept as the plan requires (copy verbatim from the probe row). A consumer that checks quotes by exact text should join the wrapped comment lines first.

### Internal references
- Every id used in t1_dispositions (M-01, M-02, M-03, M-06, M-07, M-09, M-12, M-13, M-14, M-15, M-16) exists as a finding; F10 is "clean".
- `applies_to` of RC-1 (M-05) exists; fix text refers to RC-1, RC-2, RC-3, M-01 and M-20, all present.
- Source ids named in `sources` are card ids R1-1 to R1-11, R2-1 to R2-12, Tier 1 ids F1 to F12 and probe ids INV-002, INV-003, INV-009, INV-010, INV-011, INV-013, INV-014, INV-015; the one non-card entry is "R2-coverage-audit" on M-17, a label for Variant B's coverage_audit block.

### Contradiction re-scan
- Findings whose grade differs from rounds/consensus-after-round2.md (M-01 to M-17) or from the probe disposition (M-18 to M-21): none (script check).
- Each t1_dispositions grade equals the grade of the finding it points to: none differ.
- Fix texts avoid numbered lines, REQ ids and `.dev/tasks/to-do/` paths (RC-2); the only mention of that path prefix is in the constraint wording of M-13 that forbids it.
- The task numbers in claims use the plan's current numbering; fixes give new numbers in step with RC-3 and the map in the register header.

### Additions beyond the plan
- Optional fields: `citation_note` (M-15, M-16, M-17), `scope` (F10), `applies_to` (RC-1 to RC-3), `number_map` (RC-3), plus `convergence_detail`, `invariant_gate.note` and `merge_notes` sub-keys. They carry no finding and change no grade.
- M-15, M-16 and M-17 fix texts were written from the cards' verdict and audit text (F4, F8, coverage_audit); they are small optional edits and are marked as such.

## Summary
- **Planned changes**: 10
- **Applied**: 10
- **Failed**: 0
- **Skipped**: 0
- **Validation**: PASS (structure, references and grade re-scan; one wrapped-line quote note on M-18)
