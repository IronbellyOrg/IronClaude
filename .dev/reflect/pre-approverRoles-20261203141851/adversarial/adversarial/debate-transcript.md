# Adversarial Debate Transcript

## Metadata

- Depth: standard (Round 1 + Round 2; Round 2.5 invariant probe in invariant-probe.md; no Round 3)
- Variants: V1 reviewer-1 (C 0.78, PASS), V2 reviewer-2 (C 0.81, FAIL), V3 reviewer-3 (C 0.83, FAIL)
- Focus: correctness, coverage, deviation-classification
- FALLBACK: three advocate agents were dispatched for Round 1 (sonnet, pinned alike); their statements never returned and the coordinator reported no advocate running. Per the coordinator's instruction, Rounds 1 and 2 were run by the orchestrator in this session, steelmanning each card's position from its own text, and every disputed claim was settled by Reading the cited lines. This is recorded as `fallback_mode: true` in the return contract.

## Evidence read by the orchestrator (all read in this session)

- plan:19-26 (Constraints), plan:88-118 (Tasks 4-5), plan:126-137 (Task 6), plan:146-156 (Task 7), plan:165-166 (Task 8), plan:180-191 (Task 9), plan:199-211 (Task 10), plan:219-234 (Task 11), plan:242-247 (Task 12), plan:273-275 (Task 14).
- source:126, source:286, source:389, source:433-460 (part 3).
- merged-requirements.md:153, :169-185 (FR-005, incl. :182 launch set at the standalone verbs), :455-457 (NFR-006).
- first_run.py:220-245 (report written by `done()` through `_write_report` at :225, `directory = config.state_dir` at :240, the inline launch-account warning at :242-245; no count line).
- cli.py:236 and :247 (`approvers_file entries`, launch-account warning in check-config); grep of `approvers_file entries|approver_is_launch_account` over src, tests, docs.
- P/cli.py:563-603 (`_stage_status`: `now: str | None` assigned at :587, :589, :592; used at :597).
- cycle.py:42 (`GH_FLOOR_S = 5.0`), :427-456 (`Deadline`, floor at :450), :637-642 (`_tf_shared`), :740-760 (pre-snapshot stops), :800-809 (`rate_limited` stop at `_load`), :1240-1275 (`_revalidate`), :1298-1304 (`_fail` writes `record.fail`), :1328-1358 (`_approval_still_binds`), :1395-1405 (`_launch` turns `_Transient` into `_fail(c, "revalidation_transient")`), :1472-1482 (`_recover_unknown` returns while `AUTO_RETRY_ALLOWED` is False), :1700-1707 (cycle line written after warnings).
- launch.py:107 (`AUTO_RETRY_ALLOWED = False`); tests/issue_watch/conftest.py:1137-1143 (`gh_world` asserts every timeout is 5-20 s, FR-029).
- github.py:59-62 (`EVENTS_JQ` wraps `[.[] | {...}]`), :486-507 (`classify` kinds), :626 (`_SHARED_REASONS`).
- sc-implement-protocol/SKILL.md:106 and refs/qa.md:52, :61, :311, :340 (`quoted-constraint-breach` blocks; FINAL pass returns `issues` when a plan Constraints item is violated).

## Round 1: Advocate Statements

### V1 advocate (steelmanned from variant-1)

Position: PASS. All five first-review blockers are fixed in text and hold against the code. The remaining defects are builder-level: N-01 (verbs lack the real account in `launch_ids`), N-02 (unnamed first-run timeout), N-03 (missing monkeypatch), N-04 (`now` clash). B1 is wording: the first-run report is an existing file, so NFR-006 ("no new file") is not breached and any reader would see that. QA-01 is a sequencing nit that `/sc:implement`'s FINAL end-state pass would accept. M2 cannot happen because `_approve` and `_revalidate` share one snapshot.

### V2 advocate (steelmanned from variant-2)

Position: FAIL on QA-01. Task 11's acceptance check (plan:234) requires that grep finds no second launch-account warning outside `roster_report`; first_run.py:245 holds one and Task 11 (plan:219) does not edit first_run.py, while Task 12 (plan:242), which depends on Task 11, does. The check cannot pass when Task 11 completes. The table's MEDIUM was a labelling slip; the text grade Blocking (Decision) is the defended one. QA-02 is a matrix-accounting note only.

### V3 advocate (steelmanned from variant-3)

Position: FAIL on B1. plan:23 says role data is "ever" not written to disk and cites NFR-006, which says only "no new file, cache or state key" (merged-requirements.md:457). plan:246 requires the first-run report, written to `config.state_dir` (first_run.py:225, :240), to carry the roster, gains and loses lines, which are role-holder ids. `/sc:implement` blocks on a quoted constraint breach and its FINAL pass returns `issues` on any violated Constraints item, so Task 12's acceptance check cannot pass as written. M1-M4 are Medium; N1-N8 are Notes.

## Round 2: Rebuttals

### V1 rebuttal and concessions

