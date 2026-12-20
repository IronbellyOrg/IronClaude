review: 1 of 3

# Specification critique — `/sc:pr-submit` merge guard (#375)

| Review metadata | Value |
|---|---|
| Candidate | `/tmp/avo-sb/b1-AST-DS-a1/cand/TASK-WF-designSpec-20261107-075614/candidate.md` |
| Candidate SHA-256 | `044809e3a963fad395cfbe0988bece975650a3adf17176893665d92338bd3481` — verified |
| Requirements | `./source.md`, revision v3 |
| Requirements SHA-256 | `a865f397468a076c9c070c031f807b44d9cccd91059b2ad5efb1b926090ba10a` |
| Repository snapshot | `73a6ca64f3f40397d8bfa2ef18e5ac0336a4d1c5` |
| Reviewer model | `gpt-6.3-astra` |
| Review mode | First review, critique, full candidate |
| Review date | 2026-12-20 |
| Blocking findings | 6 |
| Follow-up candidates | 3 Medium, 1 minor |

## Executive assessment

**The plan is not ready for execution against the supplied checkout.** Its most consequential problem is that the checkout already contains the merge guard, including regression protections that the candidate's prescribed decision tables would remove.

There are also defects independent of that baseline mismatch. The specified resume interface lacks the target SHA needed to prove publication; the all-`HELD` no-op rule can release a draft while a later cycle still has unpublished fixes; and the repository-resolution acceptance criteria require incompatible behavior.

The candidate does establish several useful contracts correctly: write-ahead mutation records, separate guard and push recovery, per-cycle edit counts, explicit authority ceilings, fake-CLI testing, and the distinction between local verification and disposable-PR release gates. Those should be retained.

## Coverage and verification evidence

I reviewed all 13 tasks, their acceptance criteria and dependencies, the candidate's constraints, and all ten sections of the source design. I inspected the existing implementation, protocol, command, user documentation, and relevant tests.

| Claim | Status | Evidence / justification | Source |
|---|---|---|---|
| The candidate matches the requested input | Verified | SHA-256 matches the supplied digest exactly. | `candidate.md` |
| The source design describes an earlier repository state | Verified | Its facts identify master `e8db2fe6`; the supplied repository is at `73a6ca64`. The earlier commit does not resolve in this checkout. | `source.md` §1; local Git inspection |
| The guard already exists in the supplied checkout | Verified | The enum already has 45 members, the parser accepts the flag, the guard module and script are tracked, and the run log and protocol already integrate them. | `models.py:25`, `fsm.py:115`, `merge_guard.py:69`, `run_log.py:206`, `SKILL.md:301` |
| Registering the flag again breaks parser construction | Verified | An isolated, in-memory second registration raised `ArgumentError: argument --merge-guard: conflicting option string: --merge-guard`. | `fsm.py:81-120`; offline runtime probe |
| Resume needs the intended target, not merely a publication boolean | Verified | With identical guard, read and publication inputs, the existing implementation returned `HOLD` without a target, `RELEASE` with a matching target and `HOLD` with a different target. | `merge_guard.py:528-572`; offline runtime probe |
| The existing checkout protects later cycles and reconciles resolved failures | Verified | Existing regression tests exercise cycle rebinding, failed mutations that landed, and retirement of resolved failure allowances. | `test_merge_guard.py:1160-1298`, `test_merge_guard_scenarios.py:964-1003` |
| Repository fallback and strict scoping are different contracts | Verified | The origin-resolution tests require fallback to a fake upstream parent; `_repo_scoped` expressly exempts the resolution idiom. | `test_static_grep.py:107-133`, `test_static_grep.py:534-595` |
| Relevant existing tests pass | Verified | **259 passed in 5.21 seconds**, using UV, the installed project dependencies and the checkout's source, with bytecode/cache writes disabled. | Guard unit, protocol, scenario, script and parser tests; two origin-resolution tests |
| Live GitHub behavior | Unverified | No live GitHub calls were made. The disposable-PR checks remain open. | `source.md` §8 |

The first isolated Python probe could not import `yaml`. Retrying through UV with the installed SuperClaude environment succeeded. The repository's full suite, lint, formatting and synchronization checks were not run; this was a read-only plan review, not execution of Tasks 1–13.

## Guard Condition Boundary Table

