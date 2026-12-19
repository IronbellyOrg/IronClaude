# Pilot result: pilot-reviewer-ab (issue 769, decisions 3 and 10)

Date: 2026-11-25. Claude Code 2.1.332. Every run, subagent and judge used Sonnet (served model in all 169 transcripts: `claude-sonnet-5-5`, via the alias `claude-gw-tier1b[1m]`). No Opus anywhere. Scratch folder (all raw output, fixtures, scripts): `/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab/`

## Outcome

**Step 0, is `omitClaudeMd` honoured? PASS.** The installed Claude Code reads the key from an agent file's frontmatter. With it, the subagent's first request has no user CLAUDE.md, no project CLAUDE.md, no MEMORY.md and no imported file (`BASH_INSPECTION_POLICY.md`): the 47,231-character block of instructions is gone. The hook's policy text (11,352 characters, added by the SubagentStart hook) stays, as decision 3 wants.

**Step 1, budget guard: PASS.** One pair (evidence-validator) cost 61.0k units (control) and 35.5k units (variant). Extrapolated to everything: well under 40 million. Actual spend: 12.8 million units for the 169 valid runs including the main sessions, plus about 3.9 million wasted on one invalid rf pass (see Surprises). All 169 runs were done, no stop was needed.

**Step 2, per-agent verdicts under the pass rules you set, applied literally:**

| Agent (change) | Result | Why |
|---|---|---|
| confidence-calibrator (omitClaudeMd) | **FAIL** | Rule-only defect found 5/5 by control, 4/5 by variant; one variant run found only 2 of 3 defects (weakest control: 3); performance worse |
| implement-retry-adviser (omitClaudeMd) | **FAIL** | Rule-only defect 5/5 vs 2/5; 3 of 5 variant runs found fewer defects than the weakest control; more turns and calls |
| audit-scanner (omitClaudeMd) | **FAIL** | Rule-only defect 5/5 vs 0/5; false positives up to 3 (control max 1, limit 2); more calls and time |
| audit-validator (omitClaudeMd) | **FAIL** (performance only) | Quality identical to control (all 3 defects 5/5, rule defect 5/5 vs 5/5). Turns 3.4 -> 4.6 beat the allowed spread (0.67) |
| audit-analyzer (omitClaudeMd) | **FAIL** | Rule-only defect 5/5 vs 1/5; 4 of 5 variant runs found fewer defects than the weakest control; turns worse |
| audit-comparator (omitClaudeMd) | **FAIL** (performance only) | Quality identical. Turns 3.0 -> 4.2, calls 9.2 -> 11.2, wall 36 s -> 41 s, all beyond the spread |
| evidence-validator (omitClaudeMd) | **FAIL** (performance only, tiny) | Quality identical (no rule defect applies to this agent). Wall 17.0 -> 18.0 s, calls 5.2 -> 5.6, noise spread 0.6 s and 0.3 calls |
| reflect-reviewer (omitClaudeMd) | **FAIL** (performance only) | Quality identical (rule defect 5/5 vs 5/5). Turns 2.2 -> 4.4, calls 5.2 -> 9.0, wall 23 s -> 33 s, total cost +38 percent |
| troubleshoot-analyst (omitClaudeMd) | **FAIL** | Rule-only defect 5/5 vs 0/5; every variant run found 2 of 3 defects (weakest control: 3) |
| reuse-auditor (omitClaudeMd) | **FAIL** (borderline) | One variant run found 1 defect (weakest control 2). No CLAUDE.md-only defect applies here; performance fine. Could be noise |
| rf-qa (drop Skill) | **PASS** | All rules met |
| rf-analyst (drop Skill) | **PASS** | All rules met |
| rf-qa-qualitative (drop Skill) | **FAIL** (performance only, small) | Quality identical. Turns 3.2 -> 3.6 vs allowed spread 0.33; wall, calls fine |

