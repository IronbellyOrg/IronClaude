# Re-test the plan gate of the launch-context matrix with the bullet format taught (follow-up to 1272)

## Issue body

<!-- Standard issue template (filled copy; the installed template at /home/coder/.claude/ISSUE-STANDARD.md is unchanged). -->

## [HUMAN]

**TL;DR.** The 1272 evaluation found that the full launch-context text for the plan gate catches most unsourced-id defects (4 of 6 discriminating cases every time, 0 false alarms in 9 decoy runs), but the model often writes the "Start state" plan bullet in its own shape instead of the exact format the checker reads, so the gate failed its all-runs bar by one run on two cases (W-980 1 of 3, W-755 2 of 3). **The reader is asked to decide whether to re-test the plan gate with a clearer bullet-format rule.** Nothing is built; pull request 1337 ships only the two PR-template checklist lines.

**Priority.** Medium: planned follow-up that could still close the gap behind issue 1263 (an id with no stated source reaching a plan), with no failing command today.

**Decisions: 1 open.** Answer in chat by its reply code. Every pick is the agent's suggestion; nothing is decided until the owner answers.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Re-test the plan gate with the bullet-format rule taught in the arm text and a format-tolerant check? | `D1-a`: yes, one new frozen-scorer run of the plan gate only. `D1-b`: no, close this issue and keep the plan gate not adopted. `D1-c`: leave it parked. | `D1-a`, because only the format blocked it and the cost of one gate is small (Agent triage) | OPEN. N/A: no dependency |

*Written 2026-12-13 by the coordinator session.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-13), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it).

**Goals and non-goals.**

- G1: Decide, with one more frozen-scorer run, whether the plan-gate text for the launch-context matrix is worth adopting when the bullet format is taught and checked fairly.
- N1: Do not change brainstorm, design or the pull-request table; their results stand. Do not edit `/home/coder/workspaces/worktrees/IronClaude/issue-1272/.dev/issues/1272/eval/runner/` or `runner2/`.

**Facts**

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | In the second run (frozen scorer, 314 scored calls) the plan gate's full text failed only TH-1: W-980 passed 1 of 3 and W-755 2 of 3; 0 of 9 decoy runs were false alarms; the one-liner caught none. | VERIFIED | `jq '.gates.workflow' /home/coder/workspaces/worktrees/IronClaude/issue-1272/.dev/issues/1272/eval/runner2/layer-m-results2.json` |
| F2 | The blind grader, which judges meaning, would adopt the full text for the plan gate; the frozen scorer, which needs the exact bullet format, does not. Agreement was 87.9% on plan cells. | VERIFIED | `sed -n 1,80p /home/coder/workspaces/worktrees/IronClaude/issue-1272/.dev/issues/1272/eval/runner2/README2.md` |
| F3 | In the end-to-end rehearsal the plan-rewrite step passed 1 of 5 chains because the model wrote start-state bullets in its own shape. | VERIFIED | same file, E5-lite section |
| F4 | The worktree holding the evidence is untracked (`.dev/issues/` is never committed); it is saved with the worktree archive. | VERIFIED | `ls /home/coder/workspaces/worktrees/IronClaude/issue-1272/.dev/issues/1272/eval/runner2/` |
| F5 | The shipped change is pull request 1337 (two PR-template lines, one test); the plan gate text is not in it. | VERIFIED volatile | `gh pr view 1337 --repo IronbellyOrg/IronClaude --json state,files` |

## What was tried

- **Tried and wrong.** Scoring the plan gate by prose in the first run: six scorer changes after seeing answers made it untrustworthy (VERIFIED, `.../eval/runner/README.md`).
- **Proposed.** Teach the exact `Start state:` bullet shape in the plan-gate arm text, keep the checker strict about the fields that matter (row id, evidence file) but tolerant of wording, freeze it by hash, run the plan gate cells (W-980, W-755, W-1094, W-neigh, W-fn, e3 cases, decoys) 3 times each, and apply the unchanged thresholds TH-1 to TH-4. Size: one gate, about 100 calls. Drawback: the same single-call approximation; a pass would still not prove a real `/sc:workflow` run. Rollback: nothing ships unless the run passes.
- **Steps (a proposal until the owner answers).**
  - Step 1: Copy `runner2/` kit to a new `runner3/` folder, with the format rule added to the plan-gate arm text only.
  - Step 2: Freeze the scorer and arm hashes before any scored call.
  - Step 3: Run the plan gate cells and a blind cross-check; report by the frozen scorer.
  - Step 4: If TH-1, TH-2 and TH-4 hold, open a small pull request with the plan-gate wording; otherwise record NO ADOPTION.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` and its plugin mirror, only if the run passes; keep the diff under 120 changed lines.
- Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-1272/.dev/issues/1272/eval/runner2/README2.md`.
- Related: #1272 (open, parent), pull request #1337 (open, shipped part), #1263 (closed, the defect), #1271 (closed, free lifecycle test), #1315 (open, real-Orca test).

