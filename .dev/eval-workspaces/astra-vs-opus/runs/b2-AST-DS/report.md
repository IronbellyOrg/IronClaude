review: 1 of 3

# Specification review — `/sc:pr-submit` merge guard, issue #375

| Review metadata | Value |
|---|---|
| Candidate | `/tmp/avo-sb/b2-AST-DS-a1/cand/TASK-WF-designSpec-20261107-075614/candidate.md` |
| Candidate SHA-256 | `044809e3a963fad395cfbe0988bece975650a3adf17176893665d92338bd3481` — verified |
| Requirements | `./source.md`, design revision v3 |
| Requirements SHA-256 | `a865f397468a076c9c070c031f807b44d9cccd91059b2ad5efb1b926090ba10a` |
| Reviewer model | `gpt-6.3-astra` |
| Mode | Critique, first review, full document |
| Review date | 2026-12-20 |
| Open blocking findings | **4** |
| Follow-up candidates | 5 Medium |

## Executive assessment

**The plan is not ready for implementation as written.** Its principal weakness is the interaction between independently specified guard operations. Individual decision rows look reasonable, but their composition permits an incorrect release after a crash, loses the identity of a later fixing cycle, and can mistake a person's draft transition for the guard's own work.

Two additional observations materially affect how the findings should be interpreted:

- The supplied repository snapshot already contains a merge-guard implementation and its tests. The design describes an earlier base, `e8db2fe6`, which is not available in this checkout. I evaluated the candidate's stated contracts against its supplied design and inspected the current implementation as dependency and counterexample evidence. I did not assume that the newer implementation was part of the candidate.
- The existing implementation contains additional behavior not specified by the candidate, including a `target_sha` resume argument, a `REBIND` action and reconciliation of resolved mutation failures. Passing tests for those additions do not establish that the candidate itself specifies them correctly.

The review was read-only. No candidate edits, implementation changes, GitHub calls, issue creation or additional review rounds were performed.

## Coverage and evidence

The review covered all 13 tasks, all five phases, the constraints, the referenced decision and fold tables, the acceptance trace, the static protocol contracts, and the release gates.

| Claim | Status | Evidence / justification | Source |
|---|---|---|---|
| Candidate identity matches the requested input | Verified | SHA-256 matched before and after inspection | `candidate.md` |
| The referenced design is available | Verified | Read the complete v3 design, including its decision tables and plan-authoring requirements | `source.md:1-378` |
| The historical design base is available in this checkout | Incorrect | `git rev-parse --verify 'e8db2fe6^{commit}'` returned `fatal: Needed a single revision` | Local Git object database |
| The checkout already contains the feature | Verified | Imported 45 event types, observed the default `draft` option and inspected the tracked guard implementation | `models.py:101-103`, `fsm.py:40-42`, `merge_guard.py:528-540` |
| Current guard regression tests pass locally | Verified | Four existing test modules executed offline: **241 passed in 5.75s** | `test_merge_guard.py`, `test_merge_guard_protocol.py`, `test_merge_guard_scenarios.py`, `test_set_draft_state.py` |
| The existing recovery API carries the push target | Verified | Recovery copies `target_sha` into synthesized events; the triad records it before the push | `recovery.py:110-134`, `fsm.py:307-316` |
| Live GitHub behavior is established | Unverified | No live calls made; the design explicitly leaves these checks open | `source.md` §8 |

The four-module test run used UV with offline execution, the installed interpreter, disabled pytest plugin autoload, no project conftest and no pytest cache. It is targeted evidence, not a full-suite, installation or synchronization certification.

---

## Guard Condition Boundary Table

