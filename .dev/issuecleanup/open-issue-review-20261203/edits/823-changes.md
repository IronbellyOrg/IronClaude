- Added the "Updated 2026-12-03" block at the top | review verdict relevant_but_needs_edit
- "What was tried": "Nothing in this item is built yet" changed to say the full rewrite is not built | runbook edited piecemeal in PRs 968, 1015, 1027, 1031, 1066, 1097
- Plan files and per-section analysis: "local files, not pushed" replaced by "now in the repository on integration" | git ls-tree on origin/integration shows .dev/brainstorms/20261120-pr686-unify/spec/SPEC.md, DECISIONS.md, spec/FOLLOW-UPS.md, 27 debates VERDICT.md files and .dev/implement/reference-our-research-a-3463b8ef/sections/section-01..14.md
- Pick-up note: removed "plan files are local, not pushed" | same evidence as above
- Added links to docs/designs/issue-watcher-setup.md and docs/designs/issue-watcher-live-test.md with the runbook sections 8.5, 14.1, 14.2, 16, 17 | docs/designs/issue-watcher-setup.md:298, 673, 744, 811, 827 on origin/integration; live-test.md headings
- Added "Current state" section: live-test record exists but is partial (line 1 says the section 14.1 live test "has NOT been run"; U5, U9, U11 wait for the Orca restart, U2 no PASS) | docs/designs/issue-watcher-live-test.md:1-3; docs/designs/issue-watcher-setup.md:570; PRs 1061, 1092, 1097
- Current state: piecemeal runbook updates already merged | PRs 968, 1015, 1027, 1031, 1066, 1097
- Current state: 14.1 vs 17 contradiction still present | docs/designs/issue-watcher-setup.md:753 on origin/integration; issue 774 body leaves it to W15
- Current state: issue 818 closed completed | gh issue view 818
- Added a reading note under the unchanged W15 block mapping "S17 record" to docs/designs/issue-watcher-live-test.md and the done condition to the runbook; stated no dependency on #795 (closed not planned 2026-12-02) | gh issue view 795; issue 717 body line 4
- Added "Related issues": 774 (coordinate, no merge decided), 818, 819, 717 | review overlap list; 774 body
- Added "Open decisions for the owner" (3 items) | see below
- Original W15 block kept verbatim, including SPEC.md:69 and SPEC.md:569 citations (both lines still hold that text on origin/integration)
not applied: "Drop the dependency on local-only plan files (SPEC.md, PR E naming)": the plan files are on origin/integration, so only the "not pushed" claim was fixed; the owner's W15 text and the PR E question were kept and the PR E question moved to open decisions
not applied: "Consider merging the 14.1 vs 17 part with 774": not applied as a merge (rules forbid deciding a merge); only a coordination line in Related issues
not applied: classify review claim "no S17 record found" (no docs/designs/issue-watcher-live-test*.md): wrong, the file exists on origin/integration; the relevance review was used
not applied: "Keep the issue 442 runbook only if that file still exists": no such file found in docs/designs on origin/integration (issue 442 is a closed test-gap issue); the owner's words were kept and the question moved to open decisions
open decisions: 1) which file is "the issue 442 runbook" (none exists; options: no such file / name a different file)
open decisions: 2) how the section 14.1 vs 17 contradiction is settled (keep 2026-11-18 automatic-enable decision and rewrite section 14, or add a live-test-record check in first_run)
open decisions: 3) whether the plan keeps the name "PR E" for the rewrite
title: keep
