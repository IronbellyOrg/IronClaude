eda2ee62c6c2fd15250ff62043271f03cd47c5c6
family=anchor-not-unique
defect form: a brief lets two draft bullets read the same, or an anchor match twice
search: grep -n -E 'anchor|nothing to say|none' src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md src/superclaude/skills/sc-handoff-protocol/refs/reviewer-brief.md
before (tree 2c7bbe44): assembler-brief.md:33 one identical none bullet for every empty section; reviewer-brief.md:30 no uniqueness rule
after:
after: src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md:33:- A section with nothing to say holds one bullet that names it, so no two bullets read the same: `- none: no open problems (unknown) [L1]`. Standing i
after: src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md:46:- None listed: the single bullet `- none found by code (unknown) [L<n>]`, with `<n>` a line number of the log.
after: src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md:54:The input holds `ids`, `findings` and `draft`, and no facts list. Change only what a finding names and copy every other line unchanged. Put a missing 
after: src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md:61:{"id": "L1", "action": "applied", "reason": "Added the missing decision after the anchored line."}
after: src/superclaude/skills/sc-handoff-protocol/refs/reviewer-brief.md:23:Allowed keys: `id, severity, blocking, category, anchor, anchor2, refs, claim, citations`
after: src/superclaude/skills/sc-handoff-protocol/refs/reviewer-brief.md:29:- `claim`: at most 300 characters. The reviser sees your claim and anchor, not the log or your citations: state the fact and its log line in the claim.
after: src/superclaude/skills/sc-handoff-protocol/refs/reviewer-brief.md:30:- `anchor`: 12 to 200 characters copied exactly from one line of the draft, a passage that occurs only once in the draft (only the first match counts).
after: src/superclaude/skills/sc-handoff-protocol/refs/reviewer-brief.md:31:- `anchor2` (a second passage) and `refs` (at most 8 strings) are optional.
after: src/superclaude/skills/sc-handoff-protocol/refs/reviewer-brief.md:32:- `citations`: 1 to 8 objects with `role` `artifact`, `path` (`frozen.jsonl` or the draft's file name), `line_start` and `line_end`. A finding needs an
after: src/superclaude/skills/sc-handoff-protocol/refs/reviewer-brief.md:41:{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "data-loss", "anchor": "keep the old file format", "claim": "Missing from Decisions: th
family=revise-critical-facts
defect form: revise instructions ignore the word-for-word check on critical facts
search: grep -n -E 'word for word|Revise|rewording' src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md src/superclaude/skills/sc-handoff-protocol/refs/reviewer-brief.md
before (tree 2c7bbe44): assembler-brief.md:54 says change what a finding names
after:
after: src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md:11:- Input with `"step": "draft"`: write a draft. Input with `"step": "revise"`: see Revise mode.
after: src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md:39:- Copy its text word for word: at least the first 200 characters, or all of it when shorter. Line breaks become spaces; add no backticks, quotes or em
after: src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md:45:- Only the `standing_instruction` items of `facts.critical`, word for word, at most 7 bullets (join the rest with ` ; `). A bullet holds the quoted te
after: src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md:52:**Revise mode**
after: src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md:54:The input holds `ids`, `findings` and `draft`, and no facts list. Change only what a finding names and copy every other line unchanged. Put a missing 
after: src/superclaude/skills/sc-handoff-protocol/refs/reviewer-brief.md:17:The draft holds nine sections only; code adds the header, Resume checks and Gaps later, so do not report them missing. Code chooses and quotes the stan
