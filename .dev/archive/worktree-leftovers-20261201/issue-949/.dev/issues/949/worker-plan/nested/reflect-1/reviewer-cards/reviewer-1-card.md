# Reviewer card 1 (analyzer, sonnet class)

## Verdict summary
The plan has one defect I would grade Blocking: it never implements the H2 input-hash recheck, and that check replaces a safety check the old launch path ran. I confirm T1-F1 to T1-F4, T1-F6 and T1-F7 as stated, and I grade T1-F5 and T1-F8 higher than the card did. I did not independently test T1-F9, T1-F11, T1-F12 or T1-F13.

## Findings
| id | claim | evidence | grade | reason |
|---|---|---|---|---|
| R1-F1 | The H2 recheck is missing from every task. Source H2 says "each `inputs` hash equals the file now on disk (this replaces the `stale_prompt` check of `$OW:1771`, which only `launch` runs)". Task 5 reads hashes only at create time, and `handoff-show` just prints records. Task 15 says only "validate". No task or acceptance criterion tests a mismatch. This confirms T1-F5 and raises its grade. | source.md:144; tasklist line 85 (Task 5); a grep of the tasklist for "on disk" or an inputs-hash check finds only Task 4's unrelated "intent file is still on disk"; the tasklist body names `stale_prompt` only at line 145 | Blocking (Missing) | H2 and INF-025 ("a hash mismatch ... no start", source.md:144) are named requirements with no implementing step. Affected action: H8 `worker-start`. A launch-prompt file edited after the claim would start a governed agent unchecked, which the old `launch` path refused. |
| R1-F2 | `full-submit` is refused only in `mark(start-reserved)` (Task 19). Source H3 refuses it before H6 `adopt-create`. By the time the refusal fires, an adoption row is already `reserved`. The next wake gets `uncertain-launch`, so after A5 is approved that issue can never be started. Task 15 AC and Task 5 AC never test the H3 refusal, and INF-047 is UNMAPPED. This confirms T1-F8 and raises its grade. | source.md:145,148 (H6 order); approval_record.py:113-117 (existing row refuses with `uncertain-launch`); Task 19 ACs (tasklist 255-258) | Blocking (Decision) | The plan makes the refusal point differ from the source's H3. Affected action: the coordinator's H6 `adopt-create` for a `full-submit` handoff. Correcting it moves where `submit-not-authorized` is raised and which acceptance check tests it. |
| R1-F3 | The Task 7 and Task 8 order is backwards, and Task 7 leaves a red test (`test_the_brief_has_no_level_slot`) until Task 9. This confirms T1-F1 and T1-F2. | brief.py:213-215 (`sections[row]` raises KeyError for an absent section); brief and tasklist as supplied | Medium | The final tree is fine, so no named outcome rests on it. A literal executor hits a failing QA step mid-sequence. |
| R1-F4 | Task 2 AC 4 uses the Task 3 `mark` path although Task 2 depends only on Task 1. This confirms T1-F3. | Tasklist lines 38 and 46 | Medium | Forward dependency. The test could write the file directly. |
| R1-F5 | `adopt-create` runs before `pending`, and a crash between `pending` and `mark(start-reserved)` leaves an orphan nonce with no intent. The next wake then sees `uncertain-launch` and refuses. That is fail-safe, since no start happens, but the plan does not say so. It does not contradict the "never retried" rule, because the adoption row blocks the retry. This confirms T1-F7 and corrects its reasoning. | source.md:148-149; approval_record.py:113-117 | Medium | The behaviour is safe by construction. The plan should state it and give a person a reconcile step. |
| R1-F6 | The `mark` transition does not say that `sets` apply atomically with the transition, so `approval_event_id`, `cleanup.*` and `execution.nonce` are ambiguous. `start-reserved` also requires `cleanup.claim` to be recorded, and Task 3 does not say whether that value may come from the same call. This confirms T1-F6. | Tasklist Task 3 (lines 52-54) | Medium | A literal implementer can still pass every AC. The state machine reads ambiguously. |
| R1-F7 | Task 14 edits `docs/user-guide/commands.md` and the architecture reference, which the scope constraint (tasklist line 21) excludes. This confirms T1-F4. | Tasklist line 21 and Task 14 AC (line 194) | Medium | An internal contradiction. An implementer must break one of the two. |
| R1-F8 | The `pending` call blocks on a lock, and the plan does not handle a held lock. This is only a possible issue. | Not read in full | Note | I could not confirm it, so I record it only to say I checked. |

## Coverage assessment
- INF-025 (hash mismatch, no start): wrongly mapped as unmapped in the matrix and also unimplemented in substance. It needs a recheck step and a test (R1-F1).
- INF-047 (H3 refuses `full-submit` with `blocked:submit-not-authorized`): effectively uncovered. Task 19 places the refusal later (R1-F2).
- INF-027, INF-028, INF-029, INF-031 and INF-032 (H4 to H10 refusals): Task 15 lists the steps by name only. Its ACs check just the "never retried" wording and closure-clause wording. I treat them as partly covered by prose with no verifiable AC. That is Medium, because the contract is prose-only.
- INF-038 (`cmd_launch` shares the helper): Task 10 appears to cover it.
- INF-056 and INF-058 (process rules): Medium or Note, not code-bearing.

## Recommendations
- Add to Task 15 (H2) and Task 5 (`handoff-show` or a new `--verify` flag) a recheck that each `inputs` sha256 equals the file on disk, with an AC for the mismatch case. Verify with a test that edits the launch prompt after create.
- Add to Task 15 an explicit H3 refusal of `full-submit` before H6 `adopt-create`, with an AC that no adoption row is written. Verify by grepping the contract text and by a test of `adopt-create` not being reached.
- Merge Tasks 7 and 8, or reorder them, and move the `test_brief.py` rewrite into Task 7.
- Change Task 2 AC 4 to write the `settled` file directly.
- Widen the scope constraint to include the two docs, or drop them from Task 14.

## Self-reported confidence
0.78

## Calibration (blind, card-only)
- calibrated confidence C: 0.71
- calibration record: .dev/issues/949/worker-plan/nested/reflect-1/artifacts/calibration-reviewer-1.yaml
- calibrator_diversity: degraded (all three alias classes are used by the reviewers)
