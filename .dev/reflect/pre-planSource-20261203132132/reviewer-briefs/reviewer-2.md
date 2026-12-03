## T1 card excerpt

Spec: .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md (431 lines). Plan: .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/TASK-WF-planSource-20261203-131231.md (16 tasks, 5 phases). Read both; they are the work under review. Full T1 card: .dev/reflect/pre-planSource-20261203132132/t1-card.md. Coverage matrix: .dev/reflect/pre-planSource-20261203132132/coverage-matrix.yaml.
Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

#### Summary

The plan is a careful, well-ordered build. Every symbol and file it names exists and is spelled right, the line anchors are within a few lines of the code, the expand, migrate, contract order of Tasks 6 to 11 is sound, the import-graph rules are respected by every task, `release.py` and everything tied to FR-021 are cleanly left out, and no task makes a live GitHub call.

It has three defects that would change what gets built or break the green-suite rule. First, the closed role-read kind words do not line up with what `_rest_read` really returns, so a timeout or a 5xx on the role read would put a word into the audit line that the new audit check rejects. Second, the rate-limit wait of 120 seconds in Task 5 cannot be read from the planned `gh` command. Third, an existing test holds its own copy of the audit key set and no task updates it. Seven medium points and ten notes follow.

Counts: BLOCKING 3, MEDIUM 7, NOTE 10.

#### Coverage (from the matrix)

| Field | Value |
|---|---|
| parsed_count | 8 (R-1 to R-8, all from the deviations table `spec:412-419` and their back-references) |
| parsed live / dropped by owner | 7 / 1 (R-2, release callback, `spec:413`) |
| inferred_count (INF rows kept) | 119 (109 live, 7 dropped by owner decision 5, 3 exclusion rows) |
| Pass-2 candidates removed by the span rule | 4 (DD-3, DD-10, DD-11, DD-12 rows overlap R-1 to R-4; their content is kept through INF rows from sections 4.4, 5 and 3.2) |
| coverage_pct (parsed only) | 0.0 (0 of 7) |
| coverage_pct_union | 0.8103 (94 of 116 live rows) |
| unmapped_requirements | R-1, R-3, R-4, R-5, R-6, R-7, R-8 |
| unmapped_requirements_union | the 7 above plus INF-002, 003, 004, 011, 013, 029, 034, 047, 074, 078, 108, 114, 115, 116, 117 |
| S_scope / S_domains | 16 tasks / 3 (code, tests, docs) |
| S_dev_density (union denominator) | 0.1897 (22 of 116; missing_implementations 0; no verification weight) |
| coverage_degraded | parsed-sparse (inferred 119 is more than parsed 8) |

How to read these numbers.

1. `ID_REGEX` only knows `R-n`, `REQ-n`, `SPEC-n` and `T-n`. The spec's own ids (FR, AC, NFR, DD, INV, U, T-WORD) are not matched, so the only parsed rows are the eight R-n labels of the deviations table. The tasklist never cites an `R-n` id, so parsed coverage is 0.0 although every one of R-1 to R-8 is built (R-1 in Tasks 7 and 8, R-3 in Task 3, R-4 in Task 12, R-5 in Tasks 3 and 5, R-6 in Constraints `plan:21`, R-7 in Task 9, R-8 in Task 15). This is an id-citation artifact, not a coverage hole. The parse-density guard fired, so the matrix is the less reliable half of this card; the findings below come from reading the code and the tasks.
2. Dropped by owner decision 5, reported as such and not as unmapped: R-2, FR-021, D-1, DD-10, T-REL, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and the release part of phase 5 (rows INF-027, 065, 066, 076, 086, 102, 111). The three exclusion rows (INF-007, 088, 113) were checked by script: no task body names `release.py`, `actor_check`, `approval-actor-not-allowed`, `T-REL`, `release-worker`, or any of the "not changed" files (`record.py`, `launch.py`, `runner.py`, `defaults.py`, `repos.py`, `repo_init.py`, `approval_record.py`). All three are honored.
3. I reviewed the 15 unmapped INF rows by hand. Thirteen are covered in meaning and fail only on word overlap (for example INF-013 exclusion inside `verdict` is Task 1 `plan:38`; INF-047 no `_val` handler is Task 9 `plan:172`; INF-002, 004 and 108 are in Constraints `plan:19-23`; INF-114 and 116 are the Task 16 activation order). Two are real gaps: INF-115 (F-10) and INF-117 (F-17). One matched row is a false match: INF-090 (`role_reply` fixture) was matched to Task 5 by word overlap, but Task 5 never mentions it (F-16).
4. Supplement, not in the headline numbers: of 106 spec-native ids (100 live), 51 live ids are cited by no task and not in Constraints (mostly AC-xxx and the test ids T-VERDICT, T-ROLE, T-FAIL and so on). Their content is mapped; only the traceability tags are missing. See F-20.

#### Best-practice grade: 3.5 of 5

Reasons for the grade.
- Plus: names and anchors are accurate; each task has files, symbols and observable checks; the expand, migrate, contract split is correct; boundaries and the owner's drop of FR-021 are honored exactly; the constraints record the owner's later answers and the 2026-12-03 read-only result.
- Minus (one point): the role read is the one new piece of untested ground, and its failure words, rate-limit wait and audit mirror are where the three blocking defects sit (F-01 to F-03).
- Minus (half a point): the Task 7 and 8 budget check, the Task 12 and 13 report contract and the doc list in Task 16 each leave an executor to guess.

#### Gap registry

