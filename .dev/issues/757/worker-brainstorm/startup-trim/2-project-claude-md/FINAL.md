# FINAL, rank 2 (project CLAUDE.md)

Inline, one agent. Savings from `UNION-SAVINGS.md` (same folder, rerunnable script).

## 1. S1 to S9

- S1 Agree. My `omitClaudeMd` list becomes rows in the table; the hash pin on bodies is also how I pin my five rule sections.
- S2 Agree, one change. Step 3 mixes a zero-risk part (Artifact trio, 634 sessions, 0.24 percent) with an unverified one (Skill, 291 sessions, 0.07 percent; rests on `disallowedTools` removing the listing). Ship the Artifact line first, add Skill after one live first-request check.
- S3 Agree. The script reaches 634 sessions and 0.24 percent standalone.
- S4 Agree. Cap pilot in IronClaude checkouts only: 0.72 percent; all projects: 1.07. Cap plus Skill removal lose 0.02. Cap model UNVERIFIED.
- S5 Agree, evidence-validator in Tier 2. Tier 1: 805 sessions, 0.14 percent; Tier 2: 1,469 sessions, 0.29 percent.
- S6 Agree. Only the worktree rule is test-pinned today; my PR 1 adds the pins for the other ABSOLUTE RULES.
- S7 Agree. My file is not a settings file; no conflict.
- S8 Agree, with a number: an untrimmed install adds 0.39 percent of cost; option 3 gives back 0.08. Net against today the SAFE set is 1.99 percent, not 2.38.
- S9 Agree. Standalone sums 6.51 percent; sequential 5.99.

## 2. Issue section (paste-ready)

**Trim the project CLAUDE.md in two stages, rules untouched.**
What: root `CLAUDE.md`, 27,339 characters, is loaded whole in 8,450 sessions (1,007 main, 7,443 subagent).
PR 1 (tests only): `tests/core/test_project_claude_md_absolute_rules.py` pins the five ABSOLUTE RULE sections and the worktree section by sha256, plus key phrases (`--repo IronbellyOrg/IronClaude`, `git add -f`, `--agent claude`, `/sc:pr-submit --monitor 3`) and a size ratchet. `tests/core/test_claude_md_worktree_rule.py` stays unchanged.
PR 2 (stage 1, 7,400 characters): delete Core Architecture, Testing with PM Agent, Core Development Principles, MCP Server Integration, Development & Installation, Package Information, the "Required Commands" block, the plugin-system note; append them verbatim under "Moved from CLAUDE.md" in `docs/developer-guide/technical-architecture.md`; add one pointer line.
PR 3 (stage 2, 2,500 more): condense Project Structure, Development Workflow, Plugin Override to essentials.
Saving (both stages, 36 percent of the file): per reached session 2,158 / 3,510 / 3,652 tokens (p10 / median / p90); fleet mean 2,360; **0.78 percent of the whole bill** (stage 1 alone 0.58). In the SAFE set (2.38 percent) it is the largest single lever.
Risk: low. No rule text changes; removed content is archived and derivable. Gate: the hash test must pass; `uv run pytest tests/core tests/skills -q`; `make verify-sync`; archive-contains-removed-text check.
Measure: rerun `s5_measure.py` and `s8_detail.py` after merge; the project file median should fall from 27,270 to about 20,000 (stage 1) and 17,400 (stage 2); watch Reads of the archive doc.
Regression: counts of `git add -f` on `.claude`, `gh pr create` without `--repo`, `git worktree add`, `orca worktree create` without `--agent`, hardcoded `src/superclaude` paths in transcripts must not rise.
Rollback: revert the commit; nothing else depends on it.
Out of scope here: `omitClaudeMd` (shared decision, 0.43 percent), nested CLAUDE.md for rules (rejected), rewriting rule prose (rejected).

## 3. Open owner decisions, ranked

1. `omitClaudeMd` on the read-only reviewers, in two tiers (0.14 and 0.29 percent), after a proof run of one probe agent and a seeded-defect A/B for tier 2.
2. Is the `integration` branch workflow in Git Workflow still real? The PR rule bases on `master`. If not, stage 1 deletes the 560 characters; if yes, the PR rule needs the fix instead.
3. Is the Orca project-id paragraph (dated 2026-11-02, "source unverified") still true? I keep it until an agent runs `orca worktree current --json` and you confirm.
4. May removed text go to `docs/developer-guide/technical-architecture.md` as the archive?
5. Rewriting ABSOLUTE RULE prose stays rejected unless you read every sentence.
