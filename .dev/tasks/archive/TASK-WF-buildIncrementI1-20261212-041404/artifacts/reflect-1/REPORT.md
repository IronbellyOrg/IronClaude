```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.64
citations_total: 69
citations_revalidated: 69
citations_dropped: 0
citations_inferred: 3
citation_budget_policy: full_reread   # more than 20 citations, but the validator re-read all 69
coverage_degraded: parsed-sparse
```

# Reflect report (UC-1, pre-execution): plan for increment I-1 of the iteration planning skill

Plan: `.dev/tasks/to-do/TASK-WF-buildIncrementI1-20261212-041404/TASK-WF-buildIncrementI1-20261212-041404.md` (30 tasks, 8 phases). Source: `source.md` in the same folder. Governing design: `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`.

Verdict: the plan does not yet pass. Ten blocking findings (B-1 to B-10) must be repaired before `/sc:implement` runs. Confidence 0.64 (blind calibration of the first-pass card); the three-reviewer debate converged on 0.76 of 29 diff points, blocked by 6 HIGH invariants of the independent fault-finder (merged verdict: `adversarial/merged-verdict.yaml`).

How the review ran: Tier 2 (the source has no requirement IDs, so Pass 2 inferred 20 requirement rows and the parse-density guard forbade a Tier-1 stop). Three reviewers on three model classes (sonnet, haiku, opus aliases, all gateway ids, so the legacy rotation ran, not the panel engine); blind calibration by an opus-class calibrator; adversarial merge in abbreviated form (three advocates, Round 1 and Round 2, an invariant probe, orchestrator-inline merge). Executor class was not resolved: the planning session ran as the tier1b (sonnet-class) model and sonnet is in the reviewer pool, so the anti-self-confirmation guarantee is weakened.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote (source.md) | Citation | Match result |
|---|---|---|---|
| INF-001 | Build increment I-1 (Plan to the approval brief) of the iteration planning skill, and nothing else. | source.md:1 | containment, Task 25 (0.73) |
| INF-002 | build only what the I-1 row names: the command, the router, the iterplan-worker agent with iterplan-worker-guard.sh and its install line and tests/hooks/test_iterplan_worker_guard.py | source.md:1 | none (0.57); delivered by Tasks 10, 11, 12, 28, 29 |
| INF-003 | the guard preflight in the worker verb with tests/skills/iteration_plan/test_worker_preflight.py | source.md:1 | containment, Task 12 (1.00) |
| INF-004 | install-folder hashes, iterplan.py and the library, the config loader and example (accepting publish_skill, publish_monitor and clickup_skill) | source.md:1 | containment, Task 2 (0.64) |
| INF-005 | waves 0 to 7, wave 9 for the plan target, wave 10 live, plan-writes, brief and ruling approve | source.md:1 | containment, Task 1 (0.62) |
| INF-006 | wave 13 with the status verb, templates/build/result.md and tests/skills/test_iteration_plan_return_contract.py | source.md:1 | containment, Task 26 (1.00) |
| INF-007 | run folder, rulings, state, resume, lock; static and script tests with a fake gh | source.md:1 | none (0.55); delivered by Tasks 4, 5, 6, 7 |
| INF-008 | the read side of the release pieces (DV6) including plan-writes for all ten kinds, the left-alone rows and Iteration escalation | source.md:1 | containment, Task 23 (0.69) |
| INF-009 | test_names_match_watcher.py, the rule cases of test_release_order.py and the planning cases of test_never_overwrite.py | source.md:1 | containment, Task 23 (0.83) |
| INF-010 | features and tasks of section 7.2 | source.md:1 | containment, Task 20 (1.00) |
| INF-011 | the revision 3f review loop on the shared review engine for the links and plan targets with test_review_loop.py, test_rulings.py cases | source.md:1 | none (0.58); delivered by Tasks 16, 17 |
| INF-012 | the reviewer-model brief line, the guard's copied secret lists with test_iterplan_guard_lists.py | source.md:1 | containment, Task 10 (0.67) |
| INF-013 | the carry-over read of /sc:closeout's not-done note and the widened test_names_match_watcher.py | source.md:1 | containment, Task 9 (0.78) |
| INF-014 | Rulings that stand: the approver's move ruling stays, and any already-set Status other than empty, Backlog or the planned word blocks Approved. | source.md:1 | containment, Task 23 (0.69) |
| INF-015 | Do NOT build I-2 (wave 11 apply, ready-check, set_approved, action journal) or I-3 (waves 8, 12, R, generators, handoffs, publish-prep, refresh, move ruling) or the nested ClickUp skill | source.md:1 | none (0.35); Constraints |
| INF-016 | unbuilt waves report 'wave <n> not built in this version' as section 15 says. | source.md:1 | containment, Task 26 (0.60) |
| INF-017 | I-1 writes nothing to GitHub; tests use a fake gh. | source.md:1 | containment, Task 25 (0.63) |
| INF-018 | Never hardcode a branch name into any skill or test: resolve the pull request base from the repo config. | source.md:1 | none (0.50); Constraints |
| INF-019 | Registration items 5 to 9 of section 14 (HOW-WE-WORK.md row and its byte copy, never-as-worker entry, changelog, user guide, design copy) belong in I-1. | source.md:1 | containment, Task 30 (0.72) |
| INF-020 | the I-1 builds list is the I-1 row of the table in its section 15 (Build increments), plus 'What an unbuilt wave reports' and 'Registration in I-1' in that same section | source.md:1 | none (0.53); Constraints |