| Id | Spec item | Spec line | Tasks | State |
|---|---|---|---|---|
| G-1 | Shared `role_reply(...)` test fixture in `conftest.py` | `spec:327` | none | Open (F-16) |
| G-2 | A report other than `readable` blocks activation (FR-023) | `spec:388` | Task 16 lacks the sentence; no code gate | Open (F-10) |
| G-3 | `status` output shows the roster warning | `spec:390` | none | Open (F-17) |
| G-4 | T-OFF: every parity row equals today's answer with the rule off | `spec:342` | Task 9 (scenarios), Task 15 (one row) | Partial (F-19) |
| G-5 | Wait of 120 s from `Retry-After` for a rate-limited role read (T-FAIL) | `spec:339` | Task 5 asks for it; command cannot supply it | Defect (F-02) |
| G-6 | Id traceability of AC and T-xxx rows | `spec:333-350` | none cited | Open (F-20) |
| G-7 | Stale doc statements beside the edited rows | `spec:307` | Task 16 | Open (F-09) |
| D-1 | FR-021, `actor_check`, `release-worker` options, `approval-actor-not-allowed`, T-REL, release part of phase 5 | `spec:26`, `:74`, `:124`, `:254-258`, `:285`, `:306`, `:346`, `:380`, `:383` | none, by owner decision 5 | Dropped by owner decision, honored |

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-03T13:14:39Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-753 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-753

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:1-10
```
# Plan source for issue 753 (derived file)

Built on 2026-12-03 by joining two files, in this order, with no edit to either:
1. `.dev/issues/753/owner-decisions.md` (BINDING: where it differs from part 2, it wins; answer 5 "No" means the release re-check, FR-021, D-1, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and test T-REL are all dropped from the plan, including delivery phase 5's release part).
2. `.dev/issues/753/worker-spec-design/design-report.md` (the architecture design). Requirement ids in it (FR, AC, NFR, Q, D, INV, U) are those of `.dev/issues/753/worker-spec/merged-requirements.md`, which the plan may read for acceptance-criteria wording.

Rule for the plan: do NOT run the collaborator-listing check (U-3) or any GitHub call with the deployed token; the owner decides that separately. Tests use scripted fake runners only.

---

```

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:11-12
```
# PART 1: owner-decisions.md (binding)

```

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:13-28
```
# Owner decisions for issue 753

- Date: 2026-12-03
- Channel: chat, the owner's own message in this conversation (a person's confirmation, as the worker contract defines it). Recorded by the agent in that session; the owner wrote no file.
- Exact words: "1. No  2. Yes  3. Yes  4. Yes - file followup issue for stricter rule and config schema changes  5. No  6. Yes"
- Questions are those of `.dev/issues/753/worker-spec/merged-requirements.md` section 10, worded as yes or no in the chat reply that preceded this answer.

| # | Question (yes or no form) | Answer | Effect on the build |
|---|---|---|---|
| 1 (Q1) | Should the launch account approve through its admin role? | No | Default as designed: verdict row 4 denies it by role. The two opt-in forms stay (hand-list in the approvers file; optional key `approval_launch_account_allowed`, default false). |
| 2 (Q2) | Land issue 753 before issue 900? | Yes | 753 first. Issue 900 later changes only where the static ids are loaded from (`cycle.approver_policy`). |
| 3 (Q3) | Read roles once per cycle (and once per verb run)? | Yes | One snapshot per cycle, memory only, 2 calls normally (at most 10). |
| 4 (Q5) | Keep the approvers file as an extra allow-list beside the role rule? | Yes | Union plus the `check-config` report of ids without a role. The stricter rule and its config schema change are filed as issue 1138: https://github.com/IronbellyOrg/IronClaude/issues/1138 |
| 5 (D-1) | Re-check stored plan approvals when a worker is released? | **No** (the recommendation was yes) | Declined. Drop FR-021, the `actor_check` keyword of `release.release`, the `--config` and `--repo` options of `release-worker`, the reason `approval-actor-not-allowed`, test T-REL, and the release part of delivery phase 5. `release.py` is not touched. |
| 6 (D-2) | Allow an approvers file with no ids when `approver_roles` is `on`? | Yes | FR-022 as designed: `validate_approvers(allow_empty=...)`, generator may write a comment-only file, `check-config` warns when nobody can approve. |

```

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:29-32
```
## Accepted risk from answer 5

Finding INV-002 stays open. A plan approval row stored on disk by a person who is later demoted still releases the worker, because nothing re-checks the approver at release. The goal "demoted people lose approval within one cycle" therefore holds for the watcher approval check, the Implement re-arm check and the `stage-status` and `claim-status` verbs, but not for the release of a worker from a stored plan row.

```

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:33-38
```
## What was not edited

`merged-requirements.md` and `design-report.md` were not edited. They still describe FR-021 and D-1 as proposals. The build agent treats every FR-021 and D-1 item as declined, as this file says. Section 11 of the design already says what changes for D-1 "decline".

---

```

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:39-40
```
# PART 2: design-report.md

```

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:41-48
```
# Architecture design: issue 753, always accept maintainers and admins as approvers

- Command: `/sc:design .dev/issues/753/worker-spec/merged-requirements.md --type architecture --format spec --unattended --report-dir .dev/issues/753/worker-spec-design`
- Date: 2026-12-03. Worktree `issue-753`, HEAD `c3b20c856`. Read only: no source file, test or doc was changed.
- Input: `.dev/issues/753/worker-spec/merged-requirements.md` (860 lines, adversarial status partial; owner decisions Q1, Q2, Q3, Q5, D-1, D-2 open; unverified facts U-1 to U-9 are rollout gates).
- Grounding: index_state: fresh (checked_at 2026-12-03T10:20:13Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/issue-753). Codegraph tools used: `codegraph_status`, `codegraph_callers` (approval_of, implement_mover_check, validate_approvers, validate_setup, evaluate), `codegraph_impact` (approval_of). Graph rows only located code: every `file:line` below was read in this run, except where section 13 says otherwise.


```

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:49-58
```
## 1. Scope and how to read this

This is the design the build stage works from. It turns the merged requirements (FR-001 to FR-024, NFR-001 to NFR-006) into modules, interfaces, a change map, tests and a delivery order. It writes no implementation code: signatures below are interface definitions.

Short names. `W/` is `src/superclaude/cli/issue_watch/`, `P/` is `src/superclaude/cli/issue_pipeline/`, `T/` is `tests/`. A bare `cycle.py`, `predicates.py`, `github.py`, `audit.py`, `generate.py` is under `W/`; `stage_predicates.py`, `claim_status.py`, `release.py`, `approval_record.py`, `cli.py` (pipeline) is under `P/`. When both packages have a `cli.py`, the text says which.

Requirement ids (FR, AC, NFR, Q, D, INV, U) are those of the merged requirements document. Design decisions are numbered DD-1 to DD-12 and are defined once, in section 2.

What the design does not decide: the three owner decisions (Q1 launch account, Q2 order against issue 900, Q3 read frequency), Q5 (what happens to ids already in the approvers file), D-1 (re-check stored plan approvals at release) and D-2 (an approvers file with no ids). Section 11 says what each answer changes in this design. The design builds the recommended default of each, and every default sits behind one switch or one table row so a different answer is a small edit.

```

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:59-77
```
## 2. Design decisions

Each decision names the requirement it serves, the evidence that forced or supported it, and the alternative that was rejected.

| Id | Decision | Why (evidence) | Rejected alternative |
|----|----------|----------------|----------------------|
| DD-1 | The pure part of membership (`ApproverPolicy`, `ApproverSnapshot`, `Verdict`, `verdict()`) is added to `predicates.py`. No new module. | The import-graph test gives `predicates` an empty rule: it may import no sibling (`T/issue_watch/test_module_boundaries.py:54`, the `"predicates": Rule()` entry). `approval_of` and `implement_mover_check` live in `predicates.py` (`predicates.py:241-293`, `:382-405`), and `issue_pipeline/stage_predicates.py` already imports only from `issue_watch.predicates` (`stage_predicates.py:43`). Putting the verdict there reaches every consumer with zero new import edge and zero edit to the rule table. | A separate `membership.py` (requirements section 4.2 recommended it). It would need `predicates` to import it, which the rule forbids, or a rule-table and design-doc 5.3 edit for a second pure module. The requirements named this smaller option as acceptable. |
| DD-2 | The I/O builder is `github.approver_snapshot(...)`, next to the new typed read `github.repo_role_holders(...)`. | `github` may import `runner` and `predicates` (`test_module_boundaries.py:56`, rule `"github": Rule(siblings={"runner","predicates"})`), which is all the builder needs. `cycle` already imports `github` and `predicates` (`:67-71`), and `claim_status.py:22-23` imports both. Again no rule edit. | A builder in `cycle.py`: the pipeline would import the whole watcher cycle module for it. |
| DD-3 | Two objects, not one: `ApproverPolicy` (config-derived, no I/O) and `ApproverSnapshot` (policy plus evidence read). `ClaimInputs` and the stage-status loader carry the policy; the verb builds the snapshot after its `gh.user` read. | `_load_stage_inputs` and `_load_claim_inputs` run before any runner exists (`P/cli.py:512-525`, `:744-765`); `claim_status()` and `_stage_status()` create the budget and call `gh.user` themselves (`claim_status.py:118-119`, `P/cli.py:573-574`). A snapshot cannot be built where the requirements put it (FR-009 says `ClaimInputs` carries the snapshot). Same intent, different carrier: see R-1 in section 12. | Building the runner and the read inside the loaders: moves I/O into config loading and breaks the loaders' tests. |
| DD-4 | The membership decision is one function, `predicates.verdict(snapshot, actor_id) -> Verdict`, with the FR-003 precedence. No consumer keeps an `in approvers` test. | FR-003, FR-004, AC-003.1. Today three tests differ: `predicates.py:274-282`, `:395-403`, `stage_predicates.py:131-139`. | Keeping `approval_of` params `approvers` and `excluded_ids` beside the snapshot: two sources of truth, which is the defect class of the issue. |
| DD-5 | Exclusion is applied inside `verdict()` (row 2) under both values of `approver_roles`. | FR-004, FR-020 exception. The mover check has no exclusion today (`predicates.py:395-403`; call `cycle.py:1086-1090`). | Applying it only with roles on: leaves the known mover gap open on every host that has not activated. |
| DD-6 | The role read reuses `github._rest_read` with two additive, defaulted parameters: `budget` may be None, and `on_fail` may replace the failure mapper. | `_rest_read` already pages with the repeat check and the `PAGE_CAP` bound (`github.py:729-765`); `_call` already accepts `budget=None` for shared calls (`:694-714`, docstring `:705-706`). The role read must see the HTTP status of a failed reply, which `_failed` discards (`:717-718`); `classify` cannot produce `scope_missing` for a REST list call (`:482-508`). All existing callers pass neither parameter, so their behaviour is unchanged. | A second paging loop in `repo_role_holders`: duplicates the repeat and cap logic. |
| DD-7 | Role reads are shared calls: counted with `spend_shared` through `_tf_shared`, never `CallBudget.spend`. Bound: at most `2 x PAGE_CAP` list calls per snapshot, each inside the cycle deadline. | NFR-001. `spend_shared` never refuses (`github.py:593-595`), `_tf_shared` counts a started call (`cycle.py:637-642`); the per-issue pool is 35 with 4 reserved (`github.py:51-55`, `:585-591`). | Counting against the per-issue pool: would take calls from the issue being examined (INV-012). |
| DD-8 | The snapshot is built in `Cycle._steps` after the origin check and before `_sweep()`; one per cycle, memory only. | `_steps` runs login (`cycle.py:773`), origin (`:779-780`), then `_sweep()` (`:781`) and `_recover_unknown()` (`:795`). The retry paths call `_approval_still_binds` (`:1328`; called at `:1576`, `:1601`) and need the snapshot, so it cannot wait until `_candidates`. The origin check first: a worktree whose origin is wrong stops the cycle before any role read. | After `_candidates` begins: the retry re-check would have no snapshot. |
| DD-9 | Operator report lines come from one function, `cycle.roster_report(...)`, called by `check-config` and by the first run. | `cli.py` may import `cycle` but not `github` or `predicates` (rule `"cli"`, `test_module_boundaries.py:105-119`); `first_run` may import `cycle` and `runner` (`:79-83`). Today the two print the launch-account warning separately (`W/cli.py:243-247`, `first_run.py:242-245`), which is how they drift. | New module `roster_report.py`: three rule-table edits. |
| DD-10 | `release.py` stays free of GitHub I/O. It gains one optional keyword, `actor_check: Callable[[str], str | None] | None`; the `release-worker` verb builds the snapshot and passes the callback. | The module docstring promises no GitHub text and a file-only release (`release.py:1-16`); its tests are file-only. FR-021 said release builds the snapshot: R-2 in section 12. | A GitHub read inside `release.py`: changes its trust story and its tests. |
| DD-11 | The audit detail fields are real schema: new optional keys in `audit._KEYS` and `audit._TYPES`, with closed value sets checked in `audit.line`. | `audit.line` raises on a key outside the kind's set (`audit.py:436-442`); today `decision` allows only `state` and `note` (`:336-339`) and `warning` only `issue`, `discovery_count`, `clock_skew_s` (`:340-343`). FR-015 cannot be built without this edit (R-3). | Putting the detail in `note`: `note` is validated as a reason of kind `note` (`audit.py:449-453`). |
| DD-12 | `check-config` and the first run read the roster only when `approver_roles` is `on` or the operator passes `--roles`; the default `check-config` still makes no GitHub call. | `FakeRunner` answers any unscripted command with code 99 and the tests assert none occurred (`T/issue_watch/conftest.py:79-126`, assertion `:126`); `check-config` today "writes nothing" and calls nothing (`W/cli.py:223-247`). FR-023 asked for a read whatever the value: R-4. | Reading always: every existing `check-config` and first-run test needs a scripted roster reply; acceptable if the requirements owner insists (section 11). |

```

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:78-138
```
## 3. Architecture

### 3.1 Modules and dependency direction

No new module and no change to the import-graph rule table (DD-1, DD-2). Arrows are "imports from"; every arrow already exists today.

```
                      W/predicates.py            (imports no sibling: rule "predicates": Rule())
                      ApproverPolicy, ApproverSnapshot, Verdict, verdict()
                      approval_of(), implement_mover(), implement_mover_check()
                         ^             ^                    ^
                         |             |                    |
   W/github.py ----------+             |                    +---- P/stage_predicates.py
   repo_role_holders()                 |                          _is_allowed_actor() -> verdict()
   approver_snapshot()  (the only      |                          ChannelResult(+source, +detail)
   GitHub read of roles; shared        |
   calls, never per-issue budget)      |
         ^         ^                   |
         |         |                   |
   W/cycle.py      P/claim_status.py   P/cli.py ---- P/release.py (no GitHub; takes actor_check callback)
   Config(+2 keys)  ClaimInputs.policy  stage-status, claim-status,
   approver_policy()  builds snapshot   release-worker (+--config, +--repo)
   roster_report()    after gh.user
   Cycle._steps builds the snapshot
         ^
         |
   W/cli.py (check-config)   W/first_run.py        W/generate.py (no role read any more)