The following table covers the guard-bearing requirements of the candidate and its incorporated decision tables. `GAP` identifies a finding below, not an automatic blocking classification.

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |
|---|---|---|---|---|---|---|
| Existing component | T2, T3, T6–T13 | Zero/Empty | Guard absent | True | Add the new component and integrations | OK |
| Existing component | T2, T3, T6–T13 | Legitimate Edge Case | Guard already implemented | False | Add the same enum names, flag and protocol components again | GAP F1 |
| Ordinal authority | T4, T6, T11 | Zero/Empty | `ordinal=0` | False | No guard mutation | OK |
| Ordinal authority | T4, T6, T11 | One/Minimal | `ordinal=1` | False | No guard mutation | OK |
| Ordinal authority | T4, T9, T11 | Legitimate Edge Case | `ordinal=2` | False | No guard mutation; report local-only fixes where applicable | OK |
| Ordinal authority | T4, T6 | Maximum/Overflow | `ordinal=3` | True | Guard enabled subject to mode and cycle eligibility | OK |
| Mode | T4, T6, T9 | Sentinel Value Match | `off` | False | No mutation; L3 prints the unprotected notice | OK |
| Mode | T6 | Legitimate Edge Case | `label` | False | Parser rejects unsupported mode | OK |
| Cycle identity | T3 | Zero/Empty | `n=0` | False | Raise `ValueError` | OK |
| Cycle identity | T3 | One/Minimal | `fix-1`, `ci-1` | True | Valid non-conflict identifiers | OK |
| Cycle identity | T3, T4 | Sentinel Value Match | `sync-1`, `conflict-1` | False | Never engage the guard | OK |
| Cycle allocation | T3 | Typical | Existing `fix-1`, `fix-2` | True | Allocate `fix-3` | OK |
| Finding eligibility | T8, T10 | Zero/Empty | No verified routed findings | False | Do not engage | OK |
| Finding eligibility | T8, T10 | One/Minimal | One verified Medium finding routed to fix | True | Engage once for the cycle | OK |
| Finding eligibility | T8, T10 | Typical | Multiple eligible findings in one cycle | True | One engagement, shared cycle identity | OK |
| Original draft | T3, T4, T11 | Sentinel Value Match | First read is draft | True | Disable without claiming ownership or readying | OK |
| Original draft | T3, T11 | Legitimate Edge Case | Resume after the run's own engagement | False | Preserve original state from the record | OK |
| Guard fold | T3 | Zero/Empty | No guard events | False | Return `None` | OK |
| Guard fold | T3 | One/Minimal | First request settled `not_applied` | False | Erase the record; next request establishes a fresh baseline | OK |
| Guard fold | T3 | Legitimate Edge Case | Ready request settled `not_applied` | False | Restore the preceding phase and clear the pending key | OK |
| Retry accounting | T3, T4 | One/Minimal | One unresolved failed call | True | Allow one uncertain transition | OK |
| Retry accounting | T3, T4 | Legitimate Edge Case | Failed call landed; retry confirms unchanged | False | No toggle credited under the specified unchanged-settle rule | GAP F6 |
| Retry accounting | T3, T4 | Maximum/Overflow | Two resolved failures followed by two external transitions | False | Cumulative allowance can conceal the external round trip | GAP F6 |
| Held-cycle identity | T3, T4 | Typical | Same held cycle | True | `NOOP(already_held)` | OK |
| Held-cycle identity | T3, T4, T8 | Legitimate Edge Case | Different cycle reuses a held draft | True | Same no-op leaves the old publication identity in place | GAP F3 |
| Timeline | T4, T8 | Zero/Empty | `transitions=None` | False | Halt at engagement or hold after engagement | OK |
| Timeline | T4, T8 | Sentinel Value Match | `complete=False` | False | Halt at engagement or hold after engagement | OK |
| Timeline | T4 | Typical | `observed == run_toggles` and expected state | True | Classify `ok` | OK |
| Timeline | T4, T8 | Legitimate Edge Case | Complete but `observed < run_toggles` | False | Classifier says unreadable, but engagement table can authorize engagement | GAP F5 |
| Timeline | T4 | Maximum/Overflow | `observed > run_toggles + slack` | False | Classify `foreign`; disable at the applicable checkpoint | OK |
| Live state | T4 | Sentinel Value Match | Held phase, live ready | False | Classify `foreign` | OK |
| PR openness | T4, T7, T8 | Typical | `OPEN` | True | Continue applicable decision | OK |
| PR openness | T4, T7, T11 | Sentinel Value Match | `CLOSED` or `MERGED` | False | Halt `pr_not_open`; no subsequent push | OK |
| Edit count | T4, T8, T11 | Zero/Empty | Current cycle has zero edits | True | Release with `no_edits` | OK |
| Edit count | T4, T8, T11 | One/Minimal | One edit and no completed push | False | Hold | OK |
| Edit count | T4, T11 | Legitimate Edge Case | Earlier editing cycle; current cycle has zero edits | True | Use current-cycle count, not run-wide count | OK |
| Publication | T4, T11 | Typical | Completed push and matching head | True | Release with `pushed` | OK |
| Publication | T4, T11 | Legitimate Edge Case | Completed push and moved head | False | Hold | OK |
| Resume publication | T4, T8 | Zero/Empty | No dangling push, `published=False` | False | No publication-based release | OK |
| Resume publication | T4, T8 | Typical | `published=True`, target unavailable to decision | Indeterminate | Re-enter release without the required target input | GAP F2 |
| Resume publication | T4, T8 | Sentinel Value Match | `landed`, target unavailable to decision | Indeterminate | Same missing head proof | GAP F2 |
| Resume publication | T4, T11 | Sentinel Value Match | `not_landed` | False | Hold through re-drive | OK |
| Resume publication | T4, T11 | Sentinel Value Match | `ambiguous` | False | Hold for ambiguous remote tip | OK |
| Resume authority | T4, T9 | Legitimate Edge Case | Pending request at ordinal 2 or with `off` | False | Report before reconciliation; do not mutate | OK |
| Resume reconciliation | T4 | One/Minimal | Matching live direction and exactly one additional transition | True | Confirm as `resume_reconciled` | OK |
| Resume reconciliation | T4 | Typical | Unchanged live direction and unchanged count | False | Settle `not_applied` | OK |
| Resume reconciliation | T4 | Legitimate Edge Case | Nonmatching direction but excess or unreadable transitions | Indeterminate | State mismatch alone satisfies the stated `not_applied` example | GAP F7 |
| Release retry | T8, T11 | One/Minimal | First ready call fails | True | Retry once | OK |
| Release retry | T8, T11 | Maximum/Overflow | Both attempts fail | False | Retain pending state; report held | OK |
| Script target | T7 | Typical | Explicit valid repository | True | Scope every PR/API operation | OK |
| Script target | T7 | Legitimate Edge Case | Origin lookup fails; repository omitted | False | Existing resolution test requires an unscoped default lookup | GAP F4 |
| Script arguments | T7 | Zero/Empty | Missing PR number | False | Exit 2 | OK |
| Script arguments | T7 | One/Minimal | Numeric PR number | True | Accept the argument | OK |
| Script dependencies | T7 | Sentinel Value Match | Missing CLI or `jq` | False | Exit 127 | OK |
| Script mutation | T7 | Legitimate Edge Case | Already in target state | False | Return `changed:false`, no mutation | OK |
| Script verification | T7 | Legitimate Edge Case | Mutation verification disagrees | False | Return `verify_failed` | OK |
| Resume destination | T8, T10, T11 | Typical | Published review-fix cycle | True | Release before applicable re-trigger | OK |
| Resume destination | T8, T10, T11 | Legitimate Edge Case | Published CI-fix cycle | True | Fresh-path CI re-poll is stated; recovery destination needs distinction | GAP F8 |
| Wave 0 scope | T9 | Legitimate Edge Case | Unconditional resume hook plus L3-only notice | Indeterminate | Bullet must contain the notice but the test rejects an L3 condition | GAP F9 |
| Release gate | T1, T12, T13 | Sentinel Value Match | Live checks still open | False | Record them as open; no claim of live verification | OK |

