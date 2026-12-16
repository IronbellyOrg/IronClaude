```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.72
citations_total: 98
citations_revalidated: 46
citations_dropped: 2
citations_inferred: 4
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

# Reflect report: plan TASK-WF-planSource-20261215-171338 against its source (UC-1, pre-execution)

> **Citation budget: sampled mode**
> - `citations_revalidated: 46` — size of the re-Read sample (M ≤ 98).
> - `citations_dropped: 2` — drops observed in the sample only. This is the field that gates promotion (§14.5.2 condition 6a); promotion does not apply to this UC-1 run.
> - `citations_dropped_extrapolated: 4` — population-level estimate, `round(2 × (98 / 46))`. Recording-only.
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## Verdict

The plan as written has 2 blocking findings, 7 Medium findings and 6 Notes (`finding_counts: {blocking: 2, label_high: 0, medium: 7, note: 6}`). Both blocking findings are in Task 12 (the ask-net migration): it removes the old job before the new one exists, and it treats a job with no `reuseSession` key as up to date, each against a repair that its own source lists as settled. The report status is `partial` only because the evidence validator dropped 2 citations (listed below); no Grounding Gap exists and `needs_human_decision` is false. This review is advisory for the workflow: it never changes the plan by itself.

Blocking rule used by the merged verdict: a finding is blocking when correcting it would change a named decision, a required behaviour or an acceptance check of the plan, or it is a data-loss risk; a real non-blocking weakness is Medium; wording or form only is a Note. Fixing B1 and B2 also needs three repair conditions found by the invariant probe (the changed disabled-job test and plan line 204, the whole-reply guard of plan line 194, and the old job's id and duplicate-name behaviour); they are written into B1 and B2 below.

## Findings

### Finding B1 (Blocking, data-loss)

- **Claim:** Task 12 recreates the job by remove then create and accepts that a failed create leaves no job; spec repair F4 requires create or verify first, or stop with the old job intact. Recovery through install-net recreates the job enabled.
- **[INFERRED]** Whether Orca allows two automations with one name, and the argv shape of `automations remove`, have not been read; they decide which of the three routes of `source.md:349` is workable.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:196` "The recreate is not atomic"; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:203`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:180-186`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:349`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:183`; `src/superclaude/cli/asks/net.py:87-89`; `src/superclaude/cli/asks/net.py:52`
- **Merged from:** reviewer 1 F2 and reviewer 2 F1 (re-graded MAJOR; the recovery-path harm of reviewer 2 and invariant INV-003 added as repair conditions)

### Finding B2 (Blocking, contradiction)

- **Claim:** Task 12 returns exists for a listed row with no reuseSession key and keeps the exists dict unchanged; spec repair F2 says a missing key counts as not reused and the exists assertions must be updated for the new key.
- **[INFERRED]** The real `orca automations list --json` reply has not been read; whether it omits `reuseSession` when the value is false decides how the whole-reply guard of plan line 194 must be reconciled.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:194` "A listed row without the key is not treated as false"; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:201`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:204`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:347`; `tests/asks/test_asks.py:594-597`; `tests/asks/test_asks.py:552`; `tests/asks/test_asks.py:563-566`
- **Merged from:** reviewer 1 F1 and reviewer 2 F2 (invariants INV-001, INV-002 and INV-007 added as repair conditions)

### Finding M1 (Medium, missing-requirement)

- **Claim:** Task 11 gives no outcome when orca automations create has no create-disabled option; its enabled=False acceptance and Task 12's disabled-stays-disabled rule then cannot be met.
- **[INFERRED]** Whether `orca automations create` has a create-disabled option has not been checked (the launch guard blocks an Orca call in this session).
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:180-186`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:194`
- **Merged from:** reviewer 1 F4

### Finding M2 (Medium, contradiction)

- **Claim:** Task 10 says its own Policy lists every Orca argv it uses, but bind_run (Budget argument) and discover_project_run (no runner) run under other policies, so the policy test and fake-Orca test are stated wrongly or not at all.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:165`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:173`; `src/superclaude/cli/sweep/probes.py:482`; `src/superclaude/cli/asks/relay.py:244`; `src/superclaude/cli/asks/policy.py:21-24`
- **Merged from:** reviewer 1 F11, widened by the round 2 rebuttal of advocate 1

