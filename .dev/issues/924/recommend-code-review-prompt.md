# sc-recommend output: code-review-evaluation port prompt

Generated 2026-11-27 by sc-recommend (local mode, routing guide matched). Guide: /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/HOW-WE-WORK.md

Status: success. recommendation_kind: ordered_workflow. guide_status: matched. routing rows: `external-research` (phase 1 gate), `shape-idea` (validated branch), `simple-plan` (port plan). auggie_status: skipped (matched row). Failure branch uses `/sc:recommend --plugin` (verified in recommend.md: `--plugin`, `--eval`, `--minstar` are its only flags).

---

Goal: Validate the external Evals code-review-evaluation framework, then (only if it passes) brainstorm and plan a phased port into our own eval framework; if it fails, search for other research targets first.

Level: not on the six-level scale (research and planning, no product code) - guide sections 3.5, 3.6, 3.1 and 1, rows `external-research`, `shape-idea`, `simple-plan`

Changes files: tool-owned research, brainstorm and plan artifacts only (.dev/ folders). No product code is edited, nothing is pushed, no PR is opened. `/sc:implement` is not part of this chain.

Run these in order:

1. `/sc:research "Validate https://github.com/IronbellyOrg/Evals/tree/main/code-review-evaluation as a base for our eval framework: scoring reliability, answer leakage, verifiable versus cherry-picked results, licence, maintenance and reproducibility, ground truth. Give PASS or FAIL with evidence." --depth deep`
2a. If PASS: `/sc:brainstorm "How to update and extend our eval framework (superclaude eval / cliEval, the review-panel experiments under .dev/eval-workspaces/, src/superclaude/cli/review/) to incorporate as much as possible of the Evals code-review-evaluation framework, keeping it composable and extendible. Code review of models is the main future target; current review targets are documentation." --depth deep`
3a. If PASS: read `.dev/brainstorms/<timestamp>-<name>/merged-requirements.md`, then `/sc:workflow "Phased port plan of the Evals code-review-evaluation framework into our eval framework, from <that merged-requirements.md path>" --depth standard --handoff none`; read the printed plan path and its advisory check result. Stop there.
2b. If FAIL: `/sc:recommend "Find other suitable research targets for code-review evaluation of models" --plugin`. Do no further porting work until that search is done and reported.

Notes:
- Steps 2a and 3a are skipped on FAIL; step 2b is skipped on PASS. Pick one branch only.
- Brainstorm stops at merged requirements. Workflow does not authorize execution.
- `/sc:research` does not clone the repo for you; the claiming agent reads it through the research tools.

Sources verified:
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/HOW-WE-WORK.md (routing table rows `external-research`, `shape-idea`, `simple-plan`)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/commands/research.md (Read: `--depth quick|standard|deep|exhaustive`)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/commands/brainstorm.md (options table: `--depth deep`)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/commands/workflow.md (Grep: `--depth`, `--handoff none`)
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/commands/recommend.md (Grep: `--plugin`)
- auggie semantic rank: skipped (matched row)

---

## Prompt to give the claiming agent

You are claiming a sub-issue to decide whether our eval framework should adopt the code-review-evaluation framework at https://github.com/IronbellyOrg/Evals/tree/main/code-review-evaluation, and if so how. Code review evaluation of models is the most important future target of our eval framework. It must stay composable and extendible, because today's review targets are documentation. Our side is the cliEval and Review Panel multi-model evaluation framework: `superclaude eval`, the review-panel experiments under .dev/eval-workspaces/, and the review panel under src/superclaude/cli/review/.

Phase 1 is a gate. Run:
/sc:research "Validate https://github.com/IronbellyOrg/Evals/tree/main/code-review-evaluation as a base for our eval framework: scoring reliability, answer leakage, verifiable versus cherry-picked results, licence, maintenance and reproducibility, ground truth. Give PASS or FAIL with evidence." --depth deep

Look for red flags that would mean we are better off ignoring it and starting over: unreliable scoring, leaked answers, unverifiable or cherry-picked results, licence problems, abandoned or unreproducible code, no ground truth. End Phase 1 with a clear PASS or FAIL verdict and the evidence for it. Do not skip the verdict.

If PASS, do these in order and stop after step 2:
1. Run /sc:brainstorm "How to update and extend our eval framework (superclaude eval / cliEval, the review-panel experiments under .dev/eval-workspaces/, src/superclaude/cli/review/) to incorporate as much as possible of the Evals code-review-evaluation framework, keeping it composable and extendible. Code review of models is the main future target; current review targets are documentation." --depth deep
2. Read the merged-requirements.md it writes under .dev/brainstorms/, then run /sc:workflow "Phased port plan of the Evals code-review-evaluation framework into our eval framework, from <that merged-requirements.md path>" --depth standard --handoff none. Read the printed plan path and its check result.

If FAIL, do not start any porting work. First run /sc:recommend "Find other suitable research targets for code-review evaluation of models" --plugin, and report what it returns.

Do not edit product code, push, open a PR, or run /sc:implement. Write findings to files under .dev/, and report the verdict, the artifact paths, and the branch you took back on the sub-issue.
