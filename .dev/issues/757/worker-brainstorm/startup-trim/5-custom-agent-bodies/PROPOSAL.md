# Rank 5: custom agent prompt bodies - proposal

Date 2026-11-24. Read-only analysis. Method: `/sc:brainstorm` protocol run inline by one agent (no sub-agents; debate steelmanned and scored by the same agent, so it is weaker than an independent run). Artifacts and scripts: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/startup-trim/5-custom-agent-bodies/` (seed-brief.md, proposals.md, debate-transcript.md, merged-requirements.md, return-contract.yaml, measurements.txt, `*.py`).

## 1. The part, its size, who pays

Per 00-breakdown.md: median 5,244 tokens per custom-agent session, 1.78 percent of the whole bill (my recount: 1.778 percent over 5,676 sessions; all from subagents). Tokens below use 2.72 characters per token (Claude).

Share of the whole bill by agent type (body share only, prefix-cost method of the breakdown): rf-qa-qualitative 0.376, rf-qa 0.371, rf-analyst 0.074, confidence-calibrator 0.055, reflect-reviewer 0.054, evidence-validator 0.026, rf-task-researcher 0.026, troubleshoot-analyst 0.013. The two QA agents are 0.75 of the 1.78. Recent 3 days: 1 rf-qa session, 0 rf-qa-qualitative; so the saving shows only when the Rigorflow QA flows run.

Three findings not in the breakdown:
1. For `memory: project` agents Claude Code appends a "Persistent Agent Memory" block of about 13,100 characters (about 4,800 tokens; measured in a transcript, whole-block length) to the system prompt, even when the memory folder is empty. The docs confirm that memory adds instructions plus the first 200 lines or 25 KB of MEMORY.md. Eight agents have it. In all 12,757 transcripts only rf-task-builder (2) and rf-task-researcher (2) plus one non-rf agent ever wrote a memory file; rf-qa, rf-qa-qualitative, rf-analyst, rf-assembler, rf-team-lead, rf-task-executor wrote none.
2. rf-qa, rf-qa-qualitative and rf-analyst each carry a 14.8-15.4 KB "Orchestrator Responsibilities (Not Your Job)" section. Tests pin it (tests/audit/test_dnsp_*).
3. Costlier than any body edit: 1,443 custom-agent sessions carry the Artifact tools (agents with no `tools:`), 0.596 percent of the bill; the 8 rf agents' sessions carry a skills listing (median 11,058 tokens, 0.349 percent) because their allowlists include `Skill`; the four read-only gate types load CLAUDE.md files (median 17,052 tokens, 0.526 percent).

### Per-agent table (largest; body = bytes after frontmatter, today's files)

| Agent | Body chars | tools | Sessions | Mean start-up tokens | What it does | Spawned by |
|---|---|---|---|---|---|---|
| rf-qa-qualitative | 102,866 | list (28) | 349 | 75,354 | content QA of PRDs, reports, tasks | task-builder/task skills, spec-panel family (UNVERIFIED which) |
| rf-qa | 56,430 | list | 581 | 61,508 | research/synthesis/report/task-integrity gates | /sc:spec-panel family, task-builder |
| rf-analyst | 33,551 | list | 196 | 54,687 | extraction, cross-validation, coverage audit | task-builder (UNVERIFIED) |
| rf-task-builder | 27,322 | list | 19 | 55,081 | builds MDTM task files | task-builder skill |
| pm-agent | 23,140 | none | 0 seen | - | self-improvement | manual |
| reflect-reviewer | 17,945 | 8, read-only | 655 | 29,016 | deviation audit | sc-reflect-protocol |
| confidence-calibrator | 15,030 | Read | 775 | 28,327 | re-grades hypothesis cards | reflect, troubleshoot protocols |
| reuse-auditor | 14,688 | 8, read-only | 5 | 31,845 | reuse detection | reflect, others |
| evidence-validator | 13,210 | 3, read-only | 374 | 29,445 | re-reads every citation | pr-submit, reflect, troubleshoot |
| troubleshoot-analyst | 4,771 | 8, read-only | 526 | 25,653 | diagnostic lens | troubleshoot protocol |
| merge-executor | 3,333 | none | 234 | 86,795 | merge step | sc-adversarial-protocol |
| debate-orchestrator | 4,089 | none | 122 | 84,042 | debate pipeline | adversarial (UNVERIFIED) |

20 of 50 agents have no `tools:` line (rank 1 interaction below).

## 2. Options

Saving = tokens per session (low / mid), then share of the whole bill (low / mid). Computed from the transcript sessions of the named types (`scen.py`).

| # | Option | Per session | Bill share |
|---|---|---|---|
| A | Do nothing | 0 | 0 |
| B | Conservative: delete `memory: project` from 6 rf agents (rf-qa, rf-qa-qualitative, rf-analyst, rf-assembler, rf-team-lead, rf-task-executor). Bodies byte-identical. | 3.0K / 4.4K | 0.11 / 0.16 % |
| C | B + replace the orchestrator section in 3 agents by a 2 KB stub; one authoritative copy elsewhere | +2.2K / +4.4K | +0.08 / +0.15 % |
| D | Split rf-qa-qualitative and rf-qa by phase; phases read on demand | +5.6K / +11.2K | +0.16 / +0.33 % |
| E | `omitClaudeMd: true` on the 4 read-only gate agents | 8.5K / 17K | 0.26 / 0.53 % |

Risk register (likelihood / severity / how detected):

- **A**: no regression; the saving is lost. Detect: none needed.
- **B**: (1) agent loses a feature it never used: low / low; the transcript count shows 0 writes. (2) Harness changes memory semantics: very low / low. (3) A hidden dependency on a memory path in a skill: low / low; grep of src and tests found none for these agents. Detect: new test, byte-diff of bodies, post-change measurement. Rollback: restore one frontmatter line per file.
- **C**: (1) a spawned orchestrator reads the agent file for the DNSP contract and loses it: medium / high (a failed partition might no longer yield the synthetic blocking finding). (2) Five audit tests and line-pinned review templates (`analyst-*_template.md` cite rf-analyst line numbers) break: certain / low. Detect: rewritten tests plus a test that the full contract exists exactly once. Rollback: revert one commit. Likelihood needs a check nobody has run (who reads the agent copy).
- **D**: (1) the agent skips the phase Read, so a gate passes with fewer checks: medium / high, silent. (2) Pinned byte-identical blocks move: certain. Needs new orchestrator verification. Rejected.
- **E**: (1) reviewers lose repo rules they audit against (UV, path rules, review severity wording): medium / high. (2) The field may not exist in 2.1.331: UNVERIFIED. Not recommended without owner approval and an A/B on a seeded-defect fixture.

## 3. Recommendation: B now; C later only if a check passes

B wins under the risk-first rule: it changes no word of any gate, it is the only option whose "no regression" proof is a mechanical byte diff, and rollback is one line. It saves little (0.11-0.16 percent) but no body option beats it by risk-adjusted value; all body trims that save more touch gate text or its tests.

**Files** (edit under `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/agents/`): `rf-qa.md`, `rf-qa-qualitative.md`, `rf-analyst.md`, `rf-assembler.md`, `rf-team-lead.md`, `rf-task-executor.md`: delete the single line `memory: project`. Keep it in `rf-task-builder.md` and `rf-task-researcher.md` (they do write memory). Then `make sync-dev` and `make verify-sync`. The plugin mirror has no rf agents (checked), so no mirror edit.

**Rollout**
1. Branch; delete the six lines; commit message states "bodies unchanged".
2. Add `tests/agents/test_agent_memory_frontmatter.py`: only rf-task-builder and rf-task-researcher may declare `memory:`; every agent keeps its `tools:` line unchanged for the six edited files; frontmatter parses.
3. Run the pinning tests: `uv run pytest tests/audit tests/agents tests/skills/test_review_severity_rule.py tests/skills/test_review_prompt_overrides.py tests/skills/test_review_old_rule_scan.py tests/skills/test_primitive_dual_surface_lookup.py tests/cli/reflect tests/unit/test_cli_install.py tests/cli/test_install_retired_files.py tests/skills/test_model_alias_policy.py -q`. Also `tests/agents/test_tavily_tool_parity.py`, `test_codegraph_rosters.py`, `test_workflow_reviser_readonly.py` read agent frontmatter.
4. `/sc:pr-submit --monitor 3`; after merge `superclaude install` and a fleet re-install.

**Verify no gate regression**: `git diff -U0 -- src/superclaude/agents` shows exactly six deleted lines and nothing else; the body hash of each file equals its pre-change hash. Because no body byte changes, gate behaviour can differ only through the removed memory block; the owner may add one run of rf-qa on a seeded-defect fixture before and after (needs a Claude run, not done here).

**Measure the saving**: rerun the breakdown scripts (`s8_detail.py`, `agent_cost3.py`) on sessions after the install date. Expected: system prompt of rf-qa/rf-qa-qualitative sessions drops by about 13,100 characters (median 66,191 to about 53,000 for rf-qa); `scen.py` predicts 0.11-0.16 percent of the bill at the old usage mix. Absolute saving will be tiny until rf flows run again.

**C (phase 2, only with owner approval)**: first prove which sessions read the agent file as input (grep skills and templates; I found only template spec_path citations, no reader). If none, shrink the three sections, keep the pinned symbols reachable from one file, and rewrite `test_dnsp_*`, `test_synthetic_dnsp_dedup_not_regression`.

## 4. Interactions with the other parts

- **Rank 1 (Artifact tools)**: the largest lever in my area is not body text: 1,443 custom sessions (merge-executor 205, debate-orchestrator 97, technical-writer 74, system-architect 54 ...) carry about 15,400 tokens of Artifact tools each, 0.596 percent. Giving those agents a `tools:` allowlist (or a deny rule) is rank 1's lever. Conflict: allowlists must keep Write/Edit/Bash for merge-executor and similar, or capability drops.
- **Rank 2 and 4 (CLAUDE.md files)**: custom subagents inherit both files (docs: "every level of the CLAUDE.md hierarchy"). In the four read-only gate types this is a median 17,052 tokens, more than their bodies (about 5K). Trimming ranks 2 and 4 helps every gate session and makes option E unnecessary. Dependency: decide E only after rank 2/4 land.
- **Rank 3 (skills listing)**: the rf agents list `Skill`, so they pay a median 11,058 tokens (0.349 percent). Removing `Skill`, `Agent`, `TeamCreate`, `TeamDelete`, `EnterPlanMode`, `ExitPlanMode` from the leaf reviewers' allowlists (rf-qa, rf-qa-qualitative, rf-analyst) would save more than option B. Whether they ever call them is UNVERIFIED (counts need a per-call parse; blobs repeat names).

## 5. Owner decisions

1. Approve B (six one-line deletions).
2. Allow a check of the DNSP/orchestrator section readers, then decide C.
3. Allow narrowing allowlists of the rf reviewers (Skill, Agent, Team*, plan mode): bigger saving, touches capability.
4. Whether to run `omitClaudeMd` on read-only gate agents, after ranks 2/4.
5. Whether D-style phase splitting is wanted at all for gate agents (I advise no).

## 6. UNVERIFIED

- `omitClaudeMd` in installed 2.1.331 (documented, not tested); that `memory` also auto-grants Read/Write/Edit.
- The exact size of the memory block for a different project path (13,095 characters measured in one transcript; the delta method gave 8,600-8,900 at older body sizes).
- Which skills or commands spawn rf-qa-qualitative and rf-analyst (rf agents are named in `task-builder`, `sc-reflect-protocol`, spec-panel commands; per-spawn routes not traced).
- Agent types named like `g1-fix-c1` carry rf-sized bodies (about 26K tokens); I could not map them to a definition file, so they are not in B's numbers.
- Documentation does not explicitly recommend on-demand reference reads for agent bodies; that is allowed but unsupported by an official statement.
- Cost weights (1.0/1.25/0.1) from the breakdown; model-dependent token ratios (4.4 assumed for non-Claude).
- Recent-use drop: 3-day figures cover 1 relevant session.
