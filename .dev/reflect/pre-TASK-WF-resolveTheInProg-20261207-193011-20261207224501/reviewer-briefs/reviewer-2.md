# Reviewer brief 2 (qa)

Review task (UC-1 pre-execution): audit the PLAN against its SOURCE and against the real merge inputs. You are read-only: return your findings as plain text in your final message, do not write any file. Do not run any command.
Output format (markdown): `# Reflect Reviewer - Findings`, persona, then a table `| # | Grade | Location (file:line) | Finding | Evidence | Affected action |`. Grade each finding strictly by the review severity rule in your agent definition: `Blocking (Decision)`, `Blocking (Missing)`, `Blocking (Safety)`, `Medium`, or `Note`; for any Blocking name the affected action and the evidence. Then `## Coverage` with one line per INF-001..INF-015 saying covered/partial/absent plus the plan location, then `## Verdict` with exactly PASS or FAIL (FAIL only for a Blocking finding), then `## Self-reported confidence` (0.00-1.00) and `reviewer_model_self_report: <the model you are running as, one line>`. Every citation must be a real file:line you Read; cite repo-relative paths. Verify claims about the live repo by reading it (for example whether a named make target, test function or path exists).

## T1 card excerpt

# T1 reflection card (UC-1, orchestrator single pass)

Orchestrator model class: sonnet (claude-gw-tier1b). This card is one input, not the verdict.
Plan: .dev/tasks/to-do/TASK-WF-resolveTheInProg-20261207-193011/TASK-WF-resolveTheInProg-20261207-193011.md
Source: .dev/tasks/to-do/TASK-WF-resolveTheInProg-20261207-193011/source.md (one long line, line 1)

## Semantic coverage (orchestrator judgement; the lexical matcher in artifacts/coverage-matrix.md under-matches)

| id | semantically covered by | note |
|---|---|---|
| INF-001 | Constraints bullet 1 | scope restated |
| INF-002 | Constraints bullet 4 | PR 1223 not merged or closed, no promotion PR |
| INF-003 | Task 1 first paragraph ("Read the actual unmerged index stages and histories") | |
| INF-004 | Task 1 T1.AC1, T1.AC2 | both sides' key clauses named |
| INF-005 | Task 1 ("combine"), Constraints bullet 2 | |
| INF-006 | Task 1 second paragraph | inspect-then-edit-only-if-needed |
| INF-007 | Task 1 ("byte-identical to production") | |
| INF-008 | Task 2 first paragraph | |
| INF-009 | Task 2 second paragraph, T2.AC2 | |
| INF-010 | Task 2 T2.AC3 | |
| INF-011 | Constraints bullet 5, T1.AC3, T2.AC3 | |
| INF-012 | Constraints bullet 3 | |
| INF-013 | Constraints bullet 4, Task 2 | |
| INF-014 | Constraints bullet 4 | |
| INF-015 | Constraints bullet 4 | |

## Findings (orchestrator pass; severity per review rule)

1. Medium: Task 1 and Task 2 tell the executor to write merge-decisions.md and local-checks.md "using the existing task report template" without naming a template path. No template of that name was found by Glob under /home/coder/.claude/templates. Executor cannot follow an unnamed template. Evidence: plan Task 1 paragraph 2, Task 2 paragraph 2.
2. Medium: T1.AC1 "All other integration contract text is retained" is not mechanically checkable as written; a stronger check is a diff of the resolved file against origin/integration that shows only production's intended confirmation-channel hunks. Evidence: plan T1.AC1.
3. Note: the plan relies on staged auto-merge results of production's tests (tests/skills/test_confirmation_channels.py etc.) matching the combined wording; Task 2 AC requires the four test files to pass, which covers it.

## Risk surface

- Production-only safety rule: a coordinator's reply or relay never counts as a person's confirmation (worker contract WC-3 never-counts list). Task 1 names it. Whether a resolver could weaken it while "combining" is the main safety risk; T1.AC1/AC2 name the clauses but not the never-counts line explicitly for the QA paragraph.
- Plugin/source copies drifting: covered by T1.AC3.
- Shipping boundary: execution authorized after review; commit/push/PR kept at top level.

## Self-reported confidence

0.70 (not used by any gate; the calibrator re-grades).


