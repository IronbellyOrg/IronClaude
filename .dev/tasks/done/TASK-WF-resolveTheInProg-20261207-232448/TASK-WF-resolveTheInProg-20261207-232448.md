---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-resolveTheInProg-20261207-232448
version: "1"
priority: Medium
created_date: "2026-12-07"
---

# Preserve both branches in the release sync

Source: ./source.md
Goal: Resolve the in-progress production merge without losing integration changes or production confirmation safeguards, leaving an independently reviewed, locally checked feature branch for the separately authorized replacement sync PR.

## Constraints

- Work only in this checkout on ironbelly/issue-1223. The initial integration tip is f77a110b6478fbd479e7bb66063a5c23a1664ffe; the merged production tip is e20e8cce6d4ed41657556467783f4ffee71f3171; the merge base is 8d0d73a120ca02327b1fa3a1f1353623c2d04541.
- Preserve both intended behaviors, all later integration changes and imported historical evidence. No whole-side resolution, speculative cleanup or unrelated policy rewrite. Ask the owner if the intended resolution cannot be established.
- No rebase, force push, protected-branch push, automatic merge, tag, release, shared install/update, other-worktree access, Orca call or Run binding. Fetch only origin; every gh call targets IronbellyOrg/IronClaude explicitly. Never interact with the public parent.
- Keep evidence in ./artifacts/ and stage .dev/tasks. Never stage generated .claude content. Run make sync-dev then make verify-sync.
- Execution is authorized after this plan passes review. The executor resolves and validates but does not commit or publish. After the executor finishes, the top-level job separately commits the merge with the required Co-Authored-By line, pushes only this feature branch and uses /sc:pr-submit --monitor 3 for an ordinary PR into integration. Its body replaces direct sync PR 1223 and lists decisions, exact checks and risks with the required attribution. Stop when reviewed, never merge or close PR 1223; no promotion PR is authorized.

## Phase 1: Reconcile the rule changes

## Task 1: Combine the conflicted approval rules and preserve their mirrors

