# Round 1 advocate statement: Variant 2 (sonnet, refactorer)

## Position summary

Issue 818 is a doc-and-decision problem. The smallest correct change is: drop the second-approver rule, state the mode as "not yet read", and let the owner record a dated observation. V2 is the only variant that adds nothing it cannot test. V1 adds a heavy record schema and a gate. V3 adds production code and a warning that fires on normal config.

## Steelman of each opposing variant

**V1 (architect).** Strongest version: the mode is set by three independent routes (ccsession flags, `CC_CLAUDE_FLAGS`, `permissions.defaultMode`), so one `ps` read can mislead. A fixed M1-M5 block with a computed verdict, plus a gate (R-11) tying `enabled: true` to that verdict per session kind, turns "record the mode" into a decision the owner cannot skip. V1 also fixes R13/R18, which lean on the false "interactive" claim (setup.md:642, :647), and adds residual-risk row R19. Critique: M2-M4 are config evidence, which V3 rightly says cannot prove the mode, and the verdict rule mixes them (R-2). M1, M4 and M5 each carry unverified assumptions (A-1 to A-3 in V1 itself). The gate R-11 is new policy the owner has not asked for, and it adds scope in a doc-only fix. R19 and the R13/R18 rewrite are good, but they are the same edit family as my line 623 rewrite, so V1's real advantage is breadth of runbook consistency.

**V3 (QA).** Strongest version: only an in-session observation proves the mode. Wrapper defaults, absent flags and the hook's `default` fallback (freshness-user-prompt.sh:20-24) are all inference, and a record that accepts them would give false comfort. A warning also keeps the unresolved risk visible, where a silent drop could read as "risk gone". V3's 15-row test matrix and the T-15 rule (never call a hand launch a poll launch) are real value. Critique: the warning has no exit condition while #722 holds. It fires on every default config (defaults.py:28 has two logins), so it becomes the noise that dilutes `approver_is_launch_account` (cli.py:224). It needs two sites (`cli.py:224` and `first_run.py:245`) or the outputs drift, and V3 touches only `cli.py`. It changes a golden test (`test_cli.py:360-376`). Its count counts excluded ids, so it does not measure effective approvers. Its `unobserved` verdict is honest, but V3 offers no read method.

## Strengths claimed

1. **Zero code, zero test churn.** AC-1/AC-2: no file under `src/` or `tests/` changes; T10 pin (`test_launch.py:141-175`) stays intact. V3 must alter a golden test and still misses `first_run.py`.
2. **The rule is already false.** `BUILTIN_APPROVER_LOGINS` has two ids (`defaults.py:28`) and `generate.py` adds maintainers. A rule nothing satisfies is debt; dropping it is a deletion, not a feature.
3. **Honest about the mode.** Line 623 is rewritten to "not yet read". It does not assert the mode and does not invent a reader (the constraint that no code may claim to read the mode).
4. **Uses the existing homes.** Record goes in the file runbook 8.5/line 619 already names; acceptance goes to `issue-pipeline-fu1.md` (line 627). No new file, no new schema.
5. **Delivery risk is lowest.** The edit is four lines and can fold into #823 (#813 precedent). AC-6 greps for tests pinning the sentences first; V1 verified that grep is empty, which backs A004.
6. **Per-session separation.** I-1, R-6 require one entry each for claim and worker, and dated (I-2).

## Weaknesses identified in others

