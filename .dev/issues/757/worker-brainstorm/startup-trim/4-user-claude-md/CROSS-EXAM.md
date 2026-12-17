# Cross-examination by rank 4 (user CLAUDE.md and the doubled Bash policy)

## 1. Strongest honest case

- Rank 1: one documented switch (`enableArtifact: false`, 16,219 tokens, up to 3.15 percent) is the biggest single saving, and its first step cannot remove anything in use.
- Rank 2: the ABSOLUTE RULE blocks and the worktree rule stay byte-identical (hash-pinned) while 36 percent of the file goes.
- Rank 3: the listing is pinned at a cap near 30,000 characters, so rewriting text saves nothing; only a lower cap or fewer carriers pays.
- Rank 5: deleting `memory: project` from six agents changes no gate wording, is provable by byte diff, and removes a 13,100-character block never used.

## 2. My three strongest challenges

1. Ranks 2 (stage 3) and 5 (option E), `omitClaudeMd` on read-only gate agents. Rank 5's table says evidence-validator "re-reads every citation"; the citation (freshness) rules and the policy import live in the user file. Dropping both removes the guard from the agents doing citation work, on a field neither could verify (rank 2 section 6, rank 5 section 6). Rank 5 says decide E after ranks 2 and 4 land; rank 2 lists it as stage 3 anyway. They need one decision.
2. Rank 3: option C's mid saving (4.4k) assumes every session, but its step 2 puts the keys in the tracked project settings, which reach IronClaude checkouts only, and it admits subagent reach is UNVERIFIED. The rf agents pay an 11,058-token listing (rank 5 section 1) yet sit in neither rank 3's list nor an owned plan.
3. Rank 1: reach is unreconciled (about 700 sessions from `.meta.json` against 1,443 in rank 5), and 4,328 carrying subagents are general-purpose, which option B cannot touch. B is 0.2 to 0.45 percent; the real saving (C, D, E) waits on an owner decision and an unrun test. Its test "every agent without `tools:` denies the three tools" collides with rank 3's `Skill` line in the same files.

## 3. Conflicts and one combined change set

Disjoint file sets:
- Set X, the 20 agents with no `tools:` line: ranks 1 and 3 both add `disallowedTools`. Write one line: `disallowedTools: Skill, Artifact, ArtifactComments, ArtifactData`, keeping `Skill` for the agents rank 3 names (debate-orchestrator, quality-engineer, rf-task-researcher and similar).
- Set Y, read-only allowlist agents (confidence-calibrator, evidence-validator, reflect-reviewer, troubleshoot-analyst, audit-*): ranks 2 and 5 want `omitClaudeMd: true`.
- Set Z, rf agents: rank 5 deletes `memory: project` and may narrow allowlists.
- My hook reads Sets X and Y.

Double counting: Artifact, Skill, memory and CLAUDE.md tokens differ and add as tokens, but every bill share is measured on the same subagent population and cannot be summed. Rank 2's E and my option 2 overlap: a session without CLAUDE.md saves no policy copy.

Test pins: one shared frontmatter test accepting all four fields by file class; `tests/unit/test_cli_install.py` and `tests/agents/*` read every agent file; each change ships with its own test.

Safe order:
0. Shared frontmatter test and baseline measurement.
1. Rank 5: delete six `memory` lines.
2. Ranks 1 and 3: Set X combined line, after one test subagent's first request shows the tools gone.
3. My hook (below), rank 2 stages 1 and 2, my option 3.
4. Owner-gated: `omitClaudeMd` on Set Y, last, because it depends on step 3 being installed.

## 4. What I withdraw or weaken

- Withdrawn: "skip when the type names an installed agent file" as the whole test; it is wrong for an agent with `omitClaudeMd`.
- Weakened: option 2 falls from 0.3 to about 0.25 percent if E reaches its 1,814 sessions.
- Weakened: "no interaction with ranks 1 and 3". All share one release path (Coder template) and agent files.

## 5. Revised recommendation

Option 2 need not wait, because the fix fails safe. The hook reads `~/.claude/agents/<agent_type>.md` and skips its copy only when the type is general-purpose or an installed agent whose frontmatter has no `omitClaudeMd`, is not Explore or Plan, the user file still has the exact import line, and the policy file is readable. Any doubt injects the full copy; if the field is ignored the worst case is today's duplicate. Add tests: `omitClaudeMd: true` gets the full copy; its absence is skipped. Options 3 and 4 unchanged.
Duplicate rule (rank 2's question): a rule for every project lives only in the user file; a rule about this repository only in the project file; the ABSOLUTE RULEs, `.dev/tasks` and `/sc:` skill rules stay in both, each copy test-pinned. Rank 2 may drop its UV, confidence, parallel and token-efficiency copies; I keep mine.

Install growth (+1,070 tokens) is a separate gate: trim the codegraph paragraph (option 3) before the next install; do not hold the install for the routing-table cells (option 4), which need the owner. The hard-limit paragraph stays whole.

## 6. First question for the owner

Should read-only reviewer subagents run without your CLAUDE.md files at all (`omitClaudeMd`)?
- Yes: ranks 2 and 5 save about 0.3 to 0.5 percent; the hook keeps its policy copy for them; they lose the freshness rules.
- No: they keep both files, my hook skips only the duplicate, and ranks 2 and 5 drop stage 3 and option E.