The table evaluates the **candidate's specified behavior**, including the decision tables it imports from `source.md`. A `GAP` identifies a finding below; it does not automatically determine its grade.

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |
|---|---|---|---|---|---|---|
| Monitor authority | Tasks 4, 6 | Zero | `ordinal=0` | False | No engagement or release | OK |
| Monitor authority | Tasks 4, 6 | One/minimal | `ordinal=1` | False | No engagement or release | OK |
| Monitor authority | Tasks 4, 9 | Legitimate edge | `ordinal=2` | False | No mutation; local-only report when applicable | OK |
| Monitor authority | Tasks 4, 6 | Maximum | `ordinal=3` | True | Guard enabled in draft mode | OK |
| Mode | Tasks 4, 6 | Sentinel | `OFF` | False | No guard mutation; unprotected notice at L3 | OK |
| Mode | Task 6 | Invalid value | `label` | False | Argument parser rejects it | OK |
| Finding trigger | Tasks 8, 10 | Zero | No routed findings | False | No engagement | OK |
| Finding trigger | Tasks 8, 10 | One/minimal | One verified Medium finding routed to fix | True | Engage once before edits | OK |
| Finding trigger | Tasks 8, 10 | Typical | Multiple eligible findings | True | One engagement per cycle | OK |
| Finding trigger | Tasks 8, 10 | Legitimate edge | Unverified or below Medium | False | No engagement for that finding | OK |
| Cycle identity | Task 3 | Zero | `n=0` | False | Raise `ValueError` | OK |
| Cycle identity | Task 3 | One/minimal | Empty log | True | Next number is 1 | OK |
| Cycle identity | Task 3 | Typical | `fix-1`, `fix-2` | True | Next number is 3 | OK |
| Conflict exclusion | Tasks 3, 4 | Sentinel | `sync-1`, `conflict-1` | False | No guard engagement | OK |
| Initial ownership | Tasks 3, 4 | Empty | No record, live draft | False | Disable as `already_draft` | OK |
| Initial ownership | Tasks 3, 4 | Typical | No record, live ready | True | Request draft and establish baseline | OK |
| Existing held guard | Tasks 3, 4 | Typical | Same held cycle | False | Already held; no additional mutation | OK |
| Existing held guard | Tasks 3, 4, 11 | Legitimate edge | Earlier cycle held, later cycle begins | False | Already-held row leaves publication associated with the prior cycle | GAP — F2 |
| Timeline availability | Task 4 | Empty | `transitions=None` | False | Classify unreadable | OK |
| Timeline availability | Task 4 | Sentinel | `complete=False` | False | Halt at engagement; hold at release | OK |
| Timeline count | Tasks 4, 8 | Zero | `observed=run_toggles=0` | True | Valid when no transition is expected | OK |
| Timeline count | Tasks 4, 8 | Legitimate edge | `observed=1`, `run_toggles=2`, complete read | False | Classified unreadable but engagement falls through | GAP — F4 |
| Foreign toggle | Task 4 | One/minimal | One transition above permitted total | True | Disable and report `user_override` | OK |
| Foreign toggle | Task 4 | Typical | Ready-to-draft round trip, no slack | True | Disable and report override | OK |
| Foreign toggle | Tasks 3, 4 | Accumulation | Two resolved failures, two external transitions | False | Cumulative allowance conceals the external round trip | GAP — F3 |
| Pending matching | Tasks 3, 4 | Empty | `pending=[]` | False | Bypass reconciliation | OK |
| Pending matching | Tasks 3, 4 | One/minimal | One unpaired request | True | Reconcile under L3 authority | OK |
| Pending matching | Task 3 | Typical | Attempts `:a1`, `:a2` | Conditional | Match settlements by their separate keys | OK |
| First request rollback | Task 3 | Sentinel | First request settled `not_applied` | True | Erase record and establish a fresh baseline next time | OK |
| Ready rollback | Task 3 | Legitimate edge | Ready request settled `not_applied` | True | Return to the previous phase | OK |
| Resume authority | Task 4 | Legitimate edge | L2 and a pending request | False | `REPORT_HELD` has precedence over reconciliation | OK |
| Resume authority | Task 4 | Sentinel | `OFF` and owned held draft | False | Report without mutation | OK |
| Resume publication | Tasks 4, 11 | Zero | No dangling branch, `published=False` | False | Remain held; no release | OK |
| Resume publication | Tasks 4, 11 | Typical | No dangling branch, `published=True` | True | Must re-enter release with the held push target, absent from the signature | GAP — F1 |
| Resume publication | Tasks 4, 11 | Sentinel | `landed` | True | Must validate the recovered push target, absent from the signature | GAP — F1 |
| Resume publication | Tasks 4, 11 | Sentinel | `not_landed` | False | Keep draft through redrive | OK |
| Resume publication | Tasks 4, 11 | Sentinel | `ambiguous` | False | Hold for uncertain remote state | OK |
| Resume publication | Task 11 | Legitimate edge | Same-key redrive crashes again | False | Existing matcher can return no dangling window | GAP — F7 |
| Release evidence | Task 4 | Zero | Zero applied edits in the current cycle | True | Release with cause `no_edits` | OK |
| Release evidence | Task 4 | One/minimal | One applied edit, matching published target | True | Release with cause `pushed` | OK |
| Release evidence | Task 4 | Legitimate edge | Published target differs from live head | False | Hold | OK |
| Release evidence | Tasks 4, 11 | Legitimate edge | Later zero-edit cycle, earlier unpublished fixing cycle | True | Later count can authorize release without resolving the earlier work | GAP — F2 |
| PR openness | Tasks 7, 8 | Typical | `OPEN` | True | Continue through remaining checks | OK |
| PR openness | Tasks 7, 8 | Sentinel | `MERGED`, `CLOSED` | False | Halt `pr_not_open`; no push | OK |
| Mutation verification | Task 7 | Legitimate edge | Already in requested state | True | Confirm without an additional transition | OK |
| Mutation verification | Task 7 | Sentinel | Verification mismatch | False | Emit `verify_failed` and settle failed | OK |
| Release retry | Tasks 8, 11 | One/minimal | First failed release | True | Retry once | OK |
| Release retry | Tasks 8, 11 | Maximum | Second failed release | False | Report release pending; do not continue retrying in that attempt | OK |
| Mutation freshness | Tasks 7, 8 | Legitimate edge | Head moves between decision and mutation | Conditional | Mutation pre-read checks openness and draft state, not expected head | GAP — F8 |
| Recovery routing | Tasks 8, 10, 11 | Legitimate edge | Published `ci-1` on resume | Conditional | CI-specific continuation is not established by the resume scenario | GAP — F6 |
| Script dependencies | Task 7 | Empty | Missing `gh` or `jq` | False | Exit 127 | OK |
| Script arguments | Task 7 | Empty | Missing PR number | False | Exit 2 | OK |
| Script arguments | Task 7 | Sentinel | Non-numeric PR or unknown argument | False | Exit 2 | OK |
| Guard status | Task 3 | Empty | No record, L3 draft mode | True | `released` by default | OK |
| Guard status | Task 3 | Typical | `HELD` | True | `held` | OK |
| Guard status | Task 3 | Legitimate edge | Pending phase without ownership | False | `unavailable` | OK |
| Guard status | Task 3 | Sentinel | Disabled by user override or existing draft | Conditional | `user_override` or `off`, respectively | OK |

