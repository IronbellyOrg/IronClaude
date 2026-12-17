# Issue 792: changes from orig to new

- Added at the top: the "Updated 2026-12-03 (owner ruling, C-items review): shrunk to its smallest version." block with the kept scope, the dropped parts with reasons and a pointer to `.dev/issuecleanup/c-items-review-20261203/`. The earlier relevance-review update block is kept below it unchanged.
- "Done when" intro sentence: added that the text was shrunk on 2026-12-03 by the C-items review and the dropped lines are kept below.
- "What to build" rewritten: the sweep flags an invalid `return-contract.yaml` (missing WC-4 key, `worker_status` outside succeeded, partial, failed, blocked, blocked without `blocked_question`, Orca outcome disagreeing with `worker_status` per WC-5). Removed the coordinator-side check before complete, closeout or merge, the `--report-path` and first-sentence Orca field checks, and the `result.md` sentence.
- "Where it lives" rewritten: inside the sweep's existing contract reader (`probes.py`, `classify.py`), failing open into the sweep report. Removed the new module and the `tests/issue_pipeline` test.
- "Done when" rewritten: one table test in `tests/sweep` for a good contract and each listed failure. Removed the missing-contract case and the repeated-finish and ID-mismatch cases.
- Open decision 1 marked answered by the 2026-12-03 ruling, option (a) in shrunk form; original options kept.
- Open decision 2 marked answered by the 2026-12-03 ruling, option (a) `src/superclaude/cli/sweep`, inside the existing reader; original options kept.
- Added heading "## Dropped by the 2026-12-03 review" holding every removed line, each with a one-line reason.
- Kept unchanged: What was tried, Relevant files and links, Related items (C9), Source line, Pick-up note.
- No headings removed or renamed; the issue had no template HTML comment markers.
