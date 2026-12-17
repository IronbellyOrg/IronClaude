# Cross-examination by rank 2 (project CLAUDE.md), round 2

Inline, one agent, no sub-agent. Evidence below was re-checked in `scripts/s5-all.jsonl`.

## 1. Strongest honest case for each other proposal

- Rank 1: the Artifact tools are the biggest single part (3.15 percent), and a documented off-switch (`enableArtifact:false`, deny rule) is a one-line change if the owner does not need publishing.
- Rank 3: it found the listing is pinned at about 30,000 characters, so it refuses the tempting but empty "shorten descriptions" saving and offers a cap key that really lowers it.
- Rank 4: its hook change touches no rule text, fails open to today's behaviour, and removes a measured duplicate (9,379 of 10,577 subagent sessions carry two policy copies).
- Rank 5: removing `memory: project` from six rf agents saves about 4,800 tokens each with a bytes-identical body diff as proof.

## 2. My three strongest challenges

1. Rank 4 option 2 conflicts with `omitClaudeMd` (mine and rank 5's). Rank 4 skips the hook's policy copy for any agent "named in `~/.claude/agents/`", assuming it receives CLAUDE.md (its section 3, step 2). An agent with `omitClaudeMd: true` receives none, so for it the hook copy is the only copy, exactly like Explore and Plan. The skip rule must read the agent file and exclude `omitClaudeMd: true`. Without that, shipping both removes the policy from those agents silently.
2. Rank 1's reach for option B is overstated. In `s5-all.jsonl`, 1,443 custom-agent sessions carry the Artifact tools, but only 628 belong to the ten named agents without a `tools:` line (merge-executor 205, debate-orchestrator 97, technical-writer 74, system-architect 54, requirements-analyst 49, quality-engineer 47, root-cause-analyst 37, python-expert 28, backend-architect 20, refactoring-expert 17). The other about 815 are ad-hoc types (adv-r1-v1, advocate-v1, fault-finder, qual-pass-1 ...) with no file in `src/superclaude/agents/`. So B reaches the low end (about 0.2 percent), and its table's upper figure (0.45) is not reachable by editing our 20 files. Rank 5 (1,443, 0.596 percent) and rank 1 (700 to 1,444) disagree because of this; both are now reconciled.
3. Rank 5 says trimming ranks 2 and 4 "makes option E unnecessary". It does not. After my stage 2 the project file is still about 6,400 Claude tokens, plus the user file (about 3,900) and the policy import (about 1,800): a gate agent still carries about 12,000 tokens of instructions it does not use. E still saves about 0.29 percent on top of my stage 2.

## 3. Conflicts and a combined agent-frontmatter change set

Same-file edits:
- Rank 1 and rank 3 both add `disallowedTools` to the same 20 no-`tools:` agents. Two lines with the same key make invalid YAML; it must be one line. Their tests also clash (rank 1: "names all three Artifact tools"; rank 3: "Skill appears only on the list"). The test must accept a superset.
- Rank 2 E and rank 5 E are the same change on the same read-only agents (all have `tools:` lines, so no overlap with ranks 1 and 3).
- Rank 5 B touches only six rf agents (`memory:` line); rank 4 reads agent file names; rank 5's allowlist narrowing hits the same rf files.

Double counting, cannot be summed: E overlaps rank 4's hook saving (for E agents it is zero, see challenge 1) and my stage 1 and 2 (E's gain on top of C is 0.29, not 0.46). Rank 1 B, rank 3 D and rank 2 E remove different parts, so they add per session, but each bill share assumes the same whole bill, so add them only after the measurement. Rank 4 uses 0.36 percent per 1,000 tokens; I used 0.33 (2.15 over 6,521). The 10 percent difference does not change any order.

Test pins: rank 1's new agent test, rank 3's list test and rank 5's `test_agent_memory_frontmatter.py` must be one file (`tests/agents/test_agent_frontmatter_policy.py`). Existing readers of agent files (`test_tavily_tool_parity`, `test_workflow_reviser_readonly`, `tests/cli/reflect/test_reviewer_readonly_tools`, `test_issue_worker_agents`, `tests/unit/test_cli_install.py`) must pass after each step.

ONE combined change set, in this order, each step its own PR, each followed by a measurement:
1. Test file first (no behaviour change): parses frontmatter, allows `disallowedTools` as a superset, `omitClaudeMd` only on a named list, `memory:` only on two rf agents.
2. Rank 5 B (six `memory: project` deletions). Different files, byte-identical bodies, lowest risk.
3. One line per no-tools agent: `disallowedTools: Artifact, ArtifactComments, ArtifactData` (rank 1), plus `Skill` on rank 3's named zero-call list only. One edit, one review.
4. Rank 4 hook change, written to skip only when the agent file does not set `omitClaudeMd: true`.
5. `omitClaudeMd: true` (the single decision below), last, because its proof comes from a run.

## 4. What I withdraw or weaken

- My E saving of 0.46 percent counted only sessions in IronClaude checkouts (1,814). Rank 5's count is all projects (2,421 sessions across eight read-only types, all CLAUDE.md files); E's real value is the larger one. I weaken my number, not the recommendation.
- I withdraw "no hidden cap". The listing cap does not exist for CLAUDE.md (docs: size limit 4 MiB, 200-line guidance only), but there is a refill effect I did not count: removed text that agents then read back from the archive doc costs tokens on those turns. Savings fall in proportion to how often agents open `docs/developer-guide/`. Expected small (the cut content is derivable); the measurement step must include Read counts of that file.
- I weaken the stage 3 list: the three rule-judging reviewers (reflect-reviewer, troubleshoot-analyst, reuse-auditor) leave E until a seeded-defect A/B passes (rank 5's point).

## 5. Revised recommendation

Unchanged: B, then C on the project file. E changes shape: one list, one PR, decided once for ranks 2 and 5, in two tiers (Tier 1 pure lookup agents: confidence-calibrator, evidence-validator, implement-retry-adviser, audit-scanner, audit-validator; Tier 2 rule-judging reviewers after the A/B).

(a) Proof enough before E ships: (1) the docs sentence (have it); (2) one disposable run by the owner, since I must not run `claude`: define `omit-probe.md` with `omitClaudeMd: true` and a sibling without it, spawn both from one session, and read each first request in the transcripts: the `Contents of ... CLAUDE.md` blocks absent in the first, present in the second, SubagentStart hook text present in both; (3) the agent still loads, in the version in use (2.1.331); (4) for Tier 2 only, the seeded-defect A/B. Decide once for both ranks: the same list, the same PR.

(b) Duplicate rule: an ABSOLUTE RULE or test-pinned text stays in both files (skill-invocation, `.dev/tasks`, UV sentence, worktree/Orca); any other duplicate (confidence, parallel, principles, MCP table, UV command block) stays only in the user file. Neither side deletes the last copy; the project side shrinks first. About 960 characters stay duplicated on purpose. The user file's +1,070 tokens at the next install is rank 4's decision; my cuts do not depend on it.

(c) Hidden cap or refill in my numbers: no cap, one refill (above). Also unmeasured: linear bill share (cache weights UNVERIFIED).

## 6. The one question the owner must answer first

Do you accept that the read-only reviewer agents run without any CLAUDE.md file (`omitClaudeMd: true`), keeping only the hook's policy copy?
- Yes, Tier 1 only: I list five lookup agents; proof run first.
- Yes, both tiers: Tier 2 after the seeded-defect test.
- No: ranks 2, 4 and 5 drop E, losing about 0.3 to 0.5 percent of the bill, and nothing else changes.
