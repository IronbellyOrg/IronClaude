# Refactoring Plan: Merge into Base (Variant 3)

## Overview
- Base: Variant 3 (variant-3-original.md, reviewer-3 card, opus:refactorer)
- Incorporating strengths from: Variant 1 (reviewer-1, sonnet:analyzer), Variant 2 (reviewer-2, haiku:qa)
- Output: one merged reviewer card at `<output>/merged-card.md` (the --output directory root), merge log at `<output>/adversarial/merge-log.md`
- Planned changes: 11
- Risk level: Medium overall (Change 1 rewrites the Blocking finding; the rest are additive or deletions of unsupported text)
- Grade rule used for every finding: Blocking only if correcting the text changes a named decision, required behaviour or acceptance check, or a required deliverable is missing, or safety is at stake; otherwise Medium (real, non-blocking) or Note (form only).

## Target card layout (merged-card.md)
1. Header block (key: value lines): `merge_method: adversarial`, `cards_merged`, `base_card: reviewer-3`, `debate_depth: standard`, `convergence_diff_points: 1.00`, `convergence_status: BLOCKED_BY_INVARIANTS (INV-001)`, `calibration_weights` (per-card calibrated confidence 0.80, 0.72, 0.79).
2. `# Merged card: plan audit for issue 916`
3. `## Verdict` — FAIL; one Blocking finding (M1); the other four surviving findings are Medium or Note.
4. `## Findings` — M1 to M5, in the order Blocking, Medium, Medium, Note, Note. Each finding states: grade label, one-paragraph statement, `Raised by:` (card and original finding id), `Debate confidence`, `Citations as given by the cards` (each citation tagged with the card that gave it), `Fix`.
5. `## Folded or not carried` — what was folded into another finding or dropped, with the reason.
6. `## Probe notes (raised by no card)` — INV ids and one-line statements only, no file:line, pointer to `invariant-probe.md`.
7. `## What the cards checked` and `## Not checked` — union, short.
8. Provenance annotations per the protocol: header comments plus an inline `<!-- Source: ... -->` tag on every finding, every citation line and every grade-bearing sentence (requirement-bearing artifact, requirement-level tags).

## Planned Changes

### Change 1: Rewrite M1 (Task 1 caller-override inventory) as the merged F1 (from Variant 1 F1 and Variant 2 F1, onto base F1)
- **Source**: Variant 1 F1 (counterexamples, `retry.md:187`, `:189`, `SKILL.md:39`, `:406`, `:414`, `commands/troubleshoot.md:55`, fix wording); Variant 2 F1 (`retry.md:100`, `:187`, coverage-matrix row INF-008, spec item (5)); base Variant 3 F1.
- **Target**: Base F1 (restructure, grade stays Blocking (Decision)).
- **Rationale**: C-001 and X-001, debate confidence 91% and 89%; all three advocates keep it Blocking; A-001 accepted: plan line 32 requires a false sentence, so correcting it changes a required acceptance check. All cited lines CONFIRMED in Round 1 and Round 2. `retry.md:71` is indirect context and `:100` shows agent-type selection only; the direct lines are `:172`, `:176-179`, `:187`, `:189`.
- **Integration point**: M1 lists, with the card that gave each citation: plan Task 1 acceptance (plan line 32) and plan line 28 (V3); `artifacts/codegraph-grounding.md:22-26` (V1, V3); adviser `src/superclaude/skills/sc-implement-protocol/refs/retry.md:187`, `:189` (V1), `:100`, `:187` (V2), `:71` (indirect), `:172`, `:176-179` (V3), `docs/reference/model-aliases.md:180` (V3); analyst `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:406`, `:414` (V1, V3), `:39` (V1), `src/superclaude/commands/troubleshoot.md:55` (V1, V3); the review brief (V1). Fix: Task 1 lists all three agents (`merge-executor`, `implement-retry-adviser`, `troubleshoot-analyst`) with caller file and line; plan line 32 names the three; the bullet says the list comes from a per-agent-name sweep and may be incomplete; the residual environment-variable risk line stays. Raised by: reviewer-1 F1, reviewer-2 F1, reviewer-3 F1.
- **Risk**: Medium (modifies base text; anchors must stay verbatim).

### Change 2: Fold Variant 1 F2 into M1's fix as a method clause
- **Source**: Variant 1 F2 (Medium; the Grep covered only literal `model: "<alias>"` text; require a per-agent caller check, not a pattern Grep).
- **Target**: M1 fix paragraph (append).
- **Rationale**: C-002, debate confidence 64%, advocates 3 of 3 MERGE (advocate re-sweep found no third override). Not listed as its own finding. M1's "Raised by" also names reviewer-1 F2 (folded) and notes that reviewer-3 listed the same gap as "not finished".
- **Integration point**: after the fix sentence in M1; omit V1's list of `src/superclaude/cli/` files (see Changes Not Being Made).
- **Risk**: Low (additive).