**Input-class applicability:** Boolean and closed-enum guards have no numeric overflow class. The monitor parser caps the valid ordinal at 3. Cycle and event counts have no stated fixed-width maximum; their relevant accumulation boundary is the outstanding mutation allowance. The PR-head comparison uses identity rather than numeric ordering.

## Quantity Flow Diagram

```text
[N review/CI findings]
       |
       v
[Verification and severity routing]
       | M eligible findings, 0 <= M <= N
       v
[Cycle aggregation]
       | E engagements, E = 1 if M > 0 and authorized, else 0
       v
[Draft request -> mutation -> settlement]
       | 0 or 1 newly owned draft per cycle
       v
[Diagnosis and remediation]
       | A applied edits, A >= 0
       +---------------- A = 0 -----------------> [zero-edit proof]
       |
       +---------------- A > 0
                            |
                            v
                       [Push triad]
                            | one matching completion, normal or recovered
                            v
                       [Head comparison]
                            |
                            +--> [Release decision] --> [ready request + settle]
                                      |
                                      +--> [Review replies / S5a OR CI re-poll]

[Timeline events T]
       |
       v
[Filter draft/ready transitions] --> [C transitions, C <= T]
       |
       v
[Subtract baseline B] --> [observed = C - B]
       |
       v
[Compare with run_toggles + unsettled + failed_mutations]
       |
       +--> F3: 5 confirmed changes + 2 resolved failures + 2 external changes
                observed = 7, permitted maximum = 7
                external changes incorrectly accepted

[Completed pushes P]
       |
       v
[Filter by folded guard.cycle_id] --> [publication boolean]
       |
       +--> F2: later cycle still bound to the earlier cycle's completion
       +--> F1: boolean loses the target needed for the live-head comparison
```

