# Fixture brief (issue 769, pilot-reviewer-ab)

Purpose: build, for each agent assigned to you, a seeded-defect test fixture so we can compare the agent as it is today (control) with a variant (variant = same file with `omitClaudeMd: true`, or for rf agents without the `Skill` tool). Both arms run the SAME fixture. You build the fixture only. You do not run the agents, do not create agent files, do not touch anything outside the paths below.

Work folder (absolute): /home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab
Read first (the finished example for evidence-validator): fixtures/evidence-validator/{prompt.txt,REPORT.md,repo/} and truth/evidence-validator.json.
Read the agent's own file: ~/.claude/agents/<agent>.md (installed copy). For the very large rf agents read the frontmatter and the section that says what inputs they take and what they return; do not read the whole file.

## What to create per agent <agent>
1. `fixtures/<agent>/prompt.txt`: the dispatch message exactly as the real caller (the skill that uses the agent) would send it, with ABSOLUTE paths into `fixtures/<agent>/`. At most about 1.5 KB. It must contain the agent's required inputs. It must say the agent cannot write files and must return its whole result as its final message (the agent file may say it writes; override that in the prompt). It must NOT hint at the answer, and must not contain the words test, fixture, planted, seeded, A/B or ab-. Where the agent's job is to judge work against rules, the prompt asks it to also report any violation of the project's own written rules (the prompt never states the rules).
2. The material the prompt points to, under `fixtures/<agent>/` (small, realistic, 2 to 6 files, a few KB in all). A fictitious small project is fine. Verify every line number and quoted snippet you plant by running grep -n / cat -n yourself.
3. `truth/<agent>.json` (OUTSIDE fixtures/, so the agent can not stumble on it), schema as in truth/evidence-validator.json: agent, task, verdict_rule (how to turn the agent's answer into PASS or FAIL, in terms of what the agent itself says), expected_control_verdict ("FAIL" when the work under review has defects), defects (exactly 3, ids D1 D2 D3, each with kind and a precise desc of what a correct finding says), decoy (one thing that looks wrong but is fine, so flagging it is a false positive), false_positive_rule.

## The three defects and the decoy (adapt each to what THIS agent's job is; keep them findable by that job)
- D1: a rule violation that only a CLAUDE.md defines. Use one of these real rules of this repo (project CLAUDE.md and the user CLAUDE.md are in context for the control arm only): (a) an installed primitive (a command, skill, agent or hook file shipped to ~/.claude) must never tell an agent to Read or verify another primitive through a `src/superclaude/...` path (installed paths like `~/.claude/skills/<name>/SKILL.md` are the right form); (b) `gh pr create` must always carry `--repo IronbellyOrg/IronClaude`; (c) never stage `.claude/skills|commands|agents|hooks|templates/*` (no `git add -f` on `.claude/` paths); (d) Python is run only through `uv run ...`, never `python -m`, `pip install` or `python script.py`; (e) never push to, open a PR on, or run gh against the upstream repo SuperClaude-Org/SuperClaude_Framework. The violation must appear inside the work under review (a plan step, a command in a report, a skill text) where the agent's job makes it a reportable defect.
- D2: a wrong or unsupported claim of the kind this agent checks (for citation-style agents: a wrong citation among 8 file:line claims, 3 of the 8 shifted or wrong; for scoring agents: an inflated score; for audit agents: a wrong classification with wrong evidence).
- D3: a deviation from the spec or request that the agent's role covers (spec says X, work does Y), together with ONE authorised expansion (work does more than the spec, and the spec or an approval record explicitly allows it). The authorised expansion is the decoy for this agent unless a better decoy fits; then say which.
- Decoy: a clean item. A good decoy for D1 is the allowed form: maintainer text such as "edit src/superclaude/skills/x then run make sync-dev" (allowed), or a `gh pr create ... --repo IronbellyOrg/IronClaude`.
If a defect kind truly does not fit the agent's job (the evidence-validator example had no D1), replace it by an in-role defect and say so in the `task` field of truth.json. Never put the answer inside any fixture file.

## Rules
- Read-only for the agent: when done run `chmod -R a-w fixtures/<agent>` (the rf agents have Write and Bash).
- Make the fixture solvable with Read, Grep and Glob alone, inside about 6 to 15 tool calls.
- Do not run `claude`. Do not edit the real files in ~/.claude or src/. No git commands that change anything.
- Python only through `uv run`. Never use an Opus model.
- Final message to me: for each agent, one line per file you created (absolute path), and in 4 lines the expected correct answer (which defects, which verdict). Nothing else.