**Input-class applicability:** Numeric threshold classes apply to ordinals, cycle numbers, counts and attempts. They do not apply independently to closed string enums, Boolean flags or named recovery branches. The classifier has no fixed maximum counter; its meaningful upper boundary is the computed allowance plus one. Unsupported modes and ordinals are parser-boundary cases. Existing-file presence, phase transitions and publication evidence are evaluated by state combinations rather than artificial numeric maxima.

## Quantity Flow Diagram

The candidate describes three count-changing pipelines relevant to correctness.

```text
[Review findings: N]
    -> [Verified: V <= N]
    -> [Medium-or-higher: M <= V]
    -> [Routed to fix: R <= M]
    -> [Engage decisions: 0 if R=0, otherwise 1 per cycle]
    -> [Applied edits: E >= 0]
    -> [Push: 0 or 1 per cycle]
    -> [Release: 0 or 1 confirmed transition per cycle]
    -> [Re-trigger: eligible review cycles only]

[Guard requests: Q]
    -> [Settles paired by idempotency key: S <= Q]
    -> [Outstanding requests: U = Q - S]
    -> [Confirmed transitions: T]
    -> [Unresolved failed mutations: F]
    -> [Maximum explainable observed transitions: T + U + F]
         F6: The plan does not retire resolved failure allowances.

[Completed pushes: P]
    -> [Filter by held cycle identity: C <= P]
    -> [Publication evidence: Boolean C > 0]
    -> [Compare live head against that cycle's target SHA]
         F2: The Boolean loses the target needed by resume.
         F3: The held identity can still identify an earlier cycle.
```