### Finding M3 (Medium, contradiction)

- **Claim:** State-file failures are inconsistent: unreadable gives unknown with exit 0 (Task 1), unwritable exits 3 (Task 7); Task 6 is silent on a failed state write; the first-seen record can be written before the alert step finds a corrupt state file.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:32`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:73`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:106`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:115`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:123`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:128`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:85`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:350`
- **Merged from:** reviewer 1 F6 and reviewer 2 F3 (re-graded Medium by both advocates)

### Finding M4 (Medium, unpassable-check)

- **Claim:** Task 9 and Task 10 omit the Task 8 dependency: their --help acceptance expects record and clear, which Task 8 adds, and the executor ignores the depends-on field.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:150-155`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:163`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:174`; `src/superclaude/skills/sc-implement-protocol/SKILL.md:100`
- **Merged from:** reviewer 1 F5 (the Task 16 part dropped)

### Finding M5 (Medium, missing-requirement)

- **Claim:** Spec says a missing terminal handle field falls back to unknown; Task 4 does not consume the unmatched flag of Task 3 and its acceptance never pins unknown for a handle-less terminal list (with a record the rules give wait).
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:66`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:75-77`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:84-85`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:72`
- **Merged from:** reviewer 1 F7

### Finding M6 (Medium, unpassable-check)

- **Claim:** Task 12 says to add a CALLS row per new runner call site, but rows are keyed by file, function and callee; a second runner call inside install_net edits the existing row's count, and duplicate keys collapse so the inventory test would mismatch.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:196`; `tests/engine/test_callsite_inventory.py:62-73`; `tests/engine/test_callsite_inventory.py:115-118`
- **Merged from:** invariant probe INV-004

### Finding M7 (Medium, missing-requirement)

- **Claim:** The plan does not say what install-net --migrate --dry-run does; the dry-run guard sits after the early return for an existing job, so a dry run of a migration has no stated behaviour and no acceptance check.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:194`; `src/superclaude/cli/asks/net.py:87-91`; `src/superclaude/cli/asks/commands.py:135-146`
- **Merged from:** invariant probe INV-006

### Finding N1 (Note, unpassable-check)

- **Claim:** The removal template's id pattern must reject the harness helper's literal <arg> without refusing real ids, and the refused entry at test_allowlist_asks.py:123 is the flag form --id, not the positional form the harness uses.
- **[INFERRED]** The format of an automation id is unread, so whether a strict id pattern could refuse a real id is open.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:196`; `src/superclaude/cli/asks/policy.py:31`; `tests/asks/test_sentinel_pins.py:94-100`; `tests/engine/test_allowlist_asks.py:123`; `tests/paid/harness.py:618`
- **Merged from:** reviewer 1 F3 (mechanism dropped) and invariant probe INV-005

### Finding N2 (Note, contradiction)

- **Claim:** Task 5 asserts that the function writes no file while Task 4 says the same function writes the first-seen record; scope the assertion to the no-terminal branch.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:73`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:92`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:100`
- **Merged from:** reviewer 1 F8

### Finding N3 (Note, unpassable-check)

- **Claim:** Task 14 acceptance compares failures with a run on the branch point but gives no method to obtain that baseline.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:229`
- **Merged from:** reviewer 1 F10

### Finding N4 (Note, missing-requirement)

- **Claim:** The coverage matrix has no rows for the migration repairs, the release-catalogue update or the routing-list update (reported by reviewer 2; the matrix was not re-read by the merge).
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:347-349`
- **Merged from:** reviewer 2 F4 (re-graded Note)

### Finding N5 (Note, other)

- **Claim:** net-status reports a job that still starts fresh sessions as healthy, and Task 15's wording that install-net --migrate replaces an old job must follow the repaired migration order.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md:238`; `src/superclaude/cli/asks/commands.py:146`; `src/superclaude/cli/asks/commands.py:156-160`; `src/superclaude/core/WORKER-CONTRACT.md:154-159`
- **Merged from:** invariant probe INV-008 and INV-011

### Finding N6 (Note, other)

