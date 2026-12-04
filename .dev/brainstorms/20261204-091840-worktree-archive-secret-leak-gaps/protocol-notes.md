# Protocol notes (contradictions found while running the protocol)

Each entry records both versions, the path of each source, and what this run did. None of these changes the requirements; they concern how the brainstorm tool itself runs.

## PROTOCOL-CONTRADICTION-1: instruction quoting in the agent spec

- Version A: `/home/coder/.claude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md` (section Serialization) writes the instruction in single quotes: `opus:architect:'...'`.
- Version B: `/home/coder/.claude/skills/sc-adversarial-protocol/refs/agent-specs.md` (Parsing Rules, lines 60-74) requires double quotes and says a missing quote is a STOP: "Instruction must be quoted".
- Resolution: the adversarial skill owns the parser, so its rule wins. This run serialized with double quotes. The sanitization rule strips `"` and `'` from interpolated values and the templates contain neither, so double quotes cannot be broken by the content.

## PROTOCOL-CONTRADICTION-2: token estimate scale

- Version A: `/home/coder/.claude/skills/sc-brainstorm-protocol/SKILL.md` (Wave 2B step 5) gives deep = 350000 tokens per proposal and a STOP above 650000. For 3 proposals with weights 1.3, 1.0, 1.0 that is about 1.16 million, a STOP; even 2 proposals exceed it, so `--depth deep` could never run.
- Version B: `/home/coder/.claude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md` (Token-Budget-Estimation) gives deep = 35000 per proposal, downgrade above 250000 and STOP above 350000. For this run: 3 x 35000 x 1.1 = 115500, no downgrade.
- Resolution: Version A contradicts its own statement that deep allows up to 7 proposals (any deep run would STOP), so Version B was used. The hard-kill rule (1.25 x estimate) is applied to Version B's estimate only as a warning, because tokens cannot be measured from inside this session.

## PROTOCOL-NOTE-3: persona `refactorer`

`refactorer` is a domain default for `code` (agent-spec-builder.md) but is not in the adversarial persona table (agent-specs.md lines 35-44). The adversarial skill only warns ("Unknown persona, using model defaults"); the refactorer instruction text still carries the focus. Kept as is.
