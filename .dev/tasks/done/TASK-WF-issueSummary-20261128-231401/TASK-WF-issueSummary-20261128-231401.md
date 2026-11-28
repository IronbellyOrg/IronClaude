---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-issueSummary-20261128-231401
version: "1"
priority: Medium
created_date: "2026-11-28"
---

# Safe coordinator API-error continuation

Source: ./source.md
Goal: Define one bounded in-session retry message without interrupting normal model failover.

## Constraints

- Delivery is contract text and tests only: src/superclaude/core/WORKER-CONTRACT.md and tests/skills/test_worker_contract.py. No runtime detector, proxy, observer, sweep classification, scheduler, approval or restart-budget change. Preserve other stories' contract changes, including WC-9 from PR 912.
- The Decided block in ./source.md controls this work. No new owner approval is inferred; this session selects the conservative answers authorized by the iteration story. Follow the existing L2 allowance instead of copying a proxy retry count or a WC-6 failed-start count. Stage .dev/tasks; never stage .dev/issues or generated .claude mirrors.
- Evidence found before planning: historical worker transcripts have synthetic assistant records with isApiErrorMessage true and terminal API Error text; retained #392 evidence has system/api_retry events followed by a backup OK answer and proxy switch logs. Proxy source defaults to three ordinary failures before a switch, with a 300-second first-byte wait and no body timeout after reply start. Silent production failover is normal and these transport counts are not coordinator allowances.
- Screen limit: this session's read-only screen showed an empty input line while busy. The three isolated PTY observations in .dev/issues/901/evidence failed before any request, on argument parsing or theme onboarding. No paired active-failover/error-halt screen or actual resumed-worker recovery was verified. Do not derive a screen-only detector or claim real recovery. If the coordinator cannot positively distinguish a halted turn from automatic retries/failover, the rule must send nothing, classify unknown and report the missing evidence. This limitation is part of the deliverable, not a placeholder.
- Preserve WC-6 settlement, frozen-plan and uncertain-launch protections. No API-error text, expired timer or repeated read authorizes a restart. Issues 774 and 793 retain their separate restart clarification and playbook work. Future playbook text must reference this one rule.

## Phase 1: Define safe continuation

## Task 1: Add the API-error continuation rule to the worker contract

Read the Decided block in ./source.md and existing WC-6 and Liveness supervision in src/superclaude/core/WORKER-CONTRACT.md. Add a single coordinator-owned API-error continuation subsection and an errored-state table row referencing it. Update the existing S3/L2/L3 routing only as needed to avoid a second generic nudge or ask. Clarify that continuing an interrupted API request in the same live brief is not a replacement Task. Record the same continuation message and evidence limit as the source.

Acceptance criteria:
- The contract permits input only when a fresh probe establishes both a terminal API error in the latest completed worker turn and all existing S3 idle-at-prompt conditions. A historical error, retry event, proxy count, empty input line or silence alone is insufficient. Recheck immediately before sending.
- Explicit vetoes cover busy/thinking/streaming/in-flight request, automatic retry/backoff/failover, unknown or stale evidence, person/permission prompt, pending ask, sleeping worker, person-started session, settled attempt, frozen/blocked plan and a declared silence or future cooldown/retry-after window. Unknown failover completion means S11, no typing, and L5 with missing evidence. S8 does not turn sleep into permission to restart.
- Timing uses the existing sweep and W/S3 transcript-age conditions without lowering any deadline: check at the next existing sweep after eligibility, normally 10-15 minutes from last progress at the minimum W, longer for declared waits. No timer proves failover completion. Keep costly-probe and declared-window rules.
- The existing L2 table remains the sole numeric cap authority, and API continuation consumes that same allowance. Before input, record incident identity, Task/Dispatch and lineage, evidence times, send intent and the spent allowance in run notes; after the attempt, append the receipt or unknown. Retain the allowance across sweeps/resumes; interruption never refunds it (M1). No turn-start or ambiguous receipt still spends the allowance. A new incident requires substantive resumed work followed by a distinct terminal error, not time or another sweep. Repeated error/no progress or exhausted allowance goes to L5, never a second L3 text or retry loop.
- The prescribed retry message matches ./source.md: retry only the interrupted request within the existing brief; verify uncertain tool effects, do not repeat completed work, and report worker_done when finished. Observe semantic progress at subsequent sweeps; count a real change rather than input acceptance as recovery. Report no progress by the existing 15-minute post-progress reporting deadline or at the next sweep if that deadline already passed; active resumed work is observed, never interrupted.
- WC-6 replacement/restart permissions and budgets, approval/uncertain-launch protections, and observer/sweep read-only behavior remain unchanged. The new rule explicitly distinguishes same-brief continuation from a new Task. The source's screen/recovery limitation is stated honestly, not replaced with a claim of live proof.

## Phase 2: Protect the rule with regression checks

## Task 2: Extend the existing worker-contract tests

Depends on: Task 1

Extend RULE_PHRASES in tests/skills/test_worker_contract.py using the existing _check_rule, test_contract_states_rule and test_rule_check_fails_when_rule_removed. Cover the API-error subsection, conjunction of evidence, failover and protected-session vetoes, deadline, shared cap/incident accounting, no duplicate text, message wording, exhaustion and WC-6/read-only boundaries. Add narrowly scoped mutation checks for individual safety clauses when the existing group-removal test would miss them; do not add a fake runtime classifier whose passing output would be mistaken for production behavior.

Acceptance criteria:
- Positive checks read the actual contract and fail when required error-plus-idle evidence, automatic-failover exclusion, input vetoes, shared L2 cap, allowance persistence, incident identity/reset rule, no-repeat semantics, timeout reporting, same-brief boundary or read-only observer rule is removed. Individual safety-clause removal is checked, including the before-input record clause and the after-attempt receipt-or-unknown clause (M1), not only deletion of an entire heading/group. No new dependency is introduced.
- Existing _check_rule callers keep their behavior; all pre-existing rules remain tested and no assertion is weakened merely to pass the new text. Test additions are confined to the matching contract test file.
- Run uv run pytest tests/skills/test_worker_contract.py -q and retain observed output under ./artifacts/. Run focused existing proxy checks for server-failure switching, growing parks, small streamed events and streamed error pass-through if not already observed; the baseline run passed 11 such checks without proxy changes. Do not call these a live recovery test.
- Run the relevant observer/sweep tests to confirm the read-only boundary remains unchanged, lint the changed Python test file, and run make sync-dev and make verify-sync as the repository's component checks. Retain logs under ./artifacts/; generated .claude output is never staged. Static contract success is reported separately from the unverified live recovery acceptance. Final whole-plan independent review and package archiving belong to the executor.