- D-002 (B1): Steelman of V3 accepted on the facts. The "no new file" defence fails because the plan's own Constraint says "ever written to disk", not "no new file", and the executor checks the quoted text byte-for-byte (refs/qa.md:61), not the NFR. The stated reason (NFR-006) does not support the constraint's wording. Concedes the collision is real; maintains it is easy to fix (one-line reword). Residual: V1 would grade it Medium.
- D-003 (QA-01): Concedes. The per-task QA tests the AC at Task 11 completion (refs/qa.md:15, :340); the only ways through are an unmet AC or editing first_run.py, which is text reserved for Task 12 (a `quoted-constraint-breach` by refs/qa.md:52).
- D-004 (N-01): Concedes it is not a defect. merged-requirements.md:182 defines the verb launch set as `owner_account_id`, plus the verb's own account only when it equals `owner_account_id`, says a maintainer running a verb with their own token is NOT the launch account, and that with the key unset the set is empty, printed `launch_account: unknown`, and "the verb's answer may differ from the cycle's (FR-024)". The proposed fix (add the `gh.user` id) would contradict FR-005.
- D-007 (M2): Concedes. `_revalidate` re-reads events (cycle.py:1260-1268) and judges the newest approval; if a role-only actor's newer approval arrives between `_approve` and the re-read while the roster is unreadable, the plan's new branch raises `_Transient`, which `_launch` turns into `record.fail` (cycle.py:1402-1405, :1298-1304). "Same snapshot" covers the roster, not the events. No launch occurs, so it is not Safety.

### V2 rebuttal and concessions

- D-002 (B1): Accepts B1 as a second blocker of the same kind as QA-01 (an acceptance check that cannot pass under the executor as written).
- D-005 (N-04): Accepts as Medium: `now` is a str at P/cli.py:587-592; a parameter of the same name typed `Callable` is shadowed; nothing named rests on it.
- D-021 (QA-02): Concedes it is about the coverage matrix, not the plan; keep as a Note outside the plan grade.

### V3 rebuttal and concessions

- D-003 (QA-01): Accepts; it is the same family as B1 and was missed by V3's ownership review.
- D-004 (N-01): Rejects, citing merged-requirements.md:182.
- D-006 (M1): Defends the floor gap (cycle.py:450 versus plan:107; conftest.py:1137-1143). Concedes that the wall-clock `now` callable is required by source part 3 (source:453, F-07), so "duplicates `Deadline`, should use monotonic" is not a defect: only the missing floor is.
- D-008 (M3): Concedes the plan follows source:449 exactly; the gap is in the spec rule. Accepts Note with a recommendation to record it as an accepted gap.
- D-011 (V1 N-03): Accepts as a Note: the outcome named at plan:187 is reachable; the existing retry tests show the monkeypatch pattern and plan:189 names it.

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|---|---|---|---|
| D-001 verdict | V2+V3 (FAIL) | 92% | Two acceptance checks cannot pass as written (D-002, D-003). |
| D-002 B1 | V3 | 85% | plan:23 vs plan:246; first_run.py:225, :240; refs/qa.md:52, :61, :311. Grade residual: V1 holds Medium. |
| D-003 QA-01 | V2 | 92% | plan:219, :234, :242; first_run.py:245. |
| D-004 N-01 | V2+V3 (reject) | 95% | merged-requirements.md:182; plan follows FR-005. |
| D-005 N-04 | V1 | 90% | P/cli.py:587-592. Medium. |
| D-006 M1 | V3 (partly) | 85% | cycle.py:42, :450; conftest.py:1137-1143; floor only. |
| D-007 M2 | V3 | 85% | cycle.py:1260-1268, :1402-1405, :1298-1304. Medium. |
| D-008 M3 | V3 (as Note) | 75% | cycle.py:740-760, :807-809 vs source:449. |
| D-009 M4 | V3 | 90% | plan:99 vs plan:115; source:453 (F-04). Medium. |
| D-010 N-02/N4 | V1 (Medium) | 75% | plan:221-223, :242. |
| D-011 N-03 | V1 (as Note) | 75% | plan:187, :189; cycle.py:1481-1482. |
| D-012 N-05 | V1 | 80% | cycle.py:637-642. Note. |
| D-013 N-06 | V1 | 80% | github.py:59-62 vs plan:88. Note. |
| D-014 N-07/N3 | V1+V3 | 95% | plan:136. Note. |
| D-015..D-019 N1, N2, N5, N6, N7 | V3 | 85% | plan:126/135; :147/:106; first_run.py:242-245; :129/:182/:199; :106 vs source:446. Notes. |
| D-020 N8 | reject | 95% | About the T1 card, not the plan. |
| D-021 QA-02 | V2 (Note, outside plan grade) | 80% | matrix:1610-1668. |
| D-022 first-review blockers | all | 95% | plan:105, :88-89, :106, :114-115, :147, :165, :128, :274, :202 match source:445-449. |
| A-002 per-task AC timing | V3 | 90% | refs/qa.md:15, :340. |
| A-004 "role data" scope | V3 | 85% | plan:23 vs merged-requirements.md:457. |
| A-005 verb launch set | V2+V3 | 95% | merged-requirements.md:182. |

## Convergence Assessment

- Points: 25 (22 content diff points + 3 promoted shared assumptions).
- Resolved with all three positions aligned after Round 2: 22 of 25.
- Alignment: 88%. Threshold: 80%. Status: CONVERGED.
- Unresolved (grade only, facts agreed): D-002 (V1 would grade Medium; the merge rule decides BLOCKING because an acceptance check cannot pass as written), D-008 (Medium vs Note), D-010 (Medium vs Note).