```

The seam for issue 900 is one function: `cycle.approver_policy(config, static_ids, launch_ids)`. Every consumer gets its static ids from a policy it received, so a protected store replaces only the code that fills `static_ids` (today `cycle.validate_approvers` on `config.approvers_file`, `cycle.py:323-385`). Nothing else changes (requirements 4.5).

### 3.2 Runtime flows

**Watcher cycle** (FR-006, FR-007, FR-011, FR-013, FR-018, DD-8):

1. `Cycle.run` loads the static ids with `validate_setup(config)` (`cycle.py:746`, `allow_empty` follows `config.approver_roles`, FR-022) and keeps them, not as a bare approver set but as the input of the policy.
2. `_steps`: `_load()`, `_login_step()` (`cycle.py:772-773`), origin check (`:779-780`). Then the new step: `self.policy = approver_policy(cfg, static_ids, launch_ids={self.account_id} | {cfg.owner_account_id})`; `self.snapshot = github.approver_snapshot(self.policy, runner, self._tf_shared, now=self.now())`. With `approver_roles` off the builder makes no call and returns a snapshot whose `role_state` is `off`.
3. `_sweep()`, `_recover_unknown()`, `_candidates()` run as today; every approval decision uses `self.snapshot`: `_approve` (`:978-999`), `_revalidate` (`:1240-1274`), `_approval_still_binds` (`:1328-1358`), and the mover check in `_rearm` (`:1083-1092`).
4. A failed role read does not stop the cycle: the snapshot carries `role_state` `unreadable` or `rate_limited`, the cycle writes one warning line `approver_roles_unreadable` (FR-015), and static ids keep approving (FR-018, NFR-004).

**Pipeline verbs** (`stage-status`, `claim-status`; FR-008, FR-009, FR-011, DD-3):

1. The loader reads the config and builds an `ApproverPolicy` (no I/O). `launch_ids` is `{owner_account_id}` or empty (FR-005, INV-007).
2. The verb creates its runner and budget, reads `gh.user` (`claim_status.py:119`, `P/cli.py:574`), then calls `github.approver_snapshot` once under its own 60 s total budget (FR-011).
3. `stage_predicates.evaluate` and `predicates.approval_of` call `verdict`. The JSON output gains `approver_source` and `approver_detail` on each channel and on the claim line.

**release-worker** (FR-021, DD-10): the verb reads the config for the issue's repo. Role rule `off` or no config file: today's behaviour, no GitHub call. Role rule `on`: it builds a snapshot, passes `actor_check` to `release.release`, which refuses with `approval-actor-not-allowed` unless at least one evidence entry names an actor the verdict allows now. A refused row stays on disk unchanged.

**check-config and first run** (FR-017, FR-022, FR-023, DD-9, DD-12): they call `cycle.roster_report`, which reads the roster once when the role rule is `on` or `--roles` is given, and prints the lines of FR-017 and FR-023. They still write nothing.

### 3.3 Failure semantics in one table

| Role read outcome | `role_state` | Role-only actor | Static actor | Cycle |
|---|---|---|---|---|
| Complete, valid | `ok` | allowed if in role set | allowed | continues |
| Any page fails, malformed row, repeated id, page cap, no time | `unreadable` | denied (`roles_unreadable`) | allowed | continues, one warning |
| Rate limited | `rate_limited` | denied (`roles_unreadable`) | allowed | continues, warning carries `wait_s`; `next_permitted_at` untouched |
| `approver_roles` off | `off` | denied (`not_member`) | allowed | no read |

The HTTP-status mapping (401, 403, 404, 304, redirect, 5xx) is the table in requirements FR-002 and is built in `repo_role_holders` through the `on_fail` hook of DD-6.

```

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:139-260
```
## 4. Interfaces

Signatures only. Types are Python 3.10 style as in the existing modules. A trailing default on an existing dataclass keeps every existing positional constructor working.

### 4.1 `predicates.py` (pure, no new import)

```
@dataclass(frozen=True)
class ApproverPolicy:                       # config-derived, no I/O
    repo: str
    static_ids: frozenset[int]
    excluded_ids: frozenset[int]            # config.approval_excluded_ids
    launch_ids: frozenset[int]              # caller-defined, FR-005
    role_rule: str = "off"                  # "off" | "on"      (FR-020)
    launch_by_role: bool = False            # approval_launch_account_allowed (Q1 form B)

