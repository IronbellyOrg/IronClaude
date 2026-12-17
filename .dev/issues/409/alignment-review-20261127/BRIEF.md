# Brief for the debate agents: open decisions of issue 409 (2026-11-27)

Repo: IronbellyOrg/IronClaude (a fork). Never interact with SuperClaude-Org upstream. Every `gh` call must pass `--repo IronbellyOrg/IronClaude`.
Work dir (all paths below are relative to it): /home/coder/workspaces/worktrees/IronClaude/Coordinator
Evidence folder: .dev/issues/409/alignment-review-20261127/ (absolute: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/)

## What issue 409 is
A read-only terminal dashboard (`superclaude observe`, code in src/superclaude/cli/observe/) that shows one human the state of Orca (a local app that runs Claude sessions in git worktrees) workers and the coordinator's questions. It is the human-facing half of orchestrator mode (#339). The sweep (`superclaude sweep run`, src/superclaude/cli/sweep/) is the agent-facing half: a read-only report with a JSON v1 object.
The issue body is in `issue-409-body-before-edit.md`; its section "Alignment decisions that need the owner" lists 10 items. Today the code is on branch `origin/integration` (read files with `git show origin/integration:<path>` or `git grep ... origin/integration -- <path>`; the checked-out worktree may be behind).

## What is already decided (do not re-open; build on it)
- Q17 (owner, accepted): the observer shows NO sweep facts for now. Q9: the sweep's JSON is not stored now.
- Q19 (owner, 2026-11-15): plain-English summaries, issue/PR links and named stages come FIRST in the coordinator/sweep report; Fleet Quilt and Decision Desk later.
- Q16 (owner, 2026-11-15): one shared grant vocabulary and audit record; each component enforces independently.
- Owner ruling 2026-11-22 (#726): the dashboard's read-only rule is relaxed; it is meant to become a two-way platform (#727). #727 puts an architecture, state and storage evaluation FIRST (including a per-project Postgres database, one shared question syntax with front matter, storage of decisions across coordinators). Nothing from #727 is built or scheduled.
- Owner 2026-11-25 (#727): the dashboard replaces direct talk with the coordinators for decisions; longer conversations stay in the coordinator session; later brainstorm on a narrow orchestrator plus separate conversation agents.
- Owner 2026-11-26 (D-50): observer release 3 parked. D-54: Python with Rich. #604 (remote fleet) is backlog until a cross-host ownership join is verified.
- Owner 2026-11-22 (#718): the work-report tool is parked; report-entry items D1, D2 (links to coordinator/worker sessions) are on hold with it.
- Rules: the observer must never send anything to Orca. Question text stays on screen only (PR #598). Unknown is shown as unknown, never as zero. No live Orca commands may be run by you.

## Evidence files (read what you need)
- `issue-409-body-before-edit.md`, `evidence-issue-409-comments.md`
- `evidence-issue-706.md` (remaining local work), `evidence-issue-727.md` (two-way roadmap), `evidence-issue-726.md`, `evidence-issue-604.md`, `evidence-issue-718.md`
- `evidence-owner-answers-copy.md` (dated owner answers Q1 to Q41)
- `.dev/issues/409/pr-591-relevance.md` (watcher/coordinator handoff effects)
- `.dev/issues/409/bmad/spec-orca-observer/` (observer spec, release gates, unverified register, adapter contract)
- `.dev/issues/409/owner-direction-record-20261116.md`

## How to run your debate (you are one small agent; do the whole debate yourself)
1. Read the decision card below and the evidence it names. Verify every fact you rely on against a file or `gh` read (read-only). Mark anything you could not verify UNVERIFIED.
2. Write three or more genuinely different candidate positions (not a straw man). Give each a named advocate and have it make its strongest case in 4 to 6 lines, citing evidence (file:line or issue/PR number).
3. Round 1: each advocate attacks the other positions' weakest point. Round 2: each rebuts. Be specific: name the failure scenario, not general concerns.
4. Verdict: pick ONE path. State the confidence in percent, why it wins, what the runner-up got right, and what evidence would flip the verdict.
5. Then list: (a) what the verdict means for issue 409's text and acceptance criteria; (b) what it means for each related issue it touches (#706, #727, #726, #604, #339, #534, #423, #716, #717, #718, Coder#477); (c) the broader context it changes; (d) the concrete next action and its owner (agent or person).
6. Write your result ONLY to the output file named in your card, stub first (header and section skeleton), then fill section by section. Keep it under 900 words, plain English, no em dashes, every internal code explained in a few words the first time.
7. Do not edit any other file. Do not call any GitHub write verb. Do not run any `orca`, `orca-ide` or `superclaude` command. Do not stage or commit. Reply to the parent with only the output file's absolute path and a one-line verdict.
