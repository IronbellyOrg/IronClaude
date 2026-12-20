review: 1 of 3

# Specification critique — `/sc:pr-submit` merge guard (#375)

| Review metadata | Value |
|---|---|
| Candidate | `TASK-WF-designSpec-20261107-075614/candidate.md` |
| Candidate SHA-256 | `044809e3a963fad395cfbe0988bece975650a3adf17176893665d92338bd3481` — verified |
| Design source | `./source.md`, revision v3 |
| Source SHA-256 | `a865f397468a076c9c070c031f807b44d9cccd91059b2ad5efb1b926090ba10a` |
| Repository snapshot | `73a6ca64f3f40397d8bfa2ef18e5ac0336a4d1c5` |
| Reviewer | `gpt-6.3-astra` |
| Review mode | Critique, first review, full document |
| Findings | 6 blocking, 2 Medium, 1 minor |
| Review decision | Revision required |

## Executive assessment

The plan is **not ready for execution as written**. Its task decomposition, fake-GitHub testing strategy, crash-recovery scenarios and release-gate distinction are strong. However, the proposed recovery interface cannot establish the required publication proof, the prescribed state transitions can incorrectly release a draft containing unpublished work, and the repository-resolution contract permits a mutation against the wrong repository.

There is also a material baseline discrepancy: the supplied repository already contains the merge-guard implementation and its tests. Several additions prescribed by the candidate would duplicate existing definitions or regress protections present in the checkout.

### Quality assessment

| Dimension | Score | Assessment |
|---|---:|---|
| Clarity | 8/10 | Precise task descriptions and acceptance criteria, with several conflicting instructions. |
| Completeness | 7/10 | Broad scenario coverage, but incomplete recovery inputs and cycle-transition semantics. |
| Testability | 8/10 | Strong executable checks; some expectations conflict with the actual dependencies. |
| Consistency | 5/10 | Baseline drift and contradictions between the decision tables, operational requirements and acceptance checks. |
| Operational safety | 5/10 | Incorrect-target mutations and premature draft release remain possible under the prescribed behavior. |

## Coverage and verification

Reviewed all 13 tasks against the candidate’s constraints, `source.md` §§1–10, and the relevant repository dependencies.

| Area | Evidence inspected | Status |
|---|---|---|
| Event enum and log folding | `models.py`, `run_log.py`, `test_run_log.py`, `test_codex_reviews.py` | Verified |
| Flag and public interfaces | `fsm.py`, `merge_guard.py`, `__init__.py`, `test_skill_parse.py` | Verified |
| Decision tables and recovery | `merge_guard.py`, `recovery.py`, `conflicts.py`, guard unit and scenario tests | Verified; discrepancies below |
| Repository scoping | `set-draft-state.sh`, `retrigger-review.sh`, `_RESOLUTION_SCRIPTS`, `_repo_scoped`, fake executable | Verified; unsafe fallback reproduced |
| Protocol integration | `SKILL.md`, `refs/merge-guard.md`, `refs/loop-guard.md`, protocol and static tests | Verified |
| Documentation and classifications | `commands/pr-submit.md`, both user guides, `WRITE_VERB_CLASSIFICATION` | Verified |
| Live GitHub behavior | G1 and G2 live portions, G4–G6 | **OPEN — not tested** |

**Executable evidence:** 244 focused tests passed in 5.45 seconds, using the checkout’s sources, an offline UV environment and the existing fake-`gh` fixtures. The checks covered the four merge-guard test modules, the repository-resolution fallback, flag parsing and the 45-member enum.

The first isolated Python import failed because that environment lacked PyYAML. Verification succeeded using the installed UV tool environment with the checkout’s source directory first on the import path.

The design identifies its historical base as `e8db2fe6`. That commit could not be resolved in the supplied snapshot. Consequently, the passing tests demonstrate the behavior of the **available implementation**, not that the proposed plan is executable against its historical base.

