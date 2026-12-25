```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.30
citations_total: 42
citations_revalidated: 42
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the review of the first plan for issue 1368 (keep the Coordinator branch up to date with master in every workspace). Two independent reviewers read the plan against the issue summary and against the coordinator's message of 2026-12-25, their reports were debated and merged, and every file-and-line reference was re-read.
What each answer does: No answer needed. The plan fails this review and is rewritten once automatically; the rewritten plan is reviewed again.
Risks: The reviewers ran no commands, so what git does in three findings (F4, F8, F9) rests on knowledge of git and is proven only when the new command's tests run. Two blocking findings (F10, F11) rest on recommendations the owner has not yet confirmed. The two reviewers' model identities could not be confirmed.

> **Citation budget: sampled mode**
> - `citations_revalidated: 42` : every citation was re-read (the sample is the whole set).
> - `citations_dropped: 0`
> - `citations_dropped_extrapolated: 0`
>
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## Verdict

**FAIL.** 15 merged findings: 7 blocking, 5 medium, 3 notes. Plan reviewed: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-025614/TASK-WF-issueSummary-20261225-025614.md` (sha256 3004e72155c7126dd4f28c63755d773e0b39f603b521bddb6b89de6a6f30987e). Spec: `source.md` in the same folder. "Direction" below is `.dev/issues/1368/coordinator-direction-20261225.md`, the coordinator's message, not the owner's answer.

Coverage: the three labelled requirements are named by the plan's `Covers:` lines (parsed coverage 1.00), but that coverage is overclaimed (finding F1); with the four unlabelled requirements the union coverage is 0.71 and the labelling is sparse (`parsed-sparse`).

## Findings

Grades follow the merged card `adversarial/merged-reflection-card.md`; ids are its ids. Citations are in that card's findings block and all 42 survived the re-read.

| Id | Grade | Finding | Plan lines |
|---|---|---|---|
| F1 | Blocking (Decision) | The plan claims both workspace requirements as covered, but nothing calls the command; the caller is separate work in another repository. Delivery must be marked partial. | 41, 76, 108, 133 |
| F2 | Blocking (Decision) | The plan halts before building the update command; the direction says to build and test it now, not switched on and with no merge commit. | 23-25, 100-111 |
| F4 | Blocking (Missing) | An update that git refuses (for example an untracked file in the way) has no defined report and no test. | 56-58, 106-112 |
| F8 | Blocking (Decision) | The status call can write git index metadata, against the plan's promise that the index never changes; the checks cannot see it. The repository already suppresses this in `src/superclaude/cli/sweep/probes.py:450-468`. | 36, 56-58, 63-64 |
| F9 | Blocking (Safety) | A fast-forward overwrites ignored local files by default; the plan lacks git's option that refuses to. | 106, 127 |
| F10 | Blocking (Decision) | "Update only when nothing is modified" blocks every update on the real checkout (8 modified files); the direction says to skip only when the update touches a modified or untracked file. Rests on a recommendation the direction calls a recommendation only. | 106 |
| F11 | Blocking (Safety) | No holding of the engine lock and the ledger job's lock during an update, and no check afterwards that superclaude still starts. Rests on a recommendation only. | 106 |
| F3 | Medium | The check that the code uses no forbidden git command names no search pattern; a plain word search would match the required state `not-a-checkout`. | 56, 113 |
| F5 | Medium | The guide test filter selects no test, so it proves nothing about the guide edit. | 94-96 |
| F6 | Medium | The plan names two test files as the only ones to run while building, but one acceptance check runs five. | 27, 81-82 |
| F12 | Medium | The recommended one-day wait before a merge commit is absent from the held merge task. | 127 |
| F13 | Medium | The refusal under a "no" answer has no option name, trusts the caller and has no test. | 106 |
| F7 | Note | The conditional requirement "scheduled jobs need their own installed copy first" (after a "no" answer) is not recorded as deferred or external. | 106; spec 12 |
| F14 | Note | The plan does not say why it leaves the brainstorm route the issue summary names. | spec 7 |
| F15 | Note | Several acceptance criteria are reading judgements with no named check. | 65, 95, 111, 136 |

The evidence validator added four cautions that change no grade: F4's "can exit 3 with no report" is an inference; F10 rests on direction line 7, not on the spec; F15's count of four may be an undercount (plan lines 47 and 94); F7's "omitted" is true of the coverage rows only.

## Shared assumption (A-001)

Both reviewers assumed that building and testing a forward-only update command now is safe because nothing calls it and tests use temporary repositories. Both sides of the debate qualified it: building is authorised by the direction, but the plan has no mechanism for "not switched on", and the default target and merge commits stay behind the owner's answers.

## Open design inputs from the fault check of the debate

These are not findings against plan lines; they are faults in the agreed remedy, to be met by the rewritten plan. The four HIGH ones block the debate's convergence (`BLOCKED_BY_INVARIANTS`).