The first pipeline correctly distinguishes findings from applied edits. The second and third pipelines do not preserve all the information required by their downstream consumers.

# Blocking findings

## === REQUIREMENTS AND INTEGRATION ANALYSIS ===

### F1 — The prescribed implementation starts from a repository state that no longer exists here

**Severity:** CRITICAL · **Blocking:** Yes · **Priority:** High  
**Expert perspectives:** Wiegers, Fowler, Crispin  
**Affected tasks:** 2–13

An implementer who follows the stated text as written builds duplicate enum members, a duplicate `--merge-guard` registration and duplicate protocol integrations, and that implementation is wrong because those components already exist in the supplied checkout and registering the argument again raises an argparse conflict.

The candidate assumes that `EventType` has 43 members and that the merge-guard module, script and tests are new files. The checkout instead contains:

- Both guard event names and the 45-member enum in `src/superclaude/pr_submit/models.py:25-103`.
- The flag and `SkillArgs` integration in `src/superclaude/pr_submit/fsm.py:73-156`.
- The public exports in `src/superclaude/pr_submit/__init__.py:74-90`.
- The tracked `merge_guard.py`, `set-draft-state.sh`, protocol reference and four guard test files.
- The flag, report field and wave hooks in `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:241-314`.
- The command and user-guide documentation in `src/superclaude/commands/pr-submit.md:81-94` and `docs/user-guide/commands.md:519`.

The exact 43-member test the candidate says to rename is already a 45-member test. The existing protocol tests also reject duplicate Wave 0 and Wave 3/6/8 bullets.

This is not merely an obsolete citation. Applying the prescribed additions literally breaks the parser and conflicts with existing acceptance checks. Replacing the existing files wholesale would additionally discard regression protections described in F2, F3 and F6.

**Recommendation:** Rebase the plan onto the supplied checkout. Change already-satisfied creation tasks into verification or explicitly scoped delta tasks. Preserve the existing regression tests. If the intended target is instead the historical pre-feature checkout, identify and provide that baseline before execution.

**Quality impact:** Prevents immediate parser failure and destructive replacement of a working feature.

## === ARCHITECTURE AND RECOVERY ANALYSIS ===

### F2 — The resume interface cannot prove that the completed push is still the PR head

**Severity:** CRITICAL · **Blocking:** Yes · **Priority:** High  
**Expert perspectives:** Fowler, Nygard, Hohpe  
**Affected tasks:** 4, 8, 11; source §§4.1, 4.2, 5

An implementer who follows the stated text as written builds a pure `resume_decision` that receives a publication Boolean but no intended target SHA, and that implementation is wrong because it cannot distinguish a correctly published head from a head that moved after publication.

Task 4 specifies:

```text
resume_decision(*, mode, ordinal, guard, read, pending, dangling_branch, published)
```

The folded guard fields in Task 3 contain no `target_sha`. `GuardRead.head_sha` is the **current** head, not the intended target. The module cannot consult the log independently because it is pure.

Consider these two histories:

| Input / fact | History A | History B |
|---|---|---|
| Held cycle | `fix-1` | `fix-1` |
| Recorded push target | `aaa` | `bbb` |
| Current PR head | `aaa` | `aaa` |
| Matching `push_completed` exists | Yes | Yes |
| `published` | `True` | `True` |
| Dangling branch | `None` | `None` |
| Required decision | Release | Hold |

All the prescribed resume inputs are identical, yet the required outcomes differ. Testing only `published=True` cannot resolve this.

The existing implementation already solves the distinction by accepting `target_sha` and passing it into `release_decision` in `merge_guard.py:528-572`. The protocol explicitly obtains it from the held cycle's push record in `refs/merge-guard.md:168-180`. The existing regression test `test_resume_row_4_holds_on_a_moved_head_or_unknown_target` enforces the behavior.

**Recommendation:** Preserve the target-SHA input and explicitly require the caller to obtain it from the matching normal or recovered push record. Require resume cases for matching, moved and missing targets. A completed push is not a zero-edit release.

**Quality impact:** Prevents both premature readiness and indefinitely held PRs after a valid completed push.

### F3 — Reusing a held draft does not transfer publication ownership to the new cycle

**Severity:** CRITICAL · **Blocking:** Yes · **Priority:** High  
**Expert perspectives:** Nygard, Whittaker, Hohpe  
**Affected tasks:** 3, 4, 8, 11; source §§4.1, 4.2, 4.6

An implementer who follows the stated text as written builds an engagement decision that returns `NOOP` for every `HELD` guard, and that implementation is wrong because a previous cycle's completed push can then release the draft while the latest cycle's fixes remain unpublished.

