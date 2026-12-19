# Reflect report: UC-1 pre-execution audit of the issue-949 workflow plan

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.76
citations_total: 136
citations_revalidated: 136
citations_dropped: 1
citations_inferred: 5
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **Citation budget: sampled mode (policy by count; every citation was re-read)**
> - `citations_revalidated: 136` of `citations_total: 136`.
> - `citations_dropped: 1` (observed in the re-read set; gates promotion).
> - `citations_dropped_extrapolated: 1`.
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.


## Summary
The plan for issue 949 (one primary coordinator owns all active work in the new issue worktree after a watcher claim) has **7 Blocking findings**, 8 Medium, 5 Note and one row that is not a defect, so this review's verdict is **FAIL**. None of the 7 is a design problem: they are ordering mistakes between tasks, one self-contradiction in Task 2, a state-machine step that cannot be satisfied as written, and checks the design requires that no task schedules. Each can be fixed by editing the plan, without changing the design. Three independent reviewer cards (analyzer, qa, refactorer) were debated and merged through `sc-adversarial-protocol`: convergence 0.9032, base card V3 (the refactorer card), with the debate and probe artifacts under `nested/adversarial-1/`. Limits: the five HIGH items found by the invariant probe were settled by the orchestrator against the plan and source lines, not by a further debate round (three of them stay as Medium findings), and the status is therefore `partial`. The evidence validator dropped 1 citation(s): F025; see Dropped citations and validator notes below.

## Findings
Legend: `plan` = .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md; `source.md` = .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md; code paths are repository-relative. Lines are 1-indexed. Every claim below is Grounded by the cited lines unless it starts with `[INFERRED]`.