Persona lens: qa. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. The deterministic matcher is lexical and under-matches; decide semantic coverage yourself against the plan text. Also judge whether every acceptance criterion is checkable and whether a wrong or lazy resolution could still pass them.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-07T22:47:06Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1223 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1223

### .dev/tasks/to-do/TASK-WF-resolveTheInProg-20261207-193011/TASK-WF-resolveTheInProg-20261207-193011.md:1-51
```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-resolveTheInProg-20261207-193011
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

Read the actual unmerged index stages and histories for src/superclaude/core/WORKER-CONTRACT.md and src/superclaude/skills/sc-implement-protocol/refs/qa.md before editing. In the worker plan-approval paragraph combine production's source-of-approval sentence (GitHub evidence or the released dashboard response, never the coordinator's own word) with integration's standing-order reviewed-plan instruction exception, retaining all six own-ask steps. In the QA Ruling paragraph combine production's two-channel definition reference, dashboard release timing and never-counts restriction with integration's eligibility and commit-boundary cost disclosure. Apply the identical QA paragraph to plugins/superclaude/skills/sc-implement-protocol/refs/qa.md.

Inspect the automatically merged src/superclaude/core/HOW-WE-WORK.md and plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md, src/superclaude/skills/sc-implement-protocol/SKILL.md and its plugins/superclaude/skills/sc-implement-protocol/SKILL.md mirror, src/superclaude/skills/sc-implement-protocol/refs/ledger.md and its plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md mirror, docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md, tests/skills/test_confirmation_channels.py, tests/skills/test_implement_severity_static.py, tests/skills/test_task_workspace_lifecycle.py and tests/skills/test_worker_contract.py. Keep correct automatic merges; only change a listed file if needed to retain intended behavior. Keep source/plugin pairs equal. Record three-way inputs, integration and production history evidence, automatic-merge decisions and actual conflict decisions in ./artifacts/merge-decisions.md using the existing task report template. Leave imported historical .dev task and reflect evidence byte-identical to production. Mark the three resolved files in the index explicitly when their content is settled; do not run a whole-index checkout or git add .

Acceptance criteria:
- T1.AC1: The worker plan-approval paragraph contains the six own-ask steps, production's evidence-only approval restriction and integration's standing-order reviewed-plan exception. All other integration contract text is retained except production's intended confirmation-channel additions.
- T1.AC2: The QA Ruling paragraph retains eligibility, both confirmation channels, their release timing, never-counts reference, exact-scope acceptance and the current-run commit-boundary cost disclosure. No whole-side choice drops either behavior.
- T1.AC3: No unmerged paths remain after explicit staging of the three resolved files. The three source/plugin pairs and the routing-guide pair agree. The named automatic merges and imported historical evidence are preserved, with decisions recorded in ./artifacts/merge-decisions.md.

## Phase 2: Pin the combined behavior and retain validation evidence

## Task 2: Add focused regression assertions and record local gate results

Depends on: Task 1

Add the smallest assertions to existing tests/skills/test_confirmation_channels.py so the resolved Ruling paragraph itself must contain both production's definition/timing and integration's commit-boundary disclosure. Add assertions in the existing standing-order reconciliation test in tests/skills/test_worker_contract.py so the same worker plan-approval paragraph must retain production's evidence-only source and integration's reviewed-plan exception. Do not weaken any imported or integration regression checks.

Run targeted tests/skills/test_confirmation_channels.py, tests/skills/test_worker_contract.py, tests/skills/test_implement_severity_static.py and tests/skills/test_task_workspace_lifecycle.py. Run make sync-dev, then make verify-sync, and the applicable release-local checks make test, make lint, make verify-deps, make lint-architecture and uv build, saving command output and exit status under ./artifacts/. Record the exact checks, failures, skipped live/shared-update/release checks and remaining risks in ./artifacts/local-checks.md using the task report template. A pre-existing or unrelated failure is negative evidence, not permission to edit outside scope and not a pass; investigate enough to distinguish it and report it honestly. A failure that prevents validating the resolution stays blocked for the owner rather than being waived. Independent final review is executor-owned, not another task.

Acceptance criteria:
- T2.AC1: Runnable regression assertions pin the combined paragraphs and would fail if either side's key behavior was removed. The four targeted test files pass without relaxing prior checks.
- T2.AC2: make sync-dev then make verify-sync run in that order; make test, make lint, make verify-deps, make lint-architecture and uv build each have saved output and their real exit status. Successful checks are identified separately from failures, never inferred from silence.
- T2.AC3: ./artifacts/local-checks.md records all results and explicitly states shared update/install, fresh-session live dashboard/Orca and release/tag/post-merge gates were not performed or are outside this sync's scope. Evidence remains in this worktree, .dev/tasks is staged, generated .claude content is not staged, and no commit, push or PR action runs inside this task.
```