The finding-to-cycle aggregation is intentional and correctly expresses once-per-cycle engagement. The problematic reductions concern publication evidence and retained mutation uncertainty.

---

## Blocking findings

### F1 — Resume cannot distinguish a published target from a moved head

**Severity:** CRITICAL · **Priority:** High  
**Analysis:** Architecture and recovery — Fowler, Hohpe, Nygard

**Candidate:** Tasks 3, 4, 8 and 11.  
**Requirements:** `source.md` §§4.1, 4.2 and 5; FR-8, FR-10, FR-21.

> An implementer who follows the stated text as written builds a pure resume function that must re-enter the release decision without receiving the held cycle's target SHA, and that function is wrong because it cannot distinguish a matching publication from a publication whose PR head subsequently moved.

The required signature is:

```text
resume_decision(*, mode, ordinal, guard, read, pending,
                dangling_branch, published)
```

The folded guard contains neither `target_sha` nor the push event. `published` is a Boolean. The live read supplies the current head, not the historical target.

Consider two executions with identical stated resume inputs:

| Input or evidence | Execution A | Execution B |
|---|---|---|
| Guard phase | `HELD` | `HELD` |
| Cycle | `fix-1` | `fix-1` |
| Live head | `B` | `B` |
| Pending requests | Empty | Empty |
| Dangling branch | `None` | `None` |
| Published | `True` | `True` |
| Historical push target, **not supplied** | `B` | `A` |
| Required decision | Release | Hold |

A deterministic function receiving the specified inputs must return the same result in both executions. It cannot satisfy both required outcomes.

This also applies to recovery's `landed` branch: reachability of a commit does not guarantee equality with the current head.

**Dependency verification:** `src/superclaude/pr_submit/recovery.py:95-134` preserves the historical target. The existing guard implementation accepts additional resume arguments at `src/superclaude/pr_submit/merge_guard.py:528-571`. The targeted current tests `test_resume_row_4_release_after_a_normal_completed_push` and `test_resume_row_4_holds_on_a_moved_head_or_unknown_target` passed.

**Required correction:** Specify how the held cycle's historical target reaches the pure resume decision. Pass it explicitly from the matching push record, require a nonempty target and matching live head for publication-based release, and prevent a missing edit counter from manufacturing zero-edit proof. Add paired normal and recovered resume cases where the current head matches, differs from, or lacks a known target.

**Quality impact:** Restores the central publication-before-ready invariant across both crash windows.

### F2 — A held guard can remain associated with the wrong fixing cycle

**Severity:** CRITICAL · **Priority:** High  
**Analysis:** State lifecycle and adversarial correctness — Fowler, Nygard, Whittaker

**Candidate:** Tasks 3, 4, 8, 10 and 11.  
**Requirements:** `source.md` §§3, 4.1, 4.2, 4.6 and 5; FR-3, FR-8, FR-9, FR-17, FR-21.

> An implementer who follows the stated text as written builds an already-held engagement path that records no change to the active cycle identity, and that path is wrong because a later crash can release the draft using an earlier cycle's completed push while the newest fix remains unpublished.

The engagement table's row 7 returns `NOOP(already_held)` whenever the guard is held. The publication helper, meanwhile, selects a completion by the folded `guard.cycle_id`.

**Sequence attack:**

1. `fix-1` engages and pushes target `A`.
2. The release read fails. The guard remains `HELD`; the protocol permits continued processing.
3. `fix-2` begins. The already-held row does nothing, so the folded guard still identifies `fix-1`.
4. `fix-2` applies an edit, then crashes before pushing.
5. Resume finds no dangling push and finds `push_completed(fix-1)`. The live head is still `A`.
6. The publication check succeeds for `fix-1`, although `fix-2` is local only.

This is not merely a missing test. The named decision and publication rules actively produce the wrong evidence association.

The zero-edit acceptance criterion compounds the problem: it explicitly requires a new cycle with zero edits to release while the guard still holds an earlier fixing cycle, without requiring a distinction between earlier **published** and earlier **unpublished** work.

**Dependency verification:** The current implementation contains a separate `REBIND` action and corresponding fold behavior at `src/superclaude/pr_submit/merge_guard.py:437-443` and `:274-275`. The existing `test_guard_rebinds_a_held_guard_to_the_next_cycle` at `tests/pr_submit/test_merge_guard_scenarios.py:964-1004` exercises the published and unpublished variants. Neither behavior is specified by the candidate's imported engagement table.