| id | grade | claim | evidence | origin |
|---|---|---|---|---|
| M-F1 | Blocking (Missing) | The H2 recheck (each `inputs` hash equals the file now on disk, replacing the `stale_prompt` check that only `launch` ran) has no code and no acceptance check; Task 15 reduces it to "validate" | source.md:144; plan:205, 208-211, 85 | V1 R1-F1, V2 R2-F3, V3 R3-F9; C-001 |
| M-F2 | Blocking (Decision) | Task 7's check `build(9,"implement",None,nonce,"full")` returns a brief cannot pass: the governed brief reads `sections["launch"]`, which the template only gets in Task 8 (which depends on Task 7) | plan:115, 121, 123; brief.py:76-78 | V3 R3-F2, V2 R2-F2; C-003 |
| M-F3 | Blocking (Decision) | Task 2's acceptance check sets a record to `settled` "through the Task 3 mark path", but Task 2 depends only on Task 1; reaching `settled` also needs Task 4 | plan:42, 50, 58, 71 | V3 R3-F3, V2 R2-F2; C-005 |
| M-F4 | Blocking (Decision) | Task 2 gives two results for an identical retry: `already` (plan:48) and `blocked` (plan:49); the stated check order (plan:44) puts `blocked` first | plan:44, 48, 49, 89 | V2 R2-F1; C-006 |
| M-F5 | Blocking (Decision) (the `cleanup.*` precondition; `approval_event_id` can ride the `start-reserved` call) | `start-reserved` requires a recorded `cleanup.claim` (plan:63) but Task 3 allows a same-state write only for `error_code` (plan:58); H3 writes `approval_event_id` and H5 writes `cleanup.*` while the record is `handed-off`, and the plan never says `sets` apply with the transition | plan:58, 63; source.md:113, 145, 147 | V3 R3-F1, V1 R1-F6; C-007, INV-008 |
| M-F6 | Blocking (Missing) | No task tests the required lifecycle scenarios: AC-12 (simulated claim to `worker-start` argv to Dispatch result), AC-7 (zero `pending` or `worker-start` for failed handoffs), foreign-agent versus plain-tab counting, disagreeing identity sources, unbound-Run completion, and one real start under a two-coordinator race (Task 6 tests only a record-level race of two concurrent marks) | source.md:213-229, 275, 280; plan:239-244 (plan:104 dropped by the validator) | V2 R2-F4; C-008, INV-012 |
| M-F7 | Blocking (Missing) | The closing gates named by the design (`uv run pytest`, `make lint`, `make verify-sync`) are not scheduled; the plan runs a focused test only and names `make sync-dev` as a precondition | source.md:278; plan:21, 137 | V2 R2-F5, V1 R1 coverage; C-009 |
| M-F8 | Medium | The suite is red between Task 7 and Task 9 (`test_the_brief_has_no_level_slot` pins four parameters); the plan states it | plan:115, 117; test_brief.py:228-239 | V3 R3-F4; C-004 |
| M-F9 | Medium | Task 14 edits `docs/user-guide/commands.md` and the architecture reference, which the scope constraint (edit only `src/superclaude/`, `tests/`, `docs/designs/`) excludes | plan:21, 191, 194 | V3 R3-F8, V1 R1-F7; C-010 |
| M-F10 | Medium (most consequential Medium) | No transition from `handed-off` to `settled`: a `failed` or `blocked` handoff stays open and rule L then blocks every later `handoff-create` for the issue until a record is edited by hand | plan:44, 51, 58; source.md:109-116 | V3 R3-F5; C-012, INV-001 |
| M-F11 | Medium | Task 4 has `mark(start-reserved)` create the start intent and refuse an existing one; source H7 has the coordinator create it, then mark; Task 15's copied wording ("`pending` once plus the start intent") does not say who creates it, and no verb creates an intent alone | plan:71, 205; source.md:149 | V3 R3-F7; C-013 |
| M-F12 | Medium | [INFERRED] The plan does not require every refusal in `mark` to run before the intent is created; only the `submit-not-authorized` refusal is ordered so (plan:252); a refusal after creation burns the one start | plan:63, 71, 75, 252 | probe INV-002 |
| M-F13 | Medium | [INFERRED] Task 1 validates absolute `worktree_path`, `worktree_key`, `branch` on every record, but a Wave 7 failure that writes `outcome: failed` may have none of them | source.md:81, 84; plan:32, 51 | probe INV-003 |
| M-F14 | Medium | The gates H2, H3 and H6 are contract text only; `mark(start-reserved)` checks nothing but `cleanup.claim`, so a record with `outcome: failed` can be marked | plan:58, 205; source.md:144-148 | probe INV-005 |
| M-F15 | Medium | H4 says the only agent allowed is the claim session, counted in the new worktree, but the claim runs in the Coordinator worktree | source.md:68, 146, 176 | probe INV-006 |
| M-F16 | Note | [INFERRED] A crash between `pending` and `mark(start-reserved)` leaves an unbound nonce; source.md:239 covers the wider crash window between `pending` and `worker-start`, and the adoption row blocks a retry, so it fails safe, but the plan does not say so | source.md:239, 148; plan:71 | V1 R1-F5; C-011 |
| M-F17 | Note | `_run_record` catches only `ApprovalError`; Task 5 maps `HandoffError` | cli.py:41-46; plan:85 | V3 R3-F12; C-014 |
| M-F18 | Note | Head-line wording versus the report place (`worker-{STAGE}` versus `result.md`); constraint line 26 names the wrong location for the open facts; Task 19 could fold into Task 4 | plan:26, 123, 191, 217, 252 | V3 R3-F11, R3-F13; C-015, C-016 |
| M-F19 | Note | [INFERRED] Coverage-matrix mapping corrections proposed (INF-003 and INF-008 marked unmapped but covered by Tasks 3, 12, 15 and 10; INF-036, INF-053, INF-004, INF-055 mis-mapped); proposed by V3 and consistent with the Tier 1 card's own row review (`t1-card.md`), but not re-checked row by row in Tier 2 | `artifacts/coverage-matrix.yaml` | V3 coverage assessment; C-018 |
| M-F20 | Note | [INFERRED] Design-level notes from the probe: H9 "newer than the intent" has no timestamp in the record (INV-007); absent `handoff/` folder and the `--dir`/`--issue` CLI shape (INV-009); a claim run outside the Coordinator worktree is never scanned (INV-010); the guard may refuse a coordinator-started agent at stage `implement` or level `full-submit`, recorded as open at plan:26 and source.md:287 (INV-011) | source.md:151, 132, 143, 154, 287; plan:26 | probe INV-007, 009, 010, 011 |
| (not a defect) | Not-a-defect | The H3 text refusal of `full-submit` precedes H6 `adopt-create` (source.md:145 before 148) and is carried by Task 15 (plan:205); Task 19 is a backstop (C-002, X-004). A second governed start for the same issue and stage is refused by design (source.md:189; INV-004). A held `pending` lock is not shown to be a problem (C-017). | source.md:145, 148, 189; plan:205, 252 | debate; probe |