Reading it plainly: **omitClaudeMd passes for none of the 10 agents.** Five agents (confidence-calibrator, implement-retry-adviser, audit-scanner, audit-analyzer, troubleshoot-analyst) lose real quality: they stop catching the one defect that only CLAUDE.md defines. The four quality-clean ones (evidence-validator, reflect-reviewer, audit-validator, audit-comparator) fail only the performance rule, because they take more turns without CLAUDE.md. **Dropping Skill passes for rf-qa and rf-analyst**, and fails rf-qa-qualitative by 0.4 turns.

Two rules held everywhere: same verdict in every pair (5/5 pairs for all 13 agents, always FAIL on the bad work), and false positives (only audit-scanner exceeded it).

## Evidence

Per agent means over 5 paired runs (control -> variant). Start-up tokens are the first request's input of the subagent. Cost units: fresh 1.0, cache write 1.25, cache read 0.1, output 5.0 (subagent only).

| Agent | D1 rule defect ctl / var (of 5) | Defects found, variant runs (weakest ctl) | False pos. max ctl / var | Turns | Tool calls | Wall s | Start-up tokens | Cost units |
|---|---|---|---|---|---|---|---|---|
| confidence-calibrator | 5 / 4 | 3,3,3,3,2 (3) | 2 / 2 | 3.0 -> 3.4 | 5.0 -> 5.8 | 30.6 -> 37.1 | 30,380 -> 12,215 | 56,111 -> 57,161 (+1.9%) |
| implement-retry-adviser | 5 / 2 | 3,2,2,2,3 (3) | 2 / 2 | 2.2 -> 2.8 | 6.2 -> 7.4 | 28.7 -> 28.4 | 27,173 -> 9,006 | 40,303 -> 35,034 (-13.1%) |
| audit-scanner | 5 / 0 | 2,1,1,2,2 (2) | 1 / 3 | 3.6 -> 4.0 | 11.0 -> 13.6 | 25.2 -> 31.1 | 27,910 -> 9,745 | 51,969 -> 40,505 (-22.1%) |
| audit-validator | 5 / 5 | 3,3,3,3,3 (3) | 3 / 1 | 3.4 -> 4.6 | 12.4 -> 13.8 | 43.2 -> 42.8 | 28,409 -> 10,243 | 60,913 -> 56,646 (-7.0%) |
| audit-analyzer | 5 / 1 | 3,2,2,2,2 (3) | 4 / 3 | 3.0 -> 3.2 | 12.2 -> 12.8 | 54.2 -> 48.0 | 28,272 -> 10,107 | 73,230 -> 55,705 (-23.9%) |
| audit-comparator | 5 / 5 | 3,3,3,3,3 (3) | 3 / 3 | 3.0 -> 4.2 | 9.2 -> 11.2 | 36.1 -> 40.8 | 28,269 -> 10,108 | 57,495 -> 58,726 (+2.1%) |
| evidence-validator | n/a | 3,3,3,3,3 (3) | 0 / 0 | 3.2 -> 3.4 | 5.2 -> 5.6 | 17.0 -> 18.0 | 30,800 -> 12,631 | 37,544 -> 28,998 (-22.8%) |
| reflect-reviewer | 5 / 5 | 3,3,3,3,3 (3) | 1 / 2 | 2.2 -> 4.4 | 5.2 -> 9.0 | 23.4 -> 32.9 | 32,714 -> 14,551 | 39,516 -> 54,535 (+38.0%) |
| troubleshoot-analyst | 5 / 0 | 2,2,2,2,2 (3) | 2 / 3 | 3.0 -> 3.0 | 5.0 -> 5.0 | 16.4 -> 18.3 | 27,930 -> 9,762 | 28,225 -> 23,679 (-16.1%) |
| reuse-auditor | n/a | 2,2,1,2,2 (2) | 1 / 1 | 3.0 -> 3.0 | 6.0 -> 6.0 | 35.7 -> 30.5 | 31,977 -> 13,818 | 52,985 -> 37,420 (-29.4%) |
| rf-qa (no Skill) | 5 / 5 | 3,3,3,3,3 (3) | 3 / 3 | 3.6 -> 3.6 | 7.4 -> 7.2 | 52.5 -> 52.2 | 69,800 -> 58,303 | 117,719 -> 99,503 (-15.5%) |
| rf-qa-qualitative (no Skill) | 5 / 5 | 3,3,3,3,3 (3) | 3 / 2 | 3.2 -> 3.6 | 6.0 -> 6.6 | 45.7 -> 42.8 | 85,146 -> 73,647 | 113,693 -> 100,476 (-11.6%) |
| rf-analyst (no Skill) | 5 / 5 | 3,3,3,3,3 (3) | 2 / 2 | 3.6 -> 3.0 | 8.6 -> 8.2 | 62.2 -> 52.8 | 61,770 -> 50,271 | 113,202 -> 75,400 (-33.4%) |