Union coverage by single-task containment: 0.70 (14 of 20); S_dev_density 0.30. The six rows without a single-task match are multi-task or constraint rows (checked by hand against the plan); the three rows that touch a real defect are INF-002 (B-3, B-6), INF-007 and INF-011 (B-1, B-2, B-9). Parsed-only `coverage_pct` is null (no IDs in the source).

## Deviations

### Deviation D-001 (B-1): the order of `live`, `plan-writes` and the wave 9 plan review is not stated

- **Location:** plan:201, plan:266, plan:276
- **Mapped tasklist item:** Tasks 16, 17, 22, 23, 25 (also Task 4)
- **Spec section:** design-spec.md section 10 (candidate), section 5 (wave table)
- **Evidence:** Task 16 builds the plan review candidate as `PLAN.md` followed by `apply-plan.tsv` (plan:201; design-spec.md:607), and the plan hash covers `apply-plan.tsv` (design-spec.md:621). `plan-writes` and `live` are wave 10 verbs (plan:266, plan:276; design-spec.md:452-453). Nothing says they run before the review, run again before each round, or that `prepare qa` refuses when `apply-plan.tsv` is missing or older than the last build; REQ makes `apply-plan.tsv` an input written before the brief (merged-requirements.md:773, merged-requirements.md:779).
- **Classification:** drift (inherited from the design's wave table)
- **Classification rationale:** Blocking (Missing): an implementer who follows the wave order reaches the review with no `apply-plan.tsv`, or builds it later and makes the review stale (plan:68 marks only later waves stale). Three reviewers, two advocates and the invariant probe (INV-001, INV-002, INV-004, INV-006, INV-008) agree.
- **Default remediation:** Name the order and the refusal; make Task 16 depend on Tasks 22 and 23; give `plan-writes` a byte-equal repeat rule; say which wave owns the two verbs for staleness.

### Deviation D-002 (B-2): Task 16 has `prepare qa` create the review ledger, which the engine does not allow

- **Location:** plan:201
- **Mapped tasklist item:** Tasks 16, 17
- **Spec section:** design-spec.md section 10 ("Merge and verdict")
- **Evidence:** the plan says `prepare qa` creates the ledger at round 1 "through superclaude review" (plan:201). In the engine, `review merge` creates it at round 1 and needs the reviewer's report (src/superclaude/cli/review/merge_cmd.py:43-49, src/superclaude/cli/review/merge_cmd.py:101-108); the `ledger` group has only revise, defer, verdict and capture (src/superclaude/cli/review/ledger_cmd.py:36, src/superclaude/cli/review/ledger_cmd.py:112). The design says "created by round 1" (design-spec.md:612).
- **Classification:** drift
- **Classification rationale:** Blocking (Decision): the stated behaviour cannot be implemented, and its acceptance test ("the ledger name carries the 12-hex hash", plan:204) cannot pass before the first merge. Nothing persists the ledger path for rounds 2 and 3 (INV-005).
- **Default remediation:** `prepare qa` computes and records the ledger path and round; the first `review merge` creates it with the cap of 3.

### Deviation D-003 (B-3): Task 28 builds a protocol-test case that belongs to increment I-3

- **Location:** plan:332
- **Mapped tasklist item:** Task 28
- **Spec section:** design-spec.md section 15 (I-3 row)
- **Evidence:** Task 28 asks the protocol test to check that the wave 12 publish call or printed command names `--base <the resolved pr_role branch>` (plan:332) while saying wave 12 text states only its not-built path in I-1 (plan:332); design-spec.md:927 puts "the protocol test's case for it" in I-3, and the request says not to build I-3 (source.md:1).
- **Classification:** drift
- **Classification rationale:** Blocking (Decision): correcting it removes a named acceptance clause; either the check tests nothing or the implementer writes I-3 text into I-1. (The design lists the case twice, design-spec.md:864 and design-spec.md:927.)
- **Default remediation:** Remove the `--base` publish-step case from Task 28.

### Deviation D-004 (B-4): Task 23 plans the `move` ruling's Iteration row, which the request lists among I-3 items

- **Location:** plan:276, plan:279
- **Mapped tasklist item:** Task 23 (Task 6 only accepts the kind, plan:85)
- **Spec section:** design-spec.md section 15 and section 11
- **Evidence:** the request lists "move ruling" under "Do NOT build ... I-3" and also says "the approver's move ruling stays" (source.md:1); design-spec.md:927 puts "the `move` ruling and its addendum" in I-3; design-spec.md:883 lists the move-row case among the planning cases of `test_never_overwrite.py`; design-spec.md:662 defines the ruling's effect as an Iteration row plus an addendum.
- **Classification:** drift
- **Classification rationale:** Blocking (Decision) for the two clauses only; the advocates split on whether design-spec.md:883 puts the row in I-1 and then agreed it needs a ruling by a person. After removal, a recorded `move` ruling leaves the board unchanged and the brief must say so (INV-010).
- **Default remediation:** Keep the `move` kind (plan:85) and the `moved` selection reason (plan:223); remove the Iteration-row clause (plan:276) and its acceptance line (plan:279); add a test that no Iteration write over a set value is planned in I-1. A ruling by the coordinator to keep the row in I-1 makes this finding void.

### Deviation D-005 (B-5): nothing writes the line `wave <n> not built in this version`

- **Location:** plan:25, plan:64, plan:308, plan:332
- **Mapped tasklist item:** Tasks 4, 26, 28
- **Spec section:** design-spec.md section 15 ("What an unbuilt wave reports")
- **Evidence:** the request and design require the line in `record.md` for each unbuilt wave (source.md:1; design-spec.md:933). Task 4 only checks it (plan:64), Task 26 reports "wave <n> is not built" (plan:308), Task 28's refs only describe it (plan:332); unbuilt verbs are not registered (plan:101).
- **Classification:** drift
- **Classification rationale:** Blocking (Missing): every acceptance check can pass on fixtures that already hold the line while a real run never writes it; written only at the final close, `ends_8()` fails through waves 9 and 10 and resume points at a wave with no verb (INV-007).
- **Default remediation:** Name one driver step (for example in `intake`, from a data list of unbuilt waves) that writes the lines for waves 8, 11 and 12, and test it on a real run.

### Deviation D-006 (B-6): the key/count/name rule for qa check lists has no builder, and Task 16 points at the wrong task

- **Location:** plan:205, plan:332
- **Mapped tasklist item:** Tasks 16, 28
- **Spec section:** design-spec.md section 9 (templates)
- **Evidence:** the design requires that the protocol test refuses a check line holding a key, a count or a name (design-spec.md:547). Task 16's acceptance sends it to "the protocol test of Task 29" (plan:205), but Task 29 is the command test (plan:343) and Task 28's list leaves the rule out (plan:332); `check_no_literals` covers names of people, logins, organizations, repositories, Project numbers, iteration titles and branch names only (plan:23).
- **Classification:** drift
- **Classification rationale:** Blocking (Missing): a required test has no task that builds it.
- **Default remediation:** Add the refusal and a paired negative to Task 28's protocol test; change "Task 29" to "Task 28" in Task 16.

### Deviation D-007 (B-7): the planned-`backlog` rule is missing from Task 23

- **Location:** plan:276, plan:280
- **Mapped tasklist item:** Task 23
- **Spec section:** design-spec.md section 7.1
- **Evidence:** design-spec.md:325 says a story gets no `approved` row when its planned Status is `backlog`; Task 23's closed list of causes (plan:276) and its test list (plan:280) omit it, while design-spec.md:884 requires one case per rule and per closed reason.
- **Classification:** drift
- **Classification rationale:** Blocking (Missing): `release.status_word` and a `release-status` ruling can both be `backlog`; with the rule absent, plan-writes can plan an `approved` row that starts a watcher at the wrong stage. Plan:276 incorporates section 7.1 by reference; two advocates graded it Blocking and one Medium.
- **Default remediation:** Add the cause and a test case; list such a story as start left to a person.

### Deviation D-008 (B-8): Task 23's acceptance contradicts its own body for an already-approved issue

- **Location:** plan:276, plan:279
- **Mapped tasklist item:** Task 23
- **Spec section:** design-spec.md section 11.1 ("An issue already approved")
- **Evidence:** the body says an already-approved issue gets none of the four watcher pieces (plan:276; design-spec.md:349); the acceptance requires a re-read row for a piece already at the planned value, including `Approved` (plan:279); design-spec.md:883 keeps the exception.
- **Classification:** drift
- **Classification rationale:** Blocking (Decision): a correct implementation fails the acceptance line.
- **Default remediation:** Rewrite plan:279 so an already-approved issue gets none of the four watcher pieces and is `drift` at apply.

### Deviation D-009 (B-9): `brief` has no stale-review, stale-live or review-cap refusal text, and its tests cover missing parts only (validator note: Task 25 does give `brief` a refusal for an unresolved blocking row, and `ruling approve` its two stale codes)

- **Location:** plan:297, plan:300
- **Mapped tasklist item:** Tasks 17, 25
- **Spec section:** design-spec.md section 10; merged-requirements.md section 7.5
- **Evidence:** Task 25 gives `brief` only "once review and live read are current" (plan:297) and tests it for missing parts only (plan:300); the requirements make `brief` refuse with `E-ITER-LIVE-STALE` and `E-ITER-REVIEW-STALE` and exit 5 with `E-ITER-REVIEW-CAP` while a Missing or Safety row is open (merged-requirements.md:513, merged-requirements.md:984); the cap wait lists blocking row ids with their category and ends with `DECISION NEEDED:` (design-spec.md:178, design-spec.md:615, design-spec.md:782).
- **Classification:** drift
- **Classification rationale:** Blocking (Missing): required refusals and the wait text are absent from the tasks and tests (INV-003).
- **Default remediation:** Add the three refusals, how staleness is detected, and one test each to Task 25 and `ruling approve`.

### Deviation D-010 (B-10): Task 27's offline replay cannot reach `approval-brief.md` as written

- **Location:** plan:154, plan:319-323
- **Mapped tasklist item:** Tasks 12, 27 (also 4)
- **Spec section:** design-spec.md section 8 (guard preflight)
- **Evidence:** Task 12's preflight needs the guard and agent installed, `jq`, `realpath`, `find` and `timeout`, and fails a wave with no guard-log line (plan:154); Task 4 hashes the agent copy and guard (plan:64); Task 27 requires the replay to run offline with "fake review engine output" and change nothing outside a temporary folder (plan:319-323) while Task 17 uses the real engine (plan:211); a PASS ledger needs real `review merge` calls (src/superclaude/cli/review/merge_cmd.py:22-69).
- **Classification:** drift
- **Classification rationale:** Blocking (Missing): the ship criterion (replay reaches the brief with a PASS review) cannot be met without a temporary home with the guard and agent, guard-log lines, fixture text inserted into each run's own stubs, and session-side `merge` calls; INV-014, INV-015 and INV-016 say so.
- **Default remediation:** State these in Task 27 (and the stub-fill rule in Task 12).

## Medium and Note findings (not repaired)

Medium: M-1 `Depends on:` lines miss inputs for Tasks 6, 13, 16, 18, 22, 24 (plan:83, plan:165, plan:199, plan:221, plan:264, plan:285); M-2 acceptance gaps in Tasks 17 and 28 (plan:214-215, plan:335; design-spec.md:864, design-spec.md:891); M-3 cap wait text (design-spec.md:178); M-4 Task 24 puts `ALLOWED_STATUSES` in `launch.py` (plan:287) but it is defined at src/superclaude/cli/issue_watch/predicates.py:435 (design-spec.md:886 is right); M-5 Task 26 builds per-call `--status` reports that the design lists under I-3 and contradicts itself on (plan:308, design-spec.md:927, design-spec.md:459); M-6 Task 17 puts engine calls in the driver and names unregistered verbs (plan:211); M-7 the em-dash check has no owner (plan:58, plan:312); M-8 changes after review that are neither ruling nor drift (design-spec.md:613); M-9 the no-pairs end of wave 4 versus Task 17's ledger-reading end check (plan:189, plan:211); M-10 `release.status_word: backlog` leaves the watcher route with no `approved` rows (plan:44, plan:276).
Notes: N-1 `test_turn_end_marker.py` wording (plan:337); N-2 empty refusal clause (plan:211); N-3 fixture branch string `issue-12-words` (plan:123); N-4 agent body names a re-check prompt that I-1 does not build (plan:143); N-5 Task 6 has no move acceptance case (plan:85-89; the move-row clauses are in Task 23 only); N-6 task size; N-7 review-record defects in card 2; N-8 a withdrawn coverage-matrix point.

## Grounding Gaps

None. `grounding-gaps.yaml` is empty (the review is UC-1 and every finding was graded).

## Inferred-claim audit

- `citations_inferred: 3` (the report's three non-load-bearing statements: [INFERRED] the replay problem in D-010 is likely to appear in the I-2 replay as well; [INFERRED] a person is likely to rule that the `move` row stays in I-3; [INFERRED] fixing D-001 and D-009 together removes most of the 17 probe findings)
- Inferred-fraction: `3 / 69` = 0.04

## Recommendations

### Recommendation R-001: Repair the ten blocking findings in the plan, then re-review

- **File:** .dev/tasks/to-do/TASK-WF-buildIncrementI1-20261212-041404/TASK-WF-buildIncrementI1-20261212-041404.md
- **Change:** Apply the default remediation of D-001 to D-010 to Tasks 4, 12, 16, 17, 22, 23, 25, 26, 27 and 28 (one change per finding, listed in `adversarial/merged-verdict.yaml`).
- **Verifier:** the workflow gate passes on the repaired package, and a new `/sc:reflect --mode pre` run reports zero blocking findings; `grep -n 'Task 29' <plan>` no longer finds the Task 16 reference.
- **Linked deviation(s):** D-001, D-002, D-003, D-004, D-005, D-006, D-007, D-008, D-009, D-010
- **Priority:** P0

### Recommendation R-002: Rule on the `move` ruling's scope before repairing D-004

- **File:** n/a (a decision for the coordinator or the person who owns the request)
- **Change:** Say whether the `move` ruling's Iteration row is built in I-1 or deferred to I-3 with its addendum.
- **Verifier:** the answer is written in the result file and the plan's Task 23 matches it.
- **Linked deviation(s):** D-004
- **Priority:** P1

### Recommendation R-003: Fix the Medium findings that change task order

- **File:** .dev/tasks/to-do/TASK-WF-buildIncrementI1-20261212-041404/TASK-WF-buildIncrementI1-20261212-041404.md
- **Change:** Add the missing `Depends on:` lines (M-1) and the missing acceptance cases (M-2) while repairing the blocking items, because D-001 changes the order of Tasks 16 and 23.
- **Verifier:** every `Depends on:` line names only lower task numbers, checked by the workflow gate.
- **Linked deviation(s):** D-001
- **Priority:** P2
