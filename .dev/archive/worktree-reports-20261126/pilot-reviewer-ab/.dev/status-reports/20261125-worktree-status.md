# Worktree status: pilot-reviewer-ab (2026-11-25)

Worktree: /home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab
Written by a read-only status scout. Only this file was written.

## Sources (session logs in /home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-pilot-reviewer-ab/)

| Log file | What it is | Time (UTC) |
|---|---|---|
| c941f068-7cf9-4033-aa30-18f57445875b.jsonl | The main pilot worker session (938 lines). Did all the real work. | 04:43 to 06:10 (file last modified 12:11) |
| 7ca40290-93a0-470a-827c-ec6e452fc520.jsonl | A tiny test-run session (60 lines): one call of scratch agent `ab-rf-analyst-var`, reply "DONE". It is one of the 169 test runs, not a work session. | 06:07 to 06:08 |
| dcd057d2-e787-40d9-848a-874e4657c037.jsonl | The session that wrote this report (60 lines). Not a work session. | 13:50 |

Method: jq text extraction, read in pieces under 80 lines. I also read the pilot's own result file, lines 78-95.
Note: the main log's last event is 06:10 but the file was modified at 12:11. I did not look into why.

## What this worktree is for

- Branch: `ironbelly/pilot-reviewer-ab`.
- Task: issue 769 (IronbellyOrg/IronClaude, "Trim Startup token costs"), pilot named `pilot-reviewer-ab`. Owner decisions 3 and 10.
- Question: is it safe to add `omitClaudeMd: true` to 10 read-only agents (Tier 1: confidence-calibrator, implement-retry-adviser, audit-scanner, audit-validator, audit-analyzer, audit-comparator; Tier 2: evidence-validator, reflect-reviewer, troubleshoot-analyst, reuse-auditor), and to drop the Skill tool from rf-qa, rf-qa-qualitative and rf-analyst?
- Method: paired control/variant scratch agents, planted-defect fixtures, 5 runs per arm plus 3 control-against-control, Sonnet only (never Opus), under a token-unit budget.

## What was done (main session c941f068)

- Confirmed `omitClaudeMd` is honoured by the installed Claude Code.
- Finished all 169 test runs, Sonnet only.
- Wrote the result file /home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/issues/769/pilot-reviewer-ab-result.md (95 lines: Outcome, Evidence, Commands, Surprises, Recommendation).
- Kept the scratch harness, scripts and raw outputs in /home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab/.
- Removed the scratch agent files. Checked now: 0 `ab-*` files in `.claude/agents/`.
- Spent about 12.8 million units on valid runs, plus about 3.9 million on a discarded rf pass.

Findings:
- `omitClaudeMd` passes for none of the 10 agents.
- Five agents lose quality: confidence-calibrator, implement-retry-adviser, audit-scanner, audit-analyzer, troubleshoot-analyst. They stop catching the defect only a CLAUDE.md defines. Control found it 5 of 5; the variants found it 4, 2, 0, 1 and 0 of 5.
- Four agents keep quality but take more turns: evidence-validator, reflect-reviewer, audit-validator, audit-comparator. reflect-reviewer doubled its turns (2.2 to 4.4) and costs 38 percent more in total.
- reuse-auditor fails narrowly; one variant run found fewer defects than the weakest control, possibly noise.
- Dropping `Skill` passes for rf-qa and rf-analyst: equal quality and speed, about 11,500 fewer start-up tokens, 15 to 33 percent fewer total units per run. rf-qa-qualitative misses only by 0.4 turns.
- `omitClaudeMd` saves about 18,160 tokens on the first request, but over a whole run the saving shrinks from 29 percent cheaper to 38 percent more expensive.

## In progress

- Nothing is running. The main session ended waiting for an answer to its last question (see Open decisions).
- Nothing is committed. The work exists only as untracked files (see git state).

## Open decisions

1. Should rf-qa-qualitative's Skill drop get a 10-pair rerun (about 1 million units)?
   - Yes: the pilot reruns it with the same harness and reports.
   - No: it stays as it is and the combined agent PR carries only rf-qa and rf-analyst.
2. Whether to accept the pilot's recommendation to leave all 10 agents without `omitClaudeMd` (the recommendation below). Nobody has recorded an answer.
3. Optional follow-up: put the two or three repo rules the four quality-clean agents need into their own bodies, then rerun the harness (about 2 million units).

## Open questions

- None beyond the decisions above. The pilot lists its own test limits:
  - fixtures were written by Sonnet helper agents and checked only by the pilot;
  - each agent has only 5 pairs;
  - the test sessions ran without MCP tools in both arms;
  - the installed `claude` binary was replaced mid-run (reruns used a pinned copy at /tmp/ab-claude/claude.exe).

## Last recommendation per session

- c941f068: leave all 10 agents without `omitClaudeMd`. Add the Skill drop to the combined agent PR for rf-qa and rf-analyst only. Keep rf-qa-qualitative as is, pending the rerun answer.
- 7ca40290: none. It was a test run and replied only "DONE".
- dcd057d2: none. It is the report-writing session.

## Blockers

- The answer to open decision 1 (needed to finish rf-qa-qualitative).
- No technical blocker found.
- The `claude` binary swap at 05:13 was worked around by the pinned copy.

## Git state (checked 2026-11-25)

- Branch `ironbelly/pilot-reviewer-ab` has no upstream configured.
- HEAD is 4e35750e7 "fix: make integration the base branch everywhere master was assumed (#824)". `git branch -r --contains HEAD` shows `origin/integration`, so HEAD is already on the remote.
- There are no unpushed commits of this worktree's own. This was checked by containment in `origin/integration`, not by an upstream comparison.
- `git status --porcelain` shows only two untracked paths:
  - `.dev/eval-workspaces/769-pilot-reviewer-ab/`
  - `.dev/issues/769/`
- No modified or staged files.
- Per the user's CLAUDE.md, `.dev/issues/` and `.dev/eval-workspaces/` are not named as always-staged paths (only `.dev/tasks/` is), so staging is not required by that rule.