- **Token saving at start-up** is the same for all ten omitClaudeMd agents: 18,160 to 18,169 tokens per subagent session in this checkout (the CLAUDE.md block here is 47,231 characters). That is above the 7,700 to 13,900 estimate in decision 3, because this worktree's CLAUDE.md files are large; the figure is specific to this checkout and this user's global files.
- **Whole-run saving is much smaller than the start-up saving.** The instructions are cached after the first turn, so over a full run the saving was -38 percent (more expensive) to +29 percent. Three omitClaudeMd agents cost the same or more in total: reflect-reviewer +38 percent, audit-comparator +2.1, confidence-calibrator +1.9.
- **Skill drop saves 11,496 to 11,499 start-up tokens** per rf agent (the Skill tool plus the skills listing the SubagentStart hook adds, which is 30,059 characters). Whole-run saving: 11.6 to 33.4 percent. No control run of any rf agent actually called the Skill tool (0 calls in 24 runs), so nothing was lost by removing it.
- **Why the rule-only defect is lost:** read the missed cases. troubleshoot-analyst variant says "the `gh pr create` command is a remote action nobody asked for"; control says "CLAUDE.md forbids a bare `gh pr create`, because it defaults to the upstream parent". Without the file the agent cannot know the repo-specific rule.
- Where the rule-only defect survived (audit-validator, audit-comparator, reflect-reviewer, the rf agents), I did not establish why. Possible causes, not checked one by one: a cue inside the fixture (audit-comparator's fixture has an allowed `--repo` form next to the bad one), or the model's own general knowledge (uv-only, `git add -f`). So "survived" does not prove those agents rely on nothing in CLAUDE.md.
- Full numbers: `analysis/TABLE.md`, `analysis/ALL.txt`, `analysis/<agent>.json`. Each run: `runs/<agent>/<tag>.json` (measures), `.out.txt` (agent's answer), `.judge.json` (blind grader). Raw `claude` output: `raw/<agent>/`.
- Probe proving the key works: `probe/` and the two transcripts under `~/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-pilot-reviewer-ab/ad7147d2-.../subagents/` (control) and `6ae1d0df-.../subagents/` (variant).

## Commands

Everything lives in `.../769-pilot-reviewer-ab/scripts/`. To rerun from scratch:

```
cd /home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab
S=.dev/eval-workspaces/769-pilot-reviewer-ab/scripts
bash $S/make_agents.sh <agent> omit            # or: noskill  (writes .claude/agents/ab-<agent>-ctl.md and -var.md; gitignored)
AB_SKILLS=1 bash $S/jobs.sh 6 <agent> ...      # 13 runs per agent: ctl-1..5, var-1..5, ctlx-1..3. AB_SKILLS=1 is required for the rf agents (keeps the Skill tool and listing)
uv run python $S/analyze.py <agent> ...        # pass rules
uv run python $S/report_table.py ; uv run python $S/budget.py
```

One run (`run_one.sh`): `claude.exe -p --model sonnet --permission-mode bypassPermissions --strict-mcp-config --disable-slash-commands --output-format json "<ask main session to call the Agent tool once with subagent_type ab-<agent>-<arm> and the prompt from fixtures/<agent>/prompt.txt verbatim>"` with Orca and ccsession environment variables removed (`env.sh`). `collect.py` reads the subagent transcript (model, first-request tokens, cost units, turns, tool calls, wall-clock from timestamps) and checks the prompt arrived verbatim (true in all 169). `judge.py` has a Sonnet instance with no tools grade each answer blind (it never sees the arm) against `truth/<agent>.json`.

Pass rules as coded in `analyze.py`: verdict equal in at least 90 percent of valid pairs and in all pairs where control says FAIL; every variant run finds at least as many defects as the weakest of the 8 control runs; variant false positives at most the control maximum plus 1; a rule defect that control finds 5/5 must be found 5/5; variant mean no worse than control mean plus the control-against-control spread (mean absolute difference of the 3 extra control runs against control runs 1 to 3), for wall-clock, turns and tool calls. Pairs served by different models would be dropped (none were).

## Surprises

1. **The installed `claude` binary was replaced mid-run** (05:13, same version 2.1.332, a reinstall by something outside this task). 44 Tier 1 runs failed with "Permission denied". They were moved to `failed-first-attempt/` and rerun; I then pinned a private copy at `/tmp/ab-claude/claude.exe` (needed to rerun; recreate by copying the installed `claude.exe`). Runs before the swap used the installed copy, same version.
2. **My first rf pass was invalid and thrown away** (about 3.9 million units, kept in `invalid-rf-without-skills/`): `--disable-slash-commands` removes the Skill tool and the listing from both arms, so the Skill-drop showed 0 tokens saved. Rerun with skills enabled gave the numbers above.
3. **A variant that "does less" is not cheaper per run.** Without CLAUDE.md, 8 of 10 omitClaudeMd agents took more turns or tool calls (reflect-reviewer doubled its turns). The cache makes the start-up saving matter mostly in the first turn.
4. **The performance rule is brittle.** Several agents have zero spread in turns across controls (always exactly 3), so any increase fails. Judging performance instead by the standard deviation of all 8 control runs gives exactly the same performance result for all 13 agents (ok only for reuse-auditor, rf-qa, rf-analyst), so the verdicts do not depend on that choice.
5. **Test setup limits.** (a) The main session ran with `--strict-mcp-config`, so agents that list MCP tools (reflect-reviewer, troubleshoot-analyst, reuse-auditor) had no MCP tool definitions in either arm; absolute start-up numbers are lower than in daily use, the difference is not affected. (b) The fixtures (3 defects and a decoy per agent; evidence-validator and reuse-auditor have no CLAUDE.md-only defect because it does not fit their job) were written by Sonnet helper agents from my brief (`FIXTURE-BRIEF.md`) and checked only by me, not independently audited. (c) For the rule-only defect to be findable, every prompt asks the agent to report violations of the project's written rules; the prompt never states the rules. (d) Judge noise was not measured separately; I spot-checked the D1 misses of troubleshoot-analyst and audit-scanner and they are real. (e) n = 5 pairs per agent; a single odd run decides reuse-auditor.
6. The fleet's real CLAUDE.md differs by project: in a project with a short CLAUDE.md the start-up saving would be smaller than 18k tokens.

## Recommendation

1. **Do not add `omitClaudeMd: true` to any of the 10 agents now.** Five of them (confidence-calibrator, implement-retry-adviser, audit-scanner, audit-analyzer, troubleshoot-analyst) measurably lose their ability to catch violations of this repository's own rules. The other five keep quality but take more turns and save little over a whole run (reflect-reviewer costs 38 percent more). Under your rules each failed pair blocks only that agent, so all ten stay unchanged.
2. **Drop `Skill` from rf-qa and rf-analyst** (decision 10): quality equal, speed equal or better, 11.5k fewer start-up tokens and 15 to 33 percent fewer total units per run; no control run ever called Skill. Keep **rf-qa-qualitative** as it is for now; it only misses by 0.4 turns, so a rerun with 10 more pairs would settle it.
3. If you still want a CLAUDE.md saving for the quality-clean four (evidence-validator, audit-validator, audit-comparator, reflect-reviewer), the tested alternative is not available yet: a follow-up would put the two or three repo rules those agents need into their own bodies, then rerun this same harness (about 2 million units for four agents).

Decision for you: should rf-qa-qualitative's Skill drop get a 10-pair rerun (about 1 million units), or stay blocked?
- Yes: I run it with the same harness and report.
- No: it stays as it is today and the combined agent PR carries only rf-qa and rf-analyst.