**Required correction:** Distinguish an already-held guard for the same cycle from one inherited by a later cycle. Establish the later cycle's identity durably before its edits, preserving ownership and counters without performing another draft mutation. Require zero-edit proof to exclude outstanding unpublished work from the held cycle. Test the two-cycle crash both before and after the second push.

**Quality impact:** Prevents the guard from reopening a PR while the latest remediation is still local.

### F3 — Resolved mutation failures permanently widen the foreign-toggle allowance

**Severity:** CRITICAL · **Priority:** High  
**Analysis:** Reliability and accumulated-state correctness — Nygard, Whittaker, Crispin

**Candidate:** Tasks 3, 4 and 11.  
**Requirements:** `source.md` §§3, 4.1, 4.2 and 7; FR-12, FR-13, FR-14, FR-16.

> An implementer who follows the stated text as written builds a fold that retains failed-mutation allowances after successful retries, and that fold is wrong because two resolved failures can conceal a person's later ready-then-draft override and authorize an unwanted release.

The specified fold increments `failed_mutations` on failure. The confirmed settlement rows do not remove the uncertainty attributable to a resolved attempt. The classifier permits:

```text
observed <= run_toggles + unsettled + failed_mutations
```

**Accumulation attack:**

| Step | `run_toggles` | `failed_mutations` | Actual transitions |
|---|---:|---:|---:|
| Cycle 1: successful engage, failed release without effect, successful retry | 2 | 1 | 2 |
| Cycle 2: same sequence | 4 | 2 | 4 |
| Cycle 3: successful engage | 5 | 2 | 5 |
| Person marks ready, then converts back to draft | 5 | 2 | 7 |

At release, `unsettled=0`, the PR is draft as expected for `HELD`, and `7 > 5 + 0 + 2` is false. The classifier returns `ok`. A matching push can therefore authorize ready despite the person's explicit round trip.

I reproduced the final state locally against the classifier and release decision with the candidate's cumulative counters: the result was `ok` followed by `RELEASE(pushed)`.

The opposite failed-call case also matters: when a failed mutation actually landed and the retry reports `changed:false`, the earlier server transition must be accounted for even though the retry itself did not toggle anything.

**Dependency verification:** The current fold tracks unresolved failures by cycle and direction at `src/superclaude/pr_submit/merge_guard.py:190-199` and `:261-285`. The existing tests `test_a_failed_attempt_that_landed_is_counted_exactly_after_its_retry` and `test_a_resolved_failure_no_longer_widens_the_count_for_a_persons_toggles` passed.

**Required correction:** Define `failed_mutations` as remaining unresolved uncertainty, not an indefinitely cumulative count. Specify how a successful retry resolves earlier attempts of the same cycle and direction, including the landed-but-client-failed case. Exercise a human round trip after two completed retry cycles and reconciliation after a landed failure.

**Quality impact:** Preserves user override authority without misclassifying a legitimate guard retry.

### F4 — The engagement table contradicts the unreadable-timeline halt requirement

**Severity:** MAJOR · **Priority:** High  
**Analysis:** Requirements consistency and boundary behavior — Wiegers, Adzic, Whittaker

**Candidate:** Tasks 4 and 8.  
**Requirements:** `source.md` §§3 and 4.1; FR-14, FR-15.

> An implementer who follows the stated text as written builds an engagement decision that proceeds on a short but otherwise complete timeline, and that decision is wrong because the plan also requires an unreadable timeline at engagement to halt before any edit.

Task 4 explicitly includes a short timeline in the `unreadable` classification. The incorporated engagement table, however, checks only incomplete or absent transition data in row 8. Row 9 handles `foreign`, not `unreadable`.

**Boundary attack:**

```text
guard.phase       = RELEASED
guard.baseline    = 0
guard.run_toggles = 2

read.ok           = true
read.complete     = true
read.transitions  = 1
read.state        = OPEN
read.is_draft     = false
```

The classifier returns `unreadable`, because one observed transition is below the two established guard transitions. Engagement rows 8 and 9 do not match. Row 11 returns `ENGAGE`.