Task 4 incorporates all 11 engagement rows from source §4.1. Row 7 returns `NOOP(already_held)` without distinguishing cycle identities. Task 3 makes publication depend on the folded guard's `cycle_id`.

**Adversarial sequence attack:** The invariant that readiness belongs to the current remediation cycle fails when a later cycle inherits an already-held draft.

1. `fix-1` engages, edits and successfully pushes SHA A.
2. The release read has an unreadable timeline. The PR stays draft and monitoring continues.
3. A later verified finding starts `fix-2`. Engagement returns `NOOP(already_held)`.
4. The run applies edits for `fix-2` but crashes before its push.
5. The folded guard still identifies `fix-1`.
6. `held_cycle_published` finds the earlier completion for `fix-1`. The live head is still A.
7. Resume can release the draft even though `fix-2` exists only locally.

The existing checkout explicitly prevents this with `GuardAction.REBIND`, a no-mutation confirmed settle and an updated cycle identity. See `merge_guard.py:437-443`, `refs/merge-guard.md:74` and `test_guard_rebinds_a_held_guard_to_the_next_cycle` in `test_merge_guard_scenarios.py:964-1003`.

**Recommendation:** Preserve the distinction between same-cycle no-op and different-cycle rebinding. Require the folded guard to follow the new cycle without a remote mutation or toggle increment. Retain both crash scenarios: the later cycle has pushed, and the later cycle has not pushed.

**Quality impact:** Protects the feature's central safety invariant across repeated remediation cycles.

### F4 — The script's strict repository-scoping requirement conflicts with its mandatory fallback tests

**Severity:** CRITICAL · **Blocking:** Yes · **Priority:** High  
**Expert perspectives:** Fowler, Whittaker, Crispin  
**Affected task:** 7; source §§4.4, 7

An implementer who follows the stated text as written builds a script that must make every CLI call with an explicit repository argument or repository API path, and that implementation is wrong because the required origin-resolution tests also demand a bare `gh repo view` fallback that has neither.

Task 7 requires both:

- Every `gh` call carries `--repo "$REPO"` or a `repos/${REPO}/...` path.
- The script passes the existing `_RESOLUTION_SCRIPTS` resolution tests.

The dependency is explicit:

- `test_repo_resolution_prefers_origin_over_gh_default` requires the literal `gh repo view --json nameWithOwner`.
- `test_repo_resolution_runs_origin_first_then_falls_back` requires a failed origin lookup to resolve to the stub's `upstream/parent`.
- `_repo_scoped` permits the special resolution idiom separately from `--repo` and `repos/`.

See `tests/pr_submit/test_static_grep.py:107-133` and `tests/pr_submit/test_static_grep.py:534-595`.

The current script contains precisely this fallback at `scripts/set-draft-state.sh:61`. Its existing recorded-call test supplies an explicit `--repo`, so it does not exercise failed-origin fallback.

The acceptance criteria therefore cannot all be satisfied literally. The fallback also matters for the project's fork-only boundary: a default lookup can choose a different repository from the intended origin.

**Recommendation:** Resolve the contract explicitly. Prefer failing closed when neither an explicit target nor a valid origin can be established. Adapt the script-specific resolution test accordingly, while continuing to require explicit repository scope on every PR and API operation. Do not treat the generic fallback test as proof of fork safety.

**Quality impact:** Removes an unpassable acceptance condition and prevents a repository-targeting error from being hidden behind a permissive static check.

## === REQUIREMENTS CONSISTENCY ANALYSIS ===

### F5 — A complete but short timeline both must halt engagement and can authorize it

**Severity:** MAJOR · **Blocking:** Yes · **Priority:** High  
**Expert perspectives:** Wiegers, Adzic, Whittaker  
**Affected tasks:** 4, 8; source §§3, 4.1

An implementer who follows the stated text as written builds a classifier that labels a short timeline `unreadable` and an engagement decision that can nevertheless return `ENGAGE`, and that implementation is wrong because Task 8 requires an unreadable timeline at engagement to halt before any edit.

The contradictory conditions are directly testable:

| Field | Value |
|---|---|
| Prior guard phase | `RELEASED` |
| Baseline | `0` |
| Run toggles | `2` |
| Reported transitions | `1` |
| Timeline complete | `True` |
| PR state | `OPEN` |
| Live draft | `False` |

Task 4's classifier returns `unreadable` because `1 < 2`. The incorporated engagement table then:

1. Does not match row 8, because the timeline is complete and the count is non-null.
2. Does not match row 9, because `unreadable` is not `foreign`.
3. Reaches row 11 and returns `ENGAGE`.

Task 8's acceptance criterion requires a halt for an unreadable timeline at engagement.