@dataclass(frozen=True)
class ApproverSnapshot:
    policy: ApproverPolicy
    host: str = "github.com"
    role_ids: frozenset[int] | None = None  # None unless role_state == "ok"
    role_state: str = "off"                 # "off" | "ok" | "unreadable" | "rate_limited"
    role_read_kind: str | None = None       # closed word, section 5
    wait_s: int | None = None
    read_at: datetime | None = None
    @staticmethod
    def static(ids, excluded=frozenset(), launch=frozenset()) -> "ApproverSnapshot": ...
        # roles off: the form every existing test and the "off" path use

@dataclass(frozen=True)
class Verdict:
    allowed: bool
    reason: str      # allowed | invalid_actor | excluded | launch_account | roles_unreadable | not_member
    source: str      # role | static | none

def verdict(snapshot: ApproverSnapshot, actor_id: object) -> Verdict: ...
    # FR-003 precedence. Row 1 is `type(actor_id) is int and actor_id > 0`, the same
    # bool-excluding test approval_of uses today (predicates.py:278).
    # Rows 5 and 6 are skipped when snapshot.policy.role_rule == "off".
    # Row 4 is skipped when snapshot.policy.launch_by_role.

def approval_of(events, *, labels_now, trigger_label, approval_label,
                snapshot: ApproverSnapshot, store_created_at) -> ApprovalResult: ...
    # replaces approvers= and excluded_ids=; keeps the User / login / "[bot]" checks;
    # the id-in-set tests at :279-280 become one verdict() call.

@dataclass(frozen=True)
class ApprovalResult:                       # existing fields unchanged, two added with defaults
    ...
    approver_source: str | None = None
    approver_detail: str | None = None

@dataclass(frozen=True)
class MoverResult:
    reason: str | None                      # None = authorized, else implement_mover_unauthorized
    verdict: Verdict | None                 # the verdict of the newest mover, when one was judged

def implement_mover(events, project_id, snapshot) -> MoverResult: ...
def implement_mover_check(events, project_id, snapshot) -> str | None: ...
    # thin wrapper: implement_mover(...).reason; keeps the 4 existing callers' shape (cycle.py:1086, tests)
```

### 4.2 `github.py`

```
ROLE_PERMISSIONS = ("maintain", "admin")

def argv_role_holders(repo: str, permission: str, page: int) -> list[str]: ...
    # gh api --method GET repos/<repo>/collaborators -F permission=<p> -F affiliation=all
    #   -F per_page=100 -F page=<n> --jq <projection>   (same shape as _argv_rest_page, :310-326)
    # projection keeps only id, type, role_name and the two booleans; an absent optional
    # boolean stays null, so "absent" (no information) and "false" (disagreement) differ.
    # permission must be one of ROLE_PERMISSIONS, repo goes through _repo_arg: ValueError otherwise.

def _rest_read(..., budget: CallBudget | None, ..., on_fail: Callable[[Reply], Read] | None = None) -> Read: ...
    # DD-6: both new parameters default to today's behaviour.

def repo_role_holders(runner, timeout_for, *, repo: str) -> Read: ...
    # two filtered reads, union; value: frozenset[int]. A failed Read carries the kind in
    # `kind`; `reason` is "cannot_list" for a plain 403 or a 404 (FR-002). Never calls
    # budget.spend; never hands a failure to the cycle's _val handler.

def approver_snapshot(policy: ApproverPolicy, runner, timeout_for, *, now: datetime) -> ApproverSnapshot: ...
    # role_rule "off": no call, role_state "off".
    # "on": repo_role_holders; ok -> role_ids set, role_state "ok";
    #   rate_limited -> role_state "rate_limited" and wait_s from rate_limit_wait (:555-568);
    #   anything else -> role_state "unreadable" with role_read_kind.
```

### 4.3 `cycle.py`

```
Config: + approver_roles: bool = False            # key "approver_roles": "off" | "on"
        + approval_launch_account_allowed: bool = False
_TOP_KEYS: + "approver_roles", "approval_launch_account_allowed"      (cycle.py:59-72)
validate_approvers(path, *, allow_empty: bool = False) -> frozenset[int]
    # allow_empty lifts only the refusal at :384-385; every other check stays.