### .dev/tasks/to-do/TASK-WF-resolveTheInProg-20261207-193011/source.md:1-1
```text
Resolve the in-progress origin/master merge on ironbelly/issue-1223 in this checkout only. HEAD and origin/integration at start f77a110b6478fbd479e7bb66063a5c23a1664ffe; MERGE_HEAD production e20e8cce6d4ed41657556467783f4ffee71f3171. Replace direct sync PR 1223 later with an ordinary feature PR into integration, never merge either PR. Inspect actual git index stages and three-way histories before resolving. Conflicted files: src/superclaude/core/WORKER-CONTRACT.md (plan approval paragraph), src/superclaude/skills/sc-implement-protocol/refs/qa.md (Ruling eligibility paragraph), plugins/superclaude/skills/sc-implement-protocol/refs/qa.md (same mirror). Preserve integration's eligibility, commit-boundary disclosure, standing-order reviewed-plan implementation route and every later integration change; preserve production-only exact-scope chat/dashboard confirmation definition, timing and non-approval of coordinator words. Combine compatible clauses, never take an entire side. Inspect auto-merges in HOW-WE-WORK source/plugin, implement SKILL source/plugin, ledger source/plugin, architecture reference and tests; only edit where necessary to preserve both intended behaviors. Imported production historical task/review evidence stays unchanged. Minimal regression checks in existing tests for both combined clauses. Ground broader edits with Augment (already called). Validate targeted confirmation/worker/implement/lifecycle tests, make sync-dev then make verify-sync, full release-local checks make test, make lint, make verify-deps, make lint-architecture, uv build. Do not run shared installs/update.sh, live deployment, tag or release checks; record them as not run/inapplicable. Keep evidence under package artifacts, stage .dev/tasks, never stage generated .claude files. No rebase, force push, protected-branch push, coordinator worktree access, Orca calls or run binding, speculative cleanup. Owner authorizes executing this scoped merge-resolution plan after its review passes. Commit/push/PR are separately authorized top-level operations after implementation and independent review, not plan task mutations. The top-level job commits the merge with required attribution, pushes only ironbelly/issue-1223 and opens the replacement ordinary PR through /sc:pr-submit --monitor 3, then stops without merging or closing 1223.
```

### Evidence by reference (Read these; each is a byte-exact stage or diff of the in-progress merge)
- .dev/tasks/to-do/TASK-WF-resolveTheInProg-20261207-193011/artifacts/worker-base.txt:53-65, worker-integration.txt:53-65, worker-production.txt:53-69 (stages 1,2,3 of src/superclaude/core/WORKER-CONTRACT.md around WC-3 and WC-17; the real conflict is WC-17 at base:59, integration:61, production:65)
- .dev/tasks/to-do/TASK-WF-resolveTheInProg-20261207-193011/artifacts/qa-base.txt:254-256, qa-integration.txt:254-256, qa-production.txt:254-256 (stages 1,2,3 of src/superclaude/skills/sc-implement-protocol/refs/qa.md; the real conflict is the paragraph at line 254; the plugin copy conflicts identically)
- .dev/tasks/to-do/TASK-WF-resolveTheInProg-20261207-193011/artifacts/original-conflicts.diff (combined diff of all three conflicts)
- .dev/tasks/to-do/TASK-WF-resolveTheInProg-20261207-193011/artifacts/production-intent.diff and integration-intent.diff (what each side changed since merge base 8d0d73a120ca02327b1fa3a1f1353623c2d04541)
- Live merge state: branch ironbelly/issue-1223, HEAD f77a110b6478fbd479e7bb66063a5c23a1664ffe (origin/integration), MERGE_HEAD e20e8cce6d4ed41657556467783f4ffee71f3171 (origin/master). Conflicted live files (contain markers): src/superclaude/core/WORKER-CONTRACT.md, src/superclaude/skills/sc-implement-protocol/refs/qa.md, plugins/superclaude/skills/sc-implement-protocol/refs/qa.md.
- Existing tests the plan names: tests/skills/test_confirmation_channels.py (full file), tests/skills/test_worker_contract.py (see test_the_older_rules_carry_the_standing_order_reconciliations), tests/skills/test_implement_severity_static.py, tests/skills/test_task_workspace_lifecycle.py.
- Release procedure: docs/developer-guide/release-procedure.md Step 5 and gate G5-G7.

