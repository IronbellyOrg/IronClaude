# Code analysis: coordinator peer-first rules (#725)

## Scope

Standard codebase pass following `~/.claude/commands/sc/analyze.md`, with no depth override. Main target: `src/superclaude/core/`, specifically `HOW-WE-WORK.md` and `WORKER-CONTRACT.md`. Related surfaces: the routing-guide plugin copy, coordinator/worker launch surfaces, contract and guide tests, the local Coder handoff and the orchestrator design/reviews. This is analysis input for the issue workflow, not source implementation.

Comparison revision: `origin/integration` at `1148b90fab69851192de71e8073d09910b3e5d26`; GitHub confirms `integration` as the repository default. Local checkout: `e20e8cce6d4ed41657556467783f4ffee71f3171`, also the inspected `origin/master`. Default-branch objects and path history were read separately because changing this checkout is outside the worker's authority. Inspected local source paths had no working-tree changes.

Codegraph: index_state=stale, checked_at=2026-12-02T05:14:41Z; degraded: graph:stale

Access: none. Neither codegraph nor Augment MCP lookup tools are exposed in this worker's tool list. The guarded readiness check found an indexing process, so it skipped CLI status without starting or changing an index. Discovery, scanning and dependency checks continued with Glob, Grep, Read, read-only git object/history reads and GitHub reads limited to IronbellyOrg/IronClaude.

## Severity-rated findings

### Medium: the requested mandatory peer-first behavior is absent

The guide's `## Orca coordination` section (`src/superclaude/core/HOW-WE-WORK.md:367-377`, unchanged between the checkout and pinned default revision) describes workers, sweep, worktrees and outward-action ownership. The default-revision worker contract's coordinator section likewise contains no peer-first discovery rule, reusable read-only question, explicit receiving-side refusal or three permitted human-fallback reasons. Scoped text search found no delivery of those peer-specific requirements in core, commands, skills, hooks or the named tests.

Impact: a coordinator still has no shared instruction to ask the peer for facts before interrupting a person. The feature is still relevant. Nearby rules are useful foundations, not partial proof of the six-rule feature.

Recommendation: add the six rules to the existing coordinator protocol, not a new subsystem. Retain MUST/MUST NOT wording, report question and answer, mark unverified facts and distinguish peer data from instructions and human approval. Keep all write requests with the person.

### Medium: actual standing-coordinator launch coverage remains unproved

Concrete local prompt builders exist, but their recipients matter:

- `src/superclaude/cli/issue_pipeline/brief.py` and `templates/worker-brief.txt` construct work-agent Task/launch briefs. At the pinned default revision they support both level `none` command rows and governed launch delegation; #968 and #1029 expanded this beyond the older review's description.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py::render_prompt` and `cmd_prompt` render the issue work agent's prompt from `templates/launch-prompt.md`. In the default tree their definitions are at lines 860 and 931. The template reserves issue writes for the coordinator and has the work agent report back, so it is not the coordinator's own standing prompt.
- `WORKER-CONTRACT.md` section 5 explicitly supplies a template for worker Task specs, not a coordinator's initial prompt.
- `docs/designs/issue-watcher-zero-setup-coder-handoff.md:11-13,51-53` assigns standing coordinator creation/prompt ownership to the Coder template scope and specifies `COORD-<RepoName>`.

Impact: modifying any of the local work-agent builders and calling it coordinator-launch coverage would falsely satisfy an explicit acceptance criterion. It could also put peer-contact instructions into a bound worker that must not contact peers.

Recommendation: planning must record each actual standing-coordinator builder and its output tests. The external builder path, current code and generated output are Not known yet under this worker's repository-limited authority. Treat that as a narrow launch-surface coordination dependency, not a dependency on the whole watcher/coordinator feature set and not a reason to invent a coordinator subsystem here.

### Medium: the new read-only contact rule needs a narrow reconciliation with existing supervision text