validate_setup(config) -> frozenset[int]          # passes allow_empty=config.approver_roles
approver_policy(config, static_ids, *, launch_ids) -> predicates.ApproverPolicy
roster_report(config, static_ids, runner, timeout_for, *, read: bool) -> list[str]
Cycle: self.approvers -> self.snapshot (built in _steps, DD-8)
_Cand: + approver_source: str | None, approver_detail: str | None   # set by _approve before _Skip
_warn(reason, **fields): fields may be int or a closed str (role_read_kind)
```

### 4.4 `issue_pipeline`

```
stage_predicates._is_allowed_actor(account_id, snapshot) -> Verdict
stage_predicates.ChannelResult: + approver_source: str | None = None, + approver_detail: str | None = None
stage_predicates.evaluate(..., snapshot: ApproverSnapshot, approval_label)   # was approvers=
claim_status.ClaimInputs: approvers, excluded_ids -> policy: ApproverPolicy
claim_status.claim_status(...): builds the snapshot after gh.user (:119), then approval_of(snapshot=...)
P/cli.py: _load_stage_inputs -> (label, policy, repo); _stage_status(..., policy, ...) builds the snapshot;
          _channel() adds approver_source and approver_detail; _load_claim_inputs -> policy;
          release_worker_command: + --config PATH, + --repo OWNER/NAME; builds actor_check
release.release(session_id, store=None, *, approvals_dir, issue, plan_hash,
                actor_check: Callable[[str], str | None] | None = None) -> str
    # actor_check(actor) returns None when allowed, else a closed verdict word.
    # ReleaseError(reason, detail="") ; new reason "approval-actor-not-allowed".
