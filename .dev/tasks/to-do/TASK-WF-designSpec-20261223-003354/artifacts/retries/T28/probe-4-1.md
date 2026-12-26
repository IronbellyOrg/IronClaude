eda2ee62c6c2fd15250ff62043271f03cd47c5c6
family=standing-removal-allowed
defect form: a brief lets an agent ask to remove or change a standing instruction, which the program refuses
search: git grep --untracked -n -i -E 'standing instruction|removal|rewriting' -- src/superclaude/skills/sc-handoff-protocol
before:
src/superclaude/skills/sc-handoff-protocol/refs/reviewer-brief.md:19
src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md:57 (has the limit)
src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md:60 (rejects other findings there)
coupled sites: assembler-brief.md:57-60 already state the rule; no change there.
after: src/superclaude/skills/sc-handoff-protocol/refs/reviewer-brief.md:19 (Standing instructions excluded from removal and rewriting)
