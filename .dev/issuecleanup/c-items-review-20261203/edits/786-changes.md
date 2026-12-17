# Issue 786: changes from orig to new

- Added at the top: the "Updated 2026-12-03 (owner ruling, C-items review): shrunk to its smallest version." block with the kept scope, the dropped parts with reasons and a pointer to `.dev/issuecleanup/c-items-review-20261203/`.
- "Done when" intro sentence: "The text is copied unchanged from #716." changed to say the text was shrunk on 2026-12-03 and the dropped lines are kept below.
- "What to build" rewritten: one coordinator-skill startup step (after wave 0 in PR 1123's SKILL.md, or in #782's wave table) that applies the WORKER-CONTRACT.md Run rule (run-current, run-list, run-use; never run-create on its own); the Run id is read from Orca, never stored. Removed "creates an Orca Run on first start" and "stores its id in its per-issue/state records".
- S06-F1 rewritten: kept the restart or resume check with `run-current` and `run-use` before a worker starts, done through that startup step; removed "creates or reuses one Orca Run for its repo at start".
- "Done when" and its "also" line replaced by one line: the existing startup-order test is extended to check the step sits before any dispatch verb. Both live kill-and-restart tests removed.
- Kept unchanged: research and debate results, Watch out lines, Related items (C4), What was tried, Relevant files and links, Pick-up note.
- Added heading "## Dropped by the 2026-12-03 review" holding the old What to build, the old S06-F1 phrase and both old Done when lines, each with a one-line reason.
- No headings removed or renamed; the issue had no template HTML comment markers.