```

```

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:261-288
```
## 5. Closed vocabularies and the audit schema

One list per word set. `predicates.py` owns the verdict, source and role-state words; `audit.py` repeats them as its own closed sets (it imports nothing, rule `"audit": Rule()`), and a parity test ties the two (section 8, T-AUDIT), the same pattern as the existing check that every predicate reason is in the audit table.

| Set | Words |
|---|---|
| Verdict reason | `allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member` |
| Verdict source | `role`, `static`, `none` |
| Role state | `off`, `ok`, `unreadable`, `rate_limited` |
| Role read kind | `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed`, `cannot_list` |
| Role rule | `off`, `on` |

`cannot_list` joins the kind set instead of being a separate detail key (requirements FR-015 and FR-002 describe it as a detail of kind `failed`). The information is the same and the audit line needs one key less; see R-5 in section 12.

Audit changes (`audit.py`, DD-11):

- `REASON_TABLE` gains `approver_roles_unreadable: ("warning", 0)` beside the other warning reasons (`audit.py:119-123`). It is the only new reason; every deny keeps its coarse reason (`not_approved`, `implement_mover_unauthorized`, the plan route's channel reasons).
- `_KEYS["decision"]` optional keys gain `approver_source`, `approver_detail`, `role_read_kind`; `_KEYS["warning"]` optional keys gain `role_read_kind`, `wait_s` (`audit.py:336-343`). `_TYPES` gains `approver_source`, `approver_detail`, `role_read_kind` as non-null strings and `wait_s` as a non-null int (`:347-366`).
- `line()` rejects a value outside the closed sets for the three string keys, the way it already rejects an unknown reason (`audit.py:436-453`). `decision_line` and `warning_line` gain the keyword parameters and pass them through `_optional(...)` (`audit.py:491-547`).
- No line ever holds a login, a roster, a token or raw API text (NFR-005); only ids and closed words.

Other closed outputs:

- `stage-status` JSON: each channel object gains `approver_source` and `approver_detail` (`P/cli.py:532-539`, `_channel`); `claim-status` lines gain `approver_source` and `approver_detail` only when the approval is accepted or denied by the verdict, using the existing `lines()` style (`claim_status.py:84-93`).
- `release-worker`: reason `approval-actor-not-allowed`, plus a second printed line `detail:<verdict word>` when the callback gave one.
- `check-config` and first run lines are the ones of FR-017, FR-022 and FR-023, plus `launch_account: unknown` from FR-005. Each is a fixed key followed by closed words and ids.
- Config: `approver_roles` accepts the strings `"off"` and `"on"` only; `approval_launch_account_allowed` accepts a JSON boolean only. Any other value is `config_invalid` (`cycle.py:117-119` `_invalid`).

```

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:289-311
```
## 6. Change map

Risk is the chance a change breaks something that works today: Low (additive), Medium (changes an existing signature or message), High (changes who may approve or loosens a validator).

| # | File | Change | Serves | Risk |
|---|---|---|---|---|
| 1 | `W/predicates.py` | Add the types, `verdict`, `MoverResult`, `implement_mover`; `approval_of` and `implement_mover_check` take a snapshot; `ApprovalResult` gains two fields | FR-003 to FR-007, DD-1, DD-4, DD-5 | High (authority) |
| 2 | `W/github.py` | `argv_role_holders`, `_rest_read` parameters, `repo_role_holders`, `approver_snapshot` | FR-001, FR-002, FR-018, NFR-001, DD-2, DD-6, DD-7 | Medium |
| 3 | `W/cycle.py` | Two config keys and parsing (`:59-72`, `:99-114`, `:262-308`); `validate_approvers(allow_empty)` (`:323-385`); `validate_setup` (`:396-402`); `approver_policy`; `roster_report`; the cycle builds and uses the snapshot (`:740-748`, `:769-796`, `:978-999`, `:1083-1092`, `:1240-1274`, `:1328-1358`); `_Cand` fields; `_warn` field types (`:665-676`); `_decision` and `_issue_line` pass the detail (`:678-718`) | FR-006, FR-007, FR-010 to FR-015, FR-018, FR-020, FR-022, DD-8 | High |
| 4 | `W/audit.py` | Schema additions of section 5 | FR-015, DD-11 | Medium |
| 5 | `W/generate.py` | Remove `argv_maintainers` (`:117-126`) and `_maintainers` (`:172-179`) and the maintainer union (`:239-242`); keep the fixed logins minus the launch account (`:233-245`); drop the `no_approvers` skip (`:246-247`); write `approver_roles: "on"` into the new config (`:250-259`); validate with `allow_empty=True` (`:273`); never overwrite an existing file (unchanged, `:211-214`) | FR-014, FR-020, AC-014.1 to AC-014.3 | Medium |
| 6 | `W/dispatch.py` | Remove the reason text for `maintainers_read_failed` and `no_approvers` (`dispatch.py:91-92`, read) | AC-014.2 | Low |
| 7 | `W/cli.py` | `check-config`: new count wording, `approver_roles` line, `--roles` flag, the reports from `cycle.roster_report`; the launch-account warning keeps its token and gains its path (`:223-247`) | FR-017, FR-022, FR-023, DD-9, DD-12 | Medium |
| 8 | `W/first_run.py` | Same reports at the config step (`:230-245`) | FR-017, FR-023 | Medium |
| 9 | `P/stage_predicates.py` | `_is_allowed_actor` returns a `Verdict`; both channels and `evaluate` take the snapshot; `ChannelResult` gains two fields (`:73-78`, `:131-139`, `:146-189`, `:192-224`, `:246-304`) | FR-008 | High |
| 10 | `P/claim_status.py` | `ClaimInputs.policy`; the snapshot is built after `gh.user`; `approval_of(snapshot=...)` (`:51-60`, `:110-137`) | FR-009, DD-3 | Medium |
| 11 | `P/cli.py` | Loaders return policies (`:512-525`, `:744-765`); `_stage_status` builds the snapshot (`:563-603`); `_channel` keys (`:532-539`); `release-worker` options and callback (`:379-410`) | FR-008 to FR-011, FR-021 | High |
| 12 | `P/release.py` | `actor_check` keyword; new reason; refused row stays unchanged (`:32-37`, `:48-62`, `:65-72`) | FR-021, DD-10 | High |
| 13 | Docs | `docs/designs/issue-watcher-setup.md` section 3 (`:107-122`), R10 (`:763`), R19 (`:772`), FU-9 (`:802`), the reason tables (`:388`, `:409`); `docs/designs/issue-watcher.md:979` (launch-account warning); the zero-setup handoff doc if it repeats the generator's maintainer read | FR-019 | Low |
| 14 | Tests | Section 8 | all | Medium |

Not changed: `W/record.py`, `W/launch.py`, `W/runner.py`, `W/defaults.py`, `W/repos.py`, `W/repo_init.py`, `P/approval_record.py` (its evidence `actor` stays a validated string, `approval_record.py:153`, `:169`), `test_module_boundaries.py` rule table (it must still pass; DD-1, DD-2).

```

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:312-328
```
## 7. Consumer blast radius

From codegraph callers and impact (rows are leads) and reads of each site.

| Symbol | Production callers | Test callers | What the change does to them |
|---|---|---|---|
| `approval_of` | `_approve` (`cycle.py:978`), `_revalidate` (`:1240`), `_approval_still_binds` (`:1328`), `claim_status` (`claim_status.py:110`) | 3 direct in `T/issue_watch/test_predicates.py` (`decide` at `:91`, `:103`, `:232`) plus every test that goes through `decide()`; 1 in `test_github.py:1538` | Signature change: `approvers`, `excluded_ids` become `snapshot`. The `decide()` helper at `test_predicates.py:91` is one edit that fixes most of them. |
| `implement_mover_check` | `_rearm` (`cycle.py:1060`, call `:1086`) | 2 in `test_predicates.py` (`:776`, `:780`) | Third argument becomes a snapshot; return type unchanged (wrapper). |
| `validate_approvers` | `validate_setup`, `approvers_summary`, `check_config_command`, `ensure_config`, `_load_stage_inputs`, `_load_claim_inputs` | 37 callers in total, most in `test_cycle.py` | New keyword with a default: no caller edit except `validate_setup` and `ensure_config`. |
| `validate_setup` | `Cycle.run` (`cycle.py:740`), `check_config_command`, `first_run` (`first_run.py:184`) | 5 in `test_cycle.py` (`:931` and four more through a callback) | Signature unchanged; it now passes `allow_empty`. |
| `evaluate` | `_stage_status` (`P/cli.py:563`) | 4 in `T/issue_pipeline/test_stage_predicates.py` | `approvers=` becomes `snapshot=`. |
| `_is_allowed_actor` | `_label_channel` (`stage_predicates.py:180`), `_comment_channel` (`:207`) | through `evaluate` | Returns a `Verdict`; both call sites use `.allowed`. |

Test files that mention approvers or exclusions (line counts): `test_cycle.py` 137, `test_cli.py` 21, `test_stage_status.py` 18, `test_generate.py` 17, `test_stage_predicates.py` 13, `test_first_run.py` 7, `test_claim_status.py` 7, `test_predicates.py` 6, `conftest.py` 6, `test_dispatch.py` 4. The line `approvers_file entries: 2` is pinned at `test_cli.py:373` and changes with FR-017 wording.

To keep the edit small: `ApproverSnapshot.static(ids, excluded, launch)` (section 4.1) is the one constructor tests use for the roles-off world, and one shared fixture `role_reply(...)` in `conftest.py` builds a scripted list reply for `FakeRunner`.

```

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:329-368
```
## 8. Test design

Existing conventions: pure predicates are tested without I/O; reads are tested with `FakeRunner` scripts (`conftest.py:79-126`, unscripted argv gives code 99 and fails the test); the argv forms are scanned in `test_security_invariants.py` and the no-text rule in `test_no_text.py`. New tests follow them.

| Id | File | What it proves | Requirement |
|---|---|---|---|
| T-ONE | `T/issue_watch/test_membership_single_path.py` (new) | AST scan: no module under `W/` or `P/` other than `predicates.py` holds an `in approvers` test or a `- config.approval_excluded_ids` expression. Proven to fail on a synthetic source, as `test_module_boundaries.py` does. Treated as a heuristic guard. | AC-003.1 |
| T-VERDICT | `test_predicates.py` | The seven precedence rows, and the precedence between rows (excluded and static; excluded and role; launch account and static; roles off) | AC-003.2, AC-004.1 |
| T-PAR | `T/issue_pipeline/test_membership_parity.py` (new) | One actor table run through `approval_of`, `implement_mover`, the label channel, the comment channel, `claim_status` and the release `actor_check`: identical allow or deny for every row (matrix below) | AC-008.1, AC-009.1 |
| T-ROLE | `test_github.py` | Union of the two reads; `role_name` rule (maintain, admin yes; write, triage, read, custom no); `type` User only; absent optional boolean is no information; present false is a disagreement; row without `role_name` unreadable; Boolean or null id unreadable | AC-001.1 to AC-001.6 |
| T-FAIL | `test_github.py` | Page 2 fails, five full pages, 401, plain 403, 404, rate-limited 403 and 429 with `Retry-After`, timeout, non-JSON, repeated id, redirect: each gives the right `role_state` and kind; none partial | AC-002.1 to AC-002.5, AC-018.1 |
| T-COST | `test_github.py`, `test_cycle.py` | A runner that returns full pages forever stops after 10 list calls; `calls` unchanged, `shared_calls` up; one candidate cycle makes exactly 2 more `gh` calls with roles on and 0 with roles off | NFR-001, AC-020.1 |
| T-CYCLE | `test_cycle.py` | Promotion at cycle N+1, demotion at N+1 (new approval, re-arm, retry re-check `retry_not_attempted`), role read failure before decision records no entry, one warning line per cycle, `next_permitted_at` unchanged, static approver accepted in the same cycle | AC-012.1, AC-013.1, AC-013.3, AC-013.4, AC-018.1, AC-015.3 |
| T-OFF | `test_cycle.py` | Config without `approver_roles`: no role read; every parity row equals today's answer except the mover-exclusion row | AC-020.1, AC-020.5 |
| T-CFG | `test_cycle.py` | `approver_roles: "yes"` is `config_invalid`; empty approvers file valid only with `on`; line-format refusals unchanged | AC-020.3, AC-022.1, AC-022.2, AC-022.4 |
| T-AUDIT | `test_audit.py` | New reason and keys accepted; unknown value rejected; the closed sets equal the `predicates.py` word sets | AC-015.1 |
| T-GEN | `test_generate.py` | No maintainer read, config holds `approver_roles: "on"` and `enabled: false`; fixed-login-only generation yields an empty approvers file; existing file bytes, mode and mtime unchanged | AC-014.1 to AC-014.3, AC-020.4 |
| T-REL | `T/issue_pipeline/test_release.py` | Callback refuses a demoted actor, accepts when one actor qualifies, refuses `abc` as `invalid_actor`, refuses with unreadable roster for a role-only actor; row bytes unchanged; callback absent gives today's result | AC-021.1 to AC-021.5 |
| T-CFGCMD | `test_cli.py`, `test_first_run.py` | New count and warning wording; `--roles` prints readable, unreadable, or token cannot list; ids without role; transition report; incomplete report on a failed read; exit code 0 for a valid config | AC-017.1 to AC-017.3, AC-022.3 |
| T-ISO, T-REPLAY | `test_cycle.py` | Same id in two repositories or hosts gets no cross-use; credential change, crash between read and commit, and duplicate event replay keep fail-closed answers | Round 1 C, plan N13 |
| T-ARGV | `test_security_invariants.py`, `test_no_text.py` | `argv_role_holders` is an allowed GET form with no text field, rejects a bad repo or permission, and carries `--method GET` | AC-001.4 |
| T-BOUND | `test_module_boundaries.py` | Passes unchanged | DD-1, DD-2 |

T-PAR actor table (roles on and readable, `owner_account_id` 1 as launch account, excluded {9}; expected result in every consumer):

| Actor | Static list | Role set | Expected |
|---|---|---|---|
| 11 | yes | no | allowed, `static` |
| 12 | no | maintain | allowed, `role` |
| 13 | no | admin | allowed, `role` |
| 14 | no | `write` role name | `not_member` |
| 9 | yes | admin | `excluded` |
| 1 (launch) | no | admin | `launch_account` |
| 1 (launch) | yes (form A) | admin | allowed, `static` |
| `true`, 0, -5, `None` | n/a | n/a | `invalid_actor` |
| bot or deleted actor | any | any | refused by the consumer's own type checks before the verdict |
| 12 with unreadable roster | no | unknown | `roles_unreadable` |
| 11 with unreadable roster | yes | unknown | allowed, `static` |
| 12 with `approver_roles` off | no | not read | `not_member` |

```

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:369-384
```
## 9. Delivery sequence

Each phase ends green: `uv run pytest tests/issue_watch tests/issue_pipeline -q` and `make lint`. Each is its own commit-sized step so a failure points at one change. Phases 1 to 3 change no behaviour except the mover-exclusion fix (FR-004, FR-020 exception).

| Phase | Work | Gate | Depends on |
|---|---|---|---|
| 0 | Collect real fixtures for U-1, U-2, U-4: one list read of each filter on a test repository and on a personal repository, and the deployed token's access (U-3). This is a read-only GitHub call with the deployed token, so it needs the owner's go; the build agent does not run it unasked. | Recorded rows saved as test fixtures; U-1, U-2, U-3, U-4 each marked confirmed or still UNVERIFIED | none |
| 1 | `predicates.py` types, `verdict`, `approval_of`, `implement_mover`, `implement_mover_check`; `ApproverSnapshot.static`; T-VERDICT, T-ONE | Existing predicate tests pass through the new `decide()`; the mover exclusion test (AC-004.2) fails before and passes after | none |
| 2 | Consumers on the roles-off snapshot: `stage_predicates`, `claim_status`, `P/cli.py` loaders and `_stage_status`, `cycle.py` uses `self.snapshot` built with `role_state` `off`; T-PAR, T-OFF | Whole suite green; T-OFF shows every answer equals today's except the mover-exclusion row | 1 |
| 3 | Config keys and validators: `approver_roles`, `approval_launch_account_allowed`, `validate_approvers(allow_empty)`, `approver_policy`; audit schema and `ApprovalResult` fields; decision-line detail; T-CFG, T-AUDIT | `approver_roles: "yes"` rejected; audit parity test green; no GitHub call yet | 2 |
| 4 | The role read: `argv_role_holders`, `_rest_read` parameters, `repo_role_holders`, `approver_snapshot`; the cycle builds a real snapshot; the warning line; T-ROLE, T-FAIL, T-COST, T-CYCLE, T-ARGV, T-ISO, T-REPLAY | AC-018.1 holds: a rate-limited read leaves `next_permitted_at` unchanged and the cycle running | 3, phase 0 for fixtures |
| 5 | `release-worker` re-check (`actor_check`, options), `roster_report`, `check-config --roles`, first-run lines, generator change; T-REL, T-GEN, T-CFGCMD | Existing `check-config` and first-run tests unchanged except the pinned count line | 4 |
| 6 | Docs of section 6 row 13; runbook activation and rollback procedure (AC-019.2) | Release-docs tests pass | 5 |

If the owner answers D-1 "decline", phase 5 drops the `release-worker` part and T-REL. If the owner answers Q5 "stricter rule", see section 11: it adds work to phase 3 and delays activation.

```

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:385-394
```
## 10. Rollout, operations and rollback

1. Deploy the new code to every host with the config unchanged. Result: no role read, no new warning, the exclusion fix active, plan route and `claim-status` give today's answers (FR-020, AC-020.1).
2. On each host run `check-config --roles`. Read three things: `approver_roles_read: readable (<n> holders)`; the transition report (ids that gain and lose authority); and `approvers_file_id_without_role` lines (residue to prune). A report other than `readable` blocks activation (FR-023).
3. The owner reads the report and answers in chat. The agent then sets `approver_roles` to `on` in that host's config. The config file is the record of the acknowledgement; no other state is created (FR-020, NFR-006).
4. Watch the audit log and `status` output for `approver_roles_unreadable` warnings and for decision lines whose `approver_detail` is `roles_unreadable` (FR-015). One such warning per cycle means the roster read is failing; static approvers still work.
5. Rollback: set `approver_roles` to `off` (or remove it). The next cycle goes back to today's behaviour; no code is removed (AC-020.5). A config holding the new key on a host with old code stops with `config_invalid`, which fails closed (FR-020); that is why step 1 comes first.

Cost to watch: 2 extra `gh` calls per cycle per repository while the roster fits one page per filter, at most 10 (NFR-001). At a one-minute cron that is about 120 calls an hour against a primary REST limit that is UNVERIFIED here (U-7).

```

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:395-405
```
## 11. How the open owner decisions change the design

| Decision | Recommended default (built) | If the owner answers otherwise |
|---|---|---|
| Q1 launch account | Role path denies it; hand-listing (form A) allows it | Form B: `approval_launch_account_allowed: true`: row 4 of `verdict` skipped (`policy.launch_by_role`); built already, behind the key. Fully accept by role without a key: delete row 4 and the key; AC-005.1 flips (AC-005.3). |
| Q2 order against issue 900 | Land 753 first | 900 first: only `cycle.approver_policy` and `validate_approvers` change (the seam of 3.1); phases 1 to 5 are unaffected. |
| Q3 read frequency | One snapshot per cycle and per verb run | Per-approval reads: `approver_snapshot` becomes a per-actor lookup (`actor_role`, the Should fallback of requirements 4.3); `ApproverSnapshot` gains a per-actor map; consumers unchanged because they call `verdict`. Costs a new budget class (INV-012). |
| Q5 file ids | Union plus the `check-config` report | Stricter rule: needs a place to record "confirmed" (INV-003). Nothing in today's code can hold it: the file takes one bare id per line (`cycle.py:376-383`), the config key set is closed (`:59-72`) and `check-config` writes nothing. The smallest honest form is a new optional config key `approvers_static_mode`: `union` (default) or `confirmed_only` plus a list `approvers_confirmed_ids`; a design for issue 900's store is better. Not built here. "Roles only": `verdict` row 3 is skipped when the key says so. |
| D-1 stored plan rows | Re-judge at release | Decline: omit `actor_check` and phase 5's release part; INV-002 stays open. |
| D-2 empty approvers file | Valid with `approver_roles: "on"` | Decline: `allow_empty` stays false; the generator must write at least one fixed login; a personal repository whose only admin is the excluded launch account cannot be set up role-only. |

```

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:406-420
```
## 12. Deviations from, and defects in, the requirements document

For the requirements owner. None changes an acceptance criterion; each changes where something is built.

| Id | Item | Requirement text | Design choice and why |
|---|---|---|---|
| R-1 | Carrier of the snapshot in the verbs | FR-009: `ClaimInputs` carries the snapshot | Carries the policy; the verb builds the snapshot (DD-3). The loaders run before any runner exists (`P/cli.py:512-525`, `:744-765`). |
| R-2 | Where release reads GitHub | FR-021: release builds a snapshot | The verb builds it and `release.release` takes a callback (DD-10). `release.py` is file-only by design (`release.py:1-16`). `release-worker` has no config option today (`P/cli.py:379-410`), so it gains `--config` and `--repo`; with no config file it keeps today's behaviour, with an invalid one it refuses `config-invalid`. |
| R-3 | Audit fields cannot be added by text alone | FR-015 | `audit.line` rejects keys outside the kind's set (`audit.py:436-442`); the schema edit of DD-11 is a build task the requirements did not list. |
| R-4 | `check-config` always reads | FR-023: reads whatever the value of `approver_roles` | Reads when `on` or with `--roles` (DD-12). Reason: today it makes no network call and every `FakeRunner` test fails on an unscripted argv (`conftest.py:79-126`). The transition report needs the read while the key is `off`, which `--roles` gives. Reverse this and script a roster reply in the affected tests if the owner wants the always-read form. |
| R-5 | `cannot_list` as a kind | FR-002, FR-015: a detail of kind `failed` | One closed word in `role_read_kind` (section 5). Same information, one key fewer. |
| R-6 | New module | Requirements 4.2 recommended `membership.py` | Not created (DD-1, DD-2); requirements 4.2 allowed it. The rule table of `test_module_boundaries.py` forbids the import that module would need. |
| R-7 | Snapshot placement in the cycle | FR-011: after the login step, before any candidate | After the origin check and before `_sweep()` (DD-8): the retry paths run before candidates (`cycle.py:781`, `:795`, `:1576`, `:1601`). |
| R-8 | Mixed policy risk in the verbs | FR-008 says both channels follow one value | Built that way: one policy, one snapshot per verb run, both channels read it; a test (T-PAR) asserts equal answers. |

```

