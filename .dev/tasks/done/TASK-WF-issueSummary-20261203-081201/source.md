# Summary: #918 [BUG] Coordinator contract names no reliable source for the level and stage of a watcher claim that stops early, and watcher status shows no sign of a stuck launch (seen on issue 534)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/918
- Type: bug
- Complexity: complex (rubric: `refs/claim.md`; two subsystems, the contract and the watcher status, plus four open owner decisions)
- Effort estimate: 10 hours (Part A contract bullet, H3 sentence and test about 4 hours; optional Part B status change about 6 hours)
- spec-route: brainstorm — Complex always goes to brainstorm, then `/sc:design` (the issue already holds a designed Part A, so the brainstorm can be short)

## What the issue asks for

When a watcher-launched claim stops before it writes `next-steps.md`, the coordinator contract tells the coordinator to read level and stage from that missing file, so it guessed `none` and `plan` for issue 534 when the real values were `Full Submit` and `spec`. The issue asks to edit the contract so it names the watcher's kept claim line (`launch-prompts.json`) as the first source, treats `next-steps.md` as a copy, asks the owner when no source exists, starts a worker only at level `none`, and reports an `unknown` entry without relaunching it. Part A is a one-bullet rule fix with a test. Optional Part B changes `issue-watch status` to show a stuck `unknown` launch earlier. The accuracy check says the issue is out of date on watcher facts: PR #1069 added a gated replay of an `unknown` launch and #1092 fixed the operation id read; the contract defect itself is still present (bullet now at `WORKER-CONTRACT.md:394`).

Open owner decisions listed by the issue (all OPEN, first comment on the issue): D1 what happens to issue 534 (a leave it, b hand-handle, c `reset`); D2 contract-only fix (A) or also change `status` (B, or neither); D3 where Part B lives if wanted (own PR or inside 816 or 819); D4 base branch for the PR (`integration` or `master`). Parked, owner only: C3 clear stale `claimed` entries, C4 remove stale pre-push hook files, C5 the stale `first-run.txt` gate line.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md` | Adoption bullet (line 394) and H3 (line 402) name `next-steps.md` as the source; the edit target |
| `tests/skills/test_worker_contract.py` | Pins the adoption bullet by its start (lines 4266, 4780); new test goes here |
| `src/superclaude/cli/issue_watch/cycle.py` | `_remember_prompt` and `launch-prompts.json` (1785-1804), `status_report` (1864), `_is_stale` (1766), replay (795, 1470) |
| `src/superclaude/cli/issue_watch/launch.py` | `STAGE_OF_STATUS` (55), `PIPELINE_ARGS` (82), claim line (207-210), `AUTO_RETRY_ALLOWED` (107) |
| `src/superclaude/skills/sc-issue-protocol/refs/claim.md` | Wave 5 writes `next-steps.md` (98-103); Wave 6 posts the claim marker (113) |
| `launch-prompts.json` and `dispatch.json` under the watcher state dir | The kept claim line and the store entry (runtime state, read-only) |
| Issue 534 and issues 816, 819, 772, 774 | The seen case and related work |

## Analysis

- `.dev/issues/918/analysis/analyze-issue_watch.md`
- Accuracy check: `.dev/issues/918/accuracy-check.md`

Plan sources: none: the issue body holds requirements only. (The package `TASK-WF-buildSpec-20261201-051709`, archived under `.dev/tasks/archive/` on origin/integration, is the plan for issue 899, not 918.)