## Coverage slice

# Coverage matrix (UC-1, Pass 2 only; deterministic containment rule)

Source has zero labeled requirement IDs (Pass 1 parsed_count=0); all rows are inferred. Items matched against: Constraints, Task 1, Task 2 (constraints included because the plan places requirements there).

| id | source | quote (verbatim, source.md line 1) | citation | matched item | ratio |
|---|---|---|---|---|---|
| INF-001 | inferred | Resolve the in-progress origin/master merge on ironbelly/issue-1223 in this checkout only. | source.md:1 | none | 0.2857 |
| INF-002 | inferred | Replace direct sync PR 1223 later with an ordinary feature PR into integration, never merge either PR. | source.md:1 | Constraints | 0.75 |
| INF-003 | inferred | Inspect actual git index stages and three-way histories before resolving. | source.md:1 | Task 1 | 0.875 |
| INF-004 | inferred | Preserve integration's eligibility, commit-boundary disclosure, standing-order reviewed-plan implementation route and every later integration change; preserve production-only exact-scope chat/dashboard confirmation definition, timing and non-approval of coordinator words. | source.md:1 | Task 1 | 0.619 |
| INF-005 | inferred | Combine compatible clauses, never take an entire side. | source.md:1 | none | 0.1667 |
| INF-006 | inferred | Inspect auto-merges in HOW-WE-WORK source/plugin, implement SKILL source/plugin, ledger source/plugin, architecture reference and tests; only edit where necessary to preserve both intended behaviors. | source.md:1 | none | 0.3333 |
| INF-007 | inferred | Imported production historical task/review evidence stays unchanged. | source.md:1 | none | 0.5714 |
| INF-008 | inferred | Minimal regression checks in existing tests for both combined clauses. | source.md:1 | none | 0.5714 |
| INF-009 | inferred | Validate targeted confirmation/worker/implement/lifecycle tests, make sync-dev then make verify-sync, full release-local checks make test, make lint, make verify-deps, make lint-architecture, uv build. | source.md:1 | Task 2 | 0.6875 |
| INF-010 | inferred | Do not run shared installs/update.sh, live deployment, tag or release checks; record them as not run/inapplicable. | source.md:1 | none | 0.5 |
| INF-011 | inferred | Keep evidence under package artifacts, stage .dev/tasks, never stage generated .claude files. | source.md:1 | none | 0.5556 |
| INF-012 | inferred | No rebase, force push, protected-branch push, coordinator worktree access, Orca calls or run binding, speculative cleanup. | source.md:1 | Constraints | 0.6154 |
| INF-013 | inferred | Owner authorizes executing this scoped merge-resolution plan after its review passes. | source.md:1 | none | 0.25 |
| INF-014 | inferred | Commit/push/PR are separately authorized top-level operations after implementation and independent review, not plan task mutations. | source.md:1 | none | 0.3636 |
| INF-015 | inferred | The top-level job commits the merge with required attribution, pushes only ironbelly/issue-1223 and opens the replacement ordinary PR through /sc:pr-submit --monitor 3, then stops without merging or closing 1223. | source.md:1 | none | 0.5455 |

parsed_count: 0
inferred_count: 15
coverage_pct: null (parsed_total 0)
coverage_pct_union: 0.3333
unmapped_requirements_union: ['INF-001', 'INF-005', 'INF-006', 'INF-007', 'INF-008', 'INF-010', 'INF-011', 'INF-013', 'INF-014', 'INF-015']
coverage_degraded: parsed-sparse (inferred_count > parsed_count; Tier-1 stop forbidden, Tier 2 forced)

Note: S_dev_density = unmapped_union/total_union (UC-1 numerator also adds missing implementations, none applicable).