### .dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md:421-431
```
## 13. Verification status

Read in this run, with the file and lines: `predicates.py:236-293`, `:372-411`; `stage_predicates.py:125-215`, `:245-304`, `:73-87`; `claim_status.py:45-144`; `P/cli.py:360-419`, `:505-615`, `:700-775`; `cycle.py:54-123`, `:270-320`, `:395-407`, `:634-740`, `:738-835`, `:978-1002`, `:1078-1096`, `:1258-1274`, `:1340-1360`; `github.py:40-60`, `:310-336`, `:480-511`, `:555`, `:585-605`, `:694-775`, `:1000-1040`; `audit.py:20-135`, `:328-376`, `:488-548`; `release.py:1-75`; `generate.py:96-131`, `:196-288`; `W/cli.py:205-260`; `first_run.py:215-260`; `T/issue_watch/test_module_boundaries.py:1-170`; `T/issue_watch/conftest.py:79-128`. Callers and counts come from `codegraph_callers` and `codegraph_impact`, which locate code only; each caller site that this design cites by line was also read.

Also read: `W/dispatch.py:91-92` (the two reason texts). Not read, so not relied on: `approval_record.py` beyond the evidence keys at `:153` and `:169`, the first-run and `check-config` tests beyond the pinned line `test_cli.py:373`, and the docs of section 6 row 13.

UNVERIFIED and carried as rollout gates, unchanged from the requirements: U-1 (list filter exact or "and above"), U-2 (optional and required keys of a list row), U-3 (token can list), U-4 (what a personal repository reports for its owner), U-5 (per-user endpoint token permission), U-6 (propagation delay), U-7 (rate limit), U-8 (paging consistency), U-9 (500-holder bound). The design fails closed on every one of them (section 3.3).

Not decided here: the owner answers of section 11; the measured cap of the per-actor fallback (stays off until measured, requirements 4.3); custom repository roles (denied by the exact-name rule, out of scope).

Open items for the build agent, none blocking: how many existing `check-config` and first-run tests script a call that the new count line changes (find by running the suite after phase 5); whether `_Cand` is a slotted class (it gains two attributes in phase 3).
```

