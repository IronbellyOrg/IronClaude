### Variant C Rebuttal

**Updated positions and answers**

1. **C-005 and X-002: conceded.** Preserve claim Closure unchanged. Replace its work-agent requirements with concrete release checks: eligible `closed_now` or `already_closed` closeout; no outstanding hand-back; exactly one matching Dispatch in the bound project and Run; recorded terminal identity, excluding the coordinator's own terminal; complete paging; and a fresh read immediately before release confirming `reclaimable` plus `release`, unchanged identity and no conflicting activity. Shared-handle ambiguity blocks release. Require target-specific consent and afterward read back `released`. Neither `handed-off` nor two idle reads five minutes apart applies. Status alone remains insufficient.

2. **C-003 and X-003: adopt A's implementable baseline.** Local accounting and observed Orca state are separate facts. A durable run-note entry can account for a deliberate non-release without changing Orca. Report “locally retained” with its reason, alongside the actual observed state. Reserve “Orca-confirmed retained” for an observed `retained` state with its reason. No retention mutation is required. A failed or uncertain release remains visibly unverified even when its explanation is locally accounted for. Complete accounting means every in-scope row has an explanation, not that every operation succeeded.

3. **Free text and S-002: conceded.** Use closed reason codes: `person-declined`, `person-kept`, `handback-open`, `release-failed`, `not-releasable`, `identity-uncertain`. Optional explanation and reconsideration text supplement, never replace, a code. Pending permission remains a waiting question, not final retention. Proposed acceptance cases are concrete: `test_reason_codes_closed` rejects blank and unknown codes; `test_local_retention_without_mutation` accepts a documented keep while preserving observed `reclaimable`; `test_release_requires_readback` rejects success without `released`; `test_restart_after_question` accepts later exact-target consent without asking twice; `test_incomplete_pages` forbids complete accounting. Each contract wording check needs a deletion or reversal mutation. These tests do not establish live release behavior.

4. **C-002 and X-004: withdraw the general cleanup block.** Ask about release first, but unresolved, declined or failed release alone must not hold cleanup. The cleanup question discloses any retained terminal and known workspace dependency. When retention genuinely needs that workspace, obtain an explicit decision acknowledging that loss before cleanup, without bypassing existing pin, archive or retirement checks. This replaces automatic indefinite waiting with a specific decision. Silence authorizes neither operation, but release silence cannot suppress an independently authorized cleanup.

5. **C-001 and X-001: retain separate, exact-target consent. C-004: adopt B's zero-or-several-matches rule**, plus C's paging, freshness and readback. Adopt A's corrected accounting scope: only eligible closeouts count toward zero unexplained rows; open work and unidentified or other-Run rows are reported separately. Adopt A's durable per-Dispatch pending mark and its correction that an asked mark permits later consent. Use one settlement sub-bullet before Cleanup. Accept A's future amendment seam without implementing an exemption.

**New verified evidence**

Read, not Codegraph, verified /home/coder/workspaces/worktrees/IronClaude/issue-771-2/src/superclaude/core/WORKER-CONTRACT.md:451: cleanup pending also disappears when the worktree no longer exists. Therefore terminal recovery must not depend on that mark or workspace existence. Add a restart case with a missing worktree and a still-present Dispatch. Live behavior remains unchecked; no commands were run.

**Remaining disagreement**

C still prefers one question per Dispatch; A and B allow one question listing several Dispatches, with separate outcome marks. C accepts unanswered questions without expiry, so B's claimed expiry disagreement is not real. C's explicit workspace-loss acknowledgment is stricter than A and B's disclosure alone.

Converged: separate consent, independent cleanup, local reasons, fresh exact-row checks, release readback, durable recovery and unchanged claim Closure.
