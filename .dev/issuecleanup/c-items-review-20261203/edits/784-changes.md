# Issue 784: changes from orig to new

- Added at the top: the "Updated 2026-12-03 (owner ruling, C-items review): shrunk to its smallest version." block with the kept scope, the dropped parts with reasons and a pointer to `.dev/issuecleanup/c-items-review-20261203/`. The earlier relevance-review update block is kept below it unchanged.
- "Depends on": added a line for #783 (stop code), named as a dependency in the review file.
- "Done when" intro sentence: "The text is copied unchanged from #716." changed to say the text was shrunk on 2026-12-03 and the dropped lines are kept below.
- "What to build" rewritten: a per-issue YAML block in the `/sc:closeout` result style, printed when one issue's workflow ends or the session stops early. Removed "At the end of a run ... one machine-readable return contract".
- S02-F55 rewritten: fields are issue, pr, outcome (existing status words), escalations, stop code. Removed "round" and "Run id".
- "Done when" and its "also" line merged into one: a test parses the block from a fixture with every field present, and a fixture of an early stop still prints one. Removed "A run on a throwaway issue".
- Watch out S04-F11: "a builder should decide whether the return contract is the same schema" changed to say the review settles it by reusing the closeout shape.
- "Field meaning (current rules)": the Run id bullet removed (moved to the Dropped section); escalations and Style bullets unchanged.
- "Related issues": added a line for #799 and #786 (round and Run id fields wait for them). Other lines unchanged.
- "Open decisions for the owner": decision 1 marked answered by the 2026-12-03 ruling, option (b); the original question kept; options (a) and (c) moved to the Dropped section. Removed the fallback sentence "If the owner does not answer, the builder proposes one in the plan of the #782 chain and records it there."
- Added heading "## Dropped by the 2026-12-03 review" holding every removed line, each with a one-line reason.
- Kept unchanged: What was tried, Relevant files and links, research results, Related items (C1, C19), Pick-up note.
- No headings removed or renamed; the issue had no template HTML comment markers.
