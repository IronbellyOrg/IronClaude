```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.84
citations_total: 60
citations_revalidated: 60
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
finding_counts: {blocking: 1, label_high: 1, medium: 0, note: 1}
review_verdict: FAIL
```

# Pre-execution reflection

## Coverage matrix
Original extraction: [coverage-matrix.yaml](coverage-matrix.yaml), 0 parsed and 37 inferred requirements, 16 lexical matches. QA identified the source-line-22 inspection instruction omitted from extraction; [coverage-addendum.yaml](artifacts/coverage-addendum.yaml) retains it as INF-038 without altering reviewer inputs. Final candidate union: 38 inferred, 16 matched, coverage 0.4211, unmapped density 0.5789; parsed-only coverage remains null. These are deterministic word-containment scores, not 22 proven substantive omissions. All 38 quote rows passed independent validation; no union recomputation was needed after validation.

The two tasks cover contract text and its static regression checks. The scope is not a runtime detector or proof of real worker recovery. Per-card calibration scores are 0.73, 0.76 and 0.84; calibrator diversity is degraded because all available alias classes already reviewed. Executor class and underlying routed models remain unresolved. No claim of verified model independence is made.

## Inferred requirements (Pass 2)
All `source.md:<line>` citations in this table resolve to `.dev/tasks/to-do/TASK-WF-issueSummary-20261128-212940/source.md`, the pinned driving source. Quotes retain the original spelling; HTML entities only escape Markdown display. `none` means below the 0.6 lexical-containment threshold, not a substantive omission verdict.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Have the in-session coordinator recognize a worker whose turn really ended on an API error and send one safe, bounded retry message, checking for resumed progress and reporting uncertainty or exhaustion rather than looping. | source.md:11 | none; best Task 1; 13/23 |
| INF-002 | The current iteration story limits delivery to contract text and tests: do not build a detector service, change the read-only observer or alter ccsession failover. | source.md:11 | none; best Task 1; 6/17 |
| INF-003 | Production accepts silent failover (#915 D4), so an error string, quiet screen or elapsed timer must never by itself trigger input; positive error-and-idle evidence is required and no poke may fire during automatic retries or failover. | source.md:11 | none; best Task 2; 10/25 |
| INF-004 | The actual screen/transcript distinction, exact retry wording and interpretation of “within minutes” are Not known yet and must be established and recorded in the plan; if safe distinction cannot be established, send nothing and report that limit. | source.md:11 | none; best Task 1; 9/21 |
| INF-005 | Keep the existing prompt, declared-wait, sleeping-worker, approval, restart and uncertain-launch protections. | source.md:11 | containment; Task 1; 11/12 |
| INF-006 | Reconcile the new rule with these protections rather than silently replacing them. | source.md:17 | none; best Task 1; 4/8 |
| INF-007 | Add positive/negative coverage of evidence, active-failover veto, busy/unknown/person-prompt/sleeping cases, one authoritative cap, exhaustion reporting and timing. | source.md:18 | containment; Task 1; 12/19 |
| INF-008 | Do not introduce a competing retry loop or change proxy policy. | source.md:21 | none; best Task 1; 4/7 |
| INF-009 | Keep the observer read-only and its classifications unchanged. | source.md:23 | containment; Task 1; 4/5 |
| INF-010 | The existing L2 cap, proxy failure threshold and WC-6 failed-start count have different meanings; set the recovery rule once in the contract and preserve/reconcile existing limits rather than copying numbers from another retry mechanism. | source.md:27 | none; best Task 1; 14/27 |
| INF-011 | Preserve the unrelated WC-9 change from merged PR #912 when editing the shared contract. | source.md:29 | none; best Task 1; 4/12 |
| INF-012 | Before designing detection, find out what a failover looks like on a worker screen and in its transcript compared with a real API-error halt, read the failover and retry code under &#96;src/superclaude/skills/ccsession-tag/&#96; and how the retry cap relates to failover retries, and record the finding in the plan. | source.md:40 | none; best Task 1; 15/33 |
| INF-013 | Where the answer says the issue owner decides, Clay decides at the start of the story: record the answer here and in the pull request. | source.md:41 | none; best Task 1; 3/13 |
| INF-014 | #901 and #793 write the errored-state rule together (same file, WORKER-CONTRACT.md): run in sequence. | source.md:43 | none; best Task 1; 8/14 |
| INF-015 | #869 and #901 edit the same worker contract rules (errored state and supervision): run in sequence. | source.md:44 | containment; Task 1; 8/12 |
| INF-016 | #734 and #901 both edit WORKER-CONTRACT.md: run in sequence. | source.md:45 | none; best Task 1; 4/8 |
| INF-017 | #918, #20013, #788, #793 and #901 also change WORKER-CONTRACT.md (#918 and #20013 add a bullet or a sentence, #788 the WC-6 and never-start-again rules, #793 and #901 the errored-state rule): one pull request at a time; #918 keeps its bullet self-contained and does not quote WC-6. | source.md:46 | none; best Task 1; 15/28 |
| INF-018 | These are historical examples, not present permission to touch either session. | source.md:50 | none; best Task 1; 3/6 |
| INF-019 | Do not generalize a screen-only detector from these attempts. | source.md:51 | none; best Task 1; 1/4 |
| INF-020 | A coordinator unable to establish that automatic retries/failover have ended must stay unknown, send nothing and report the missing evidence. | source.md:51 | none; best Task 1; 8/14 |
| INF-021 | Keep S3's existing W and transcript-age conditions and declared-silence protection. Inspect an eligible error halt at the next existing sweep (up to 5 minutes after eligibility); normally the 10-minute minimum W gives a 10-15 minute observation window from last progress, longer for declared waits. | source.md:52 | containment; Task 1; 26/34 |
| INF-022 | Never shorten W or use elapsed time to infer failover completion. | source.md:52 | none; best Task 1; 5/9 |
| INF-023 | [coordinator API-error recovery &lt;incident&gt;] Your last turn ended on an API error. Retry the interrupted request and continue your existing brief from the first unfinished step. | source.md:53 | containment; Task 1; 12/18 |
| INF-024 | Verify any uncertain tool effect before repeating it; do not restart finished steps. If all Command: lines are done, send worker_done per WC-5. | source.md:53 | none; best Task 1; 9/17 |
| INF-025 | Treat the message as the existing L2 nudge, whose table is the sole numeric authority (one per incident, two per lineage). | source.md:54 | containment; Task 1; 10/14 |
| INF-026 | It consumes that allowance even without a proven turn start, across sweeps and coordinator resumes. | source.md:54 | containment; Task 1; 9/11 |
| INF-027 | A new incident requires observed substantive resumed work followed by a distinct terminal API-error halt; a timer, another sweep, a repeated error or an uncertain receipt cannot reset it. | source.md:54 | containment; Task 1; 18/21 |
| INF-028 | No second L3 text for this incident. On no progress or exhaustion, report via L5, never loop or restart. | source.md:54 | containment; Task 1; 10/12 |
| INF-029 | Proxy failure counts and Claude Code's retry count do not spend or reset this coordinator allowance. | source.md:54 | none; best Task 1; 6/12 |
| INF-030 | Require the latest completed worker turn's terminal API error and all positive S3 idle-at-prompt evidence, refreshed immediately before sending. | source.md:55 | containment; Task 1; 15/18 |
| INF-031 | Exclude active automatic retries, request/thinking/streaming/failover, stale error text, a pending ask, a person prompt, busy or unknown state, sleeping workers and person-started sessions. | source.md:55 | containment; Task 1; 18/22 |
| INF-032 | Any unverified eligibility condition means no input and a report. Preserve future retry-after/cooldown and declared-wait windows. | source.md:55 | containment; Task 1; 9/14 |
| INF-033 | Resume only the same brief, never bypass a blocked/frozen plan or settled attempt. This is continuation, not a new WC-6 retry Task and not L4 restart authorization. | source.md:55 | containment; Task 1; 15/19 |
| INF-034 | Change only the worker contract and its existing static regression tests. | source.md:56 | containment; Task 2; 5/7 |
| INF-035 | Do not alter proxy, observer, sweep classifications, scheduler, approvals or restart budgets; #774 remains open, so do not settle its separate restart question. | source.md:56 | none; best Task 1; 6/15 |
| INF-036 | #793 will reference the one contract-owned error rule rather than duplicating it. | source.md:56 | containment; Task 1; 5/8 |
| INF-037 | Use &#96;Refs #901&#96; unless the full original recovery acceptance is verified; do not claim a live end-to-end recovery result from static contract tests. | source.md:57 | none; best Task 2; 6/16 |
| INF-038 | Read existing fake-gateway examples for retry-twice-then-switch, parking, named fallback and streamed error events. | source.md:22 | none; best Task 2; 6/14 |

POSTSCRIPT: independent evidence-validator verified all 38 quote rows; zero row drops. See evidence-validation.md. Final union remains 38 inferred, 16 matched.

## Findings
Plan verdict: **FAIL**. The actual adversarial pipeline completed successfully with one Blocking plan finding and one Note; its independent evidence gate verified all 60 citation occurrences, with zero drops. [Merged card](adversarial/merged-review-card.md), [merged verdict](adversarial/merged-verdict.yaml), [producer contract](adversarial/adversarial/return-contract.yaml). Convergence: 1.0, no unresolved conflict or HIGH open invariant. All debate advocates, scorers and the merge executor used the same served alias; convergence is agreement, not independent model confirmation.

### Deviation D-M1: Send receipt is required before the send

- **Location:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261128-212940/TASK-WF-issueSummary-20261128-212940.md:35`.
- **Mapped tasklist item:** Task 1, with Task 2's ordering checks.
- **Spec section:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261128-212940/source.md:54`, persistent allowance and uncertain receipt.
- **Evidence:** The plan requires "send intent and receipt in run notes before input". The existing contract's L2 allowance at `src/superclaude/core/WORKER-CONTRACT.md:153` counts a nudge even without a turn start; line 162 requires its receipt to be logged.
- **Classification:** drift. **Grade:** Blocking (Decision). **Severity label:** HIGH.
- **Classification rationale:** The named Task 1 compliance check is impossible as written. An executor must impose impossible ordering or silently reinterpret the check. Current text already preserves allowance across resumes; present cap loss is not claimed. Moving all records after sending would instead expose an interruption gap and duplicate input.
- **Default remediation:** On a private plan copy, require incident identity, Task/Dispatch and lineage, evidence, send intent and allowance consumption before input; append receipt-or-unknown afterward; interruption or uncertainty never refunds. Explicitly pin before-input/after-input ordering in Task 2's individual-clause removal checks (`plan:48`).

### Deviation D-M6: Ambiguous no-turn-start wording

- **Location:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261128-212940/TASK-WF-issueSummary-20261128-212940.md:35`.
- **Mapped tasklist item:** Task 1.
- **Spec section:** `source.md:54` (source path defined above).
- **Evidence:** "No turn-start or ambiguous receipt still spends" is grammatically ambiguous. Source line 54 and `src/superclaude/core/WORKER-CONTRACT.md:153` fix the intended meaning.
- **Classification:** drift. **Grade:** Note. **Severity label:** LOW.
- **Classification rationale:** No required value changes; authoritative source/L2 text already makes consumption unambiguous.
- **Default remediation:** Record as a Note only; this finding does not start a plan fix.

### Review-inventory correction M5 (not a plan deviation)

The initial matrix omitted the explicit existing-example inspection instruction at `source.md:22`. This Medium correction is already represented by INF-038 and the coverage addendum; it does not prove inspection was skipped, increase plan Drift counts, or enter a reviser brief.

### Considered and dropped

The merge dropped the sequencing omission because plan lines 20 and 29 bind source lines 43-46 and the parent story's line-15 gate. It dropped a new live-recovery obligation because the bounded source permits fail-closed reporting, and dropped a predicted mutation-test defect because plan lines 45/48 already demand scoped clause removal. See `adversarial/merged-review-card.md:51-57` for the exact adjudication. These drops do not authorize missing runtime evidence or waive the owner's pre-design presentation investigation. The main session obtained later local comparison evidence separately; it is not credited retroactively to the pinned plan review.

Adherence from merged card: 12 base units, 10 adherent, 2 Drift (one Blocking and one Note), zero authorized expansion, necessary deviation or Regression. The review-inventory correction is outside those counts.

## Inferred-claim audit
- citations_inferred: 0. The requirement rows are quote-pinned extraction, not uncited report-claim inferences.
- No static test result is treated as proof of live worker recovery. Baseline lint is retained in verify-logs; no post-change tests exist because implementation has not started.
- Independent validator disposition: 60 verified, zero dropped, zero passed-through command citations. Full reread covered every requirement quote and narrative citation. Zero-drop audit flag is set. Confidence 0.84 is the selected base card's calibrated score, not a new calibration of the merged result. Input per-file hashes were unchanged for all 11 pinned inputs at the main-session check; the new coverage addendum is output, not a mutation of pinned source or plan.

## Recommendations
### Recommendation R-M1: Correct causal ordering on a private plan copy

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261128-212940/TASK-WF-issueSummary-20261128-212940.md` (repair copy, never this placed original).
- **Change:** Separate pre-input durable reservation/intent from post-input receipt-or-unknown, preserve allowance on interruption, and add Task 2's explicit clause-removal check for both stages. Repair only M1 through workflow's surgical helper/restricted reviser.
- **Verifier:** A fresh read-only re-review compares the placed replacement with the archived original, confirms M1 resolved and no new blocker, after the quick schema gate.
- **Linked deviation(s):** D-M1.
- **Priority:** P0.

M6 remains a Note. M5 is a review-inventory correction already recorded, not a product follow-up or plan repair. No issue creation is authorized or needed for these review bookkeeping items.
