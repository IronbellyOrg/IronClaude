# /sc:recommend output for #1374

- Recorded: 2026-12-14T22:57:00Z (4:57 PM US Central)
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1374. Type: feature. Complexity: complex. Summary: .dev/issues/1374/issue-summary.md. Suggested route: the default row "Feature, complex" of the /sc:issue chains. Owner's order for this run: only the issue, the claim, a brainstorm (standard depth, research none) and a design are wanted; nothing is built.

The block below is the skill's output, copied verbatim.

````text
Goal: Brainstorm and then design how release-prep nests post-release (no tag needed) for issue 1374, and stop at the design.

Level: not on the six-level scale for the pair; routing rows `shape-idea` (guide section 3.1, 3.6) then `focused-design` (guide section 3.13). Guide status: no single row covers both, so the two rows are chained in order.

Changes files: writes only report and design artifacts under .dev/brainstorms/ and .dev/designs/; no source file is edited.

Run these in order:

1. /sc:brainstorm "<topic> @.dev/issues/1374/issue-summary.md" --depth standard --research none --output .dev/brainstorms/20261214-prep-nests-post-release
2. /sc:design .dev/brainstorms/20261214-prep-nests-post-release/merged-requirements.md --type architecture --format spec --output .dev/designs/20261214-prep-nests-post-release/design.md
3. append the issue's acceptance criteria (.dev/issues/1374/criteria.md) to the design file with issue_criteria.py
(stop here: no /sc:workflow and no /sc:implement; the owner decides the next step after reading the design)

Differs from the default row: depth standard and research none instead of deep, no workflow and no implement step. The reason is the owner's order for this run.

Sources verified:
- src/superclaude/core/HOW-WE-WORK.md (routing table, rows shape-idea and focused-design)
- src/superclaude/commands/brainstorm.md (--depth, --research, --output verified in its option table)
- src/superclaude/commands/design.md (--type, --format and --output <file> verified in its Usage block)
- auggie semantic rank: skipped (rows matched by objective)
````
