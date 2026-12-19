# Three competing proposals (written inline by one agent, as three personas, one after the other)

No agent ran. Agent-spec that would have been composed: `sonnet:architect:'...',haiku:qa:'...',sonnet:refactorer:'...'`. The owner authorised doing this step inline.

## Variant A, architect persona: "Cap the budget"
Idea: the listing is pinned at its cap (about 30,000 characters), so text edits only move descriptions around. Lower the cap and shrink the per-entry limit.
- Set `skillListingBudgetFraction` to 0.006 (about 18,000 characters, UNVERIFIED mapping) and `skillListingMaxDescChars` to 400 in settings.
- No source edits. Names always stay listed; protocols stay invocable by exact name.
- Saving: 2.2k / 4.4k / 6.6k tokens per Claude session where present.
- Weakness (own admission): which descriptions survive is decided by the harness's usage ranking, and 400-character cuts will chop trigger text that sits at the end of many descriptions.

## Variant B, qa/risk persona: "Prove, then trim"
Idea: change nothing that can change behaviour until tests prove invocability.
- Add tests: every skill named by a command resolves; no `disable-model-invocation`, `user-invocable: false` or `skillOverrides` for our skills; every description non-empty and at most 400 characters with the use case first.
- Rewrite only descriptions longer than 400 characters (16 entries). Fix `sc:agent`.
- Measure first with the transcript scripts; touch no settings.
- Saving: about 0 while the cap binds (freed budget is refilled by other descriptions). Value is allocation quality and a safe base for later steps.

## Variant C, refactorer persona: "Remove the duplicates and the unused carriers"
Idea: the same text is listed twice (command `sc:x` plus protocol `sc-x-protocol`; 22 pairs) and 3 of 100 subagents ever use Skill.
- Cut protocol descriptions to one pointer line ("Protocol for /sc:x. Invoke by name from the command.").
- Add `disallowedTools: Skill` to custom agents that never call it. Name-only override for 46 BMad skills.
- Saving: protocol lines about 10k characters natural, but the cap refills them (about 0 in the listing); agent change about 0.5 percent of the bill; BMad about 0.15 percent.
- Weakness: protocol descriptions carry auto-trigger text (troubleshoot, recommend, reflect); pointer lines remove it.