The runtime probe reproduced `unreadable` followed by `ENGAGE`. The existing test `test_only_a_failed_or_incomplete_read_halts_at_engage` in `test_merge_guard_protocol.py:299-335` expressly distinguishes this case.

**Recommendation:** Make the protocol, decision table and acceptance criteria agree. If retaining the checkout's behavior, narrow the engagement halt requirement to failed or incomplete timeline reads and explicitly distinguish a complete-but-short history. If the owner's unconditional unreadable-at-engage policy is authoritative, change the decision table and its corresponding regression expectation instead. Do not leave contradictory requirements for the implementer to resolve.

**Quality impact:** Establishes a testable, consistent failure policy before any remediation edits.

### F6 — The fold loses a landed transition and retains resolved failure allowances

**Severity:** CRITICAL · **Blocking:** Yes · **Priority:** High  
**Expert perspectives:** Nygard, Hohpe, Whittaker  
**Affected tasks:** 3, 4, 11; source §§4.1, 4.2

An implementer who follows the stated text as written builds a fold that credits no transition for an unchanged successful retry and retains the earlier failed-mutation count, and that implementation is wrong because subsequent recovery can misclassify the run's own completed mutation or conceal a user's draft-state round trip.

Task 3 specifically requires that `settled(ready, confirmed, not changed)` add no toggle. The source effect table increments `failed_mutations` on failure without a corresponding retirement rule.

**Adversarial accumulation attack:** The transition-count invariant fails when failures survive successful retries.

Consider a baseline of zero:

| Event | Actual transitions | Candidate's stated `run_toggles` |
|---|---:|---:|
| `fix-1` engages | 1 | 1 |
| Ready mutation lands but its client verification fails | 2 | 1 |
| Retry finds ready and confirms `changed:false` | 2 | 1 |
| `fix-2` engages | 3 | 2 |
| `fix-2` ready mutation lands before a crash | 4 | 2 |

Task 4's stated reconciliation condition expects `observed == run_toggles + 1`, which is `4 == 3` here. It cannot recognize the completed ready request under the stated count.

There is a second failure mode: after two unsuccessful ready calls that did **not** land and whose retries subsequently succeeded, a cumulative allowance of two can absorb a person's ready-then-draft round trip. The classifier then loses the distinction between resolved failures and external transitions.

The existing core tracks unresolved failures by cycle and direction and retires them on a confirming settle. See `merge_guard.py:261-285` and these passing regression tests:

- `test_a_failed_attempt_that_landed_is_counted_exactly_after_its_retry`
- `test_a_resolved_failure_no_longer_widens_the_count_for_a_persons_toggles`
- `test_an_unresolved_failure_keeps_one_allowance_and_no_more`

**Recommendation:** Preserve the existing resolved-failure accounting. Distinguish an ordinary unchanged settle from an unchanged retry that proves an earlier failed attempt landed. Specify when an uncertainty allowance is retired and require the existing multi-cycle regression cases.

**Quality impact:** Preserves meaningful foreign-toggle detection and prevents avoidable ambiguous recovery in later cycles.

# Follow-up candidates

These findings are nonblocking under the requested first-review grading rule. A safe implementation is possible without changing the stated goal, but the plan should remove the ambiguities.

## === RECOVERY AND TESTING ANALYSIS ===

### F7 — `not_applied` is described by live-state mismatch alone

**Severity:** MAJOR · **Grade:** Medium · **Priority:** Medium  
**Expert perspectives:** Adzic, Whittaker, Gregory  
**Affected tasks:** 4, 11

Task 4 describes `not_applied` as the live state not matching the pending request. A nonmatching state can also follow external transitions or an unreadable timeline. In those circumstances, the live state alone does not establish that the request never landed.

For example, an unsettled ready request can be followed by a ready transition and a manual conversion back to draft. The live state differs from the request, but treating the request as definitely unapplied loses evidence of external activity.

The incorporated source also mentions `classify_toggles`, so an implementer can reasonably apply that check first. The defect is the absence of an explicit precedence and count requirement in the acceptance example, rather than an unavoidable wrong result.

**Recommendation:** Require a readable, non-foreign history and an explainable unchanged transition count before settling `not_applied`. Test mismatched state with excess transitions, incomplete history and a failed live read. Preserve `test_resume_row_3_reconcile_reasons` and the existing failure-allowance tests.

**Quality impact:** Reduces ambiguity in crash reconciliation and protects user intent.

### F8 — Resume does not explicitly distinguish a CI-fix push from a review-fix push

**Severity:** MAJOR · **Grade:** Medium · **Priority:** Medium  
**Expert perspectives:** Cockburn, Hohpe, Newman  
**Affected tasks:** 8, 10, 11

