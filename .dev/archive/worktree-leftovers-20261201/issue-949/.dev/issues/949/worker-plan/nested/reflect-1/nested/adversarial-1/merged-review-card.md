<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 3 (reviewer-3 refactorer card, sonnet-class advocate) -->
<!-- Merge date: 2026-11-30T20:41:00Z -->

# Merged review card (Tier 2, adversarial merge)

## Verdict summary
The plan has 7 Blocking findings (M-F1 to M-F7), 8 Medium findings (M-F8 to M-F15), 5 Note rows (M-F16 to M-F20) and one not-a-defect row. The Blocking items are ordering and missing-check defects in the plan, not design defects, and they are fixable without changing the design. Medium rows M-F10 to M-F15 from the probe rest on judge-only adjudication (the Round 2.5 probe, not advocate debate).

## Findings
| id | claim | evidence | grade | reason |
|---|---|---|---|---|
<!-- Source: Base (original, modified) - M-F1 regraded from base R3-F9 Medium to Blocking (Missing) per Change #1; V3 evidence kept -->
| M-F1 | The H2 recheck (each `inputs` hash equals the file now on disk, replacing the `stale_prompt` check that only `launch` ran) has no code and no acceptance check; Task 15 reduces it to "validate" | src:144; plan:205, 208-211, 85 | Blocking (Missing) | V1 R1-F1, V2 R2-F3, V3 R3-F9; C-001 |
<!-- Source: Base (original, modified) - M-F2 and M-F3 kept as Blocking (Decision), V1 R1-F3/R1-F4 folded in, per Change #4 -->
| M-F2 | Task 7's check `build(9,"implement",None,nonce,"full")` returns a brief cannot pass: the governed brief reads `sections["launch"]`, which the template only gets in Task 8 (which depends on Task 7) | plan:115, 121, 123; brief.py:76-78 | Blocking (Decision) | V3 R3-F2, V2 R2-F2; C-003 |
| M-F3 | Task 2's acceptance check sets a record to `settled` "through the Task 3 mark path", but Task 2 depends only on Task 1; reaching `settled` also needs Task 4 | plan:42, 50, 58, 71 | Blocking (Decision) | V3 R3-F3, V2 R2-F2; C-005 |
<!-- Source: Variant 2, R2-F1 - merged per Change #2 -->
| M-F4 | Task 2 gives two results for an identical retry: `already` (plan:48) and `blocked` (plan:49); the stated check order (plan:44) puts `blocked` first | plan:44, 48, 49, 89 | Blocking (Decision) | V2 R2-F1; C-006 |
<!-- Source: Base (original, modified) - M-F5 narrowed to the cleanup.* precondition and widened with probe INV-008 per Change #5 -->
| M-F5 | `start-reserved` requires a recorded `cleanup.claim` (plan:63) but Task 3 allows a same-state write only for `error_code` (plan:58); H3 writes `approval_event_id` and H5 writes `cleanup.*` while the record is `handed-off`, and the plan never says `sets` apply with the transition | plan:58, 63; src:113, 145, 147 | Blocking (Decision) (the `cleanup.*` precondition; `approval_event_id` can ride the `start-reserved` call) | V3 R3-F1, V1 R1-F6; C-007, INV-008 |
<!-- Source: Variant 2, R2-F4 - merged per Change #3 (extended with probe INV-012) -->
| M-F6 | No task tests the required lifecycle scenarios: AC-12 (simulated claim to `worker-start` argv to Dispatch result), AC-7 (zero `pending` or `worker-start` for failed handoffs), foreign-agent versus plain-tab counting, disagreeing identity sources, unbound-Run completion, "two coordinators race: one start" | src:213-229, 275, 280; plan:104, 239-244 | Blocking (Missing) | V2 R2-F4; C-008, INV-012 |
<!-- Source: Variant 2, R2-F5 - merged per Change #3 (V3 R3-F10 evidence merged in) -->
| M-F7 | The closing gates named by the design (`uv run pytest`, `make lint`, `make verify-sync`) are not scheduled; the plan runs a focused test only and names `make sync-dev` as a precondition | src:278; plan:21, 137 | Blocking (Missing) | V2 R2-F5, V1 R1 coverage; C-009 |
<!-- Source: Base (original, modified) - M-F8 to M-F9 per Change #7 (R3-F4 stays Medium; R3-F8 becomes M-F9) -->
| M-F8 | The suite is red between Task 7 and Task 9 (`test_the_brief_has_no_level_slot` pins four parameters); the plan states it | plan:115, 117; test_brief.py:228-239 | Medium | V3 R3-F4; C-004 |
| M-F9 | Task 14 edits `docs/user-guide/commands.md` and the architecture reference, which the scope constraint (edit only `src/superclaude/`, `tests/`, `docs/designs/`) excludes | plan:21, 191, 194 | Medium | V3 R3-F8, V1 R1-F7; C-010 |
<!-- Source: Base (original, modified) - M-F10 merges base R3-F5 with probe INV-001 per Change #6 (judge-only adjudication) -->
| M-F10 | No transition from `handed-off` to `settled`: a `failed` or `blocked` handoff stays open and rule L then blocks every later `handoff-create` for the issue until a record is edited by hand | plan:44, 51, 58; src:109-116 | Medium (most consequential Medium) | V3 R3-F5; C-012, INV-001 |
<!-- Source: Base (original) - M-F11 (base R3-F7) stays Medium per Change #7 -->
| M-F11 | Task 4 has `mark(start-reserved)` create the start intent and refuse an existing one; source H7 has the coordinator create it, then mark; Task 15's copied wording ("`pending` once plus the start intent") does not say who creates it, and no verb creates an intent alone | plan:71, 205; src:149 | Medium | V3 R3-F7; C-013 |
<!-- Source: Variant 3, probe section INV-002, INV-003, INV-005, INV-006 - merged per Change #6 (judge-only adjudication) -->
| M-F12 | The plan does not require every refusal in `mark` to run before the intent is created; only the `submit-not-authorized` refusal is ordered so (plan:252); a refusal after creation burns the one start | plan:63, 71, 77, 252 | Medium | probe INV-002 |
| M-F13 | Task 1 validates absolute `worktree_path`, `worktree_key`, `branch` on every record, but a Wave 7 failure that writes `outcome: failed` may have none of them | src:81, 84; plan:32, 51 | Medium | probe INV-003 |
| M-F14 | The gates H2, H3 and H6 are contract text only; `mark(start-reserved)` checks nothing but `cleanup.claim`, so a record with `outcome: failed` can be marked | plan:58, 205; src:144-148 | Medium | probe INV-005 |
| M-F15 | H4 says the only agent allowed is the claim session, counted in the new worktree, but the claim runs in the Coordinator worktree | src:68, 146, 176 | Medium | probe INV-006 |
<!-- Source: Variant 1, R1-F5 - merged per Change #7 (regraded to Note) -->
| M-F16 | A crash between `pending` and `mark(start-reserved)` leaves an unbound nonce; this fails safe (the adoption row blocks a retry) but the plan does not say so | src:239, 148; plan:71 | Note | V1 R1-F5; C-011 |
<!-- Source: Base (original, modified) - M-F17 to M-F19 regraded to Note per Change #7 -->
| M-F17 | `_run_record` catches only `ApprovalError`; Task 5 maps `HandoffError` | cli.py:41-46; plan:85 | Note | V3 R3-F12; C-014 |
| M-F18 | Head-line wording versus the report place (`worker-{STAGE}` versus `result.md`); constraint line 26 names the wrong location for the open facts; Task 19 could fold into Task 4 | plan:26, 123, 191, 217, 252 | Note | V3 R3-F11, R3-F13; C-015, C-016 |
| M-F19 | Coverage-matrix mapping corrections proposed (INF-003 and INF-008 marked unmapped but covered by Tasks 3, 12, 15 and 10; INF-036, INF-053, INF-004, INF-055 mis-mapped); not verified against the matrix by any advocate | `artifacts/coverage-matrix.yaml` | Note | V3 coverage assessment; C-018 |
<!-- Source: Variant 3, probe section INV-007, INV-009, INV-010, INV-011 - merged per Change #6 -->
| M-F20 | Design-level notes from the probe: H9 "newer than the intent" has no timestamp in the record (INV-007); absent `handoff/` folder and the `--dir`/`--issue` CLI shape (INV-009); a claim run outside the Coordinator worktree is never scanned (INV-010); the guard may refuse a coordinator-started agent at stage `implement` or level `full-submit`, recorded as open at plan:26 and src:287 (INV-011) | src:151, 132, 143, 154, 287; plan:26 | Note | probe INV-007, 009, 010, 011 |
<!-- Source: Base (original, modified) - base R3-F6 (H3 refusal point) becomes the not-a-defect row per Change #7 -->
| (not a defect) | The H3 text refusal of `full-submit` precedes H6 `adopt-create` (src:145 before 148) and is carried by Task 15 (plan:205); Task 19 is a backstop (C-002, X-004). A second governed start for the same issue and stage is refused by design (src:189; INV-004). A held `pending` lock is not shown to be a problem (C-017). | src:145, 148, 189; plan:205, 252 | Not-a-defect | debate; probe |