Read the actual unmerged index stages and histories for src/superclaude/core/WORKER-CONTRACT.md and src/superclaude/skills/sc-implement-protocol/refs/qa.md before editing. In the worker plan-approval paragraph combine production's source-of-approval sentence (GitHub evidence or the released dashboard response, never the coordinator's own word) with integration's standing-order reviewed-plan instruction exception, retaining all six own-ask steps. In the QA Ruling paragraph combine production's two-channel definition reference, dashboard release timing and never-counts restriction with integration's eligibility and commit-boundary cost disclosure. Apply the identical QA paragraph to plugins/superclaude/skills/sc-implement-protocol/refs/qa.md. The contract file has a second conflict hunk in the coordinator's Issue pipeline duties (markers at lines 438, 477 and 482 of the unmerged file, besides the worker hunk). Keep integration's side (lines 439 to 476). Add to integration's Plan approval bullet (line 458) the two sentences production's Plan approval bullet (line 478) adds: the approval is the GitHub evidence stage-status accepts or, once the dashboard answer path is released, the person's dashboard response, never the coordinator's own word; and reading a dashboard response in this flow is a code follow-up. Insert production's Never-bullet parenthetical (a grant row is recorded from the person's confirmation as WC-3 defines it, line 481) inside integration's Never bullet (line 476) after "post an issue write without that issue's grant row" and before "; start closeout or cleanup", so the bullet still ends with its settlement-limit sentence. Integration's Completion bullet (line 460) wins, because production's (line 480) equals the merge-base text.

Inspect the automatically merged src/superclaude/core/HOW-WE-WORK.md and plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md, src/superclaude/skills/sc-implement-protocol/SKILL.md and its plugins/superclaude/skills/sc-implement-protocol/SKILL.md mirror, src/superclaude/skills/sc-implement-protocol/refs/ledger.md and its plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md mirror, docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md, tests/skills/test_confirmation_channels.py, tests/skills/test_implement_severity_static.py, tests/skills/test_task_workspace_lifecycle.py and tests/skills/test_worker_contract.py. Keep correct automatic merges; only change a listed file if needed to retain intended behavior. Keep source/plugin pairs equal. Record three-way inputs, integration and production history evidence, automatic-merge decisions and actual conflict decisions in ./artifacts/merge-decisions.md using the existing task report template. Leave imported historical .dev task and reflect evidence byte-identical to production. Mark the three resolved files in the index explicitly when their content is settled; do not run a whole-index checkout or git add .

Acceptance criteria:
- T1.AC1: The worker plan-approval paragraph contains the six own-ask steps, production's evidence-only approval restriction and integration's standing-order reviewed-plan exception. Integration's contract text is otherwise retained, and the Issue pipeline duties Plan approval bullet carries production's two added sentences and the Never bullet carries production's grant-row parenthetical.
- T1.AC2: The QA Ruling paragraph retains eligibility, both confirmation channels, their release timing, never-counts reference, exact-scope acceptance and the current-run commit-boundary cost disclosure. No whole-side choice drops either behavior.
- T1.AC3: No unmerged paths remain after explicit staging of the three resolved files, and a grep finds no line that starts with <<<<<<<, ======= or >>>>>>> in src/superclaude/core/WORKER-CONTRACT.md, src/superclaude/skills/sc-implement-protocol/refs/qa.md or plugins/superclaude/skills/sc-implement-protocol/refs/qa.md. The three source/plugin pairs and the routing-guide pair agree. The named automatic merges and imported historical evidence are preserved, with decisions recorded in ./artifacts/merge-decisions.md.

## Phase 2: Pin the combined behavior and retain validation evidence

## Task 2: Add focused regression assertions and record local gate results

Depends on: Task 1

Add the smallest assertions to existing tests/skills/test_confirmation_channels.py so the resolved Ruling paragraph itself must contain both production's definition/timing and integration's commit-boundary disclosure. Add assertions in the existing standing-order reconciliation test in tests/skills/test_worker_contract.py so the same worker plan-approval paragraph must retain production's evidence-only source and integration's reviewed-plan exception. Do not weaken any imported or integration regression checks. Also pin, in those same existing test files, the Never-bullet parenthetical and the code-follow-up sentence of the Issue pipeline duties, and assert that exactly one line starts with "- **WC-17.".

Run targeted tests/skills/test_confirmation_channels.py, tests/skills/test_worker_contract.py, tests/skills/test_implement_severity_static.py and tests/skills/test_task_workspace_lifecycle.py. Run make sync-dev, then make verify-sync, and the applicable release-local checks make test, make lint, make verify-deps, make lint-architecture and uv build, saving command output and exit status under ./artifacts/. Record the exact checks, failures, skipped live/shared-update/release checks and remaining risks in ./artifacts/local-checks.md using the task report template. A pre-existing or unrelated failure is negative evidence, not permission to edit outside scope and not a pass; investigate enough to distinguish it and report it honestly. A failure that prevents validating the resolution stays blocked for the owner rather than being waived. Independent final review is executor-owned, not another task.

Acceptance criteria:
- T2.AC1: Runnable regression assertions pin the combined paragraphs and would fail if either side's key behavior was removed, if the Issue pipeline duties additions (code-follow-up sentence, grant-row parenthetical) were dropped, or if the WC-17 line were duplicated. The four targeted test files pass without relaxing prior checks.
- T2.AC2: make sync-dev then make verify-sync run in that order; make test, make lint, make verify-deps, make lint-architecture and uv build each have saved output and their real exit status. Successful checks are identified separately from failures, never inferred from silence.
- T2.AC3: ./artifacts/local-checks.md records all results and explicitly states shared update/install, fresh-session live dashboard/Orca and release/tag/post-merge gates were not performed or are outside this sync's scope. Evidence remains in this worktree, .dev/tasks is staged, generated .claude content is not staged, and no commit, push or PR action runs inside this task. After the last edit of the task, the staged and working copies of the three resolved files are identical (git diff --quiet over them exits 0) and the marker grep is empty; if not, re-stage the three files explicitly and re-run both.
