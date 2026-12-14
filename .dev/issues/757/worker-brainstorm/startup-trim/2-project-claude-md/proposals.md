# Three competing proposals (written inline by one agent, as three personas)

Record: no sub-agent ran. The owner authorised doing Wave 3 inline. Model labels (sonnet, haiku, sonnet) are nominal; one agent wrote all three in separate steps.

## P1 Architect (nominal sonnet): split by audience
Keep the five ABSOLUTE RULE sections and the worktree section byte-identical. Move everything that is knowledge about the code (structure, architecture, testing example, dev commands, install, package info, MCP notes) to docs/developer-guide/ with a one-line pointer. Add a nested `src/superclaude/CLAUDE.md` for the two edit-time rules (no hardcoded src paths, component sync) so they load only when someone works there. Cut about 13,500 characters.

## P2 QA/Risk reviewer (nominal haiku): delete only what is duplicated or stale
Delete sections that the user-level CLAUDE.md already holds (UV block, confidence, parallel, token efficiency, MCP table) or that are stale or derivable (core architecture, testing example, MCP integration, install, package info). Touch no rule text. Add a golden-hash test over the five rule sections first, so any later trim that touches a rule fails CI. Cut about 7,400 characters.

## P3 Refactorer (nominal sonnet): compress everything
P2 plus rewrite the rationale paragraphs and the Orca and pre-PR text inside the ABSOLUTE RULES into shorter sentences, drop "See also" memory pointers, merge Component Sync into the rules. Cut about 12,800 characters.