## Coverage assessment
<!-- Source: Base (original, modified) - rebuilt per Change #8 -->
- Real coverage gaps: C-001 (M-F1, the H2 hash recheck), C-008 (M-F6, the lifecycle scenarios) and C-009 (M-F7, the closing gates).
- M-F19 lists proposed coverage-matrix corrections: INF-003 and INF-008 wrongly marked unmapped (covered by Tasks 3, 12, 15 and by Task 10), and INF-036, INF-053, INF-004 and INF-055 mis-mapped. No advocate verified these against `artifacts/coverage-matrix.yaml`.
- Also weak in the plan (see M-F10 and M-F5): a way to settle a failed or blocked handoff, and the rule for when `sets` apply.

## Recommendations
<!-- Source: Base (original) plus Variant 2 and Variant 1 recommendations - merged per Change #8 -->
- **Task 3 (M-F5, M-F14):** state that `sets` apply in the same call as the transition and that preconditions are checked after they are applied. Allow, or route, the H3 `approval_event_id` and H5 `cleanup.*` values into the H7 `start-reserved` call, and make Task 15's H3/H5/H7 text say so. Verify with: a Task 3 test where one `handoff-mark --to start-reserved` that sets `cleanup.claim=blocked` and `approval_event_id` succeeds from `handed-off`.
- **Tasks 7 and 8 (M-F2, M-F8):** merge them (or reorder them) and put the signature-test rewrite in the merged task. Verify with: `uv run pytest tests/issue_pipeline/test_brief.py` passes at the end of the merged task.
- **Task 2 (M-F3, M-F4):** move the acceptance check about a `settled` second attempt to Task 4, or write the `settled` file directly in the test; make the identical-retry result agree (`already` versus `blocked`) in Tasks 2 and 3. Verify with: Task 2's tests import only Task 1 and Task 2 functions.
- **Tasks 3 and 15 (M-F10):** add a `handed-off` to `settled` transition by a person's decision for outcomes other than `ready`. Verify with: a test where a create after a failed handoff is settled returns `written`.
- **Task 15 and Task 5 (M-F1):** add the H2 recheck that each `inputs` sha256 equals the file on disk (in `handoff-show` or a new `--verify` flag), with an acceptance check for the mismatch case. Verify with: a test that edits the launch prompt after create.
- **Task 15 (M-F11, M-F14):** say that `handoff-mark` creates the intent, and add acceptance checks for the H2 hash recheck and the H3 `full-submit` refusal before H6 `adopt-create`. Verify with: the Task 18 text test, and a test that `adopt-create` is not reached.
- **Tasks 6 and 18 (M-F6):** extend them with the named rejection, launch/read-back and recovery scenarios (AC-12, AC-7, foreign-agent versus plain-tab counting, disagreeing identity sources, unbound-Run completion, the two-coordinator race). Verify observable calls, reports and unchanged files, not just required words.
- **New final task (M-F7):** run `make sync-dev`, `make verify-sync`, `make lint` and `uv run pytest`, plus the observations-test rerun.
- **Constraints line 21 and Task 14 (M-F9):** add `docs/user-guide/` and `docs/architecture/` to the allowed folders, or drop those edits. Split Task 14 by document.
- **Coverage rows (M-F19):** rebuild the coverage rows against `source.md`, distinguishing implementation instructions from acceptance evidence.

## Self-reported confidence
0.8 (Medium rows M-F10 to M-F15 from the probe rest on judge-only adjudication; the coverage-matrix corrections in M-F19 were not verified by any advocate).