No candidate edits, live GitHub calls, full-suite execution, implementation changes or additional review were performed. This is a single-reviewer assessment. The findings block was accepted by the review merger, which returned `FAIL` and `REVISE`.

## Guard Condition Boundary Table

Notation: `r = run_toggles`, `s = unsettled + failed_mutations`, `o = transitions − baseline`.

Equivalent outcomes are grouped. Finite modes, phases and branch names have no numeric overflow class. Counters have no declared maximum except the single release retry. Null cases apply where a read, record or publication proof may be absent.

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |
|---|---|---|---|---|---|---|
| Authority | T4, T9, T11 | Zero/minimum | Ordinals 0–2 | Inert | No mutation; report an existing hold | OK |
| Authority | T4, T9 | Sentinel | Ordinal 3, `off` | Inert | Print unprotected notice; no draft mutation | OK |
| Finding trigger | T8, T10 | Zero/empty | No verified Medium+ finding routed | False | Do not engage | OK |
| Finding trigger | T8, T10 | One/minimum | One verified Medium finding | True | Engage once | OK |
| Finding trigger | T8, T10 | Typical/large | Multiple routed findings | True | One engagement per cycle, not per finding | OK |
| Cycle identity | T3, T4 | Sentinel | `sync-1`, `conflict-1` | Excluded | No guard engagement | OK |
| Cycle number | T3 | Zero/edge | `n=0`, invalid kind | Invalid | Raise `ValueError` | OK |
| Cycle number | T3 | Empty/typical | Empty log; highest number 2 | 1; 3 | Advance independently by kind | OK |
| Original draft | T3, T4 | First read | Already draft | Disable | Skip and report `off` | OK |
| Engage read | T4, T8 | Failure | Failed or incomplete read | Halt | Report unavailable before editing | OK |
| Engage timeline | T4, T8 | Legitimate edge | Complete read, `o < r` | Conflicting | Engage versus required halt | GAP — F6 |
| Existing hold | T4 | Same cycle | `fix-1 → fix-1` | NOOP | Preserve existing draft | OK |
| Existing hold | T4 | New cycle | `fix-1 → fix-2` | NOOP | Old cycle remains associated with the hold | GAP — F4 |
| PR state | T7, T8 | Sentinel | Closed or merged | Halt | No push; report local commit | OK |
| Repository selection | T7 | Empty | Missing explicit repo and origin | Fallback | CLI default can resolve to parent | GAP — F2 |
| Release timeline | T4 | Empty/short | No usable timeline | Hold | Do not mark ready | OK |
| Foreign toggle | T4 | Above bound | `o > r+s` | Foreign | Disable and report override | OK |
| Stable phase | T4 | Contradiction | HELD but live PR ready | Foreign | Recognize external intervention | OK |
| Retry | T3, T4, T8 | One/minimum | First failed release | Retry | One additional attempt | OK |
| Retry | T8 | Maximum | Second failed release | Pending | Remain draft and report | OK |
| Toggle allowance | T3, T4 | At bound | `r=5`, two resolved failures, `o=7` | Accepted | Human round trip can go undetected | GAP — F5 |
| Publication | T4 | Zero | Current cycle proven empty | Release | `no_edits` without push | OK |
| Publication | T4 | Positive | Completed push and matching head | Release | `pushed` | OK |
| Publication | T4 | Legitimate edge | Missing push or moved head | Hold | No ready mutation | OK |
| Pending request | T3, T4 | One | Matching direction and expected count | Reconcile | Confirm landed mutation | OK |
| Pending request | T3, T4 | Unapplied | Live state unchanged | Reconcile | Restore prior phase | OK |
| Pending request | T4 | Ambiguous | Insufficient evidence | Hold | No mutation | OK |
| Resume | T4, T11 | Empty | No guard record | NOOP | No guard recovery | OK |
| Resume | T4, T11 | Sentinel | `not_landed` | NOOP | Remain draft through redrive | OK |
| Resume | T4, T11 | Sentinel | `ambiguous` | Hold | Preserve draft | OK |
| Resume | T4, T11 | Normal/recovered | `published=True` or `landed` | Recheck | Pushed target absent from proposed inputs | GAP — F3 |
| Report | T3, T8 | Empty/settled | No record, released or disabled | Map | `off`, `released` or `user_override` | OK |
| Report | T3, T8 | Pending | Owned versus unowned | Map | `held` versus `unavailable` | OK |