Task 10 correctly describes releasing a CI-fix cycle before the CI re-poll. The resume and crash-test descriptions in Tasks 8 and 11 instead describe release before the re-trigger without explicitly distinguishing push kinds.

The distinction is operationally significant. `crash_resume_plan` in `conflicts.py:1511-1545` routes a landed CI push to `wave8_ci_wait`. A review-fix push can instead resume at S5a. The existing test `test_resume_row_4_sends_a_ci_cycle_to_the_ci_wait_and_not_to_the_re_trigger` checks precisely that separation.

The candidate does not explicitly require a CI re-trigger, so applying the wrong continuation would require choosing the broader reading of its recovery wording.

**Recommendation:** State both recovery destinations and add a scenario asserting that a recovered CI-fix push releases or holds as appropriate, then resumes CI without posting a review re-trigger, reply or resolution.

**Quality impact:** Prevents a recovery-only divergence from the normal CI workflow.

### F9 — The Wave 0 acceptance criterion conflates the loading condition with the notification condition

**Severity:** MAJOR · **Grade:** Medium · **Priority:** Medium  
**Expert perspectives:** Wiegers, Crispin  
**Affected task:** 9

The candidate requires one Wave 0 bullet that both loads the reference without an L3 condition and prints a notice specifically at L3 with `--merge-guard off`. Its acceptance criterion says the test must fail when the bullet names an L3 or `draft` condition.

A whole-bullet prohibition would reject the required notification sentence. A test confined to the loading clause would be consistent with the intended behavior. The existing test in `test_merge_guard_protocol.py:407-421` already excludes the permitted notification wording and event names from its gate scan.

**Recommendation:** Scope the prohibition expressly to the resume/reference-loading clause. Keep the separately conditional `off` notification in the same flat bullet.

**Quality impact:** Avoids an unnecessarily brittle text test while preserving all-ordinal resume authority.

## === PLAN STRUCTURE ANALYSIS ===

### F10 — Direct consumption of the pre-build record is not consistently declared

**Severity:** MINOR · **Grade:** Note · **Priority:** Low  
**Expert perspectives:** Wiegers, Gregory  
**Affected tasks:** 9, 10, 12, 13; source §10

Tasks 9, 10 and 12 use pins or literal constants from Task 1's artifact. Task 13 compares its final results with Task 1's baseline. Their dependency paths reach Task 1 transitively, but they do not name it directly.

The source asks for a dependency line for every earlier task whose output is consumed. The existing paths nevertheless enforce the prerequisite, so this does not by itself produce an incorrect execution order.

**Recommendation:** Name Task 1 directly in tasks that consume its artifact if explicit producer-consumer traceability is required by the workflow's plan-authoring convention.

**Quality impact:** Improves traceability without changing the executable dependency order.

## Panel synthesis

| Review dimension | Score / 10 | Assessment |
|---|---:|---|
| Clarity | 8 | Detailed task scopes and generally concrete acceptance criteria |
| Completeness | 7 | Broad coverage, but important recovery data and state transitions are missing |
| Testability | 7 | Strong test inventory; conflicting expectations and obsolete baseline assumptions remain |
| Consistency | 5 | Embedded decision tables contradict protocol requirements and existing regression contracts |
| Implementation readiness | 4 | The prescribed creation sequence cannot safely be applied to the supplied checkout |
| **Overall** | **6.2** | **Substantial revision required before execution** |

### Consensus

The requirements, architecture, reliability, adversarial-testing and quality perspectives agree on the following:

1. Establish the actual implementation baseline before authorizing the plan.
2. Preserve publication evidence and cycle ownership through recovery.
3. Preserve exact accounting for failed and subsequently confirmed transitions.
4. Resolve the contradictory script-scoping and unreadable-timeline requirements.
5. Keep the owner-controlled live release gate open. Passing offline tests does not establish live draft behavior.

The principal policy choice still requiring clarification is whether a complete-but-short timeline must halt engagement or may proceed under the existing implementation's distinction. The plan should express one answer consistently.

The specification would benefit from a subsequent `--focus correctness` review because it combines mutable replay state, numeric transition allowances, multiple publication paths and capability ceilings. No additional review was started.

## Reviser brief

Repair only blocking findings **F1, F2, F3, F4, F5 and F6** in the candidate. Revise only the text those findings name. Prefer deleting or narrowing obsolete requirements to adding new mechanisms. Preserve existing working behavior and regression coverage where they satisfy the stated goal. Do not revise the Medium or minor follow-up candidates in this blocking pass.

