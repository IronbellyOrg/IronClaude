# Refactoring Plan

## Overview

- Base variant: Variant 2 (/home/coder/workspaces/worktrees/IronClaude/issue-1108/.dev/reflect/pre-design-20261204055304/adversarial/adversarial/variant-2-original.md)
- Incorporated: Variant 1 (variant-1-original.md), the Round 2 findings in debate-transcript.md, and invariant-probe.md
- Planned changes: 7
- Overall risk: Low (the output is a review verdict and findings list; nothing in the repository changes)
- Output file to write: /home/coder/workspaces/worktrees/IronClaude/issue-1108/.dev/reflect/pre-design-20261204055304/adversarial/merged-verdict.md

## Planned Changes

### Change 1: Add the seven-item adherence mapping
- Source: Variant 1, variant-1-original.md:23-27
- Target: a new section "## Coverage of the source items" after "## Findings"
- Approach: insert
- Rationale: both advocates agree the mapping is correct (debate-transcript.md, Round 1); Variant 2 holds the same conclusion in one line (variant-2-original.md:7)
- Risk: Low

### Change 2: Add the static-review scope statement
- Source: Variant 1, variant-1-original.md:36
- Target: the end of the card, before reviewer_model_self_report
- Approach: append
- Rationale: carried by Variant 2's advocate in Round 2 (item b)
- Risk: Low

### Change 3: Add the `_REPO` check as a sound item
- Source: Variant 1, variant-1-original.md:34
- Target: "What I checked and found sound" (Task 8 bullet)
- Approach: append to the Task 8 bullet
- Rationale: both advocates verified it (handoff.py:96, :158)
- Risk: Low

### Change 4: Add finding N1 as Blocking (Decision)
- Source: Round 2, Variant 2 advocate; INV-001 gives the rule for the fix
- Target: "## Findings" table, after F1
- Content: Task 4's mandated text (plan:65, source.md:42) puts "(the check reads that line as proof of a typed `--stage`)" into the one-line guarantee paragraph (claim.md:106) that already holds "a typed `--stage`". The mutation test removes only the first copy of each limit (tests/skills/test_issue_protocol.py:2633-2634), so the second copy keeps the limit and `guarantee_problems` (:2575) returns an empty list, and the mutation assert fails. Task 4's own acceptance (plan:69-70) and Task 9's full run cannot pass as written. Fix: reword the parenthetical so each of the six pinned phrases occurs once and no overclaim word appears (for example "the check treats that line as proof that `--stage` was typed"), and say so in Task 4.
- Risk: Low

### Change 5: Add finding N2 as Medium
- Source: Round 2, Variant 2 advocate
- Target: "## Findings" table, after F2
- Content: Task 8's comment text (plan:100) lists "an unknown level as `bad-level`" among the refusals after the floor check and says any `handoff.create` fault reports `route-floor`; the code skips the gate for an unknown level (cli.py:264) and the existing test pins `refused:bad-level` (tests/issue_pipeline/test_handoff_cli.py:395-400). Source.md:106 repeats the error. Fix: drop the unknown level from that sentence.
- Risk: Low

### Change 6: Move F4 to F7 out of the plan findings
- Source: debate consensus (C-004)
- Target: the table of F4 to F7 becomes a short "Orchestrator notes on the coverage matrix" list under the Notes
- Rationale: they are defects of the reflect matrix, not of the plan (Variant 2 advocate, Round 2 (a))
- Risk: Low

### Change 7: Regrade and renumber
- Target: set the verdict to FAIL on F1 and N1; regrade F3 to Note, F8 to Note, F9 to Note; keep F2 and N2 as Medium; add INV-002 and INV-003 as Notes (INV-001 is part of the N1 fix)
- Rationale: consensus grades under the review severity rule (debate-transcript.md, Round 2)
- Risk: Low

## Changes NOT Being Made

| Diff point | Non-base approach | Why the base approach stands |
|---|---|---|
| X-001 | Variant 1's verdict PASS with zero deviations | Both advocates conceded F1 holds and that PASS is wrong |
| S-001 | Variant 1's Deviations table layout | A populated findings table with grades is the usable form |
| X-002 | "Independently checked ... guarantee checks" (variant-1-original.md:33) | Contradicted by tests/skills/test_issue_protocol.py:2630-2635 |

## Risk Summary

Every change edits one markdown file in the output folder; rollback is deleting `merged-verdict.md`.

## Review Status

Auto-approved (non-interactive).
