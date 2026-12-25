eda2ee62c6c2fd15250ff62043271f03cd47c5c6
family=anchor-line-not-changed
defect form: the brief lets an anchor sit on a line the repair does not change
search: grep -n -E 'anchor|heading' src/superclaude/skills/sc-handoff-protocol/refs/reviewer-brief.md
before:
19:Some text is quoted by code and checked word for word: the Standing instructions, and the text after the labels `latest goal:`, `latest status:`, `no human prompt:`, `next requested action:`, `pend
23:The heading `## Findings block` and one closed fence with the info string `findings-v2`, one JSON object per line, one line per finding.
25:Allowed keys: `id, severity, blocking, category, anchor, anchor2, refs, claim, citations`
31:- `claim`: at most 300 characters. The reviser sees your claim and anchor, not the log or your citations: state the fact and its log line in the claim.
32:- `anchor`: 12 to 200 characters copied exactly from one line of the draft, a passage that occurs only once in the draft (only the first match counts). Every blocking finding carries one. For an om
33:- `anchor2` (a second passage) and `refs` (at most 8 strings) are optional.
34:- `citations`: 1 to 8 objects with `role` `artifact`, `path` (`frozen.jsonl` or the draft's file name), `line_start` and `line_end`. A finding needs an anchor or citations.
43:{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "data-loss", "anchor": "keep the old file format", "claim": "Missing from Decisions: the cache was dropped because it went stale (log
48:Send the same heading and fence with nothing inside, and outside the fence one line in exactly this form: `Read: frozen.jsonl L<a>-<b>[, L<c>-<d>]`. Between the file name and the ranges put nothing
coupled sites: src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md:55 (an item put into an empty section replaces its none bullet).
after:
after: 19:Some text is quoted by code and checked word for word: the Standing instructions, and the text after the labels `latest goal:`, `latest status:`, `no human prompt:`, `next requested action:`, `pend
after: 23:The heading `## Findings block` and one closed fence with the info string `findings-v2`, one JSON object per line, one line per finding.
after: 25:Allowed keys: `id, severity, blocking, category, anchor, anchor2, refs, claim, citations`
after: 31:- `claim`: at most 300 characters. The reviser sees your claim and anchor, not the log or your citations: state the fact and its log line in the claim.
after: 32:- `anchor`: 12 to 200 characters copied exactly from one line of the draft, a passage that occurs only once in the draft (only the first match counts). Every blocking finding carries one. A finding
after: 33:- `anchor2` (a second passage) and `refs` (at most 8 strings) are optional.
after: 34:- `citations`: 1 to 8 objects with `role` `artifact`, `path` (`frozen.jsonl` or the draft's file name), `line_start` and `line_end`. A finding needs an anchor or citations.
after: 43:{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "data-loss", "anchor": "keep the old file format", "claim": "Missing from Decisions: the cache was dropped because it went stale (log
after: 48:Send the same heading and fence with nothing inside, and outside the fence one line in exactly this form: `Read: frozen.jsonl L<a>-<b>[, L<c>-<d>]`. Between the file name and the ranges put nothing