- **Claim:** Reviewer 2 reported itself as GPT-5.5 against the pinned claude-haiku-5-5; its card is kept as evidence with unverified items marked, and the mismatch is provenance only.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/reflect/pre-TASK-WF-planSource-20261215-171338-20261215171625/adversarial/adversarial/variant-2-original.md:2-7`
- **Merged from:** reviewer 2 self-report

## Coverage (Step 1B.0, deterministic matrix)

- Parsed requirements: 5 (all five `REQ-` ids matched by exact `Covers:` lines); `coverage_pct` 1.0.
- Inferred requirements: 38; `coverage_pct_union` 0.9535; `S_dev_density` 0.0465; `coverage_degraded: parsed-sparse` (more inferred than parsed rows), which forbids a Tier 1 stop.
- Unmapped inferred rows: INF-004 (the plan must not contain a task that edits the Coder repository) is a prohibition carried by the plan's Constraints on purpose; INF-031 (a contract test of the verb's output and exit codes) is covered in substance by Task 7's acceptance.
- Weak containment matches: INF-009 and INF-025 matched at ratio 0.6; the first is carried by Task 16 prose and the plan Constraints, the second is pinned in Task 12 acceptance.
- Finding N4 notes that the matrix has no rows for the migration repairs, the catalogue update or the routing-list update.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | the ask-net automation change with its migration | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:7` | Task 11 (containment 0.75) |
| INF-003 | the `.claude/` copies are made by `make sync-dev` and are never staged | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:9` | Task 13 (containment 0.857) |
| INF-004 | the plan must not contain a task that edits the Coder repository | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:3` | none (best ratio 0.5) |
| INF-005 | Use `uv run` for every Python command | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:10` | Task 12 (containment 0.8) |
| INF-006 | `decide`, `begin-create`, `record`, `clear`, `owned` | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:39` | Task 9 (containment 1.0) |
| INF-007 | passes `--reuse-session` instead of `--fresh-session` | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:40` | Task 11 (containment 1.0) |
| INF-008 | with the contract check in `tests/skills/test_worker_contract.py` updated | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:41` | Task 15 (containment 0.714) |
| INF-009 | The verb never resumes anything: it answers `wait` and relies on Orca restoring the tab | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:49` | Task 5 (containment 0.6) |
| INF-010 | the verb must be installed on a workspace before the changed Coder script runs | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:50` | Task 16 (containment 0.875) |
| INF-011 | Nothing is closed. | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:82` | Task 4 (containment 1.0) |
| INF-012 | Never launch; log every run. | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:83` | Task 6 (containment 0.75) |
| INF-013 | No launch. The answer lists `candidates` | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:84` | Task 16 (containment 0.75) |
| INF-014 | Saved evidence only BLOCKS `create`; it never identifies the standing session. | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:86` | Task 4 (containment 0.625) |
| INF-015 | `begin-create` writes the marker atomically and exits 0 only when it wrote it; when the marker exists it exits 4 and the script launches nothing | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:92` | Task 7 (containment 0.75) |
| INF-016 | A failed launch keeps the marker spent | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:94` | Task 16 (containment 1.0) |
| INF-017 | the verb writes the record (the standing session) and the next answer is `keep` | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:95` | Task 8 (containment 0.875) |
| INF-018 | Person-run commands take the same lock file as the cron and boot runs | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:143` | Task 8 (containment 1.0) |
| INF-019 | refuses a session with no saved conversation for the Coordinator folder unless `--force` | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:139` | Task 8 (containment 1.0) |
| INF-020 | comparing the repo part case-insensitively and anchored at both ends | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:76` | Task 3 (containment 1.0) |
| INF-021 | if no handle field exists, the match falls back to `unknown` (never `keep`) | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:72` | Task 2 (containment 0.667) |
| INF-022 | An unmatched terminal never produces `keep`. | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:70` | Task 3 (containment 0.8) |
| INF-024 | returns a new status `needs-migration` when it is false | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:182` | Task 12 (containment 1.0) |
| INF-025 | it stays as it is, and the migration never switches a job on | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:183` | Task 12 (containment 0.6) |
| INF-026 | prints which worktrees of the project are under the Run | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:196` | Task 10 (containment 1.0) |
| INF-027 | It never gates `decide`: a failed ownership read changes nothing about the session answer. | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:196` | Task 10 (containment 0.818) |
| INF-028 | the coordinator runs `owned`, records in its run note the worktrees it adopts, and reports the ones not under the Run to the person | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:197` | Task 15 (containment 0.909) |
| INF-030 | a coordinator session never starts another coordinator session, another Run or an automatic second session | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:209` | Task 15 (containment 1.0) |
| INF-031 | The IronClaude repo ships the same table as a contract test of the verb's output and exit codes | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:177` | none (best ratio 0.583) |
| INF-032 | the next `decide` answers `keep` with session 2471fb62 | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:287` | Task 7 (containment 0.833) |
| INF-033 | after the alert bound (default 24 hours, `COORD_WAIT_ALERT_SECS=86400` | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:83` | Task 6 (containment 1.0) |
| INF-034 | state the order for overlapping answers | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:339` | Task 5 (containment 1.0) |
| INF-035 | require the same terminal on two runs before recording | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:341` | Task 8 (containment 0.667) |
| INF-133 | Only restart agents that the coordinator needs to interface with | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:190` | Task 15 (containment 0.8) |
| INF-134 | If a new agent is respawned then a handoff needs to happen | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:302` | Task 13 (containment 0.667) |
| INF-135 | the coordinator picks the one most relevant to the work it must continue | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:200` | Task 15 (containment 0.8) |
| INF-136 | never copy a token, password, key or credential into the document | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:218` | Task 13 (containment 1.0) |
| INF-137 | At each later wake the coordinator counts the live agents | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:204` | Task 15 (containment 1.0) |
| INF-138 | Not in v0: no skill, no `## Unattended mode` section | `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md:219` | Task 13 (containment 1.0) |