## Quantity Flow Diagram

```text
[N review/CI findings]
    |
    v
[Verification and severity routing]
    |
    +--> [V actionable findings, 0 <= V <= N]
             |
             +--> V = 0: no engagement
             |
             +--> V > 0: one engagement per eligible cycle
                              |
                              v
                       [E applied edits]
                              |
                 +------------+-------------+
                 |                          |
               E = 0                      E > 0
                 |                          |
         [Zero-edit proof]          [One fix commit]
                 |                          |
                 |                  [0 or 1 push]
                 |                          |
                 |             [0 or 1 matching completion]
                 |                          |
                 +------------+-------------+
                              |
                    [Release decision]
                              |
                    [0 or 1 ready mutation,
                     plus at most one retry]
                              |
                 +------------+-------------+
                 |                          |
          [Review-fix cycle]            [CI-fix cycle]
                 |                          |
       [Missing reviewer posts]         [CI re-poll]


[Timeline: T events]
    --> [D draft/ready transitions, D <= T]
    --> [Observed transitions: o = D - baseline]
    --> [Compare with r + s]
                         |
                         +--> Resolved failures retained
                              in s can mask external toggles (F5)

[Q guard requests]
    --> [K distinct matched request keys]
    --> [Q - K pending requests]
    --> [Resume reconciliation]

[Completed pushes across cycles]
    --> [Filter by held cycle_id]
    --> [Publication boolean]
                         |
                         +--> Stale cycle identity (F4)
                         +--> Missing target SHA (F3)
```

The filtering and aggregation of findings into one engagement and one fix push per cycle are consistent. The problematic transformations are the conversion of the publication record into a boolean without its target, the association of a continuing hold with the preceding cycle, and retention of resolved mutation uncertainty.

## Blocking findings

### F1 — The plan adds definitions already present in the supplied baseline

**Severity:** MAJOR — Blocking  
**Category:** Unpassable check  
**Experts:** Karl Wiegers, Martin Fowler  
**Priority:** High  
**Location:** Tasks 2–12, particularly Tasks 6 and 9

**Grading check:** An implementer who follows the stated text as written builds a second argument registration and a second guard output row, and that is wrong because argparse rejects the duplicate option and the required protocol tests insist on exactly one output row.

The candidate instructs the implementer to add the flag, events, module, script, protocol reference, tests and output contract. The checkout already contains these deliverables.

| Candidate instruction | Verified checkout state |
|---|---|
| Change the event count from 43 to 45 | `src/superclaude/pr_submit/models.py:25` already specifies 45; both guard members exist at `models.py:102–103`. |
| Add `--merge-guard` | Already registered at `src/superclaude/pr_submit/fsm.py:115–118`. |
| Create `merge_guard.py` | Tracked implementation already exists, including additional recovery protections. |
| Add the guard output row | Already present at `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:266`. |
| Create the script, reference and four test modules | All six additional paths are already tracked. |

An in-memory attempt to apply the proposed flag registration to `build_arg_parser()` produced:

```text
argument --merge-guard: conflicting option string: --merge-guard
```

`tests/pr_submit/test_merge_guard_protocol.py:498–505` also requires exactly one guard output row. A second additive row fails that acceptance check.

**Recommendation:** Bind the plan to an available pre-feature revision, or rewrite the affected tasks as verification and reconciliation of existing behavior. Do not overwrite the current implementation with the older design tables.

**Quality impact:** Prevents execution against the wrong baseline, duplicate definitions and regressions of existing protections.

### F2 — Required repository-resolution fallback can mutate the upstream parent

