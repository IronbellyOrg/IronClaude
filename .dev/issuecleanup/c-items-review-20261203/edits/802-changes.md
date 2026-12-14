# Issue 802: changes from orig to new

- Added at the top: the "Updated 2026-12-03 (owner ruling, C-items review): shrunk to its smallest version." block with the kept scope, the dropped parts with reasons and a pointer to `.dev/issuecleanup/c-items-review-20261203/`. The earlier relevance-review update block is kept below it unchanged.
- "Relevant files and links": "Reuse it for the secret half" changed to "Reuse its patterns for the secret half". Other lines unchanged.
- "Done when" intro sentence: "The text is copied unchanged from #716." changed to say the text was shrunk on 2026-12-03 and the dropped lines are kept below.
- "What to build" rewritten: extend `settle.sh` `text_refused` with a secret-pattern refusal using `credential_scanner.py` patterns, fail closed, only a closed reason printed; agent-written PR and issue text stays under the written rule. Removed "every text the coordinator writes" and "fixed or masked".
- "Done when" rewritten: one test on `text_refused` with a dash text, a token text and a normal sentence. Removed "each path the coordinator uses" and "rejected or masked with a visible marker".
- Removed the "Claimant, find the real write paths first" line and the "Starting list of write paths" with its four sub-items (complete.py, brief.py and handoff.py, approval_line.py and release.py and cli.py, agent-written skill text).
- "Open decisions for the owner": secret handling marked answered by the 2026-12-03 ruling, option (A) fail closed; options (B) and (C) moved to the Dropped section; removed "No comment on #716 or this issue records the owner's ruling yet. Please confirm in chat."
- "Pick-up note": last bullet narrowed to build only the `settle.sh` `text_refused` check reusing the scanner's patterns.
- Kept unchanged: the "Edited 2026-12-02" note, research results, Watch out line, What was tried, the other Pick-up note bullets.
- Added heading "## Dropped by the 2026-12-03 review" holding every removed line, each with a one-line reason.
- No headings removed or renamed; the issue had no template HTML comment markers.
