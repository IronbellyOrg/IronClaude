- Added update banner | review verdict relevant_but_needs_edit
- Replaced "local files, not pushed" for plan, DECISIONS and section files with "in the repository on integration" | git ls-tree origin/integration lists .dev/brainstorms/20261120-pr686-unify/{DECISIONS.md,spec/SPEC.md,spec/FOLLOW-UPS.md} and .dev/implement/reference-our-research-a-3463b8ef/sections/section-06.md; SPEC.md:498 is the S14 "skill-text scan" row
- Replaced pick-up note saying plan files are local with the same fact | same evidence
- Added #782 as prerequisite and stated that no sc-coordinator-protocol skill or refuse(argv) exists | #782 OPEN; git grep 'refuse(' origin/integration finds only src/superclaude/cli/issue_watch/record.py:543 (_refuse, a state-transition error); no coordinator skill under src or plugins
- Added "Related issues" line: #786, #801, #785, plus shipped rules to cover | #786, #801, #785 OPEN; PRs 1012, 1065, 1100 MERGED
- Removed stale "stages S0-S17, not waves 0-9" watch-out (the skill's waves are now the C1 layout, #782) | #782 title
- Replaced the unresolvable TRO:971-980 citation with the section-06.md S06-F16 row that quotes the same fact | section-06.md:139-148; docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:971-980 is a key-files table, not the cited text
- Added "Open decisions for the owner": who builds refuse(argv) | SPEC.md:228 (FR-26, new tests/coordinator/test_refuse_argv.py, not present on integration)
not applied:
- Keep "Nothing in this item is built yet" framing: review said it is fine, so unchanged.
open decisions:
- Who builds the closed refuse(argv) list (A: C6 itself, B: separate issue first, C: plain allowed-verbs list now, refuse check later). No issue owning FR-26 was found; the full #716 closing review was not read in full.
title: keep