**Severity:** CRITICAL — Blocking  
**Category:** Safety  
**Experts:** Kelsey Hightower, Sam Newman  
**Priority:** High  
**Location:** Task 7; `source.md` §4.4

**Grading check:** An implementer who follows the stated text as written builds a mutation script that falls back to the CLI default when the origin cannot be resolved, and that is wrong because the required resolution test explicitly selects the upstream parent in that condition.

The candidate requires both:

- Every `gh` call to carry a repository pin.
- The new mutation script to pass the `_RESOLUTION_SCRIPTS` origin-resolution tests.

The referenced helper and tests implement different behavior from the literal pinning requirement.

`tests/pr_submit/test_static_grep.py:586–595` explicitly expects:

```python
no_origin = _run_resolution(script, tmp_path, "exit 2")
assert no_origin == "upstream/parent"
```

The existing resolution idiom also receives a special exemption in `_repo_scoped`, so a static scoping test using that predicate is not sufficient to prove the requested property.

**Reproduced with the existing fake executable**, with neither an explicit repository nor an available origin:

```text
repo view --json nameWithOwner -q .nameWithOwner
pr view 7 --repo upstream/parent --json state,isDraft,headRefOid,autoMergeRequest
pr ready 7 --repo upstream/parent
pr view 7 --repo upstream/parent --json state,isDraft,headRefOid,autoMergeRequest
```

The fake script returned exit code 0. No live repository was contacted.

The first call is unscoped. The later calls are syntactically scoped but point to the wrong repository. This violates the fork-only operational boundary and defeats the intended protection.

**Recommendation:** Require the mutation script to resolve an explicit repository or a valid origin and fail closed otherwise. Separate it from the shared assertion that mandates fallback to the CLI default. Add a fake-CLI test requiring no mutation when repository identity cannot be established.

**Quality impact:** Prevents accidental draft or ready mutations against an unrelated or forbidden upstream PR.

### F3 — Resume cannot establish the required head-equality proof

**Severity:** CRITICAL — Blocking  
**Category:** Contradiction  
**Experts:** Martin Fowler, Michael Nygard  
**Priority:** High  
**Location:** Tasks 3, 4, 8 and 11; `source.md` §§4.1 and 5

**Grading check:** An implementer who follows the stated text as written builds a pure resume decision without the pushed target SHA, and that is wrong because the function cannot distinguish a correctly published PR head from a subsequently moved head.

Task 4 specifies:

```python
resume_decision(
    *, mode, ordinal, guard, read, pending, dangling_branch, published
)
```

Neither the proposed folded guard fields nor this signature contains the expected pushed SHA. `held_cycle_published` returns only a boolean.

Yet resume row 4 must re-enter `release_decision`, whose release condition requires equality between the live head and `target_sha`.

Consider these two histories:

| Input | History A | History B |
|---|---|---|
| Guard phase | HELD | HELD |
| Guard cycle | `fix-1` | `fix-1` |
| Published | `True` | `True` |
| Dangling branch | `None` | `None` |
| Live head | A | A |
| Actual pushed target | A | B |
| Required decision | RELEASE | HOLD |

The proposed resume inputs are identical. The required outputs differ.

The current checkout demonstrates the missing contract at `src/superclaude/pr_submit/merge_guard.py:528–572`: its signature accepts `target_sha`, and row 4 passes it to `release_decision`.

A direct probe of that implementation produced:

| Invocation | Result |
|---|---|
| Proposed inputs without target | `HOLD(head_mismatch)` |
| Same inputs with matching target A | `RELEASE(pushed)` |
| Same inputs with different target B | `HOLD(head_mismatch)` |

**Recommendation:** Explicitly carry the held cycle’s pushed target from its matching normal or recovered push record into the resume decision. Require a hold when that target cannot be established. Preserve the positive-edit publication path so that an absent or stale edit counter cannot bypass the head check.

**Quality impact:** Makes both recovery acceptance cases implementable without incorrectly readying a moved head or indefinitely retaining a correctly published draft.