Postscript: no inferred row was dropped by the evidence validator (16 of the 38 rows were in the re-Read sample and all 16 were verified); `coverage_pct_union`, `unmapped_requirements_union` and `S_dev_density` are therefore unchanged.

## Evidence validation

- Policy: sampled (98 citations: 60 in the merged findings, 38 inferred-requirement quotes). The sample holds every citation of the two blocking findings and of the flagged coverage-matrix path (15), 25 of the remaining 83 chosen by a fixed hash order (30%), and 6 more as the 10% spot check, 46 in all. The separate `audit-validator` agent was not used; its 10% spot check is folded into this one sample. The validator (class opus) re-Read every cited range itself: 44 verified, 2 dropped.
- Dropped citations (a dropped citation is removed, not downgraded):
  - `B1.c7`: net.py:73-74 (`find_net` first-row lookup) backs a repair condition (duplicate-name handling), not the claim of B1 that the migration removes first and the recovery recreates the job enabled.
  - `N4.c1`: plan line 225 shows that Task 14 covers the catalogue and routing updates; it says nothing about coverage-matrix rows, so it does not support N4.
- The pre-check flagged two citations `missing-file` (paths outside the input snapshot); the validator Read them directly.
- Partly checked: B1.c7 (close call, dropped), B2.c6 (kept: the fake's create path is why the existing `exists` assertions compare rows without the key), N1 (harness.py:618 not sampled), M2 (only plan line 165 sampled).

## Process and degradation notes

- Tier 2 was forced by structure: `coverage_degraded: parsed-sparse` (a table-wide pre-filter on the Tier 1 stop) and `S_domains` = 3 (rule 4 of the tier rubric); the Tier 1 card's blind calibration gave C = 0.59 (below 0.85).
- Engine: `--t2-engine panel` (the default), template `@wonsol`, 2 reviewers (sonnet class, haiku class); the third slot was skipped by the resolver. Reviewer cards calibrated by the opus class (C 0.73 and 0.70): `calibrator_diversity: full`. The debate ran through `sc-adversarial-protocol` Mode A at depth standard: convergence 0.96 after Round 2 (25 of 26 points), invariant probe 11 findings with 3 HIGH unaddressed, folded into B1 and B2 by the merge (`unaddressed_invariants` empty).
- WARN: executor class not resolved (no flag, env or log hint), so the anti-self-confirmation guarantee is weakened. Reviewer identity is `requested-pinned`; reviewer 2 reported itself as GPT-5.5 against the pinned claude-haiku-5-5 and reviewer 1 reported the gateway id, so a mismatch is suspected (the host routes through a gateway). `t2_vendor_diversity: single`.
- The Tier 1 card was written by the orchestrator inline (the root-cause and requirements agents were not spawned). The advocates, the invariant probe, the two scoring passes and the merge ran as sonnet-class agents; the calibrators and the evidence validator ran as opus-class agents.
- Memory files were not written (`memory_persist_skipped`): a UC-1 plan review yields no deviation patterns, and the tracked `docs/memory/reflect/` file would add an unrelated change to this issue's branch.
- Input drift guard: no drift (input tree hash 9f201aef7901 before and 9f201aef7901 after, 27 files).

## Inferred-claim audit

- `citations_inferred: 4`
- Inferred-fraction: `4 / 98` = 0.04

## Recommendations

### Recommendation R-001: Replace the remove-then-create step so that no step can lose the job

- **File:** Task 12 and Task 11 of the plan
- **Change:** Replace the remove-then-create step so that no step can lose the job: read the old row's `id`, `enabled` and `reuseSession` first; create the new job with `create_args(workspace, enabled=<old value>)` and check it with `list_automations`; remove the old job by its recorded id only after that; when the create or the check fails, stop with the old job intact and report `failed`; if Orca cannot hold two jobs with one name (read it once from the Orca help and one list reply), stop at `needs-migration` and print the manual steps instead. No recovery path may run `install_net`'s default creation for a job that was off. Make `--migrate` idempotent (a second run adds no third job).
- **Verifier:** re-read Task 12: acceptance covers a failed create that leaves the old job, a disabled job that stays disabled after a failed and a successful run, a second `--migrate` run that creates nothing, and `uv run pytest tests/asks/ tests/engine/ -v` passes
- **Linked finding(s):** B1
- **Priority:** P0

### Recommendation R-002: Say that a listed row with no `reuseSession` key counts as not reused (source

- **File:** Task 12 of the plan and tests/asks/test_asks.py
- **Change:** Say that a listed row with no `reuseSession` key counts as not reused (source.md:347); keep the `exists` dict `{status, enabled}` only for a row whose value is true and give `needs-migration` the observed value; rewrite plan lines 194, 201 and 204 and the row of `test_a_disabled_job_is_reported_not_switched_on` (tests/asks/test_asks.py:594-597) to agree; reconcile the whole-reply guard of line 194 by naming one rule for a reply that never carries the field and how it is told apart from one row without the key; name `null` and non-boolean values; have the fake store `reuseSession` from the create argv so the `exists` assertions at :563-566 keep their expected dict.
- **Verifier:** re-read Task 12: its rule, its acceptance rows (true, false, absent, null) and plan line 204 agree, and `uv run pytest tests/asks/ -v` passes with the changed disabled-job test
- **Linked finding(s):** B2
- **Priority:** P0

### Recommendation R-003: Add the outcome when the Orca create command has no create-disabled option

- **File:** Task 11 and Task 12 of the plan
- **Change:** Add the outcome when the Orca create command has no create-disabled option: the migration stops with `needs-migration` and says so, and the `enabled=False` acceptance of Task 11 holds only when the option exists.
- **Verifier:** re-read Task 11 and Task 12: both name the stop and the conditional acceptance
- **Linked finding(s):** M1
- **Priority:** P1

### Recommendation R-004: State which Orca calls `owned` makes itself under its own `Policy` and which come from `bind_run` and `discove

- **File:** Task 10 of the plan
- **Change:** State which Orca calls `owned` makes itself under its own `Policy` and which come from `bind_run` and `discover_project_run` (other policies), and say how the fake-Orca test drives those two helpers.
- **Verifier:** re-read Task 10: the policy claim and the acceptance agree with probes.py:482 and relay.py:244
- **Linked finding(s):** M2
- **Priority:** P1

### Recommendation R-005: Say what the alert step does with a corrupt or unwritable state file, and whether the first-seen record may be

- **File:** Tasks 1, 4, 6 and 7 of the plan
- **Change:** Say what the alert step does with a corrupt or unwritable state file, and whether the first-seen record may be written before the state file is read; settle the exit-3 versus `unknown` seam for a directory that is unreadable and unwritable.
- **Verifier:** re-read Tasks 1, 4, 6 and 7: one rule each, and a test that combines a corrupt state file with a first-seen terminal
- **Linked finding(s):** M3
- **Priority:** P1

### Recommendation R-006: Add `Depends on

- **File:** Tasks 9 and 10 of the plan
- **Change:** Add `Depends on: Task 8` to Task 9 (and to Task 10) or move the `record` and `clear` listing out of Task 9's acceptance.
- **Verifier:** re-read Tasks 9 and 10: the dependency lines and the `--help` checks agree
- **Linked finding(s):** M4
- **Priority:** P2

### Recommendation R-007: Consume the handle-less flag of Task 3 in Task 4 and pin `unknown` for a handle-less terminal list in the acce

- **File:** Task 4 of the plan
- **Change:** Consume the handle-less flag of Task 3 in Task 4 and pin `unknown` for a handle-less terminal list in the acceptance, including the case with a record.
- **Verifier:** re-read Task 4: a handle-less list gives `unknown` in both the record and no-record cases
- **Linked finding(s):** M5
- **Priority:** P2

### Recommendation R-008: Say where the migration code lives and that a second runner call inside `install_net` edits the existing `CALL

- **File:** Task 12 of the plan
- **Change:** Say where the migration code lives and that a second runner call inside `install_net` edits the existing `CALLS` row's count (rows are keyed by file, function and callee).
- **Verifier:** re-read Task 12: the `CALLS` instruction matches tests/engine/test_callsite_inventory.py:62-73 and :115-118
- **Linked finding(s):** M6
- **Priority:** P2

### Recommendation R-009: State what `--migrate --dry-run` does (neither create nor remove; report both argvs) and add an acceptance row

- **File:** Task 12 of the plan
- **Change:** State what `--migrate --dry-run` does (neither create nor remove; report both argvs) and add an acceptance row.
- **Verifier:** re-read Task 12: the dry-run row exists
- **Linked finding(s):** M7
- **Priority:** P2

### Recommendation R-010: Say that the removal template's id pattern must reject the literal `<arg>` of the harness helper without refus

- **File:** Task 12 of the plan
- **Change:** Say that the removal template's id pattern must reject the literal `<arg>` of the harness helper without refusing real ids, and that the refused entry at test_allowlist_asks.py:123 is the flag form.
- **Verifier:** re-read Task 12
- **Linked finding(s):** N1
- **Priority:** P2

### Recommendation R-011: Scope the no-write assertion of Task 5 to the no-terminal branch

- **File:** Task 5 of the plan
- **Change:** Scope the no-write assertion of Task 5 to the no-terminal branch.
- **Verifier:** re-read Task 5 acceptance
- **Linked finding(s):** N2
- **Priority:** P2

### Recommendation R-012: Name the baseline method (list the failing test ids in the task note) or drop the comparison

- **File:** Task 14 of the plan
- **Change:** Name the baseline method (list the failing test ids in the task note) or drop the comparison.
- **Verifier:** re-read Task 14 acceptance
- **Linked finding(s):** N3
- **Priority:** P2

### Recommendation R-013: Add rows for the migration repairs, the catalogue update and the routing-list update when the matrix is next r

- **File:** artifacts/coverage-matrix.json
- **Change:** Add rows for the migration repairs, the catalogue update and the routing-list update when the matrix is next regenerated.
- **Verifier:** regenerate the matrix and compare the union coverage
- **Linked finding(s):** N4
- **Priority:** P2

### Recommendation R-014: Make the contract wording about `install-net --migrate` follow the repaired migration order; optionally report

- **File:** Task 15 of the plan and the install-net status output
- **Change:** Make the contract wording about `install-net --migrate` follow the repaired migration order; optionally report `needs-migration` in `net-status`.
- **Verifier:** re-read Task 15
- **Linked finding(s):** N5
- **Priority:** P2

### Recommendation R-015: None for the plan; reviewer 2's card is kept as evidence with its unverified items marked

- **File:** (provenance)
- **Change:** None for the plan; reviewer 2's card is kept as evidence with its unverified items marked.
- **Verifier:** none
- **Linked finding(s):** N6
- **Priority:** P2

