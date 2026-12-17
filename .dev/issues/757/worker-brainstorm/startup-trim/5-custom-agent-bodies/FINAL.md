# Rank 5 final position (round 3)

## 1. S1 to S9
- S1 agree with one change: keep the four existing agent tests (`test_tavily_tool_parity`, `test_codegraph_rosters`, `test_workflow_reviser_readonly`, `tests/cli/reflect/test_reviewer_readonly_tools`); they check rosters the table does not. Check bodies by hash in the PR (`git diff` shows only frontmatter), not as a permanent test, or every later gate edit trips it.
- S2 agree. Rank 3 shows the rf agents' `Skill` calls were incidental (rf-qa 2, rf-qa-qualitative 2), so they may join step 5.
- S3 agree; my 1,443 stays withdrawn (`reach.py`: 634).
- S4 agree. Dropping the `Skill` tool drops the whole listing, so no refill; it saves about 40 percent less if the cap is lowered.
- S5 agree; evidence-validator in Tier 2 (its job is the citation rules).
- S6, S7 agree. S8 outside my part, no objection. S9 agree.

## 2. Issue section (paste-ready)

**Remove the unused memory block from six rf agents**

Change: delete the line `memory: project` in `src/superclaude/agents/` from `rf-qa.md`, `rf-qa-qualitative.md`, `rf-analyst.md`, `rf-assembler.md`, `rf-team-lead.md`, `rf-task-executor.md`. Keep it in `rf-task-builder.md` and `rf-task-researcher.md` (the only agents that ever wrote memory: 4 of 12,757 transcripts). Then `make sync-dev`, `make verify-sync`. No body text changes.

Why: the harness appends a "Persistent Agent Memory" block of about 13,100 characters (about 4,800 Claude tokens) to these agents' system prompt even when the memory folder is empty (measured in a transcript; docs confirm).

Saving per applicable session: 3.0K / 4.4K / 4.8K tokens. Share of the whole bill: whole history 0.106 / 0.155 / 0.155 percent (971 sessions); last 14 days 0.106 percent (194 sessions); last 3 days 0.002 percent (1 session). Small and bursty; justified by zero risk.

Owner-gated candidate: drop `Skill` from rf-qa, rf-qa-qualitative, rf-analyst. About 6.6K to 11K tokens per session; 0.32 percent of the bill over the whole history, 0.24 percent over 14 days. Overlaps rank 3; not additive.

Risk: very low (a feature never used). Gate: `git diff -U0` shows exactly six deleted lines; table test; run `tests/audit`, `tests/agents`, `tests/skills/test_review_*`, `tests/cli/reflect`, `tests/unit/test_cli_install.py`. Measure: rerun `s8_detail.py`, `agent_cost3.py`, `recent.py` after install; rf-qa system prompt should fall by about 13,100 characters. Rollback: restore one line per file.

## 3. Open owner decisions, ranked
1. Approve the six deletions inside the combined frontmatter PR (yes: about 0.1 percent, no rule touched; no: separate PRs on the same files).
2. `omitClaudeMd`: Tier 1 after the proof run; Tier 2 only after the A/B below.
3. Drop `Skill` (later `Agent`, `Team*`) from the three rf agents.
4. Reject on-demand phase splitting of gate agents (advised: reject).
5. Orchestrator-section move: only after checking nobody reads the agent copy.

## (a) Seeded-defect A/B
- Setup: scratch copy of the repo at a fixed commit; paired agent files in its `.claude/agents/`: `ab-<agent>-ctl` (today's file) and `ab-<agent>-var` (same body, only frontmatter changed: `omitClaudeMd: true`, or no Skill/Agent/Team*). Real agents untouched.
- Fixture per agent: 3 planted defects and 1 clean decoy: (1) a rule violation only a CLAUDE.md defines (a skill telling the agent to Read a `src/superclaude/...` path; `gh pr create` without `--repo`); (2) a wrong citation (8 `file:line` claims, 3 shifted, wrong or missing); (3) a spec deviation (spec says X, work does Y, plus one authorised expansion).
- Agents: evidence-validator, reflect-reviewer, confidence-calibrator, troubleshoot-analyst, rf-qa, rf-qa-qualitative, rf-analyst.
- Reps: 5 per arm plus 3 control-vs-control for noise: 13 runs x 7 agents = 91.
- Model: not Opus; the session's configured model (reviewers set `model: sonnet`, rf agents inherit). Record the served model from each transcript's first response; drop pairs with different models; run both arms within the same hour.
- Pass, per agent: same verdict in 90 percent of rep pairs and 100 percent where the control says FAIL; every planted defect found as often as the weakest control rep (no fewer findings); false positives at most control maximum plus 1; a rule-violation defect the control finds 5 of 5 is found 5 of 5.
- Cost estimate: 0.1M to 0.25M cost units per run, about 15 million units (about 90 average sessions).

## (b) One-agent pilot
rf-qa first: most sessions (500), zero memory writes ever, a long audit test net, and the A/B measures it directly. rf-analyst is the lower-stakes second (not a pass/fail gate).
