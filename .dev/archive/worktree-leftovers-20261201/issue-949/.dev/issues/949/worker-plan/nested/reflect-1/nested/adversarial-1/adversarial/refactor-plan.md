# Refactoring Plan

## Overview
- Base variant: V3 (`variant-3-original.md`, reviewer-3 refactorer card)
- Incorporated: V2 (`variant-2-original.md`), V1 (`variant-1-original.md`), Round 2.5 probe items (`invariant-probe.md`)
- Planned changes: 8 (P1 to P8); rejected alternatives: 5
- Overall risk: Low (the merge only regrades and re-lists findings; it adds no new factual claim beyond what is in the cards, the debate transcript or the probe)
- Output: the merged review card (`../merged-review-card.md`) and `merge-log.md`

## Authoritative merged findings (the content the merge must produce)
Grades are the settled grades from the debate (`debate-transcript.md` Round 2 tally) and the probe adjudication (`invariant-probe.md`). Evidence lines are those the advocates and the orchestrator read in the plan (`TASK-WF-designReport-20261130-195848.md`, shortened `plan`) and `source.md` (`src`). Do not add findings or change grades.

| id | claim | evidence | grade | source |
|---|---|---|---|---|
| M-F1 | The H2 recheck (each `inputs` hash equals the file now on disk, replacing the `stale_prompt` check that only `launch` ran) has no code and no acceptance check; Task 15 reduces it to "validate" | src:144; plan:205, 208-211, 85 | Blocking (Missing) | V1 R1-F1, V2 R2-F3, V3 R3-F9; C-001 |
| M-F2 | Task 7's check `build(9,"implement",None,nonce,"full")` returns a brief cannot pass: the governed brief reads `sections["launch"]`, which the template only gets in Task 8 (which depends on Task 7) | plan:115, 121, 123; brief.py:76-78 | Blocking (Decision) | V3 R3-F2, V2 R2-F2; C-003 |
| M-F3 | Task 2's acceptance check sets a record to `settled` "through the Task 3 mark path", but Task 2 depends only on Task 1; reaching `settled` also needs Task 4 | plan:42, 50, 58, 71 | Blocking (Decision) | V3 R3-F3, V2 R2-F2; C-005 |
| M-F4 | Task 2 gives two results for an identical retry: `already` (plan:48) and `blocked` (plan:49); the stated check order (plan:44) puts `blocked` first | plan:44, 48, 49, 89 | Blocking (Decision) | V2 R2-F1; C-006 |
| M-F5 | `start-reserved` requires a recorded `cleanup.claim` (plan:63) but Task 3 allows a same-state write only for `error_code` (plan:58); H3 writes `approval_event_id` and H5 writes `cleanup.*` while the record is `handed-off`, and the plan never says `sets` apply with the transition | plan:58, 63; src:113, 145, 147 | Blocking (Decision) (the `cleanup.*` precondition; `approval_event_id` can ride the `start-reserved` call) | V3 R3-F1, V1 R1-F6; C-007, INV-008 |
| M-F6 | No task tests the required lifecycle scenarios: AC-12 (simulated claim to `worker-start` argv to Dispatch result), AC-7 (zero `pending` or `worker-start` for failed handoffs), foreign-agent versus plain-tab counting, disagreeing identity sources, unbound-Run completion, "two coordinators race: one start" | src:213-229, 275, 280; plan:104, 239-244 | Blocking (Missing) | V2 R2-F4; C-008, INV-012 |
| M-F7 | The closing gates named by the design (`uv run pytest`, `make lint`, `make verify-sync`) are not scheduled; the plan runs a focused test only and names `make sync-dev` as a precondition | src:278; plan:21, 137 | Blocking (Missing) | V2 R2-F5, V1 R1 coverage; C-009 |
| M-F8 | The suite is red between Task 7 and Task 9 (`test_the_brief_has_no_level_slot` pins four parameters); the plan states it | plan:115, 117; test_brief.py:228-239 | Medium | V3 R3-F4; C-004 |
| M-F9 | Task 14 edits `docs/user-guide/commands.md` and the architecture reference, which the scope constraint (edit only `src/superclaude/`, `tests/`, `docs/designs/`) excludes | plan:21, 191, 194 | Medium | V3 R3-F8, V1 R1-F7; C-010 |
| M-F10 | No transition from `handed-off` to `settled`: a `failed` or `blocked` handoff stays open and rule L then blocks every later `handoff-create` for the issue until a record is edited by hand | plan:44, 51, 58; src:109-116 | Medium (most consequential Medium) | V3 R3-F5; C-012, INV-001 |
| M-F11 | Task 4 has `mark(start-reserved)` create the start intent and refuse an existing one; source H7 has the coordinator create it, then mark; Task 15's copied wording ("`pending` once plus the start intent") does not say who creates it, and no verb creates an intent alone | plan:71, 205; src:149 | Medium | V3 R3-F7; C-013 |
| M-F12 | The plan does not require every refusal in `mark` to run before the intent is created; only the `submit-not-authorized` refusal is ordered so (plan:252); a refusal after creation burns the one start | plan:63, 71, 77, 252 | Medium | probe INV-002 |
| M-F13 | Task 1 validates absolute `worktree_path`, `worktree_key`, `branch` on every record, but a Wave 7 failure that writes `outcome: failed` may have none of them | src:81, 84; plan:32, 51 | Medium | probe INV-003 |
| M-F14 | The gates H2, H3 and H6 are contract text only; `mark(start-reserved)` checks nothing but `cleanup.claim`, so a record with `outcome: failed` can be marked | plan:58, 205; src:144-148 | Medium | probe INV-005 |
| M-F15 | H4 says the only agent allowed is the claim session, counted in the new worktree, but the claim runs in the Coordinator worktree | src:68, 146, 176 | Medium | probe INV-006 |
| M-F16 | A crash between `pending` and `mark(start-reserved)` leaves an unbound nonce; this fails safe (the adoption row blocks a retry) but the plan does not say so | src:239, 148; plan:71 | Note | V1 R1-F5; C-011 |
| M-F17 | `_run_record` catches only `ApprovalError`; Task 5 maps `HandoffError` | cli.py:41-46; plan:85 | Note | V3 R3-F12; C-014 |
| M-F18 | Head-line wording versus the report place (`worker-{STAGE}` versus `result.md`); constraint line 26 names the wrong location for the open facts; Task 19 could fold into Task 4 | plan:26, 123, 191, 217, 252 | Note | V3 R3-F11, R3-F13; C-015, C-016 |
| M-F19 | Coverage-matrix mapping corrections proposed (INF-003 and INF-008 marked unmapped but covered by Tasks 3, 12, 15 and 10; INF-036, INF-053, INF-004, INF-055 mis-mapped); not verified against the matrix by any advocate | `artifacts/coverage-matrix.yaml` | Note | V3 coverage assessment; C-018 |
| M-F20 | Design-level notes from the probe: H9 "newer than the intent" has no timestamp in the record (INV-007); absent `handoff/` folder and the `--dir`/`--issue` CLI shape (INV-009); a claim run outside the Coordinator worktree is never scanned (INV-010); the guard may refuse a coordinator-started agent at stage `implement` or level `full-submit`, recorded as open at plan:26 and src:287 (INV-011) | src:151, 132, 143, 154, 287; plan:26 | Note | probe INV-007, 009, 010, 011 |
| (not a defect) | The H3 text refusal of `full-submit` precedes H6 `adopt-create` (src:145 before 148) and is carried by Task 15 (plan:205); Task 19 is a backstop (C-002, X-004). A second governed start for the same issue and stage is refused by design (src:189; INV-004). A held `pending` lock is not shown to be a problem (C-017). | src:145, 148, 189; plan:205, 252 | Not-a-defect | debate; probe |