## Done when

- [ ] A frozen plan-gate run exists with its hashes recorded before the first call: `jq '.frozen_at' <runner3>/freeze.json`.
- [ ] The decision follows the thresholds unchanged (TH-1, TH-2, TH-4): `jq '.gates.workflow' <runner3>/layer-m-results3.json`.
- [ ] If adopted: a test that fails without the wording and passes with it: `uv run pytest tests/skills -q -k workflow`; otherwise N/A: nothing ships and the report says NO ADOPTION.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. The plan-gate result is a near miss, not a clear no. Your first output is a recommendation to the owner on D1, in plain English. Change no file until the owner answers in chat. Do not redo the first two runs.

**Re-check first** (read-only).

1. `jq '.gates.workflow' /home/coder/workspaces/worktrees/IronClaude/issue-1272/.dev/issues/1272/eval/runner2/layer-m-results2.json`: expect NO ADOPTION with TH-1 failing; a different result means the file changed.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub, push or merge without the owner's typed go in chat for that exact action.
- You would change a threshold after a result or edit the first two runs' evidence.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** UNVERIFIED: that the format rule alone lifts W-980 and W-755 to 3 of 3; that a single-call cell predicts a real `/sc:workflow` run.

## [/AGENT]

<!-- issue-template: standard -->

## Comments

### Comment 1

Owner answer recorded by the coordinator session (given in chat, 2026-12-13): D1-a, yes, re-test the plan gate.

Plan as filed: one more run of the plan gate only, in a new folder `runner3/` beside `runner2/` in the issue 1272 worktree, with the bullet format taught in the arm text and a check that reads the fields that matter (row id, evidence file) rather than exact wording. The scorer, arm texts, cases and thresholds are locked by hash before the first scored call, thresholds TH-1 to TH-4 are unchanged, and the strict-format numbers are reported next to the tolerant ones. A blind grader cross-checks. Nothing ships unless the thresholds hold. If they do, adopting the wording needs the owner's go for the plugin mirror (O-1), asked at that point.

### Comment 2

Owner go recorded by the coordinator session (given in chat, 2026-12-13): yes, ship the plan-gate wording, including its plugin copies. This answers the plugin scope go (O-1) that the issue 1272 plan left unrecorded, for this change only.

Re-test result (runner3, scoring locked by hash before the first scored call and verified unchanged four times, strict scorer and blind grader agree): the wording with a worked example caught all 6 discriminating cases in every run (the one-line version caught none), raised no false alarm in 9 decoy runs and passed both clean cases. Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-1272/.dev/issues/1272/eval/runner3/README3.md` and `adopt-text.md` in the same folder.

Limits that stay: each test cell is one model call, not a real plan run; the result shows the model follows a worked example, not that it finds the shape alone; the baseline's false-alarm rate was not measured. One sentence of the tested text cites a template line number and must be reworded before it ships. Scope: the plan-gate rules, the task template copies and the plugin mirror, plus a test pinning the wording; nothing for brainstorm, design or the pull request table.

## Merged pull requests

- #1341 | fix(sweep-engine): close the seven follow-ups of issue 1210 and record D1 and D2 (issue 1324) | 2026-12-13T05:30:56Z | docs/developer-guide/orchestration-cli-internals.md, docs/developer-guide/sweep-engine.md, docs/user-guide/run-ledger.md, src/superclaude/cli/asks/{commands,relay,store}.py, src/superclaude/cli/sweep/{ledger,probes}.py, tests/asks/, tests/engine/test_allowlist_sweep.py, tests/paid/test_harness.py, tests/sweep/
- #1340 | docs(designs): add the watcher and coordinator chain map (issue 777) | 2026-12-13T12:38:32Z | docs/designs/issue-watcher-chain-map.md
- #1338 | docs(evidence): add Read 3 of the WC-18 real-prompt check (#725, #1091) | 2026-12-13T03:31:32Z | none
- #1337 | docs(pr-template): add the launch-contexts and real-host checklist lines (issue 1272) | 2026-12-13T04:29:19Z | none
- #1336 | feat(issue-watch): launch account approves through its admin or maintain role by default | 2026-12-13T04:28:58Z | docs/designs/issue-watcher-{setup,zero-setup-coder-handoff}.md, docs/designs/issue-watcher.md, src/superclaude/cli/issue_watch/{cycle,predicates}.py, tests/issue_pipeline/test_membership_parity.py, tests/issue_watch/{test_cli,test_cycle}.py
- #1335 | feat(engine): start the sweep worker in / with an explicit checkout root | 2026-12-13T02:28:49Z | docs/developer-guide/sweep-engine.md, src/superclaude/cli/engine/{cli,contract,state,worker}.py, src/superclaude/cli/sweep/{commands,module}.py, tests/engine/, tests/sweep/test_module_stages.py

## Commits

- 7297bea9f63d7b06fa4c4a1d85585a1f96f28554 | docs/designs/issue-watcher-chain-map.md