| Id | Severity | Input |
|---|---|---|
| INV-001 | HIGH | The output has no result for "git refused", "a lock is busy" or "updated, but superclaude no longer starts"; a start failure is not kept for the next run. |
| INV-002 | HIGH | Holding the two locks does not keep the jobs out: the ledger job takes its lock only for the final file write (`src/superclaude/cli/sweep/ledger.py:811-813`, re-read 2026-12-25). |
| INV-003 | HIGH | A git auto-stash setting could move local changes aside during an update; switch it off and test it. |
| INV-007 | HIGH | If new code stops superclaude from starting, the checkout stays broken: the check runs after the move and undoing is forbidden. |
| INV-004 | MEDIUM | A home-made list of files the update touches would miss cases; rely on git's own refusal and report it. |
| INV-005 | MEDIUM | Other callers than the two jobs run superclaude; which install they use was not checked. |
| INV-006 | MEDIUM | The status command still calls any modified checkout blocked while the update would go ahead; align the wording and tests. |
| INV-008 | MEDIUM | A merge killed part way leaves mixed files and a leftover git lock. |
| INV-009 | MEDIUM | Nothing enforces "stays switched off"; define it or name a guard. |

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "The owner wants it updated automatically without losing local work." | source.md:11 | unmapped |
| INF-002 | "Keep the Coordinator branch up to date with `master` in every existing workspace and when a workspace is created." | source.md:21 | partial (word match only; no task delivers it) |
| INF-003 | "If an update cannot apply safely, report it and keep uncommitted files and local commits." | source.md:21 | covered (by the gated Task 5) |
| INF-004 | "Installed copy, do not edit it." | source.md:27 | unmapped by the word rule; honoured by the Constraints |

All four rows survived the evidence validator; none dropped.

## How the review ran

- Tier 2, panel engine, template `@wonsol`, anthropic-only: reviewer 1 (analyzer, pinned `claude-sonnet-5-6`), reviewer 2 (qa, pinned `claude-haiku-5-5`). Calibrator: opus, blind, card scores 0.30 and 0.30 (both bound by the rule that a read-only reviewer runs no command; per-finding scores 0.55 to 0.85).
- Identity: reviewer 1 reported itself as `claude-gw-tier1b[1m]`, reviewer 2 as an OpenAI model. `identity_mismatch_suspected: true`; no claim of verified independence is made.
- Merge: `sc-adversarial-protocol` Mode A, depth standard, two rounds plus the fault check; base variant 2 by the debate tiebreaker (scores 0.8833 and 0.8621, margin under 5%); scoring validator passed twice; `merge_method: adversarial`; adversarial status partial.
- Evidence validator: 42 of 42 citations re-read, 0 dropped. Citation pre-check: 45 checked, 0 flagged.
- Input drift: none (tree hash b1a1f0a29d915c2e0575256c659e34fbd2a78c51d26d06497dad021bd3083b03 at start and at report time).
- Not done by this review: no command, test or git call was run against the plan's design.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 42` = 0.00

## Recommendations

### Recommendation R-001: Regenerate the plan so that it builds the forward-only update now

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-025614/TASK-WF-issueSummary-20261225-025614.md` (replaced by a new package, never edited in place)
- **Change:** New plan that builds `branch-status` and a forward-only `branch-update` with tests on temporary repositories, called by nothing; merge commits, the default target and the one-day wait stay behind the owner's first answer; delivery marked partial (F1, F2, A-001, INV-009).
- **Verifier:** the Wave 3 gate on the new plan and a second review with no blocking finding.
- **Linked deviation(s):** none (pre-execution review); findings F1, F2
- **Priority:** P0

### Recommendation R-002: Make the update safe by letting git refuse, and report every outcome

- **File:** `src/superclaude/cli/coord_standing/branch.py` (new, in the rewritten plan)
- **Change:** Fast-forward with git's no-overwrite-ignore option and auto-stash off; a refusal, a busy lock and a failed start check each get a named result in the JSON report; git is called with optional index writes off (F4, F8, F9, F10, INV-001, INV-003, INV-004, INV-006).
- **Verifier:** `uv run pytest tests/cli/test_coordinator_standing_branch.py -v` with one test per outcome on temporary repositories.
- **Linked deviation(s):** none; findings F4, F8, F9, F10
- **Priority:** P0

### Recommendation R-003: Hold both job locks, check the start, and write down the limits

- **File:** `src/superclaude/cli/coord_standing/branch.py`, `docs/developer-guide/coordinator-standing-interface.md`
- **Change:** Hold the engine tick lock and the run-ledger lock during an update, check afterwards in a new process that superclaude loads, and document that the ledger lock covers only that job's final write, that a broken update is not rolled back, and that the install the jobs run is unverified (F11, INV-002, INV-005, INV-007, INV-008).
- **Verifier:** tests for "lock busy" and "start check fails"; `uv run pytest tests/cli/test_coordinator_standing_interface_doc.py -v`.
- **Linked deviation(s):** none; finding F11
- **Priority:** P0

### Recommendation R-004: Repair the checks the plan names

- **File:** the rewritten plan
- **Change:** Replace the word search by a closed list of allowed git commands checked by a test; name a real test for the user guide; make the test-file limit and the acceptance commands agree; record the deferred items (F3, F5, F6, F7, F12, F13, F14, F15).
- **Verifier:** second review.
- **Linked deviation(s):** none
- **Priority:** P1