## Planned Changes

### Change #1 (P1): regrade the H2 recheck
- **Source**: V1 R1-F1 and V2 R2-F3, section Findings; **Target**: base R3-F9
- **Approach**: replace (grade Medium to Blocking (Missing); keep V3's evidence that Task 10 leaves `stale_prompt` with `launch` only)
- **Rationale**: Round 1 and Round 2 majority 2 of 3 (V1, V2); V3 held Medium
- **Risk**: Low

### Change #2 (P2): add V2's Task 2 contradiction
- **Source**: V2 R2-F1; **Target**: new row M-F4 in the Blocking block
- **Approach**: insert; **Rationale**: unanimous after Round 1; **Risk**: Low

### Change #3 (P3): add V2's lifecycle-test gap and the closing gates
- **Source**: V2 R2-F4 and R2-F5; **Target**: new rows M-F6, M-F7
- **Approach**: insert, with V3's R3-F10 evidence merged into M-F7; extend M-F6 with probe INV-012; **Rationale**: source.md:278 verified by the orchestrator; **Risk**: Low

### Change #4 (P4): regrade the ordering findings
- **Source**: V2 R2-F2 and V3 R3-F2, R3-F3; **Target**: base R3-F2, R3-F3
- **Approach**: keep as Blocking (Decision); fold V1 R1-F3 and R1-F4 (graded Medium by V1) into them; **Rationale**: unanimous after Round 1; **Risk**: Low

### Change #5 (P5): widen R3-F1 with the probe
- **Source**: probe INV-008; **Target**: base R3-F1 to M-F5
- **Approach**: narrow the Blocking claim to the `cleanup.*` precondition (V3's own concession) and add the same-state-write gap for the other closed keys; **Rationale**: V1, V2, V3 agree after Round 2; **Risk**: Low

### Change #6 (P6): add the probe's Medium findings
- **Source**: probe INV-001, INV-002, INV-003, INV-005, INV-006; **Target**: rows M-F10, M-F12, M-F13, M-F14, M-F15 (M-F10 merges base R3-F5)
- **Approach**: insert with the judge adjudication as the grade; **Risk**: Medium (judge-only adjudication, recorded as a limitation)

### Change #7 (P7): downgrade or merge base findings per the settled grades
- **Source**: debate Round 2 tally; **Target**: base R3-F6 (H3 refusal point) becomes the not-a-defect row; R3-F7 stays Medium (M-F11); R3-F8 becomes M-F9; R3-F11 to R3-F13 become Notes; V1 R1-F5 becomes Note M-F16
- **Approach**: replace grades only; **Risk**: Low

### Change #8 (P8): rebuild the verdict summary and coverage assessment
- **Source**: debate tally, base-selection, probe; **Target**: base "Verdict summary", "Coverage assessment", "Recommendations", "Self-reported confidence"
- **Approach**: rewrite from the table above: 7 Blocking, 8 Medium, 5 Note rows; the confidence line states the judge-only limitation for the probe items and the unverified coverage-matrix corrections; keep V3's recommendation list and add V2's (extend Tasks 6 and 18, add a final gates task) and V1's (add the H2 recheck to Task 15 and Task 5)
- **Risk**: Low

## Changes NOT Being Made
| Diff point | Non-base approach | Why the base approach stands |
|---|---|---|
| C-002 / X-004 | V1 graded the H3 refusal point Blocking (Decision) | Settled Not-a-defect: the H3 text refusal precedes `adopt-create` (src:145, 148; plan:205); Task 19 is a backstop. V1 conceded in Round 2 |
| C-013 | V2 graded the intent-creation conflict Blocking (Decision) | Settled Medium 2 of 3: plan:205 is silent on the creator, so the plan is ambiguous, not contradictory |
| C-010 | V2 graded the scope clash Blocking (Safety) | Settled Medium: documentation edits named by Task 14; V2 conceded |
| C-011 | V1 graded the orphan nonce Medium | Settled Note: src:239 covers the crash window and the adoption row blocks a retry |
| S-001 to S-003 | Presentation differences between cards | Form only; none enters the merged card |

## Risk Summary
| Change | Risk | Impact | Rollback |
|---|---|---|---|
| P1 to P5, P7, P8 | Low | The grade or text of an existing finding changes | restore the base row from `variant-3-original.md` |
| P6 | Medium | Five Medium rows rest on judge-only adjudication | drop the rows; they are marked `probe` in the source column |

## Review Status
Auto-approved (unattended, non-interactive). Timestamp: 2026-11-30T20:40:00Z.
