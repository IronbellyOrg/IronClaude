# Summary: #703 Surgical-remediation current-code analysis

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/703
- Type: bug
- Complexity: medium (rubric: `refs/claim.md`)
- Effort estimate: 6 hours
- spec-route: design — The five bounded corrections and their acceptance gates are stated; no new lifecycle or metadata-writing feature is needed.

## What the issue asks for

Correct five leftovers in workflow's surgical-remediation feature: distinguish a real superseded warning from an unrelated mention, correct copy-only and routing instructions, limit recording promises to actual output, and directly test the existing archive-before-place rule. The implementation from issue #624 is already merged. All five gaps remain in the inspected integration snapshot, despite the later restricted-reviser fix in PR #705.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | Main analysis target. Standard-library command helper; routing, contract text edits and package lifecycle. Only the marker predicate needs behavior correction for this issue. |
| `src/superclaude/skills/sc-workflow-protocol/SKILL.md` | Wave 4R promises recording for none, and Wave 5 preserves fields already written by helpers. |
| `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` | Authoritative ordered thresholds, copy/archive/place sequence, recording wording and restricted-agent controls. |
| `src/superclaude/commands/workflow.md` | Existing public flag text repeats the unsupported recording promises. |
| `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md` | A documentation-only correction at the caller boundary: Phase B incorrectly says repairs happen in place. |
| `.dev/README.md` | Short package-routing description omits HIGH and Medium thresholds. |
| `tests/skills/test_workflow_remediation.py` | Fixtures and direct helper calls for warning deduplication, list forms, restoration, routing and placement; add the two requested regression scenarios here. |
| `plugins/superclaude/skills/sc-workflow-protocol/{scripts/remediate.py,SKILL.md,refs/remediation.md}` | Three existing skill mirrors carry the same defects. |
| `plugins/superclaude/commands/workflow.md` | Fourth existing mirror, needed when correcting the command's duplicate recording text. |
| `docs/designs/surgical-remediation.md` | Historical design and acceptance context. Its proposed-design/current-state language is not a description of today's implementation; do not silently rewrite the historical owner decisions as part of this fix. |
| `.dev/tasks/to-do/TASK-WF-blockerStage4-20261117-170451/return-contract.yaml` | Real unrelated-mention example. Read as evidence only; do not modify or archive the live package to reproduce this issue. |

## Analysis

### Method and scope

Followed the Discover → Scan → Evaluate → Recommend → Report flow of the installed `/sc:analyze` command, without a depth flag. This is a static pass over the workflow protocol, helper, named documentation, callers and tests; no runtime reproduction, tests, builds, environment changes or source edits were performed.

Baseline: `origin/integration` at `f6c2a870d83f2cd0d32434aec4b6daa2529daefd`. Scoped local-source diff against that ref was empty. The default branch was independently confirmed through GitHub. The full scout commit list and the complete scoped integration history since issue creation were checked, rather than assuming the returned PR file arrays are complete.

Codegraph: index_state=fresh, checked_at=2026-11-26T16:07:55Z; degraded: graph:unlisted

Access: cli; worktree_root: `/home/coder/workspaces/worktrees/IronClaude/Coordinator`. The readiness check was guarded by a no-build-running check; CLI version was 1.6.2 and status reported up to date. No codegraph MCP tools or Augment/Auggie search tools were exposed to this worker. Per the analyze command's CLI-only rule, all discovery and dependency checks used Glob, Grep and Read, not graph lookups. No index initialization or refresh was attempted.

Template basis: installed `sc-issue-protocol/templates/issue-summary.md`, retaining its heading structure. The issue-protocol template directory supplies no separate analysis template; the analysis content follows the output requirements of the analyze command.

### Prioritized findings

| Severity | Item | Verified current behavior and impact | Minimum complete correction |
|---|---|---|---|
| Medium | M2: false existing-warning detection | `scripts/remediate.py:434-443` searches the entire contract for a word. An unrelated sentence or the key `superseded_by` can therefore suppress the warning about this package. The live contract's unresolved item begins with ordinary narrative and mentions a different superseded package. | Scope recognition to actual `unresolved` items whose content begins with SUPERSEDED, case-insensitively. Preserve supported block/flow forms and the existing text-edit/undo mechanism. |
| Medium | QA-5: incorrect in-place repair instruction | Reflection handoff `:81` says “surgically in place”, contrary to workflow `refs/remediation.md:3,43-57`. An agent following the short handoff could violate the copy-only invariant. No live violation was reproduced. | Change that instruction to repair on a copy; retain archive/replace semantics and the ban on hand-editing placed packages. |
| Low | QA-6: incomplete routing summary | `.dev/README.md:63-64` implies blocker count alone selects the route. The actual rule checks all three counts after giving zero blockers priority. | State B == 0 → none first; otherwise B <= 3 AND H <= 5 AND M <= 9 → surgical; otherwise regenerate, with a link to the authoritative ref. |
| Low | M3: recording promises exceed durable writes | Workflow `SKILL.md:101`, `refs/remediation.md:31`, and command `:44,100` overstate recording. The route command prints route/forced; `mark` writes metadata only for regenerate, and `place` writes it for surgical. A durable forced flag is not written. | Clarify printed versus contract-written output in all existing affected documentation and corresponding mirrors. Do not add a new writer, schema or flag. |
| Low | F2: guard has no direct test | `scripts/remediate.py:608-609` already refuses placement before archive; writes begin at `:631`. Existing placement tests archive first, including the missing/nonempty-leaf tests. | Add a direct test with a reserved leaf and prepared copy while the old package remains in to-do; assert `E-REMEDIATE-SOURCE`, old package preservation and an untouched empty reserved leaf. |