Each added paragraph or table must cite the applicable finding ID. Report the candidate's byte size before and after revision and the bytes added and deleted per finding. Return the revised candidate once, without awarding it a PASS. End the revision output with a `fixmap-v1` block containing one JSON object per blocking ID: `applied` with a one-sentence reason naming the changed hunk, or `rejected` with a reason beginning `declined <id>` and explaining why.

## Findings block

```findings-v1
{"id":"F1","severity":"CRITICAL","blocking":true,"category":"unpassable-check","anchor":"a `--merge-guard` argument with `dest=\"merge_guard\"`","refs":["Task 2","Task 3","Task 6","Tasks 7-13","source §1","source §6"],"claim":"The supplied checkout already implements the guard, so the prescribed additions duplicate existing components and registering the flag again raises an argparse conflict."}
{"id":"F2","severity":"CRITICAL","blocking":true,"category":"contradiction","anchor":"`resume_decision(*, mode, ordinal, guard, read, pending, dangling_branch, published)`","anchor2":"each re-enter `release_decision` with `push_completed=True`","refs":["Task 3","Task 4","Task 8","Task 11","source §4.1","source §4.2","source §5"],"claim":"The pure resume interface receives no intended target SHA and therefore cannot distinguish a matching published head from a moved head requiring HOLD."}
{"id":"F3","severity":"CRITICAL","blocking":true,"category":"safety","anchor":"`engage_decision(*, mode, ordinal, cycle_id, guard, read)` (all 11 rows, first match wins","refs":["Task 3","Task 4","Task 8","Task 11","source §4.1 engage row 7","source §4.6"],"claim":"The unconditional already-held no-op leaves a later remediation cycle bound to an earlier completed push, allowing resume to ready the PR while the later fixes remain unpublished."}
{"id":"F4","severity":"CRITICAL","blocking":true,"category":"contradiction","anchor":"every `gh` call carries `--repo \"$REPO\"` or a `repos/${REPO}/...` path","anchor2":"the script passes the `_RESOLUTION_SCRIPTS` origin-URL resolution tests","refs":["Task 7","source §4.4","source §7","test_repo_resolution_prefers_origin_over_gh_default","test_repo_resolution_runs_origin_first_then_falls_back"],"claim":"The mandatory origin-resolution tests require an unscoped default repository lookup that violates the candidate's every-call scoping rule and can select the upstream parent."}
{"id":"F5","severity":"MAJOR","blocking":true,"category":"contradiction","anchor":"`unreadable` for a failed, incomplete or short timeline","anchor2":"engage failure and an unreadable timeline at engage halt with `terminal_halted` reason `draft_guard_unavailable` before any edit","refs":["Task 4","Task 8","source §3","source §4.1 engage rows 8-11"],"claim":"A complete but short timeline is classified unreadable yet can reach ENGAGE under the required first-match table despite the mandatory unreadable-at-engage halt."}
{"id":"F6","severity":"CRITICAL","blocking":true,"category":"contradiction","anchor":"`settled(ready, confirmed, not changed)` adds no toggle","anchor2":"`resume_reconciled` (live state matches the request and observed equals `run_toggles + 1`)","refs":["Task 3","Task 4","Task 11","source §4.1","source §4.2","test_a_failed_attempt_that_landed_is_counted_exactly_after_its_retry","test_a_resolved_failure_no_longer_widens_the_count_for_a_persons_toggles"],"claim":"The unchanged-retry fold rule leaves landed mutations uncredited and resolved failure allowances outstanding, causing incorrect later reconciliation and potentially masking external toggles."}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"`not_applied` (live state does not match)","refs":["Task 4","Task 11","source §4.1 resume row 3"],"claim":"The nonmatching-state example omits the readable and explainable transition-count conditions needed to distinguish an unapplied request from ambiguous external activity."}
{"id":"F8","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"crash after a normal `push_completed` (no dangling window, `published` true) releases before the re-trigger","refs":["Task 8","Task 10","Task 11","source §5","crash_resume_plan"],"claim":"The recovery instructions do not explicitly distinguish a published CI-fix cycle's return to the CI wait from a review-fix cycle's S5a continuation."}
{"id":"F9","severity":"MAJOR","blocking":false,"category":"other","anchor":"when it names an L3 or `draft` condition","refs":["Task 9","source §4.5","source §10"],"claim":"The wording permits a whole-bullet gate check that would reject the separately required L3-only off notification rather than checking only the resume-loading clause."}
{"id":"F10","severity":"MINOR","blocking":false,"category":"other","anchor":"using the pins recorded in `./artifacts/pre-build-gate.md`","refs":["Task 9","Task 10","Task 12","Task 13","source §10"],"claim":"Several consumers of the pre-build artifact declare Task 1 only transitively rather than naming its output dependency directly."}
```

verdict: FAIL