1. **V1 R-2 verdict mixes config and observation.** A "default" verdict needs M2-M4 plus M5, where M5 relies on the hook envelope that prints nothing for `default` (V1's own I-3). The computed verdict is complex for an owner to run by hand, with five reads per session kind.
2. **V1 R-11 gate is scope creep.** The seed asks for a record and a rule decision. A new enablement gate changes owner policy and is not needed to close 818. It belongs in an owner decision, not a requirement.
3. **V1 M3 reads `/proc/<pid>/environ`.** It tells the owner to read an environment file that holds tokens. V1 adds R-4 to limit it, which shows the cost of the approach. My plan reads two named variables only as well, but treats it as supporting, not proof.
4. **V3 warning is permanent noise.** The count it uses (distinct listed ids) is the wrong unit (A-005). With the generator's output normally 2+ ids it fires almost always. It cannot be acted on without breaking #753.
5. **V3 name `multiple_approvers_before_fu6` bakes a dead deadline into code.** Once FU-6 is re-keyed to #722, the warning name is stale. A code-level rename later is more churn than a runbook edit.
6. **V3 touches only `cli.py`.** The same predicate is duplicated in `first_run.py:242-245`. V3 would make the two outputs disagree, a defect V1 spotted (S-2) and I recorded as debt.
7. **V3 requires a mode UI that may not exist.** R-1 demands the human read "the permission-mode indicator" but offers no tested method. It permits `unobserved` forever, which makes the record weaker than a `ps` read plus a `/status` cross-check.

## Concessions

- V3 is right that X-002: runbook line 627 says the first session is the claim since 2026-11-17. My D-2 phrase "does the acceptance cover the claim session and the worker" is loose. The acceptance covers the first test claim; the open question is later claims and the worker.
- V3 is right (X-001) that config evidence is not proof. I should downgrade `ps` args to "strong evidence" and `/status` to a co-equal check, and allow `unobserved`. My section 3 treats process args as primary; that is stronger than I can show (A3 is unverified).
- V1 is better on runbook consistency: R13/R18 and residual-risk row R19. I did not cover them, and my RK-4 depends on them.
- V3's T-15 (hand launch is not a poll launch) and per-row time-bound records are worth adopting.
- My record fields are thin compared with V1 and V3 (no session id, no verdict set).
- I also did not re-read #753 and #722 (A2).

## Per-point verdict table

| Point | Winner | Confidence | Evidence |
|---|---|---|---|
| S-001 | V2 | 55 | Seed-claim check table is the most compact; layout is low stakes |
| S-002 | V2 | 60 | Only table with a debt-cost column (two warning sites, two test sets) |
| C-001 | V2 (V1 tied) | 85 | defaults.py:28 makes "second approver" already true; flag fires always |
| C-002 | V2 | 85 | No `src/` change; V3 edits `cli.py` and a golden test, misses `first_run.py:245` |
| C-003 | V1 | 60 | Covers all three routes, but V3 is right that config is not proof; hybrid is best |
| C-004 | V3 | 60 | Verdict `unobserved`, timezone, session association; V1 verdict adds `unknown` |
| C-005 | V1 | 65 | R13/R18 and R19 fix dependent claims (setup.md:642, :647) that V2 and V3 leave |
| C-006 | V2 | 60 | No new gate needed to close 818; V1 R-11 is policy beyond the ask, V3 close second |
| C-007 | V2 | 70 | #813 precedent, #823 fold; V1 and V3 leave it open |
| C-008 | V1 | 55 | Finds the `defaultMode` route and Orca command setting; V3's hook-fallback point is also strong |
| X-001 | V3 | 70 | Config evidence is inference; hook `default` fallback proves nothing |
| X-002 | V3 | 80 | setup.md:627 says the first session is the claim since 2026-11-17; V2 phrasing is loose |
| X-003 | V2 | 85 | Count is wrong unit; no exit condition while #722 holds; duplicate sites |

## Shared-assumption responses

- **A-001:** QUALIFY. The test may slip; V2 RK-2 keeps the runbook at "not yet read" so no work depends on it.
- **A-002:** QUALIFY. The `ps` and `/status` reads are untested here (V2 A3); the record must allow `unobserved` as V3 says.
- **A-003:** ACCEPT. The orchestrator confirmed both issues open on 2026-12-01, and the drop decision rests on them only for #722 blocking per-actor checks.
- **A-004:** ACCEPT. V1 grep of `tests/` found no pin; V2 AC-6 keeps that grep as a first step.
- **A-005:** REJECT. Distinct listed ids do not measure who acts or in what mode; the owner and AI helpers share one login (#722), so count is the wrong axis.