Scope metrics: five unresolved requested items; seven canonical implementation/test/documentation files identified for changes; four existing source/plugin pairs compared with matching SHA-256 hashes. The historical design and real task contract are context, not additional edit targets. No claim is made about coverage percentage, runtime speed or passing gates.

### Dependency and preservation checks

- CLI dispatch calls `archive` and `place` from `main`; tests import the same script by file path and call those helpers directly. The workflow remediation ref invokes those CLI subcommands. An exported Python API or new dependency is not needed.
- `_contract_edit` delegates unresolved-list insertion to `_add_unresolved`; the existing helpers edit text and record inverse operations for `restore`. Keep that design rather than introducing a general YAML reserialization pass, which could change bytes or list formatting.
- Existing genuine-warning cases exercise SUPERSEDED, superseded and Superseded. Existing list/restore cases cover empty, missing, indented, unindented and inline unresolved lists and the absence of a final newline. A detection fix must not weaken these cases.
- Retain the pre-existing undo-file conflict refusal, non-overwriting moves and rollback tests. These are the previously resolved AG-2/F3 items, not new work.
- Retain PR #705's pinned workflow-reviser tools, untrusted-report rule, post-edit digest checks and fail-closed behavior. Its exact merged patch only changes the reviser instructions and allowed-agent wording, not any of the five repairs. It also moved the coordinator-supplied diff instruction to remediation ref line 73.
- Reflection is touched only to correct one instruction; no reflection engine, contract format, grading rule or wrapper change is required. This remains one remediation-workflow area for the complexity rubric, not a multi-subsystem implementation.
- The three existing workflow skill mirrors and the existing command mirror need the same content corrections. No reflection handoff plugin mirror was found. `make sync-dev` handles generated development copies, not those plugin mirrors.

### Implementation and validation guidance

1. Fix marker recognition without changing insertion, moves or restoration. Add one unrelated-mention regression, with cases for narrative mentions and genuine existing warnings as appropriate; retain or extend current deduplication/list-form coverage.
2. Make the three requested documentation corrections, including the existing command's duplicate recording statements. Narrow the promise to actual output; no owner decision is needed to add behavior because no new metadata-writing behavior is proposed.
3. Add the direct placement-order regression without changing `place`'s already-correct guard. This test is expected to pass on the baseline; only the new unrelated-mention regression is expected to fail before the marker fix. Those are static expectations, not observed results.
4. Update the four corresponding existing plugin files and generated development copies through the normal maintainer process. Do not stage generated `.claude/` content. Use an integration-based implementation branch, not the issue's stale master baseline.
5. In the authorized implementation run, execute the issue's focused test file, skills tests, lint, formatting check and dev-sync verification, then independently compare source/plugin bytes. The pin is in the dev extra; no package installation or UV synchronization was done during this pass.

The smallest complete change is one marker-detection fix, documentation alignment and regression coverage. A none/forced writer, new placement guard, new reflection mirror, broad parser replacement and unrelated historical-design cleanup were intentionally excluded.

### Quality, security, performance and architecture assessment

Quality: a concrete warning omission and several misleading instructions are established by source inspection. The missing placement test is a coverage gap, not a missing guard.

Security: no new exploit or security change is established by this pass. Preserve the restricted-agent and filesystem fail-closed controls already added by #696/#705; do not expand this issue into agent-tool changes.

Performance: the affected work is contract text recognition and documentation. No performance bottleneck or benchmark result was established; there is no reason to add caching, indexing or dependencies for this repair.

Architecture: use the existing workflow-owned lifecycle and standard-library helpers. Reflection remains a reporting/handoff caller, and persisted route fields remain limited to the actual surgical/regenerate writers.

### Effort and limits

Estimate: 6 hours — 2 for marker recognition and regression cases, 1 for documentation, 1 for the direct guard test and mirrors, and 2 for review and validation. This is an estimate, not measured time. Medium follows the over-4/up-to-16-hour rubric in one workflow area; it is not a security or data-migration change.

The original issue-624 deep review was not available at its named local path, so its complete historical counts and exact branch-head review could not be independently repeated. The linked historical findings were readable at the issue comment's commit, but PR #861 is closed without merge and is not completion evidence. Current runtime behavior of the full agent-driven remediation loop, test results, lint, formatting and whole-checkout sync remain unverified.

Related inputs: [accuracy check](../accuracy-check.md) and [issue summary](../issue-summary.md).