## Coverage slice

#### Coverage (from the matrix)

| Field | Value |
|---|---|
| parsed_count | 8 (R-1 to R-8, all from the deviations table `spec:412-419` and their back-references) |
| parsed live / dropped by owner | 7 / 1 (R-2, release callback, `spec:413`) |
| inferred_count (INF rows kept) | 119 (109 live, 7 dropped by owner decision 5, 3 exclusion rows) |
| Pass-2 candidates removed by the span rule | 4 (DD-3, DD-10, DD-11, DD-12 rows overlap R-1 to R-4; their content is kept through INF rows from sections 4.4, 5 and 3.2) |
| coverage_pct (parsed only) | 0.0 (0 of 7) |
| coverage_pct_union | 0.8103 (94 of 116 live rows) |
| unmapped_requirements | R-1, R-3, R-4, R-5, R-6, R-7, R-8 |
| unmapped_requirements_union | the 7 above plus INF-002, 003, 004, 011, 013, 029, 034, 047, 074, 078, 108, 114, 115, 116, 117 |
| S_scope / S_domains | 16 tasks / 3 (code, tests, docs) |
| S_dev_density (union denominator) | 0.1897 (22 of 116; missing_implementations 0; no verification weight) |
| coverage_degraded | parsed-sparse (inferred 119 is more than parsed 8) |

How to read these numbers.

1. `ID_REGEX` only knows `R-n`, `REQ-n`, `SPEC-n` and `T-n`. The spec's own ids (FR, AC, NFR, DD, INV, U, T-WORD) are not matched, so the only parsed rows are the eight R-n labels of the deviations table. The tasklist never cites an `R-n` id, so parsed coverage is 0.0 although every one of R-1 to R-8 is built (R-1 in Tasks 7 and 8, R-3 in Task 3, R-4 in Task 12, R-5 in Tasks 3 and 5, R-6 in Constraints `plan:21`, R-7 in Task 9, R-8 in Task 15). This is an id-citation artifact, not a coverage hole. The parse-density guard fired, so the matrix is the less reliable half of this card; the findings below come from reading the code and the tasks.
2. Dropped by owner decision 5, reported as such and not as unmapped: R-2, FR-021, D-1, DD-10, T-REL, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and the release part of phase 5 (rows INF-027, 065, 066, 076, 086, 102, 111). The three exclusion rows (INF-007, 088, 113) were checked by script: no task body names `release.py`, `actor_check`, `approval-actor-not-allowed`, `T-REL`, `release-worker`, or any of the "not changed" files (`record.py`, `launch.py`, `runner.py`, `defaults.py`, `repos.py`, `repo_init.py`, `approval_record.py`). All three are honored.
3. I reviewed the 15 unmapped INF rows by hand. Thirteen are covered in meaning and fail only on word overlap (for example INF-013 exclusion inside `verdict` is Task 1 `plan:38`; INF-047 no `_val` handler is Task 9 `plan:172`; INF-002, 004 and 108 are in Constraints `plan:19-23`; INF-114 and 116 are the Task 16 activation order). Two are real gaps: INF-115 (F-10) and INF-117 (F-17). One matched row is a false match: INF-090 (`role_reply` fixture) was matched to Task 5 by word overlap, but Task 5 never mentions it (F-16).
4. Supplement, not in the headline numbers: of 106 spec-native ids (100 live), 51 live ids are cited by no task and not in Constraints (mostly AC-xxx and the test ids T-VERDICT, T-ROLE, T-FAIL and so on). Their content is mapped; only the traceability tags are missing. See F-20.


Unmapped rows of the union set (see matrix): R-1,R-3,R-4,R-5,R-6,R-7,R-8 (parsed, deviation labels R-n that the plan never cites) and INF-002,003,004,011,013,029,034,047,074,078,108,114,115,116,117.