## Dropped citations and validator notes

The evidence validator (independent read-only agent) re-read all 136 citations: 127 verified, 8 weak, 1 dropped. A pass with zero drops would be suspect; this one dropped 1.

- **Dropped F025**: plan line 104 (Task 6) is the acceptance for two concurrent marks to start-reserved, so it contradicts the claim that no task tests a two-coordinator race as written (M-F6). Original claim kept in the table with the citation marked dropped; the claim text was corrected to what the remaining lines support.
- Weak F004 (M-F1): plan:85 shows create-time hashing only; the claim is the absence of an H2 recheck, which no line can show.
- Weak F008 (M-F2): brief.py:76-78 shows the section lookup; the governed read of sections["launch"] is plan:111, cited in the claim text.
- Weak F030 (M-F8): plan:115 is the Task 7 build check; the red-suite statement rests on plan:117, also cited.
- Weak F045 (M-F12): plan:77 was the wrong line; corrected to plan:75.
- Weak F048 (M-F13): source.md:84 was the wrong line; corrected to source.md:85 (the outcome row).
- Weak F057 (M-F16): source.md:239 covers the wider crash window (pending to worker-start); claim reworded and tagged [INFERRED].
- Weak F070 (M-F20): source.md:154 covers the coordinator being down only; the claim is tagged [INFERRED].
- Weak F075 (not a defect): source.md:189 shows a second attempt writes a new file and the adoption row stays keyed by issue and stage; that a second start is refused follows from approval_record.py behaviour, not cited here.

Corrections made after the validator (re-Read by the orchestrator): M-F12 cites plan:75 (the intent-kept-after-raise criterion), not plan:77; M-F13 cites source.md:85 (the `outcome` row), not source.md:84; M-F16 and M-F19 are now tagged `[INFERRED]` and reworded; M-F6 no longer says no task tests a race (Task 6 tests a record-level race only).