### F4 — A continuing hold remains bound to an earlier cycle

**Severity:** CRITICAL — Blocking  
**Category:** Safety  
**Experts:** Gregor Hohpe, James Whittaker  
**Priority:** High  
**Location:** Tasks 3, 4, 8 and 11; `source.md` §§4.1, 4.2 and 4.6

**Grading check:** An implementer who follows the stated text as written builds an unconditional no-op for an already-held guard, and that is wrong because an earlier cycle’s completed push can authorize release while the current cycle’s edits remain unpublished.

Task 4 requires all 11 engage rows from the design. Row 7 is:

```text
guard.phase == HELD → NOOP(already_held)
```

There is no distinction between the same cycle and a later cycle reusing the existing draft.

**Adversarial analysis — sequence attack.** The publication invariant fails when a later remediation cycle begins while a previous hold remains active.

| Step | Event | Folded guard | Publication evidence |
|---|---|---|---|
| 1 | Engage `fix-1` | HELD, `fix-1` | None |
| 2 | Push `fix-1`, target A | HELD, `fix-1` | `fix-1` completed |
| 3 | Release timeline unreadable | HELD, `fix-1` | `fix-1` completed |
| 4 | Start `fix-2` | HELD, `fix-1`; engage returns NOOP | Old completion remains |
| 5 | Apply `fix-2` edits, then crash | HELD, `fix-1` | No `fix-2` push |
| 6 | Resume with live head A | HELD, `fix-1` | `held_cycle_published=True` |
| 7 | Evaluate release using prior publication | RELEASE | Current fixes still local |

This violates the goal that the PR becomes ready only after **that cycle’s** publication.

The checkout already distinguishes these cases through `GuardAction.REBIND` at `src/superclaude/pr_submit/merge_guard.py:437–443`. The regression test at `tests/pr_submit/test_merge_guard_scenarios.py:964–1003` exercises both the published and unpublished second-cycle outcomes.

**Recommendation:** Preserve the same-cycle no-op, but require a durable reassociation of a continuing hold with the new cycle before editing. Test that the preceding cycle’s completion no longer satisfies publication after reassociation.

**Quality impact:** Prevents an earlier successful push from being mistaken for publication of newer local fixes.

### F5 — Cumulative failed-mutation slack can conceal a human override

**Severity:** CRITICAL — Blocking  
**Category:** Safety  
**Experts:** James Whittaker, Michael Nygard  
**Priority:** High  
**Location:** Tasks 3, 4 and 11; `source.md` §§4.1–4.2

**Grading check:** An implementer who follows the stated text as written builds a cumulative failed-mutation allowance, and that is wrong because two failures already resolved by successful retries can conceal a person’s subsequent ready-then-draft override.

The prescribed fold increments `failed_mutations` on failure. The referenced effect table contains no corresponding retirement of those failures when a later attempt establishes precisely what happened.

The classifier permits observed transitions up to:

```text
run_toggles + unsettled + failed_mutations
```

**Adversarial analysis — accumulation attack.**

| Step | Run toggles | Failed allowance | Timeline transitions |
|---|---:|---:|---:|
| First cycle engages and releases after a failed, non-landed first attempt | 2 | 1 | 2 |
| Second cycle repeats that sequence | 4 | 2 | 4 |
| Third cycle engages | 5 | 2 | 5 |
| Person marks ready and then converts back to draft | 5 | 2 | 7 |

At the release checkpoint:

```text
observed > run_toggles + unsettled + failed_mutations
7 > 5 + 0 + 2
7 > 7 → false
```

The draft flag also agrees with HELD. The classifier therefore returns `ok`, permitting a later ready mutation despite the human override.

A direct probe using these counters returned `ok`.

The checkout’s fold at `src/superclaude/pr_submit/merge_guard.py:278–285` already retires resolved attempts and accounts for a failed attempt that actually landed. Tests at `tests/pr_submit/test_merge_guard.py:1160–1213` cover both cases.

