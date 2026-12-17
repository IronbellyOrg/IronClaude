# Three competing proposals (written inline by one agent, one persona at a time; no model other than the running one was used; the `--models sonnet,haiku` rotation could not be honored because the Agent tool is unavailable, owner-authorized substitution)

## Proposal A: architect (maintainability, single source of truth)
Give each session type exactly one copy of the policy. Remove `@BASH_INSPECTION_POLICY.md` from CLAUDE.md; main sessions get the policy from a new SessionStart hook, subagents from the existing SubagentStart hook. Move the 4,905-byte "How to choose a workflow" block to the on-demand HOW-WE-WORK.md with a pointer, and the 2,331-byte freshness discipline to an on-demand doc with a 3-line stub.
Saving: about 1,365 tokens per subagent for the duplicate, plus about 2,500 per session for the moved blocks: 1.0 to 1.3 percent of the bill.
Weakness (self-assessed): changes how the guards reach the model in every session.

## Proposal B: QA / risk reviewer (smallest blast radius)
Keep CLAUDE.md and the import untouched. Change only the SubagentStart hook: when the hook input names an `agent_type` known to receive CLAUDE.md, and `~/.claude/CLAUDE.md` still holds the import line, emit no policy copy. Every other case (unknown type, missing field, bad JSON, Explore, Plan, no CLAUDE.md) keeps today's full injection. Add tests that pin each branch. No wording change in any rule.
Saving: about 1,365 tokens per subagent on about 89 percent of subagents, 0.3 percent of the bill. Main sessions: nothing.

## Proposal C: refactorer (remove duplication, keep every rule)
Cut text that exists verbatim in another always-or-on-demand place: the codegraph paragraph (1,264) down to the pointer plus the one destructive-command warning (the full rule is in CODEGRAPH.md item 7); the long "what you end up with" cells of level-table rows 2 and 3, kept in HOW-WE-WORK.md only, with the test-pinned phrases kept; no policy change.
Saving: about 1,700 bytes, about 620 tokens per session in every session, about 0.22 percent of the bill; it also offsets 58 percent of the pending install growth.
Weakness: edits the owner's routing table (tests pin it), and trims guidance a main session may need at hand.