### Change 3: Keep base F2 as M2 (Medium, Task 11 test scope), annotate the count
- **Source**: Variant 3 F2.
- **Target**: Base F2 becomes M2, text and citations verbatim (plan line 132; `tests/troubleshoot/test_diagnostic_worker_contract.py:33-43`; `tests/unit/test_cli_install.py`; `test_severity_floor_unweakened.py:145-151`; `test_dnsp_all_agents_fail_bypass.py:376-394`; `.github/workflows/test.yml:47`).
- **Rationale**: C-003, debate confidence 72%, 3 of 3 KEEP Medium. Annotation (from the debate, not a new citation): "about 16 files in tests/audit" is approximate (advocate count 17 naming agent paths, judge count 15 test files); a break was not shown.
- **Integration point**: same position, second finding. Raised by: reviewer-3 F2 only.
- **Risk**: Low.

### Change 4: Keep base F3 as M3 (Medium, format gate), verbatim
- **Source**: Variant 3 F3.
- **Target**: Base F3 becomes M3 (plan lines 104 and 132; `.github/workflows/test.yml:106`; `.pre-commit-config.yaml:126-134`; `Makefile:48-50`).
- **Rationale**: C-004, debate confidence 85%, 3 of 3 KEEP Medium. Advocates: the new test code could pass every plan check and fail CI formatting; whether the pre-commit hook is installed locally is advocate evidence, not carried as a citation.
- **Integration point**: third finding. Raised by: reviewer-3 F3 only.
- **Risk**: Low.

