# [FEATURE] Peer coordinator question: record the four research points and the real-prompt check (follow-up of #725)

## Issue body

<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Feature Summary

Follow up #725 and merged PR #1065 by recording checks of four open questions about peer coordinator communication and enforcement, plus the real-prompt check. Do not decide the research points in code.

## Problem Statement

Coordinators need evidence for peer discovery, reply wake-up, messages held across permission modes, and possible hook enforcement of WC-18. The installed contract and rendered coordinator launch prompt also need a real-prompt check after Coder's image picks up PR #1065.

## User Story

As a coordinator, I want these checks recorded with evidence, so that peer-question rules can be grounded in verified behavior rather than assumptions.

## Proposed Solution

- Check reliable peer discovery: `/usr/local/bin/coordinator-ensure`, owned by the Coder template (Coder issue 516), accepts `ORCH-<Repo>` and `COORD-<Repo>`; determine which names are live and which listing command is reliable. Record the check in an evidence file.
- Check whether a reply wakes a waiting coordinator. The messaging tool says messages queue for the receiver's next step; idle wake-up is unverified. Record the check in an evidence file.
- Check incoming peer questions across different permission modes: the messaging tool describes holding messages for the person's approval and possible expiry; verify the peer-question case and record it in an evidence file.
- Check whether a hook can enforce the read-only rule, such as blocking a peer message not marked read-only, and record feasibility and cost in an evidence file.
- After Coder's image picks up PR #1065, read the installed `~/.claude/WORKER-CONTRACT.md` and the launch prompt rendered from `/usr/local/bin/coordinator-ensure`; record whether the installed contract contains WC-18 and the sentence at the top of “Issue pipeline duties”, and what the rendered prompt establishes. Do not start a second coordinator session.

No rule text may state a fixed wait, wake-up guarantee, discovery command or permission-mode behavior until its corresponding check is recorded.

## Acceptance Criteria

- [ ] A recorded live or documented discovery check answers which coordinator names are live and which listing command is reliable, naming its evidence file.
- [ ] A recorded live or documented check answers whether a reply wakes a waiting coordinator, naming its evidence file.
- [ ] A recorded live or documented check answers how peer questions are held across permission modes, including approval and expiry where applicable, naming its evidence file.
- [ ] A recorded live or documented check answers hook enforcement feasibility and cost, naming its evidence file.
- [ ] After image pickup, a recorded real-prompt check names its evidence file and verifies the installed WC-18, the opening sentence of “Issue pipeline duties”, and the rendered launch prompt, without starting a second coordinator session.
- [ ] No rule text states a fixed wait, wake-up guarantee, discovery command or permission-mode behavior before its corresponding check is recorded.

## Out of Scope

Deciding the four research points in code or starting a second coordinator session for the prompt check.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/core/WORKER-CONTRACT.md` on `origin/integration`: WC-18 and “Issue pipeline duties”.
- `src/superclaude/core/HOW-WE-WORK.md`: Orca coordination.
- `tests/skills/test_worker_contract.py`: contract regression coverage; the checkout inspected is older than integration.
- `src/superclaude/hooks/scripts/launch-level-guard.sh` and `src/superclaude/hooks/hooks.json`: existing hook surface to investigate, not evidence that peer enforcement is feasible.
- `docs/designs/issue-watcher-zero-setup-coder-handoff.md`: coordinator naming and launch-prompt handoff design.
- `/home/coder/workspaces/worktrees/IronClaude/issue-725/.dev/tasks/done/TASK-WF-issueSummary-20261202-052131/artifacts/launch-surface.md`: existing launch-surface record and open questions.

Codegraph and Auggie tools were unavailable for this pass; used Git, Glob, Grep and Read instead.

## Related Issues/PRs

- Parent: #725.
- Merged implementation: #1065.
- Related, not confirmed duplicates: #757 and #761.
- Coder template coordinator: https://github.com/IronbellyOrg/Coder/issues/516.

## Priority

Medium: planned feature; assumption: these unverified research points do not presently block other work or indicate a documented command or gate failure.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:research`; `/sc:workflow` only if a follow-up code change is chosen; `/sc:pr-submit --monitor 3` for the record.

Assumption: the research record can be submitted as documentation, with evidence-file locations selected during the work; a later code change is separately chosen, not decided here.

Steps, in order:

