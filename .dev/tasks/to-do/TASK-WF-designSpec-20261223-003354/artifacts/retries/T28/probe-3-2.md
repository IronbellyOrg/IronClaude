eda2ee62c6c2fd15250ff62043271f03cd47c5c6
family=anchor-line-not-changed
defect form: a brief allows an anchor on a line the repair does not change
search: git grep -n -E 'directly above|directly after|full bullet' bdddfd161f89bfe0e56ef1e4912bf475b7dc7c93 -- src/superclaude/skills/sc-handoff-protocol/refs
note: entry written after the edit; the before-output is read from the restored base tree
before:
bdddfd161f89bfe0e56ef1e4912bf475b7dc7c93:src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md:55:The input holds `ids`, `findings` and `draft`, and no facts list. Change only what a find
bdddfd161f89bfe0e56ef1e4912bf475b7dc7c93:src/superclaude/skills/sc-handoff-protocol/refs/reviewer-brief.md:32:- `anchor`: 12 to 200 characters copied exactly from one line of the draft, a passage that
coupled sites: assembler-brief.md revise-mode paragraph (where a missing item goes).
after:
after: src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md:55:The input holds `ids`, `findings` and `draft`, and no facts list. Change only what a finding names and copy every other line uncha
after: src/superclaude/skills/sc-handoff-protocol/refs/reviewer-brief.md:32:- `anchor`: 12 to 200 characters copied exactly from the draft, a passage that occurs only once in it (only the first match counts)