### Change 5: Merge base F4 and Variant 1 F3 into M4 (Note, Depends-on lines)
- **Source**: Variant 3 F4 (plan lines 75, 81, 97; `src/superclaude/skills/sc-implement-protocol/SKILL.md:97`, `:115`); Variant 1 F3 (plan `.md:108`: Task 9 depends on Task 6 but names the test Task 8 creates; should name Task 8).
- **Target**: Base F4 becomes M4; append the Task 9 sub-point.
- **Rationale**: C-005, debate confidence 87%, 3 of 3 MERGE Note; harmless because `/sc:implement` runs tasks in file order.
- **Integration point**: M4 states three defects (Task 6 needs Tasks 2-5; Task 8 needs Tasks 2-6; Task 9 names Task 8's test). Raised by: reviewer-1 F3, reviewer-3 F4.
- **Risk**: Low.

### Change 6: Merge base F5 and Variant 1 F4 into M5 (Note, Task 9 pointers)
- **Source**: Variant 3 F5 (plan line 110 says to read "line 17" first; `docs/reference/model-aliases.md` line 17 is about launcher tier access; lines 3, 50, 150 mention issue 916); Variant 1 F4 (`docs/reference/model-aliases.md:3`, `:50`, `:150` stay true; pin the acceptance wording at plan line 113 to line 33).
- **Target**: Base F5 becomes M5; append V1's wording point.
- **Rationale**: C-006, debate confidence 86%, Note. Record the dispute: the V2 advocate holds that "read line 17 first" is a contextual-reading instruction and the replacement target (line 33) is correct; the V1 and V3 advocates hold the pointer is unrelated to the edit; all agree it has no effect on the replaced line.
- **Integration point**: M5 states both points and the disagreement in one sentence. Raised by: reviewer-1 F4, reviewer-3 F5.
- **Risk**: Low.

### Change 7: Drop the live-proof sentence from base F1's consequence
- **Source**: Variant 3 F1 ("the live proof could pick one of them and get a wrong result").
- **Target**: M1 consequence (delete the clause).
- **Rationale**: X-002, debate confidence 87%, DROP 3 of 3: `source.md` puts the live proof outside the plan. Disposition: dropped-with-rationale; logged in the "Folded or not carried" section.
- **Risk**: Low.

### Change 8: Drop the inexact "tools: lines are YAML lists" premise from base "What I checked"
- **Source**: Variant 3 "What I checked".
- **Target**: What the cards checked (edit): keep the conclusion that a trailing `model: inherit` line keeps the frontmatter valid, drop the premise.
- **Rationale**: Correctness judges (both passes and the re-evaluation) found it false for `implement-retry-adviser.md` and `troubleshoot-analyst.md`; orchestrator confirmed. Disposition: dropped-with-rationale.
- **Risk**: Low.

### Change 9: Add the merged header and Verdict
- **Source**: base verdict (Variant 3), Variant 1 and Variant 2 verdicts.
- **Target**: new header block and `## Verdict`; verdict FAIL with one Blocking finding (M1).
- **Rationale**: all three cards return FAIL; S-001 no winner (all-equal). Grades in M1 to M5 come from the debate, not from reviewer-assigned labels (Variant 2's "Drift"/"MEDIUM" labels are not carried; its grade was Blocking by consequence).
- **Risk**: Low.

### Change 10: Add "Folded or not carried" and union of checked / not checked
- **Source**: Variant 1, Variant 2, Variant 3 "What I checked" sections and not-checked disclosures.
- **Target**: new sections.
- **Rationale**: S-004 (V3 has the most specific disclosure); union keeps each card's checks without new claims. Includes V2's note that live proof is outside the plan and that no other omitted in-plan requirement group was established.
- **Risk**: Low.

### Change 11: Add "Probe notes (raised by no card)"
- **Source**: `invariant-probe.md` (Round 2.5), not a card.
- **Target**: new section after Folded or not carried.
- **Rationale**: the invariant gate is BLOCKED (INV-001 HIGH UNADDRESSED) and three MEDIUM warnings exist; the caller needs to see them. They are not findings: no card raised them, and the section carries IDs and one-line statements only, with no file:line (the grading task forbids new citations).
- **Integration point**: list INV-001 (HIGH; parent may read specialist model metadata in the troubleshoot skill, so the three-agent list may be incomplete), INV-002 (MEDIUM; what counts as a caller is undefined), INV-006 (MEDIUM; Task 9's "every agent file" sentence needs scoping because other tracked agent copies exist), INV-008 (MEDIUM; tests that read agent files also sit outside tests/audit), and a pointer to the LOW items.
- **Risk**: Low.

## Threshold and anchor preservation

| Anchor | Source variant | Value | Target disposition |
|--------|----------------|-------|--------------------|
| Plan line 32 (Task 1 second acceptance bullet) | V1, V2, V3 | `line 32` | preserved-exact |
| Plan line 28 (caller list) | V3 | `line 28` | preserved-exact |
| `retry.md` lines | V1 187, 189; V2 100, 187; V3 71, 172, 176-179 | as listed | preserved-exact (71 tagged indirect, 100 tagged agent-type selection) |
| `SKILL.md` (troubleshoot) lines | V1 39, 406, 414; V3 406, 414 | as listed | preserved-exact |
| `commands/troubleshoot.md:55` | V1, V3 | `55` | preserved-exact |
| `docs/reference/model-aliases.md` | V3 180; V1 3, 50, 150, 33; V3 3, 50, 150, "line 17" | as listed | preserved-exact |
| `artifacts/codegraph-grounding.md:22-26` | V1, V3 | `22-26` | preserved-exact |
| CI lines `test.yml:47`, `test.yml:106`; `.pre-commit-config.yaml:126-134`; `Makefile:48-50` | V3 | as listed | preserved-exact |
| Test-file cites `test_diagnostic_worker_contract.py:33-43`, `test_severity_floor_unweakened.py:145-151`, `test_dnsp_all_agents_fail_bypass.py:376-394`, `tests/unit/test_cli_install.py` | V3 | as listed | preserved-exact |
| `sc-implement-protocol/SKILL.md:97`, `:115` | V3 | as listed | preserved-exact |
| Plan lines 75, 81, 97, 104, 108, 110, 113, 132 | V1, V3 | as listed | preserved-exact |
| "about 16 files" | V3 | `about 16` | modified-with-rationale (annotated approximate, count 15 to 17) |
| Counts 32, 49, 17, 12, 33, 9+7+4+4+8 | V1, V2, V3 | as listed | preserved-exact |

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-002 | Keep V1 F2 as its own Medium finding | Folded into M1's fix: 3 of 3 advocates MERGE; no third override found by re-sweeps; calibrated 0.60 |
| C-002 anchor | V1 F2 list of `src/superclaude/cli/` files with `model=` (`eval/claude_process.py`, `reflect/*`, `swarm/commands.py`) | Incomplete "only" claim (the correctness judges found `src/superclaude/cli/recommend/eval_pipeline.py:70`); the list is dropped, the method clause kept |
| S-003 | V2's parenthetical (reviewer category "Drift", label "MEDIUM", graded Blocking by consequence) | Form only; the merged card states grades from the debate |
| X-002 | V3's live-proof consequence | Outside the plan per `source.md`; dropped |
| C-001 | V2's single-counterexample framing | V1 and V3 both found two counterexamples; V2's cites are kept as supporting |

Anchor-level omissions (non-base variants): none of V1's or V2's requirement-level anchors is silently dropped; each is either preserved in M1, M4 or M5 or listed above.

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Medium | A citation line moves or loses its card tag | Re-copy base F1 from variant-3-original.md |
| 2 | Low | Method clause missing from fix | Remove the appended sentence |
| 3-6 | Low | Citation drift | Re-copy from the source card |
| 7-8 | Low | Unsupported text survives | Delete the clause |
| 9-11 | Low | Header or probe notes malformed | Remove the added section |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-01T04:55:00Z