- Step 1: Check live peer names and listing reliability against the Coder handoff design and `coordinator-ensure`; record evidence.
- Step 2: Check reply wake-up behavior against the messaging tool's documented queue behavior; record evidence.
- Step 3: Check held peer messages across permission modes, including approval and expiry; record evidence.
- Step 4: Examine `src/superclaude/hooks/hooks.json` and `src/superclaude/hooks/scripts/launch-level-guard.sh` for possible read-only enforcement; record feasibility and cost.
- Step 5: After Coder image pickup, compare the installed contract and rendered prompt with `origin/integration:src/superclaude/core/WORKER-CONTRACT.md`, including WC-18 and the opening sentence of the issue-pipeline subsection; record the real-prompt result without starting a second coordinator.

## Test plan

- Tests to add or change: assumption: these are manual or documented checks unless a follow-up code change is chosen. For each of the four questions and the real-prompt check, record date, method, observed result, source or output, limitations and evidence-file path; distinguish an inconclusive check from an answer.
- Regression gate: when files change, run `uv run pytest`, `make lint`, and `make verify-sync`; investigate failures rather than claiming a pass.
- How a reviewer verifies: read each named evidence file against its acceptance criterion and sources, verify image pickup before the real-prompt result, and inspect the recorded regression results. For any contract change chosen later, review `tests/skills/test_worker_contract.py` and add or update appropriate coverage.

[masked line]

## Comments

(none)

## Merged pull requests

- #1274 | Find the project's Run when no Run is bound | 2026-12-10T21:06:25Z | none
- #1255 | State the review rule the new rulesets enforce | 2026-12-08T20:13:43Z | src/superclaude/core/HOW-WE-WORK.md
- #1234 | Refuse git operations next to xargs or parallel | 2026-12-08T17:05:52Z | src/superclaude/hooks/scripts/launch-level-guard.sh
- #1223 | Sync master back into integration | 2026-12-08T13:14:00Z | none
- #1211 | Put ask coverage in the sweep JSON | 2026-12-05T00:11:17Z | src/superclaude/core/HOW-WE-WORK.md
- #1207 | Keep each worker's return contract | 2026-12-04T16:15:29Z | none
- #1203 | Add issue preparation | 2026-12-04T09:23:07Z | tests/skills/test_worker_contract.py
- #1199 | Run route floor check from enforce | 2026-12-04T15:47:58Z | src/superclaude/core/WORKER-CONTRACT.md
- #1178 | Sweep history and export fields | 2026-12-03T23:49:04Z | src/superclaude/core/HOW-WE-WORK.md
- #1177 | Stop sends and advances for changed issues | 2026-12-03T23:28:56Z | none
- #1165 | Write standing orders into the worker contract | 2026-12-03T19:33:58Z | none
- #1161 | Bind pushes and refuse forced adds | 2026-12-03T17:54:12Z | none
- #1149 | Correct stale contract sentences | 2026-12-03T15:30:39Z | none
- #1134 | Add WC-21 escalation checks | 2026-12-03T13:03:32Z | none
- #1133 | Hand-back rounds and named stops | 2026-12-03T13:02:40Z | none
- #1131 | Identify workers by Orca dispatch | 2026-12-03T13:00:32Z | none
- #1130 | Stage-claim check and relaunch rule | 2026-12-03T13:01:10Z | none
- #1125 | Approve amendment A5 | 2026-12-03T11:53:14Z | none
- #1124 | Add coordinator protocol skeleton | 2026-12-03T14:56:47Z | none
- #1121 | Name claim line as level and stage source | 2026-12-03T08:55:14Z | none
- #1119 | Limit sweep to project of root | 2026-12-03T08:20:26Z | none
- #1100 | Coordinators read only their own project | 2026-12-02T20:53:40Z | none
- #952 | Require fresh integration-protecting guard | 2026-12-03T08:13:48Z | src/superclaude/hooks/scripts/launch-level-guard.sh

## Commits

- eadb8e215 | src/superclaude/core/HOW-WE-WORK.md
- 6544e37dc | src/superclaude/core/HOW-WE-WORK.md
- ccb7b0495 | src/superclaude/core/HOW-WE-WORK.md
- 2abfd19e1 | src/superclaude/hooks/scripts/launch-level-guard.sh
- d280690f3 | src/superclaude/hooks/scripts/launch-level-guard.sh
- 2e14dc0ed | src/superclaude/hooks/scripts/launch-level-guard.sh
- 072aba9eb | src/superclaude/hooks/scripts/launch-level-guard.sh
- 229a70639 | docs/designs/issue-watcher-zero-setup-coder-handoff.md
- 01549a8ae | docs/designs/issue-watcher-zero-setup-coder-handoff.md
- 1a34ca6a6 | docs/designs/issue-watcher-zero-setup-coder-handoff.md
- f159b3b61 | docs/designs/issue-watcher-zero-setup-coder-handoff.md
