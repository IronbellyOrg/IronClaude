Changes in issue 787 (orig -> new)

- Added: opening block "Updated 2026-12-03 (owner ruling, C-items review): shrunk to its smallest version." with kept scope (option C, one allowed-verb table, one scan test sharing the #783 parser), dropped list and pointer to the review folder. The earlier relevance-review block is kept unchanged below it.
- Changed: "Prerequisite" bullet now also names #785 (skill file in PR 1123) next to #782.
- Changed: "Related issues" bullet: #786 verbs now go into the allowed-verb table (was: per-step lists); #801 now owns `refuse(argv)` if it is built (was: coordinate so its refusals use the same list); added #783 (merged into #782, shared parser); last sentence now says the allowed-verb table must cover the shipped rules (was: per-step lists).
- Added: "Relevant files and links" bullet naming the three existing verb lists (launch-level-guard.sh, observe/adapter.py, sweep/probes.py) from the review file.
- Changed: "Done when" intro sentence "The text is copied unchanged from #716." replaced by a sentence saying the text is shrunk by the 2026-12-03 review.
- Changed: C6 "What to build" rewritten to one allowed-verb table plus a short deny list (worker-stop, terminal send to a worker, run-create without the owner's line, task-create or worker-start from a worker). Original moved under "Dropped by the 2026-12-03 review".
- Changed: C6 done-when rewritten to the whole-skill scan test on the #783 parser, needing #782 and #785. Original moved under "Dropped by the 2026-12-03 review".
- Kept unchanged: Related items line and the S06-F16 research line.
- Changed: watch-out reworded to "Keep the allowed-verb table short enough to review." Original moved under "Dropped by the 2026-12-03 review".
- Added: watch-out on the unsettled binary name (`orca` versus `orca-ide`), from the review file's unverified line.
- Added: new heading "## Dropped by the 2026-12-03 review" holding the original What to build, done-when and watch-out with reasons (per-step lists deferred; `refuse(argv)` belongs to #801 or an owner decision; R38 supersedes the spec row).
- Changed: "Open decisions for the owner": added a "Resolved 2026-12-03" line (option C); the original question and options A, B, C are kept below it, labelled as kept for the record.
- Added: Pick-up note bullet pointing to the review file.
- Headings: all original headings kept byte-identical. The original body has no template HTML comment markers.
