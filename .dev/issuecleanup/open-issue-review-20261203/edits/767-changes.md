- Added the "Updated 2026-12-03" block at the top | review verdict relevant_but_needs_edit (/tmp/fu/relevance/767.md)
- WC-16 cite changed from WORKER-CONTRACT.md:288-290 to src/superclaude/core/WORKER-CONTRACT.md:342-344 (sweep paragraph at :133, WC-19 at :346) | origin/integration src/superclaude/core/WORKER-CONTRACT.md lines 133, 342-346
- SKILL.md cite changed from 23-26 to src/superclaude/skills/sc-sweep-protocol/SKILL.md:25 (step 3, still says read in chunks of at most 150 lines until "Report complete") | origin/integration SKILL.md:25
- Replaced master report.py:327-349 and :405-439 links with origin/integration report.py:493-530 (_could_not_determine) and :584-622 (_sessions); duplicate rendering still present | origin/integration src/superclaude/cli/sweep/report.py
- Marked the 2026-11-24 report-size baseline as stale, to be re-measured on current integration | issue 766 closed completed; PRs 937, 945, 948, 1036 merged
- Added "Related issues and who owns what": 766 (delivered), 939, 1103, 757 (open), PR 1100 / WC-19, PR 907, and the part this issue owns (read rule plus size-budget test) | gh issue and pr view on each; issue 939 body (stdout size and repeated text)
- Added "Open decisions for the owner" (output design, sequencing) | review recommended_changes; backlog comment step 2
- Annotated "Done when" item 5 as needing a real coordinator session | /tmp/fu/classify/767.md (live_evidence_needed)
not applied: no re-measurement of the report size (a fresh sweep is outside a read-only draft); the issue now says to re-measure.
not applied: issues 534 and 706 as related sweep follow-ups, because the review did not check them in detail.
open decisions: output design (summary or scoped mode, remove duplicated rows only, or wait for 939 and 1103 and re-measure)
open decisions: start before or after 939 and 1103
title: keep