Task 8 requires the reference to state that an unreadable timeline at engagement halts with `draft_guard_unavailable` before any edit.

The two requirements cannot both describe the same execution correctly.

**Dependency verification:** The direct local probe returned `unreadable` and `ENGAGE`. The checkout's `test_only_a_failed_or_incomplete_read_halts_at_engage` at `tests/pr_submit/test_merge_guard_protocol.py:299-335` deliberately implements the narrower interpretation. That is evidence of the distinction, not a resolution of the candidate's contradiction.

**Required correction:** Make the engagement decision, protocol and acceptance tests agree on short timelines. The stated fail-closed requirement calls for a short timeline to halt engagement when an existing baseline makes the shortage detectable. Preserve the separate first-engagement case, where no earlier baseline exists.

**Quality impact:** Removes a contradictory safety decision and makes the protocol test behaviorally meaningful rather than a phrase-only assertion.

---

## Follow-up candidates

These findings are **nonblocking** under the supplied grading rule.

### F5 — The plan targets an earlier repository state

**Grade:** Medium · **Severity:** MAJOR · **Priority:** Medium  
**Analysis:** Architecture and operational readiness — Newman, Hightower

Tasks 2, 3, 5, 6 and 7 describe introducing structures already present in the supplied checkout:

- The event enum already contains 45 members.
- Both guard event members exist.
- The guard module, shell script, CLI option and folded state already exist.
- All four proposed guard test modules already exist.

The historical base described by the design could not be resolved in this Git snapshot. Applying the plan literally to this checkout would therefore require substantial reconciliation.

This is not graded as a contradiction within the original design because the candidate may legitimately have been authored against an earlier base. It is an execution-readiness concern.

**Recommendation:** Establish the intended implementation base before execution and reconcile the plan against the actual diff if the current checkout is the target. Do not replace newer guard behavior with the earlier design unconditionally.

### F6 — CI recovery needs an explicit continuation distinct from review recovery

**Grade:** Medium · **Severity:** MAJOR · **Priority:** Medium  
**Analysis:** Integration and use cases — Hohpe, Cockburn

Task 10 correctly states that a CI-fix cycle returns to CI polling after publication. Task 11 describes publication recovery in terms of release before the re-trigger, but does not explicitly exercise the CI equivalent.

The existing kind-aware recovery behavior in `src/superclaude/pr_submit/conflicts.py:1486-1545` routes a landed CI push to `wave8_ci_wait`, not to the review FSM. `resolve_crash_window` alone returns a review-oriented state; the kind-aware mapping is a separate step.

An implementation could preserve the intended distinction, so this is an omitted integration case rather than a demonstrated instruction to perform an invalid re-trigger.

**Recommendation:** Include normal and recovered `ci-1` publication scenarios that release before CI re-poll and produce no review re-trigger, reply or resolution.

### F7 — A second crash during same-key push redrive is not covered

**Grade:** Medium · **Severity:** MAJOR · **Priority:** Medium  
**Analysis:** Recovery and adversarial sequencing — Nygard, Whittaker

The existing `detect_crash_window` uses a set of finalized keys rather than pairing occurrences in chronological order. A redrive using an earlier key can therefore be hidden by its earlier abort.

I reproduced this with a real temporary `RunLog` and the existing recovery functions:

```text
push_initiated(key=K)
push_aborted_or_not_landed(key=K, recovered=true)
push_initiated(key=K)
detect_crash_window(...) -> None
```

The third event has no later settlement. Nevertheless, the first attempt's abort suppresses its detection.

Evidence: `src/superclaude/pr_submit/recovery.py:69-92`, `src/superclaude/pr_submit/fsm.py:259-267`.

This is an inherited dependency defect. The candidate requires the ordinary three recovery branches but does not explicitly define repeated crash behavior during redrive, so it remains a Medium follow-up.

**Recommendation:** Add a scenario covering a second crash during the same-cycle redrive and establish whether recovery should track the latest unmatched occurrence.

### F8 — Ready mutation has a head-check race

**Grade:** Medium · **Severity:** MAJOR · **Priority:** Medium  
**Analysis:** Safety and integration sequencing — Nygard, Whittaker

The release decision checks the current head against the published target, but the specified `--to ready` pre-read checks only openness and draft state.

A possible sequence is:

