# Cross-examination by part 3 (skills listing), round 2

Inline, one agent. Extra evidence gathered this round (counts only): which skills custom agents actually call (`scripts/` method, unique tool-use ids).

## 1. Strongest honest case of each other proposal

- Rank 1 (Artifact tools): the biggest single part (3.15 percent), and its step B (`disallowedTools` on 20 agents) is a documented field, provably scoped and undone by git.
- Rank 2 (project CLAUDE.md): it cuts 36 percent of the file while keeping every ABSOLUTE RULE byte-identical and pins them by hash first; the cheapest safe test-before-cut design of the five.
- Rank 4 (user CLAUDE.md): the hook-copy skip touches no rule text, defaults to today's behaviour on any doubt, and fixes a measured duplicate (9,379 of 10,577 subagents carry both copies).
- Rank 5 (agent bodies): it found a cost nobody listed, the 13,100-character `memory: project` block, removable by one line with bodies byte-identical.

## 2. My three strongest challenges

1. **Rank 4's hook skip collides with ranks 2 and 5 `omitClaudeMd`.** Rank 4 skips the policy copy when the type "names a file in `~/.claude/agents/`" and the import exists; ranks 2 (stage 3) and 5 (option E) set `omitClaudeMd: true` on read-only agents. Those agents would then get neither the import nor the hook copy. Fix: the hook must read the agent file's frontmatter and print the policy when `omitClaudeMd` is true. Also rank 4's `agent_type` for built-ins is UNVERIFIED in its own text.
2. **Rank 1 hopes `enableArtifact:false` also drops built-in skills from the listing (saving "more than 3.15 percent").** Under the cap I measured (Claude sessions: median 30,025, max 30,099 characters), freed listing space is refilled by other descriptions, so that extra saving is about 0. Only the three tool definitions are real.
3. **Rank 5 says narrowing the rf reviewers' allowlists (Skill and others) is "bigger than option B" but marks usage UNVERIFIED.** I can settle part of it: unique Skill calls by custom agents are `rf-qa` 2 (both `artifact-design`), `rf-qa-qualitative` 2 (`orca-cli`, `claude-api`), `rf-task-researcher` 5 (`claude-api` 2, `orca-cli` 2, `artifact-design` 1), `rf-analyst` 0. None is a protocol the agent needs; they are harness skills triggered by listing text. Only `debate-orchestrator` (6 `sc-adversarial-protocol` / `sc:adversarial-protocol`) and `merge-executor` (2 workflow) really call a protocol.

## 3. Conflicts, double counting, ordering

**(a) The cap, and how to correct the other estimates.** The breakdown treats ours (1.85 percent) as fully removable. It is not: names stay (3,199 of about 36,400 natural characters), and trimming text without lowering the cap saves about 0. Realistic ceiling of ours is about 1.5 percent. Does any other part refill? Tool definitions (rank 1), instruction files (ranks 2, 4) and agent bodies (rank 5) have no cap, so their savings are real. Two corrections: rank 1's extra listing saving is 0 (above); rank 5's "listing median 11,058 tokens" equals the cap, so after my cap change (about 18,000 characters) removing the listing from an agent saves about 40 percent less. Listing savings from cap and from Skill removal are therefore not additive.

**Do not sum:** (i) rank 5's rf listing line (0.349 percent) and my option D are the same saving; count once. (ii) Ranks 2 (E) and 5 (E) are the same lever on the same four gate agents; count once. (iii) Rank 1 B, my D and rank 5 B reach overlapping agent sessions but remove different parts, so they do add in tokens, but each percentage was computed on a different session base; recompute from one script before summing. (iv) The cap saving and D overlap as said.

**Test pins:** rank 1 adds `tests/agents/test_artifact_tools_denied.py`, rank 5 `test_agent_memory_frontmatter.py`, rank 3 an agent test for Skill, rank 4 `test_freshness_subagent_start_policy.py`. Four separate pins on the same files will fight. Use one table-driven `tests/agents/test_agent_frontmatter_policy.py`: per agent, the exact expected `tools`, `disallowedTools`, `memory`, `omitClaudeMd`.

**One combined change set for `src/superclaude/agents/*.md`, in this order:**
1. Tests first: the table test plus a check that bodies are byte-identical to the pre-change hash (rank 5's method).
2. `memory: project` deleted from six rf agents (rank 5 B). Lowest risk, one line each.
3. For the 20 agents with no `tools:`: one line `disallowedTools: Artifact, ArtifactComments, ArtifactData, Skill` (ranks 1 and 3 together), except `debate-orchestrator` and `merge-executor`, which get only the Artifact names.
4. Owner-gated: remove `Skill` from the `tools:` list of `rf-qa`, `rf-qa-qualitative`, `rf-analyst`, `rf-task-researcher` (zero protocol use, above). Rank 5's other tools (Agent, Team*, plan mode) are its own call.
5. Last, owner-gated: `omitClaudeMd: true` on the read-only gate agents, only after ranks 2 and 4 have landed and the rank 4 hook reads that field.
Mirror to `plugins/superclaude/agents/` once (rank 1 says a mirror exists, rank 5 says it has no rf agents), then `make sync-dev`, `make verify-sync`.

**(b) Settings.** Rank 1's key (`enableArtifact:false` or a deny) and my cap keys live in the same file but should not ship in one commit: mine has low severity (names stay, calls work), rank 1's can remove a capability the owner uses (its own register says high). Separate commits, separate keys, independent rollback; one person edits `.claude/settings.json` (it also holds the hooks block) to avoid merge conflicts: I propose the lead, taking each rank's key from its PROPOSAL. Pilot mine in an untracked `.claude/settings.local.json` first; rank 1's own pilot (`--settings` session-only) is already designed. Built-in artifact skills: see challenge 2.

**(c) rf agents versus my D list.** My earlier list kept Skill for rf-qa because of 2 calls. With the call names now known, I withdraw that: they are incidental. D now includes the rf reviewers (owner-gated step 4).

## 4. Claims I withdraw or weaken

- Withdrawn: "keep Skill for rf-qa, rf-task-researcher, quality-engineer" (all incidental harness skills).
- Weakened: my D saving 0.3 / 0.5 / 0.6 percent becomes 0.3 / 0.6 / 0.8 including the three rf reviewers, but overlaps rank 5's 0.349 and shrinks when the cap is lowered.
- Weakened: my ceiling for ours (1.85 percent) to about 1.5 percent because names stay.
- Weakened: the claim that rank 1 and 3 can both cut the "same sessions" cleanly; rank 1's carrier count (700 against 1,444) is unreconciled, so D's reach is a range too.

## 5. Revised recommendation

Same order (tests, B description rewrite, piloted cap in the project settings file, then agents), but step D now sits inside the combined agent change set above and is gated by the owner for the rf reviewers. No change to the rejection of any hiding flag.

## 6. The owner's first question

Should the settings-level savings (my listing cap now, and rank 1's Artifact switch if you choose it) apply only inside IronClaude checkouts through the tracked `.claude/settings.json`, or to every project on this host through `~/.claude/settings.json`? Project only: smaller saving, no effect on other work, reviewable in git. Every project: larger saving, changes your other projects and cannot be reviewed in this repo.
