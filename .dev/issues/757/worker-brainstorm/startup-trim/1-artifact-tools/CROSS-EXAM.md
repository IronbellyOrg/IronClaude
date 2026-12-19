# Cross-examination, rank 1 (Artifact tools), round 2

Run by one agent, inline. Read: proposals 2, 3, 4, 5. One new measurement: agent types in all subagent `.meta.json` files (sizes only).

## 1. Strongest honest case of each other proposal
- **Rank 2 (project CLAUDE.md):** it protects every ABSOLUTE RULE with section hashes and still cuts 36 percent of the file (0.78 percent of the bill) in two staged, revertable steps.
- **Rank 3 (skills listing):** it found that the listing is pinned at a cap (about 30,000 characters), so shortening our text saves nothing; only a lower cap or fewer carriers pays, and it measured that 3.1 percent of subagent sessions ever call Skill.
- **Rank 4 (user CLAUDE.md):** a hook-only change, defaulting to today's behaviour on any doubt, removes the duplicate Bash policy copy that about 89 percent of subagents carry (0.3 percent of the bill).
- **Rank 5 (agent bodies):** it deletes one line (`memory: project`) from six files, proves "no gate text changed" by byte diff, and it is the only proposal whose regression proof is mechanical.

## 2. My three strongest challenges

1. **Ranks 2 and 4 collide and the collision removes a guard.** Rank 4 skips the SubagentStart policy copy when `agent_type` "names a file in ~/.claude/agents/" because such agents receive CLAUDE.md (and its import). Rank 2 stage 3 and rank 5 option E set `omitClaudeMd: true` on exactly those agents (confidence-calibrator, evidence-validator, reflect-reviewer and others). An agent with both changes gets no import and no hook copy: the Bash inspection policy disappears silently. Fix: rank 4's skip must also require that the agent file does not set `omitClaudeMd`, with a test for it. The same two proposals also count one lever twice: rank 2 E (0.46 percent) and rank 5 E (0.26 to 0.53 percent) are the same `omitClaudeMd` on the same four to ten agents.
2. **Rank 2 uses "no Bash, Write or Edit" as the safety test for `omitClaudeMd`.** Rank 2's own text says reflect-reviewer may audit against the no-hardcoded-path rule. A read-only agent that loses a rule produces a gate verdict that silently misses a finding. Evidence: rank 2 section 2 risk E (medium / medium) and rank 5 risk E (medium / high). Neither lever is verified in 2.1.331. Under the risk-first rule it stays owner-gated, behind an A/B on a seeded-defect fixture, as rank 5 says.
3. **Rank 5 attributes 1,443 custom-agent sessions to "agents with no `tools:`". That is wrong.** My count below shows only 711 sessions belong to our 14 no-allowlist agents that have run; about 730 belong to ad-hoc agent names (`adv-r1-v1`, `probe3`, `fault-finder` ...) that have no file of ours. Its suggestion to give merge-executor a `tools:` allowlist is also the riskier form: the docs describe `disallowedTools` as removing only the named tools from the inherited set, so Write, Edit, Bash and MCP tools stay.

Rank 3 deserves one more point: its D (`disallowedTools: Skill`) rests on the same unverified claim as my B (that `disallowedTools` removes the definition or listing from a subagent request), and its zero-call evidence for small agents (system-architect 59 sessions, technical-writer 74) is thin. One live test answers both.

## 3. Conflicts, double counting, one combined change set

**Same files.** Agent frontmatter is touched by rank 1 (`disallowedTools` for Artifact), rank 3 (`disallowedTools: Skill`), rank 2 (`omitClaudeMd`), rank 4 (a hook that reads agent files) and rank 5 (`memory:` lines in rf files, which have allowlists, so they do not overlap mine). The `plugins/superclaude/agents/` mirror also needs the same edits.

**Do not sum.** Rank 2 E and rank 5 E are one lever. Rank 2 stage 1 and rank 4 remove duplicated rules from two files. Rank 3 D is smaller if C lowers the cap. Ranks 1 and 3 hit different parts of the same sessions, so those two do add, but their per-session figures must be re-measured together on the same agent types.

**One combined frontmatter change set (safe order):**
1. PR 1, tests only: a single table-driven test, `tests/agents/test_agent_frontmatter_policy.py`, holding the expected `disallowedTools`, `omitClaudeMd` and `memory` value for every agent. All four proposals fill that table, so no two tests contradict.
2. PR 2: rank 5's six `memory:` deletions (disjoint files, byte-identical bodies).
3. PR 3: rank 1's line `disallowedTools: Artifact, ArtifactComments, ArtifactData` on the 20 files.
4. After one shared live test (a subagent's first request shows both the tools and the skills listing gone): rank 3 extends the same line to `Skill, Artifact, ArtifactComments, ArtifactData` on its named list only.
5. Rank 4's hook change, with the `omitClaudeMd` guard from challenge 1, before step 6.
6. Rank 2 and 5 `omitClaudeMd`, last, only with owner approval and the seeded-defect A/B.

## 4. What I withdraw or weaken

- **Withdrawn:** my B high estimate of 0.45 percent of the bill and the use of 1,444 as its reach. Reconciliation: breakdown 1,444 and rank 5's 1,443 both count sessions that carry the tools with a custom agent type, including about 730 ad-hoc names. My 711 counts `.meta.json` sessions of our 14 no-allowlist agents that ran (merge-executor 239, debate-orchestrator 122, technical-writer 74, system-architect 59, requirements-analyst 54, quality-engineer 51, root-cause-analyst 39, python-expert 28, backend-architect 20, refactoring-expert 17, others 9); rank 5's 205 for merge-executor against my 239 shows usable-session filtering. B's reach is about 700 of 5,167 carriers, so **B saves 0.15 to 0.22 percent of the bill** (1.62 times 711/5,167 is 0.22), not 0.3 to 0.45.
- **Weakened:** option C's low case stays an assumption until the live test.
- **Added fact:** the 8 calls ever made are a list I can extract (date and project, no content) to show who publishes. I have not done it.

## 5. Revised recommendation

B stays step 1 because it is the only risk-free move, but it is now clearly the small one. **What B can and cannot save:** B reaches about 711 sessions (0.22 percent). It cannot reach the 3,723 general-purpose carriers (72 percent of subagent carriers, about 1.17 percent of the bill), the ad-hoc agents (about 0.23 percent) or any main session (1.53 percent): about 2.9 of the 3.15 percent are out of its reach. Only a user, project or launcher-level switch reaches them.

**Is a user-level switch consistent with the risk-first rule?** Conditionally yes. It removes no guard, permission or verification step; it removes a capability, with immediate detection (the assistant says it cannot publish) and a one-step rollback (delete the key or use the `/config` Artifacts row). It is not consistent if the owner publishes from person-started sessions without a cheap way back. Evidence that would make it safe: (1) the owner's answer below; (2) the list of the 8 historical calls showing who and where; (3) a disposable interactive session started with `claude --settings '{"enableArtifact":false}'` showing all three definitions absent from its first request and from a spawned general-purpose subagent's; (4) a second session without the flag showing they return; (5) a measured drop of about 16,000 tokens.

## 6. The one question the owner must answer first

Do you publish pages from person-started sessions on this host, and if so is it acceptable that publishing is off by default and you switch it on with one step (`/config`, Artifacts row) when you need it? Yes: I ask for the live test and then recommend the user-level switch (up to 3.15 percent). No: I keep B only (0.22 percent) and propose the launcher-scoped variable for worker sessions instead.