**Recommendation:** Limit failure slack to unresolved attempts. When a confirmed retry resolves earlier failures in the same cycle and direction, retire their allowances and account for any proven landed transition exactly once. Make the accumulation scenario an explicit acceptance test.

**Quality impact:** Preserves foreign-toggle detection across multiple remediation cycles and prevents the guard from undoing a deliberate human draft decision.

### F6 — The engage decision contradicts the unreadable-timeline halt requirement

**Severity:** MAJOR — Blocking  
**Category:** Contradiction  
**Experts:** Gojko Adzic, Lisa Crispin  
**Priority:** High  
**Location:** Tasks 4 and 8; `source.md` §§3 and 4.1

**Grading check:** An implementer who follows the stated text as written builds an engage path that proceeds on a short but complete timeline, and that is wrong because Task 8 requires an unreadable timeline at engage to halt before any edit.

Task 4 defines a short timeline as `unreadable`. However, the referenced engage decision table:

- Halts in row 8 only when the timeline is incomplete or the transition count is missing.
- Skips in row 9 only when classification is `foreign`.
- Engages in row 11 otherwise.

A short but complete timeline falls through both checks.

**Concrete boundary case:**

```text
phase          = RELEASED
baseline       = 0
run_toggles    = 2
read.ok        = true
read.complete  = true
transitions    = 1
state          = OPEN
is_draft       = false
```

The specified classifier returns `unreadable` because `1 < 2`. The engage table nevertheless selects `ENGAGE`.

The checkout reproduced exactly this combination:

```text
classify_toggles → unreadable
engage_decision  → ENGAGE
```

`tests/pr_submit/test_merge_guard_protocol.py:299–335` explicitly pins that distinction in the existing implementation.

**Recommendation:** Select one policy and make the classifier, engage rows, protocol and scenario expectations consistent. If Task 8’s unconditional unreadable-timeline halt is authoritative, require that outcome for short reads and reconcile the existing regression test accordingly.

**Quality impact:** Removes contradictory acceptance expectations and makes the pre-edit failure policy deterministic.

## Follow-up candidates

These findings are nonblocking and do not independently affect the verdict.

| ID | Grade | Expert | Finding and recommendation |
|---|---|---|---|
| F7 | Medium | Janet Gregory | **Timeline-only failure semantics.** Task 7 broadly requires exit 1 and `ok:false` for a failing `gh` call, but separately requires an incomplete timeline response without defining that case’s exit code. The checkout’s `test_read_with_a_failing_timeline_call_is_incomplete` expects exit 0 and `ok:true` when the PR view succeeded. Specify whether timeline-only failure is partial success, distinct from failure to read the PR. |
| F8 | Medium | Alistair Cockburn, Gregor Hohpe | **CI recovery continuation.** The normal-completion crash scenario describes release before re-trigger without distinguishing push kind. `conflicts.py:1486–1544` routes landed CI pushes to `wave8_ci_wait`, not S5a. State explicitly that review fixes resume re-trigger logic while CI fixes resume CI polling, and cover both in recovery scenarios. |
| F9 | Note | Karl Wiegers | **Direct dependency declarations.** Tasks 9 and 12 directly consume Task 1’s pre-build record but declare Task 1 only transitively through Tasks 6 and 8. Naming the direct dependency would align the plan with `source.md` §10. The current dependency graph already preserves execution order. |

## Panel synthesis

The architecture’s separation of pure decisions from protocol-managed I/O is appropriate. The fake executable, existing recovery functions, durable event pairing and release-gate distinction provide a sound foundation.

The principal requirement is to preserve the identity of the work being protected. A guard must know which cycle it currently protects, which target that cycle published, and which timeline transitions are genuinely attributable to the run. None of those proofs can be replaced by an older cycle’s completion or an indefinitely accumulating uncertainty allowance.

The repository evidence is particularly important here: the current implementation already contains protections absent from the referenced design. Executing the candidate literally would risk discarding them.

### Recommended revision order