## Coverage (UC-1)
- parsed requirement ids: 0 (the spec and plan carry no `R-`, `REQ-`, `SPEC-` or `T-` ids); `coverage_pct`: null; `coverage_undefined`: false (union is defined)
- inferred rows (Pass 2): 59; matched to a task by containment (ratio 0.6 or more): 41; unmapped: 18
- `coverage_pct_union`: 0.6949; `S_dev_density`: 0.3051; `coverage_degraded`: parsed-sparse
- Review of the 18 unmapped rows (Tier 1 card, `t1-card.md`, and V3's coverage assessment agree): 14 are false negatives of the word matcher (a task carries them in words the matcher does not score), 4 are real gaps (INF-025 H2 hash recheck, INF-031 zero-or-several Dispatches rule, INF-032 AC-1 live count, INF-058 closing gates). Counting the false negatives as carried, 55 of 59 rows are carried (0.932). The deterministic union value above is kept as computed.
- Best-practice grade: 3 of 5 (unchanged from Tier 1: Tier 2 added defects of the same classes, ordering and missing checks). Missed: ordering defects (M-F2, M-F3), contradictory acceptance (M-F4), test-only tasks split from their implementation, no closing gates (M-F7).

Unmapped rows and disposition:

| INF id | Verbatim quote | Disposition |
|---|---|---|
| INF-003 | required closure by recorded identity, after proving the session stopped; otherwise `cleanup-blocked` and escalate | false negative (carried by a task in other words) |
| INF-008 | an `enforce` subcommand that gives the coordinator the IR-4 preflight and L2 check that only `launch` runs today (3.5) | false negative (carried by a task in other words) |
| INF-014 | a Wave 7 failure writes `failed` so the coordinator can report it instead of seeing silence (AC-7) | false negative (carried by a task in other words) |
| INF-022 | Orca wins on any disagreement about whether a Dispatch exists. | false negative (carried by a task in other words) |
| INF-023 | The claim skill reaches package behaviour only through the `superclaude` CLI, as the repository rule for installed primitives requires. | false negative (carried by a task in other words) |
| INF-025 | A malformed record, a hash mismatch or `outcome: failed|blocked` is reported to the person; no start (AC-5, AC-7). | real gap |
| INF-027 | A foreign agent session: `blocked:foreign-agent`, report, no start (INV-001, INV-002, INV-013). | false negative (carried by a task in other words) |
| INF-028 | `W-ENFORCEMENT-ABSENT`: report, start nothing, leave the handoff unchanged (FR-6.14). | false negative (carried by a task in other words) |
| INF-029 | `pending --level <level>` once (it publishes a new nonce on every call, `$OW:1545-1555`, so it is never retried) | false negative (carried by a task in other words) |
| INF-031 | Zero or several matches: a person decides, no second start (FR-8.4). | real gap |
| INF-032 | A count of 2 is reported with the terminal handles; nothing is closed automatically (AC-1). | real gap |
| INF-033 | If the coordinator is down, records wait: nothing starts while it is down (`$WC:311`). | false negative (carried by a task in other words) |
| INF-038 | `cmd_launch` calls the same helper, so both paths agree (FR-6.13). | false negative (carried by a task in other words) |
| INF-039 | the rollout condition of the input stays. | false negative (carried by a task in other words) |
| INF-046 | a second attempt in the same worktree under another Run writes a new handoff file and never overwrites the first (GAP-3-R2, INV-017). | false negative (carried by a task in other words) |
| INF-047 | Safe default until A5 is approved: H3 refuses level `full-submit` with `blocked:submit-not-authorized`, so nothing pushes | false negative (carried by a task in other words) |
| INF-056 | never stage `.claude/` paths. | false negative (carried by a task in other words) |
| INF-058 | Gates: `uv run pytest`, `make lint`, `make verify-sync`. | real gap |

## Inferred requirements (Pass 2)
| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | No second, restricted agent is ever started. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:17 | matched Task 4 (ratio 0.6) |
| INF-002 | The claim agent finishes after it has made the worktree and written a handoff. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:17 | matched Task 12 (ratio 0.75) |
| INF-003 | required closure by recorded identity, after proving the session stopped; otherwise `cleanup-blocked` and escalate | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:18 | unmapped (best ratio 0.5, task 12) |
| INF-004 | The coordinator starts the work agent at level `full-submit` too. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:19 | matched Task 12 (ratio 0.75) |
| INF-005 | The `launch` subcommand is no longer called by the claim. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:20 | matched Task 15 (ratio 0.8) |
| INF-006 | A Task and a Dispatch id now exist for every governed claim, so `/sc:closeout --dispatch` can reach it. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:20 | matched Task 15 (ratio 0.6) |
| INF-007 | The design makes levels `worktree`, `full` and `full-submit` follow the `none` path from the point where the worktree exists: | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:28 | matched Task 7 (ratio 0.636) |
| INF-008 | an `enforce` subcommand that gives the coordinator the IR-4 preflight and L2 check that only `launch` runs today (3.5) | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:58 | unmapped (best ratio 0.545, task 10) |
| INF-009 | It runs no `launch`, no `orca agent launch` and no `pending`. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:65 | matched Task 12 (ratio 1.0) |
| INF-010 | A claim run that finds an open handoff for the issue does not create another one (3.2, rule L). | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:67 | matched Task 12 (ratio 0.9) |
| INF-011 | `copy_issue_dir` (`$OW:450`) must skip the `handoff/` folder, so the worktree copy never holds a second copy of the record. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:69 | matched Task 11 (ratio 0.917) |
| INF-012 | Location: `<D>/handoff/<handoff_id>.json`, mode 0600, in a folder of mode 0700. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:73 | matched Task 2 (ratio 0.875) |
| INF-013 | `sc-handoff/v1`; an unknown value is refused | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:79 | matched Task 1 (ratio 0.833) |
| INF-014 | a Wave 7 failure writes `failed` so the coordinator can report it instead of seeing silence (AC-7) | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:85 | unmapped (best ratio 0.5, task 2) |
| INF-015 | `dispatch_id` and `run_id` come from Orca's `worker-list`, never from a file | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:96 | matched Task 15 (ratio 0.625) |
| INF-016 | `error_code` is a closed enum and never resets `state` (FR-5.7) | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:97 | matched Task 3 (ratio 0.714) |
| INF-017 | The partition is exact: `handoff-mark` rewrites only the progress keys and checks that the setup keys and `handoff_sha256` of the setup part are unchanged (RK-6). | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:99 | matched Task 3 (ratio 0.692) |
| INF-018 | a refusal; never a move back to an earlier state | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:113 | matched Task 3 (ratio 0.667) |
| INF-019 | Rule L (INV-004): `handoff-create` returns `blocked:handoff-open` when any handoff of the same issue is not `settled`. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:116 | matched Task 2 (ratio 1.0) |
| INF-020 | First write: `publish_no_replace` (`$OW:1166-1201`) on the final name. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:120 | matched Task 2 (ratio 0.875) |
| INF-021 | A malformed or unknown-schema record is refused, not treated as absent (FR-4.7). | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:122 | matched Task 1 (ratio 0.875) |
| INF-022 | Orca wins on any disagreement about whether a Dispatch exists. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:123 | unmapped (best ratio 0.429, task 14) |
| INF-023 | The claim skill reaches package behaviour only through the `superclaude` CLI, as the repository rule for installed primitives requires. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:127 | unmapped (best ratio 0.462, task 12) |
| INF-024 | Run `handoff-show` over the `.dev/issues/*/handoff/` folders of its own worktree (the claim ran there, 3.1). | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:143 | matched Task 15 (ratio 0.7) |
| INF-025 | A malformed record, a hash mismatch or `outcome: failed|blocked` is reported to the person; no start (AC-5, AC-7). | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:144 | unmapped (best ratio 0.545, task 1) |
| INF-026 | A level `full-submit` is refused until contract amendment A5 is approved (3.8). | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:145 | matched Task 15 (ratio 1.0) |
| INF-027 | A foreign agent session: `blocked:foreign-agent`, report, no start (INV-001, INV-002, INV-013). | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:146 | unmapped (best ratio 0.4, task 3) |
| INF-028 | `W-ENFORCEMENT-ABSENT`: report, start nothing, leave the handoff unchanged (FR-6.14). | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:148 | unmapped (best ratio 0.5, task 3) |
| INF-029 | `pending --level <level>` once (it publishes a new nonce on every call, `$OW:1545-1555`, so it is never retried) | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:149 | unmapped (best ratio 0.5, task 15) |
| INF-030 | A timeout never removes the intent or the pending record | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:150 | matched Task 4 (ratio 0.833) |
| INF-031 | Zero or several matches: a person decides, no second start (FR-8.4). | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:151 | unmapped (best ratio 0.25, task 1) |
| INF-032 | A count of 2 is reported with the terminal handles; nothing is closed automatically (AC-1). | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:152 | unmapped (best ratio 0.375, task 2) |
| INF-033 | If the coordinator is down, records wait: nothing starts while it is down (`$WC:311`). | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:154 | unmapped (best ratio 0.333, task 14) |
| INF-034 | Level `none`: output byte-identical to today (AC-8; | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:161 | matched Task 7 (ratio 0.857) |
| INF-035 | a `route` is refused, because the spec route is already inside `launch-prompt.md`. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:162 | matched Task 7 (ratio 0.889) |
| INF-036 | New template section `[launch]`, used instead of a `Command:` row | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:163 | matched Task 15 (ratio 0.75) |
| INF-037 | New subcommand `orca_worktree.py enforce --number <N> --source <D> --level <worktree|full|full-submit>` | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:168 | matched Task 10 (ratio 1.0) |
| INF-038 | `cmd_launch` calls the same helper, so both paths agree (FR-6.13). | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:168 | unmapped (best ratio 0.25, task 3) |
| INF-039 | the rollout condition of the input stays. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:170 | unmapped (best ratio 0.25, task 2) |
| INF-040 | It never comes from a list filter. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:178 | matched Task 12 (ratio 0.75) |
| INF-041 | H5 closes a terminal only when all of these hold: the handle is recorded; it differs from the coordinator's own handle; | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:179 | matched Task 15 (ratio 0.778) |
| INF-042 | the coordinator reports it once and the start goes on. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:180 | matched Task 3 (ratio 0.6) |
| INF-043 | `$WC` needs an explicit clause that lets the coordinator close another session's terminal under rule 2 and nowhere else (amendment A2, INV-007) | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:183 | matched Task 15 (ratio 0.625) |
| INF-044 | closeout then ends `task: not_reached`, which is stated, not a fault (GAP-1-R3). | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:187 | matched Task 15 (ratio 0.75) |
| INF-045 | it never runs `run-create` because of a claim wake. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:188 | matched Task 15 (ratio 1.0) |
| INF-046 | a second attempt in the same worktree under another Run writes a new handoff file and never overwrites the first (GAP-3-R2, INV-017). | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:189 | unmapped (best ratio 0.529, task 2) |
| INF-047 | Safe default until A5 is approved: H3 refuses level `full-submit` with `blocked:submit-not-authorized`, so nothing pushes | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:201 | unmapped (best ratio 0.429, task 15) |
| INF-048 | `launch-result.json` is not written for the coordinator path | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:205 | matched Task 12 (ratio 1.0) |
| INF-049 | add the one-line identity rule (the JSON record is identity; markdown handoffs are bodies). | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:251 | matched Task 15 (ratio 0.8) |
| INF-050 | Add the clause that lets the coordinator close the claim terminal under the rule of 3.6 and nowhere else. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:252 | matched Task 15 (ratio 0.889) |
| INF-051 | Add the Run rule of 3.7 and name issues 755 and 786 as owners. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:253 | matched Task 15 (ratio 0.875) |
| INF-052 | State that the commands in the prompt are not forced to carry `--unattended`, and that every outward action stays off except under A5. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:254 | matched Task 16 (ratio 0.818) |
| INF-053 | Until it is approved, H3 refuses `full-submit`. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:255 | matched Task 15 (ratio 0.667) |
| INF-054 | add that the `worker-start` path is not yet observed | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:256 | matched Task 12 (ratio 1.0) |
| INF-055 | `$SRC/cli/issue_pipeline/handoff.py` (new): record, state machine, locks, writes. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:262 | matched Task 2 (ratio 0.909) |
| INF-056 | never stage `.claude/` paths. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:268 | unmapped (best ratio 0.5, task 1) |
| INF-057 | Add: `tests/issue_pipeline/test_handoff.py` | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:275 | matched Task 2 (ratio 1.0) |
| INF-058 | Gates: `uv run pytest`, `make lint`, `make verify-sync`. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:278 | unmapped (best ratio 0.375, task 9) |
| INF-059 | AC-9 (unchanged `full --submit` argv) is replaced by a test that `full-submit` is refused until A5 is approved. | .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:280 | matched Task 16 (ratio 0.636) |

## Tier 2 process
- Tier decision: Tier 2 (rubric rule 4, three or more domains; pre-filter `coverage_degraded: parsed-sparse`; `S_dev_density` above 0.20). Tier 1 card: 13 findings, 0 Blocking, calibrated C 0.87 (`t1-card.md`).
- Reviewers (read-only `reflect-reviewer` agents): analyzer (sonnet class), qa (haiku class), refactorer (opus alias class). Blind per-card calibration C: 0.71, 0.78, 0.78 (`artifacts/calibration-reviewer-N.yaml`). `calibrator_diversity`: degraded (all three alias classes are used by the reviewers).
- Adversarial merge: `sc-adversarial-protocol` Mode A, depth standard, output `nested/adversarial-1/adversarial/`; convergence 0.9032 (28 of 31 diff points); base V3; combined scores V1 0.7677, V2 0.8667, V3 0.8667 (tiebreaker: points won 11, 6, 4). The merged verdict is `nested/adversarial-1/adversarial/merged-verdict.yaml` (`merge_method: adversarial`).
- Invariant probe (Round 2.5): 12 findings, 5 HIGH unaddressed; adjudicated by the orchestrator against read lines, no further debate round (limit). INV-001, INV-002, INV-003 stand as Medium (M-F10, M-F12, M-F13); INV-004 is not a defect; INV-011 is a documented open fact.
- Judge identity: unknown; `judge_class_collision`: unknown (the installed adversarial contract names no judge). Five rubric disagreements between the two judge passes were resolved by the orchestrator, not a third independent call.
- Input integrity: plan sha256 `1fa1c82a...`, source sha256 `f2da738d...`, tree `1767cce6...`; recomputed at Wave 5, unchanged (`input_drift_detected: false`); the approved plan hash (`superclaude issue-pipeline plan-hash`) is still `6af0d76a...`.

## Inferred-claim audit
- `citations_inferred: 5` (M-F12, M-F13, M-F16, M-F19, M-F20)
- Inferred-fraction: `5 / 136` = 0.04

## Recommendations
### Recommendation R-001: Add the H2 hash recheck to the plan and test it

- **File:** .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md
- **Change:** Add to Task 15 and Task 5 a step and acceptance line that each `inputs` hash must equal the file now on disk (refusal reported, no start), and a test that edits the launch prompt after create
- **Verifier:** `uv run pytest tests/issue_pipeline/test_handoff_cli.py -v` includes a mismatch case that refuses; re-Read plan Task 15 acceptance
- **Linked finding(s):** M-F1
- **Priority:** P0

### Recommendation R-002: Merge Task 7 and Task 8

- **File:** .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md
- **Change:** Merge the brief `level` slot (Task 7) and the `[launch]` template section (Task 8), and move the rewrite of `test_the_brief_has_no_level_slot` (Task 9) into the merged task
- **Verifier:** `uv run pytest tests/issue_pipeline/test_brief.py -v` passes at the end of the merged task
- **Linked finding(s):** M-F2, M-F8
- **Priority:** P0

### Recommendation R-003: Make Task 2's settled check runnable

- **File:** .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md
- **Change:** Move the check that a second attempt is accepted after `settled` to Task 4, or have the Task 2 test write the settled state directly
- **Verifier:** Task 2's tests import only Task 1 and Task 2 functions (`grep -n 'mark' tests/issue_pipeline/test_handoff.py` finds none for Task 2)
- **Linked finding(s):** M-F3
- **Priority:** P0

### Recommendation R-004: State the create order in Task 2

- **File:** .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md
- **Change:** State that an identical retry returns `already` before rule L is applied, and that a different record while one is open returns `blocked`; align line 48, 49 and 89
- **Verifier:** Task 2 test: identical retry returns `already`, different id returns `blocked`
- **Linked finding(s):** M-F4
- **Priority:** P0

### Recommendation R-005: Let H3 and H5 progress writes land and apply `sets` with the transition

- **File:** .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md
- **Change:** In Task 3 allow same-state writes of the closed keys (`approval_event_id`, `cleanup.*`) or require them in the `start-reserved` call, apply `sets` before the precondition check, and add an `outcome == ready` check to `mark(start-reserved)`
- **Verifier:** Task 3 test: one `handoff-mark --to start-reserved` that sets `cleanup.claim` and `approval_event_id` succeeds from `handed-off`; a `failed` record is refused
- **Linked finding(s):** M-F5, M-F14
- **Priority:** P0

### Recommendation R-006: Schedule the lifecycle checks the design requires

- **File:** .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md
- **Change:** Add the record-side tests of the design's Section 4 table to Tasks 2 to 6 (AC-10, AC-11, INV-008 three cases, INV-015, INV-019, INV-011 at record level) and list the live scenarios (AC-12, AC-1, AC-7, INV-001, INV-009, INV-010, INV-016, INV-018) as observations of the ship gate in Task 12; a unit harness for the live ones would need a decision API the design does not specify, which is an owner decision
- **Verifier:** Each named record-side test exists and fails when its behaviour is broken (`uv run pytest tests/issue_pipeline -k handoff -v`); re-Read Task 12's ship-gate list
- **Linked finding(s):** M-F6
- **Priority:** P0

### Recommendation R-007: Put the design's gates in the last task's acceptance criteria

- **File:** .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md
- **Change:** Add `uv run pytest`, `make lint` and `make verify-sync` to the acceptance criteria of the last task and a per-task `make verify-sync` line in Constraints; the plan format forbids a verification-only task (`refs/quality-gates.md`, template comment), so do not add one
- **Verifier:** re-Read the last task's acceptance lines and the Constraints bullet
- **Linked finding(s):** M-F7
- **Priority:** P0

### Recommendation R-008: Add a way to settle a failed or blocked handoff

- **File:** .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md
- **Change:** Add a person's-decision transition from `handed-off` to `settled` (Task 3) and the matching sentence in Task 15
- **Verifier:** Task 3 test: after settling a `failed` record a new `handoff-create` returns `written`
- **Linked finding(s):** M-F10
- **Priority:** P1

### Recommendation R-009: Say who creates the intent and order the refusals

- **File:** .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md
- **Change:** In Task 15 say that `handoff-mark --to start-reserved` creates the intent, and in Task 4 require every refusal to run before the intent is created
- **Verifier:** Task 4 test: each refusal leaves no intent file; Task 18 text test finds the sentence
- **Linked finding(s):** M-F11, M-F12
- **Priority:** P1

### Recommendation R-010: Allow a failed record without a worktree

- **File:** .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md
- **Change:** In Task 1 make `worktree_path`, `worktree_key` and `branch` nullable when `outcome` is not `ready`
- **Verifier:** Task 1 test: a `failed` record with null path fields validates
- **Linked finding(s):** M-F13
- **Priority:** P1

### Recommendation R-011: Resolve the Task 14 scope clash

- **File:** .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md
- **Change:** Add `docs/user-guide/` and `docs/architecture/` to the allowed edit folders in Constraints (line 21), or drop those edits from Task 14
- **Verifier:** re-Read plan line 21 and Task 14 acceptance agree
- **Linked finding(s):** M-F9
- **Priority:** P1

### Recommendation R-012: Clarify the agent count in H4

- **File:** .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md
- **Change:** State in Task 15 which worktree holds the claim session and what count H4 expects, and add a fixture test
- **Verifier:** Task 6 fixture: the count rows for 0, 1 and 2 agents
- **Linked finding(s):** M-F15
- **Priority:** P1

### Recommendation R-013: Tidy the Note items

- **File:** .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md
- **Change:** State that an unbound nonce between `pending` and the mark fails safe; make `HandoffError` a subclass of `ApprovalError`; correct the wording items in M-F18
- **Verifier:** re-Read the edited lines
- **Linked finding(s):** M-F16, M-F17, M-F18
- **Priority:** P2