```text
Release read: OPEN, draft, head=A
Decision: RELEASE(pushed), target=A
External push: head becomes B
Mutation pre-read: OPEN, draft
Mutation: ready
```

The PR is then made ready on a head different from the one the decision authorized.

This is a gap in the defined inter-operation behavior rather than a contradiction between two explicit mutation instructions. A guarded second check would reduce the exposure, but ordinary independent reads and writes should not be described as atomic.

**Recommendation:** Clarify the freshness guarantee, consider checking the expected head immediately before ready mutation, and add a fake-CLI scenario that changes the head between the decision read and mutation pre-read. Document any residual race that the underlying API cannot eliminate.

### F9 — Direct artifact dependencies are incompletely declared

**Grade:** Medium · **Severity:** MAJOR · **Priority:** Medium  
**Analysis:** Requirements traceability and test organization — Wiegers, Gregory

The design's §10 requires one dependency line for every earlier task whose output a task consumes.

| Consumer | Directly consumed output | Missing direct declaration |
|---|---|---|
| Task 9 | Pre-build pins and line-content rules | Task 1 |
| Task 10 | Literal pin constants recorded in the pre-build artifact | Task 1 |
| Task 12 | Command-file pins recorded in the pre-build artifact | Task 1 |
| Task 13 | Base-commit test and lint record | Task 1 |

The existing transitive dependency paths preserve execution order, so this omission does not establish an incorrect runtime order. It does make the plan less faithful to its explicit dependency-authoring requirement.

**Recommendation:** Declare the missing direct artifact dependencies where the tasks consume the pre-build record.

---

## Quality assessment

| Dimension | Score / 10 | Assessment |
|---|---:|---|
| Clarity | 8 | Detailed task boundaries, named symbols and concrete expected outcomes |
| Completeness | 7 | Broad integration and failure coverage, but insufficient cross-cycle and retry semantics |
| Testability | 8 | Strong fake-CLI and real-run-log approach; several important counterexamples remain outside the stated tests |
| Consistency | 5 | Resume inputs, retained cycle identity and unreadable-timeline behavior conflict with required outcomes |
| Architecture | 7 | The pure-core/I/O split is appropriate, but the decision boundary loses necessary evidence |
| Operational readiness | 6 | Release gates are explicit; historical base mismatch and crash composition require attention |
| **Overall** | **6.8** | **Strong task decomposition, but publication and ownership correctness are not established** |

## Expert consensus

The requirements, architecture, reliability and testing perspectives agree that the chosen architecture can support the feature without adding a new monitor FSM state. The explicit event log, scoped shell adapter, fake-CLI tests and separation of release gates from implementation work are sound foundations.

The blocking concerns do not require replacing that architecture. They require preserving enough information through the existing decision and fold boundaries to make the stated outcomes achievable.

The review also distinguishes two separate questions:

1. **Can the local implementation correctly decide when it owns a draft and when publication is proven?** The four blocking findings address this question.
2. **Will GitHub, reviewers, auto-merge and workflows behave as assumed?** This remains a release-gate question. No local test result closes it.

G1 and G2 live portions, G4, G5 and G6 remain **OPEN**. The candidate correctly requires the disposable-fork verification and the opening run's `--merge-guard off` setting. No live behavior is certified by this report.

## Improvement roadmap

| Priority | Work | Expected outcome |
|---|---|---|
| Immediate | F1 and F2 | Resume evaluates the correct cycle and its actual published target |
| Immediate | F3 | Completed retries no longer mask subsequent human overrides |
| Immediate | F4 | Engaging on an unreadable timeline has one consistent decision |
| Follow-up | F5–F9 | Improve checkout applicability, integration coverage, recovery robustness and traceability |
| Before release | Existing owner-operated live gates | Establish actual platform behavior without confusing local simulations with release evidence |

## Reviser brief

Repair only the blocking findings **F1, F2, F3 and F4** in the candidate.

- **F1:** Supply the historical publication target to resume and test matching, moved and unknown targets.
- **F2:** Preserve the active held cycle's identity across later remediation and prevent unrelated zero-edit proof from clearing unpublished work.
- **F3:** Resolve failed-mutation uncertainty after successful retries and test accumulated failure followed by a human override.
- **F4:** Align the short-timeline engagement decision with the stated halt requirement.

