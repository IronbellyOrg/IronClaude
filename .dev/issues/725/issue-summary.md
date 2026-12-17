# Summary: #725 [FEATURE] Coordinators MUST ask the peer project's coordinator (read-only) before asking a human

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/725
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`; one coordinator-protocol text/test area, over 4 and no more than 16 hours under the bounded-launch-update assumption below)
- Effort estimate: 10 hours
- spec-route: design — The six mandatory rules and explicit acceptance criteria define a bounded Medium feature; design must identify the real standing-coordinator launch surface without deciding the four open research questions by assumption.

## What the issue asks for

Require a coordinator that needs facts from another project to find and ask that project's open coordinator before interrupting a person. Questions must ask only for evidenced facts, tell the peer to change nothing, and never give write instructions or count as human approval; receivers must refuse non-read-only requests and tell their own person. Replies must be treated as data, reported with the question, and marked where unverified; human fallback is limited to no open coordinator, no reply after a reasonable wait, or an answer needing a human decision. The rule must appear in the guide, shared contract and actual standing-coordinator launch prompts, with tests, while leaving cross-project supervision unchanged.

The feature is still needed. Accuracy verdict: **out_of_date**, because the body names the old master base and its older review references moved tests and an earlier worker-brief implementation. No peer-first rule was found in the inspected default-branch source. `integration` is now the repository default; the actual standing-coordinator builder remains unverified, and a worker launch renderer does not satisfy that acceptance criterion.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/core/HOW-WE-WORK.md` | Add all six mandatory rules in `## Orca coordination`, outside machine-read routing tables; installed as `~/.claude/HOW-WE-WORK.md`. |
| `src/superclaude/core/WORKER-CONTRACT.md` | Shared coordinator rules, reusable question and receiving-side refusal. Reconcile the narrow peer question with WC-16's no-messaging language without weakening worker or supervision limits. Installed as `~/.claude/WORKER-CONTRACT.md`. |
| `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | Routing-guide distribution copy that must stay aligned. |
| `tests/skills/test_worker_contract.py` | Existing `RULE_PHRASES`, positive phrase assertions and negative removal tests; extend with independent safety-clause removals and MUST-to-may weakening. Locate by symbol, not the review's old line numbers. |
| `tests/core/test_how_we_work_routing_table.py` | Guide tests and ASCII restriction; add peer-rule checks without altering table structure. |
| `tests/core/test_claude_md_routing_block.py` | Regression guard for the always-loaded routing-table copy; new peer prose need not change that table. |
| `docs/designs/issue-watcher-zero-setup-coder-handoff.md` | Local record assigning the standing coordinator session/prompt to the Coder template scope and specifying `COORD-<RepoName>`; not proof of today's running name or external implementation. |
| Actual standing-coordinator launch builders and output tests | Not known yet. Must be located and recorded before launch acceptance is claimed. External code was not read under this worker's single-repository access rule. |
| `src/superclaude/cli/issue_pipeline/brief.py`, `templates/worker-brief.txt`, `tests/issue_pipeline/test_brief.py` | Concrete work-agent brief builder/template/tests. Now includes governed launch delegation, but is not a standing-coordinator prompt builder. Do not use it as substitute launch coverage. |
| `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, `templates/launch-prompt.md` | Concrete issue work-agent prompt renderer/template. Recipient reports back to the coordinator; not a builder of the coordinator's own standing prompt. |
| `docs/designs/orchestrator-mode.md` and its three reviews | Existing Phase 1 sweep design context; scoped search did not identify the peer rule there. Do not expand this feature into a sweep redesign. |
| Peer discovery, wait/wake-up, held messages across permission modes, possible hook enforcement | Four open research topics. No session-discovery command, fixed wait, wake-up guarantee or enforcement hook was invented. |

The 10-hour estimate allocates 2 hours to launch ownership and bounded research, 3 to shared text/templates, 3 to wording/mutation and actual launch-output tests, and 2 to synchronization/regression review. **Assumption:** the standing-prompt owner can supply a bounded text/test update without new session-management infrastructure. It is one coordinator-protocol change expressed on several distribution surfaces, not a new messaging/security subsystem. If the missing builder requires independent runtime-system changes or more than 16 hours, re-score rather than silently broadening this estimate. The Coder launch-surface dependency is not a verified prerequisite to all shared-rule work; related IronClaude #716/#717/#339 are not established hard blockers.

## Analysis

- [Coordinator protocol and launch-surface analysis](analysis/analyze-core.md)
- [Accuracy evidence and merged-PR relevance](accuracy-check.md)

Analysis used the installed `/sc:analyze` command instructions at standard depth. Codegraph/Augment MCP tools were unavailable to this worker, and a running index caused the guarded status check to be skipped; inspection continued with local search, file reads and read-only git/GitHub reads. Default-branch comparison: `origin/integration` at `1148b90fab69851192de71e8073d09910b3e5d26`; the older checkout was not changed. No tests, live peer-message experiments or external builder inspection ran, so no runtime or test-pass claim is made.