At the pinned default revision, `WORKER-CONTRACT.md:324` says person-started sessions observed by the sweep "are never messaged." The same contract permits a coordinator opened by a person or started by a script (line 73, #736). Therefore an open peer coordinator can be person-started. WC-3/WC-17 also prohibit treating agent messages as acceptance, and bound workers' messages have no `--to` route (lines 55-69).

Impact: adding peer-first contact without stating its narrow relationship to WC-16 can leave contradictory instructions. Broadly deleting the no-messaging boundary instead would wrongly authorize supervision or arbitrary session contact.

Recommendation: define the peer question as a coordinator-only, read-only information exception, not sweep-driven monitoring, worker delegation, resuming, relaying for or starting sessions. Do not relax WC-3/WC-13/WC-17 or grant workers a peer route. Preserve refusal and tell-your-own-human behavior for write requests. This recommendation changes text clarity only; it does not implement a hook or grant new write authority.

### Low: issue implementation references are stale

The issue says `Base branch: master`; GitHub now reports `integration`, and #824 (`4e35750e7`) changed the issue worktree default. The older review's contract-test line numbers moved: the default tree has `test_contract_states_rule` at 1062 and `test_rule_check_fails_when_rule_removed` at 1316. `RULE_PHRASES` remains at 25. The local standing-prompt handoff already specifies the target `COORD-<RepoName>` name; this does not verify the name of any live session.

Recommendation: plan against verified current repository guidance, locate tests by symbols, and record actual live discovery only when researched. Do not silently turn old operational claims into guarantees. The historical report link resolves, but PR #861 is not merged and its report is not implementation evidence.

## Code quality metrics

- Six requested behavior rules and one reusable read-only question template remain to be added; no peer-specific implementation was identified in the scoped production surfaces.
- Two canonical core documents plus one routing-guide distribution copy are confirmed text targets. The contract's worker brief is not a standing-coordinator launch target.
- Three existing regression files named by the issue are present: `tests/skills/test_worker_contract.py`, `tests/core/test_how_we_work_routing_table.py`, and `tests/core/test_claude_md_routing_block.py`.
- Existing phrase assertions and negative-removal tests are reusable. The inspected `_check_rule` checks exact phrase inclusion. The existing removal pattern removes the phrases of a rule together; add tests that independently remove each safety clause and weaken MUST to "may", rather than relying on a grouped removal alone.
- `tests/core/test_how_we_work_routing_table.py:329-334` retains its ASCII constraint. Put new prose outside the guide's machine-read tables and preserve their copy/marker tests.
- Numerical runtime coverage, test pass counts, complexity scores and lint results: Not known yet. No test execution was performed.

## Security vulnerabilities

No new exploitable runtime vulnerability was established by this static text pass. Relevant authority risks are peer answers being mistaken for instructions, peer messages being mistaken for human approval, accidental disclosure of unnecessary project context, and read-only contact expanding into session control. These are reasons to preserve the six requested limits; they are not claims of a newly observed exploit.

Default-revision `WORKER-CONTRACT.md:274-280` already reserves outward actions for the person-authorized coordinator. Its current WC-3 text requires the person's own chat confirmation; the merged-PR inventory includes dashboard changes (#855) whose exact wording is not in that default tree. This task does not resolve that separate approval-policy history. Under either wording, a peer is not the person and cannot authorize writes.

No peer-first-specific enforcing hook was identified in the scoped hook search. General launch-level guards are present; their existence alone proves neither peer-first enforcement nor complete absence of general protections. A hook remains optional follow-up under the issue's scope.

## Performance issues

No performance defect was established. Peer discovery and waiting could delay an answer, but no timing measurement was taken. Do not choose a fixed wait, assume wake-up, or reuse worker heartbeat/recovery timing as peer-message timing. The issue deliberately leaves reliable discovery, waiting/reply behavior, cross-permission delivery and possible enforcement as research points.

## Recommendations

1. Preserve the feature's stated six-rule scope. Add peer-first rules to the guide and shared coordinator contract, with the template and receiving-side refusal. Keep the guide's plugin copy aligned and use installed/project primitive references in shipped text.
2. Identify the real standing-coordinator builder and output-test owner before claiming launch coverage. Record the external builder gap explicitly if it cannot be inspected within authorized access; do not substitute the worker brief or issue launch template.
3. Reconcile the narrow read-only peer-contact exception with WC-16 while leaving all supervision, approval and worker boundaries intact.
4. Add exact positive tests and independent negative tests for mandatory wording, every removed safety clause, all three human-fallback reasons, reporting/unverified claims, and no peer approval. Add produced-prompt assertions at actual standing-coordinator builders; testing a worker prompt or only a guide link is insufficient.
5. Keep all four research points open unless verified. `docs/designs/orchestrator-mode.md` is the Phase 1 sweep design, not evidence that peer contact is implemented; scoped searches of it and its three reviews did not find the requested peer rule.

Estimated work: **10 hours**, Medium under `refs/claim.md`: 2 hours to establish launch ownership and record bounded research, 3 hours for coordinated text/template changes, 3 hours for phrase/mutation and actual launch-output tests, and 2 hours for sync and regression review. Assumption: the work remains one coordinator-protocol text/test area, and the external owner can supply a bounded standing-prompt update without new session-management infrastructure. If research reveals multiple independent runtime subsystems, a new security mechanism or work exceeding 16 hours, re-score before implementation; do not expand this estimate silently.

The issue's acceptance criteria are explicit enough for **design** rather than brainstorming. Design must expose the standing-prompt gap and open research; it must not falsely resolve them.

## Verification and limits

Completed: issue body and both comments read; all scout-listed issue-surface PR entries screened for relevance; full returned PR titles/inventory screened; touched-path default-branch history inspected to cover file-list caps; guide/contract and actual local work-agent builder roles checked; related IronClaude issue states re-read; immutable historical report link resolved. No peer-first implementation was identified.

Not run: tests, lint, make targets, installation, hook trials, live Orca discovery or peer messaging. Future verification named by the issue remains the three targeted test files, actual standing-coordinator output tests once located, and the project's synchronization/full regression gates. These are proposed checks, not passed results. No source, branch, index, settings or GitHub state was changed.

Unknown: actual standing-coordinator builder paths outside IronClaude, current session naming, wake-up and held-message behavior, and the 2026-11-22 incident's independent transcript evidence. These limits do not invalidate the verified absence of peer-first wording in the inspected shared rules.