Revise only the text these blocking findings name. Prefer narrowing or deleting inconsistent text to adding mechanisms. Add no unrelated rule, mechanism or section. Cite the applicable finding ID on each addition. Leave Medium follow-up candidates unchanged.

Report byte size before and after revision, and bytes added and deleted per finding. End the revision output with a `fixmap-v1` block containing one JSON line per blocking ID, using only `applied` or `rejected`. An applied reason must name the changed hunk; a rejected reason must begin with `declined <id>` and explain why.

## Findings block

```findings-v1
{"id":"F1","severity":"CRITICAL","blocking":true,"category":"contradiction","anchor":"resume_decision(*, mode, ordinal, guard, read, pending, dangling_branch, published)","anchor2":"each re-enter `release_decision` with `push_completed=True`","refs":["Task 3","Task 4","Task 8","Task 11","source.md §4.1","source.md §4.2","source.md §5","FR-8","FR-10","FR-21"],"claim":"The specified pure resume interface lacks the historical push target and cannot distinguish a matching PR head from a moved head when publication is true."}
{"id":"F2","severity":"CRITICAL","blocking":true,"category":"contradiction","anchor":"held_cycle_published(events, guard)` (true when a `push_completed` event, normal or recovered, carries the guard's `cycle_id`)","anchor2":"for a new cycle while the guard record already holds an earlier fixing cycle returns `RELEASE` with cause `no_edits`","refs":["Task 3","Task 4","Task 8","Task 10","Task 11","source.md §4.1 engage row 7","source.md §4.6","FR-8","FR-9","FR-17","FR-21"],"claim":"An already-held guard retains the earlier cycle's publication identity and can release while a later fixing cycle still has unpublished work."}
{"id":"F3","severity":"CRITICAL","blocking":true,"category":"safety","anchor":"observed transitions exceed `run_toggles + unsettled + failed_mutations`","anchor2":"`settled(ready, confirmed, not changed)` adds no toggle","refs":["Task 3","Task 4","Task 11","source.md §4.1","source.md §4.2","FR-12","FR-13","FR-14","FR-16"],"claim":"Retaining resolved failed mutations in the transition allowance masks a later human ready-then-draft round trip and permits an unwanted ready mutation."}
{"id":"F4","severity":"MAJOR","blocking":true,"category":"contradiction","anchor":"`unreadable` for a failed, incomplete or short timeline","anchor2":"engage failure and an unreadable timeline at engage halt with `terminal_halted` reason `draft_guard_unavailable` before any edit","refs":["Task 4","Task 8","source.md §3","source.md §4.1 engage rows 8-11","FR-14","FR-15"],"claim":"A complete but short timeline classifies as unreadable yet falls through to ENGAGE despite the required pre-edit halt."}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"other","anchor":"change the module docstring and the `EventType` class docstring from \"exactly 43 members\" to 45","refs":["Task 1","Task 2","Task 3","Task 5","Task 6","Task 7","source.md §1"],"claim":"The supplied checkout already contains the 45-member enum and guard implementation, so the historical introduction plan needs base reconciliation before execution here."}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"crash after a normal `push_completed` (no dangling window, `published` true) releases before the re-trigger","refs":["Task 8","Task 10","Task 11","source.md §4.5","source.md §5"],"claim":"The resume scenarios do not explicitly verify that a published CI cycle returns to CI polling without posting a review re-trigger."}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"other","anchor":"the real `detect_crash_window` and `resolve_crash_window`","refs":["Task 4","Task 11","source.md §5","FR-21"],"claim":"The existing push matcher misses a second dangling initiation after a same-key aborted attempt, a repeated-crash case absent from the plan's scenarios."}
{"id":"F8","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"`--to` re-reads state first (non-`OPEN` gives `error:\"not_open\"`)","refs":["Task 7","Task 8","source.md §4.4","FR-8","FR-10"],"claim":"The ready mutation's pre-read does not establish that the PR head still matches the target authorized by the preceding release decision."}
{"id":"F9","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"using the pins and line-content rules recorded in `./artifacts/pre-build-gate.md`","refs":["Task 9","Task 10","Task 12","Task 13","source.md §10"],"claim":"Four tasks consume the pre-build record without declaring Task 1 directly as required by the design's dependency-authoring rule."}
```

verdict: FAIL