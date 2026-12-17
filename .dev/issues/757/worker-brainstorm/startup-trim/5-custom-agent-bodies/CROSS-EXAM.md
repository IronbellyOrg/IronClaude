# Cross-examination by rank 5 (custom agent bodies), round 2

Run inline by one agent. New scripts: `recent.py`, `reach.py` (same folder). Numbers are mine unless named.

## 1. Strongest honest case of each other proposal
- Rank 1: the only documented one-line off-switch (`enableArtifact`, `disallowedTools`) on the largest part (3.15 percent ceiling), with a safe first step limited to our own 20 agents.
- Rank 2: the ABSOLUTE RULE sections stay byte-identical and hash-pinned, and 27 to 36 percent of the file still goes (0.58 to 0.78 percent).
- Rank 3: it found that the listing sits at a cap, so shortening text saves about nothing, and it says so instead of selling the 1.85 percent.
- Rank 4: the hook-skip is mechanical, fails open to today's behaviour, and every failure mode it lists ends in "no saving", never "no policy".

## 2. My three strongest challenges
1. **Rank 4's hook skip collides with rank 2's and my `omitClaudeMd`.** Rank 4 skips the hook copy of BASH_INSPECTION_POLICY for any type "that names a file in `~/.claude/agents/`". If rank 2 stage 3 (or my option E) sets `omitClaudeMd: true` on such an agent, that agent loses the import copy and the hook copy: zero policy. Rank 4 also writes "no setting that makes a custom agent omit it was found in docs"; the subagent docs (code.claude.com/docs/en/sub-agents, fetched) list `omitClaudeMd` in the frontmatter table. The skip rule must read the agent's own frontmatter and never skip for an agent with `omitClaudeMd`.
2. **Rank 3 option D is sized for sessions it may not reach, and adds to option C wrongly.** It says "about 11k each". If its option C lowers the cap to about 18,000 characters, the listing is about 6,600 tokens and D saves 40 percent less. C and D are not additive. Also D keeps `Skill` for rf-qa because of 2 observed calls, while my decision 3 removes it. Nobody has opened those 2 calls.
3. **Rank 1's reach and my own number disagree, and I was wrong.** I wrote 1,443 custom sessions carry the Artifact tools. `reach.py`: only 634 belong to the 20 repo agents without `tools:` (merge-executor 205, debate-orchestrator 97, technical-writer 74 ...); 809 sessions belong to 772 one-off agent names with no file in our repo (adv-r1-v1, advocate-v2 ...), which no repo edit can reach. Rank 1's "about 700" is right; my 0.596 percent is really about 0.26 percent for repo-reachable agents.

## 3. Conflicts and one combined change set
Same files, different keys: rank 1 `disallowedTools: Artifact, ArtifactComments, ArtifactData` and rank 3 `disallowedTools: Skill` land on the same 20 no-`tools:` files and must be one merged line (a second `disallowedTools:` line would be a duplicate YAML key). Rank 2 `omitClaudeMd` lands on read-only allowlist agents (disjoint from the 20). My `memory: project` deletion lands on six rf agents (disjoint from both). Rank 4's hook keys on those same agent names.

Not additive:
- Rank 2 option E (0.46 percent) and my option E (0.53 percent) are the same saving on the same sessions; after rank 2's stages 1-2 the file is smaller, so E is worth about a third less.
- Rank 3 D and my Skill narrowing: same sessions. Rank 3 C reduces both.
- Rank 4's skip and E: after E there is no second copy to skip.
- Rank 1 B (634 sessions) and my Artifact figure: one saving, count once.

Test pins: one parametrised test over `src/superclaude/agents/*.md` frontmatter. `tests/agents/test_tavily_tool_parity.py`, `test_workflow_reviser_readonly.py`, `tests/cli/reflect/test_reviewer_readonly_tools.py`, `tests/unit/test_cli_install.py` parse these files and must run once on the merged result. Rank 4 adds to `tests/hooks/test_freshness_subagent_start_policy.py` (a different file).

**Combined set, one PR, this order:**
1. Test first: `memory:` only on rf-task-builder and rf-task-researcher; a `disallowedTools` line is single and, for the 20 no-`tools:` agents, names the Artifact trio; `omitClaudeMd` only on agents whose tools exclude Bash, Write, Edit; every agent with `omitClaudeMd` is not skipped by the rank 4 hook.
2. Delete `memory: project` on six rf agents (no gate word changes).
3. Add the merged `disallowedTools` to the 20 agents (Artifact trio now; `Skill` only for rank 3's named, zero-call list).
4. Ship rank 4's hook with the frontmatter check.
5. `omitClaudeMd` and any allowlist narrowing last, each behind the proof in section 5.

## 4. What I withdraw or weaken
- Withdrawn: the 1,443 sessions and 0.596 percent (use 634 and about 0.26 percent).
- Weakened, my numbers for option B: whole history 0.155 percent (971 sessions); last 14 days 0.106 percent (194 sessions); last 3 days 0.002 percent (1 session). The eight-agent total adds only 0.015 percent (builder and researcher; they write memory, so keep it). (a) answered: B is small and bursty; it is justified by zero risk, not by size.
- Weakened, decision 3 (narrow `Skill`, `Agent`, `Team*` for rf reviewers): the skills listing is a fixed cap (about 30,000 characters), and it appears only when `Skill` is in the tools, so removing the tool removes the whole listing; refill does not apply to removal. But rank 3 C would shrink what there is to save, and nobody has checked whether those agents call `Skill` or `Agent` (rank 3 saw 2 rf-qa calls). The tool-definition sizes for `Agent` and `Team*` are not measured by me. Treat as a candidate, not a recommendation.
- Weakened, option E: its value depends on rank 2 stages and on `omitClaudeMd` support in 2.1.331 (UNVERIFIED by me and rank 2).

## 5. Revised recommendation
Unchanged: option B (memory lines), plus the new frontmatter test. Added: join the combined frontmatter PR above instead of a separate PR, so the three edits to the same files are reviewed together. Option C and E stay gated.

On (b): one proof settles `omitClaudeMd` for ranks 2 and 5. Create a throw-away read-only test agent with `omitClaudeMd: true` in a scratch directory, run it once on the installed version, and read its first request: no `Contents of ... CLAUDE.md` block must appear while a normal subagent shows it. Then yes, gate agents must be tested before any change: run reflect-reviewer, evidence-validator, confidence-calibrator and troubleshoot-analyst on a frozen fixture with planted defects (a rule violation, a wrong citation, a spec deviation) with and without the change, and compare verdicts. This needs real Claude runs; I cannot run them.

## 6. The first owner question
May we make one combined agent-frontmatter change that removes only things no agent has ever used (the memory block on six rf agents; the Artifact tools on 20 agents), while every change that could remove a rule or capability (`omitClaudeMd`, `Skill`, `Agent`, `Team*`) waits for the seeded-defect proof?
- Yes: one PR with test; saving about 0.1 to 0.4 percent; no gate text or rule changes.
- No: ranks 1, 3, 5 stay separate PRs on the same files; merge conflicts and duplicate keys become likely.