1. Establish the intended implementation baseline and reconcile existing deliverables.
2. Correct repository selection so the mutation path fails closed.
3. Restore the complete publication proof and durable cycle reassociation.
4. Correct failed-mutation accounting.
5. Resolve the conflicting short-timeline engagement requirements.

The disposable-fork release gate remains necessary. Passing the focused local tests does not establish draft behavior under auto-merge, merge queues, reviewer integrations or live CI workflows.

## Reviser brief

**Blocking findings only:** F1, F2, F3, F4, F5, F6.

The review merger grouped these into ledger entries L1 (baseline), L2 (repository selection) and L3 (guard decision and recovery behavior). Only the blocking findings identified above are in scope for revision.

Revise only the text named by those findings. Prefer deleting or narrowing text where the requirements remain satisfied. Add no rule, mechanism or section unrelated to a blocking finding. Cite the applicable finding ID on every added paragraph or table.

Report the candidate’s byte size before and after revision and the bytes added and deleted per finding ID. End the revision with a `## Fix map` section containing one `fixmap-v1` JSON line per blocking ID. An applied entry must identify the changed hunk in its one-sentence reason. A rejected entry must begin its reason with `declined <id>` and explain the rejection. Do not revise the Medium or minor findings in this pass, and do not award the revision a PASS.

## Findings block

```findings-v1
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","anchor":"one row `merge_guard` to the output table","refs":["2","6","9","10"],"claim":"Adding the existing flag and output row breaks parser construction and the single-row test."}
{"id":"F2","severity":"CRITICAL","blocking":true,"category":"safety","anchor":"the script passes the `_RESOLUTION_SCRIPTS` origin-URL resolution tests","refs":["4.4","FR-23"],"claim":"The required fallback selects the CLI default and can send a ready mutation to the parent repository."}
{"id":"F3","severity":"CRITICAL","blocking":true,"category":"contradiction","anchor":"resume_decision(*, mode, ordinal, guard, read, pending, dangling_branch, published)","anchor2":"it returns `HOLD` for a head different from `target_sha`","refs":["4.1","5","FR-8","FR-21"],"claim":"Resume cannot prove head equality from a publication boolean and a guard without the pushed target."}
{"id":"F4","severity":"CRITICAL","blocking":true,"category":"safety","anchor":"`engage_decision(*, mode, ordinal, cycle_id, guard, read)` (all 11 rows","refs":["4.1","4.6","FR-17","FR-21"],"claim":"An unconditional HELD no-op leaves the old cycle published and can release a draft with newer unpublished edits."}
{"id":"F5","severity":"CRITICAL","blocking":true,"category":"safety","anchor":"observed transitions exceed `run_toggles + unsettled + failed_mutations`","refs":["4.1","4.2","FR-12","FR-13"],"claim":"Counting resolved failures as slack masks a human ready-then-draft override and permits an unwanted release."}
{"id":"F6","severity":"MAJOR","blocking":true,"category":"contradiction","anchor":"`unreadable` for a failed, incomplete or short timeline","anchor2":"an unreadable timeline at engage halt with `terminal_halted` reason `draft_guard_unavailable` before any edit","refs":["3","4.1","FR-15"],"claim":"A short complete timeline falls through to ENGAGE despite the required unreadable-timeline halt."}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"other","anchor":"1 on a failing `gh` (JSON still printed with `ok:false`)","refs":["4.4","7"],"claim":"The blanket failure rule leaves the timeline-only partial success contract unclear."}
{"id":"F8","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"crash after a normal `push_completed` (no dangling window, `published` true) releases before the re-trigger","refs":["4.5","5","FR-21"],"claim":"The crash scenario does not distinguish the CI wait from the review re-trigger."}
{"id":"F9","severity":"MINOR","blocking":false,"category":"other","anchor":"using the pins recorded in `./artifacts/pre-build-gate.md`","refs":["10"],"claim":"Tasks 9 and 12 consume Task 1 directly but declare it only transitively."}
```

verdict: FAIL