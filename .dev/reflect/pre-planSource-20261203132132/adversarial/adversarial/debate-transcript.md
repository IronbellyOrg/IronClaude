# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2, plus the Round 2.5 invariant probe and one targeted follow-up on its HIGH item (INV-001)
- Convergence achieved: 100% on grade (14 of 14 adjudicated points); 93% when the 15th point, INV-001's R1-01 regrade, is counted with Advocates 2 and 3 not polled again
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 3 (Advocate 1 for variant-1 analyzer card; Advocate 2 for variant-2 qa card; Advocate 3 for variant-3 refactorer card)
- Calibration weights (blind C): variant-1 0.78, variant-2 0.87, variant-3 0.85
- Grading rule given to every advocate: BLOCKING only if (Decision) correcting it changes a named decision, acceptance check or number the plan rests on, (Missing) a required deliverable or behaviour is absent in substance, or (Safety) following the plan would widen authority, lose data or break a safety boundary. Real defects nothing named rests on are Medium; form-only defects are Note. Only BLOCKING produces FAIL.

## Round 1: Advocate Statements

Round 1 ran in parallel. Each advocate read the cited lines itself (19-21 read-only tool calls each). Statements are condensed faithfully; per-finding tables are reproduced in full.

### Advocate 1 (variant-1, analyzer card)
**Position**: FAIL. Holds F-01, F-02, F-03 and R1-01; concedes that the other cards found real blockers it missed (R3-01, R2-03, R2-08) and that the runbook omission (R2-07) is more than a sentence.

**Steelman of variant-2**: widest coverage; only card that checked operator surfaces against requirement bullets (R2-07, R2-08) and executability of checks (R2-01, R2-03). R2-03 is right: label events need a positive actor id (`github.py:852-854`) and the mover keeps `actor_id > 0` (plan:125), so plan:268/272 cannot pass for `claim_status` or `implement_mover`.
**Steelman of variant-3**: most exact on mechanism. F-01 crashes the cycle because `_locked_body` catches only `_Stop` (`cycle.py:762-767`). R3-01 holds: plan:140 invents `roles_state`/`roles_read_at` while FR-024 needs `approver_role_state`, `approver_evidence_read_at`, `approver_evidence: verb_snapshot` (merged:407-408); AC-024.1 (:411) fails.

**Key strengths claimed**:
1. R1-01 is real and unique. `_revalidate` raises `revalidation_failed` (`cycle.py:1271-1275`), which is in `_DEFINITE_NO` (`:526-528`, docstring "a person's action" `:529-530`); `_replay` then calls `_close_unspent` (`:1567-1568`), which spends and saves (`:1533-1539`). `_approval_still_binds` does the same via `retry_not_attempted` (`:1353-1358`, `:1577-1578`, `:1602-1603`). The existing contract defers on failed reads (`:1551-1552`, `:1333`). The spec moved the snapshot before `_sweep` precisely because retry paths use it (spec:418). The spec names `retry_not_attempted` only for demotion (merged:254, :263).
2. F-01/F-02 mechanisms: `classify` kinds (`github.py:487-507`), `_failed` copies the kind; headers only with `--include` (`:517-518`); plan:146 expects `gh_timeout` but the real kind is `timeout`.
3. Caller inventory, import graph, `_tf_shared` counting (`cycle.py:637-642`) are sound.

**Weaknesses identified in others**: both missed R1-01; V2's "Blocking"+MEDIUM grading is incoherent and its Safety basis for R2-07 is overstated (unreadable roster with the rule on fails closed, plan:38); V2's R2-01 is an under-specified mechanism, not a missing deliverable (plan:221 states the intended outcome); V3 grades F-05 Note though plan:130 vs plan:209-210 is a real contradiction; V3 did not check F-17.

**Concessions**: withdraws R1-02 (spec:73 lists `roster_report.py` in DD-9's rejected-alternative column, so the spec does not contradict itself); `_NO_CALL` is at `github.py:725`, not `:173`; under-graded F-10 (FR-023 puts the readable gate only in the runbook, merged:393), now BLOCKING (Missing); R1-03 downgraded to Note; missed R2-03, R2-08, R3-01 and did not check F-12..F-20.

**Shared assumptions**: A-001 ACCEPT (spec:51 turns FR-001..FR-024 into the design; FR-024 keys and FR-015 `status` bullet are not among the deviations at spec:410-419). A-003 QUALIFY (a contradiction surfaced by the plan's own green gate with one obvious fix is Medium). A-004 ACCEPT (merged:320 "every other step runs as today"; `_replay` defers on failed reads, `cycle.py:1551-1552`).

| Id | Status | Grade | Basis | Evidence | Fix task |
|---|---|---|---|---|---|
| F-01 | CONFIRMED | BLOCKING | Decision | github.py:487-507, :617-618; plan:25, :103; cycle.py:762-767 | 5 (kind table), 3 |
| F-02 | CONFIRMED | BLOCKING | Decision | github.py:517-518; plan:87, :111, :195 | 5 (and 4 argv) |
| F-03 | CONFIRMED | BLOCKING | Missing | test_no_text.py:76-82, :211; plan:197, :23 | 10 |
| F-04 | CONFIRMED | Medium | none | plan:151, :157 | 8 |
| R1-01 | CONFIRMED | BLOCKING | Safety | cycle.py:526-530, :1271-1275, :1353-1358, :1533-1539, :1551-1552, :1567-1568; plan:173 | 9 |
| R1-02 | REJECTED | Note | none | spec:73 rejected-alternative column | none |
| R1-03 | PARTLY | Note | none | plan:112; cycle.py:637-642 | 5 |
| R1-04 | CONFIRMED | Medium | none | plan:176-180 | 9 |
| R2-01 | PARTLY | Medium | none | plan:56, :104, :221, :225; spec:415 | 12 |
| R2-02=R3-01 | CONFIRMED | BLOCKING | Decision | plan:140, :156; merged:407-411 | 7, 8 |
| R2-03 | CONFIRMED | BLOCKING | Decision | plan:125, :268, :272; github.py:852-854 | 15 (and 6) |
| R2-04 | CONFIRMED | Medium | none | spec:339, :348; plan:107-113, :180 | 5, 9, 15 |
| R2-05=F-05 | CONFIRMED | Medium | none | plan:130, :205, :209-210 | 11 |
| R2-06=F-06 | CONFIRMED | Medium | none | plan:221-222, :237, :240-241; cli.py:236 | 12, 13 |
| R2-07(+F-10) | CONFIRMED | BLOCKING | Missing | plan:282; spec:388-389; merged:335, :393 | 16 |
| R2-08=F-17 | CONFIRMED | BLOCKING | Missing | merged:288; spec:390; status_report has no warning field | 10 |
| R3-02 | CONFIRMED | Medium | none | plan:221, :269, :273; spec:68 | 12 |

Verdict: FAIL; BLOCKING F-01, F-02, F-03, R1-01, R2-02/R3-01, R2-03, R2-07, R2-08.

### Advocate 2 (variant-2, qa card)
**Position**: FAIL with eight BLOCKING (F-01, F-02, F-03, R1-01, R2-02=R3-01, R2-03, R2-07, R2-08). Commits to one grade per row and moves R2-01, R2-04, R2-05, R2-06 down to Medium because the plan's own checks force the single correct fix.

**Steelman of variant-1**: R1-01 is the most serious new defect from any card, confirmed in code (`cycle.py:1271-1275`, `:526-528`, `:1533-1539`, `:1566-1568`, `:1353-1358`, `:1576-1578`); also plan:146 expects `gh_timeout` while a per-call timeout classifies as `timeout` (`github.py:489-490`).
**Steelman of variant-3**: supplies the crash mechanism (`cycle.py:762-767`), anchors R3-01 on AC-024.1 (merged:411), and R3-02 correctly sees a hand-written `static_ids - approval_excluded_ids` in cycle.py trips Task 15's scan (plan:269, :273).

**Key strengths claimed**:
1. R2-02: plan:140 `roles_state`/`roles_read_at`; plan:156 `roles` only when on; FR-024 requires `approver_role_state`, `approver_evidence_read_at`, `role_read_kind`, `approver_evidence: verb_snapshot` (merged:407-408); not overridden at spec:410-419.
2. R2-03 (unique): `_pos_int` on labelled-event actor ids (`github.py:657-660`, `:855`) turns True/0/-5/None into `non_json` in `claim-status`; mover keeps `newest.actor_id > 0` (`predicates.py:401`), so None raises `TypeError` and 0/-5 return no verdict; plan:268/272 demand the same verdict reason everywhere. An executor could "fix" it by loosening trust-boundary parsers, so the right fix is ambiguous and potentially harmful.
3. R2-08: FR-015 "The `status` output shows the latest such line" (merged:288), repeated at spec:390; status dict has no such field (`cycle.py:1957-1966`).
4. R2-07: FR-023 makes the readable report a runbook gate (merged:393); spec:389 adds the owner's chat answer; plan:282 has neither.
5. R2-01: Task 12 builds via `approver_policy` (plan:221) which gives rule `off` when the key is off (plan:56), and the snapshot then makes no call (plan:104).

**Weaknesses identified in others**: V1 `_NO_CALL` cite wrong; V1 silent on FR-024, invalid ids, `status`; V1's "runbook sentence only" ignores that merged:393 makes it the only activation gate; V3 grades F-05 Note; V3 missed R2-01 and did not check F-17; V3's F-08 "5 not 10" holds only if the second read is skipped.

**Concessions**: missed R1-01 (BLOCKING); "Blocking"+MEDIUM mix was incoherent; R2-07 is not Safety (unreadable roster with the rule on grants no authority, merged:380), basis is Missing; R2-09 audits the matrix, not the plan; `role_reply` fixture is a suggestion ("To keep the edit small", spec:327); did not re-check test_no_text.py:38-57.

**Shared assumptions**: A-001 ACCEPT (spec:408: no deviation changes an acceptance criterion). A-003 QUALIFY (BLOCKING only when the right resolution is ambiguous or the defect can pass unnoticed; when a green gate or exact acceptance line forces the single fix, Medium). A-004 QUALIFY (FR-018 pins `next_permitted_at` and continuation; "every other step runs as today", merged:320, carries the defer contract `cycle.py:1551-1552`, so allowances must survive).

| Id | Status | Grade | Basis | Evidence | Fix task |
|---|---|---|---|---|---|
| F-01 | CONFIRMED | BLOCKING | Decision | plan:103; github.py:489-507; plan:25; cycle.py:762-767 | 5 (+3, 10) |
| F-02 | CONFIRMED | BLOCKING | Decision | github.py:519, :743-745; plan:87, :111, :195 | 4, 5 |
| F-03 | CONFIRMED | BLOCKING | Decision | test_no_text.py:76-82, :113-118; plan:197 (executor could "fix" by dropping keys) | 10 |
| F-04 | CONFIRMED | Medium | none | plan:151, :157 | 8 |
| R1-01 | CONFIRMED | BLOCKING | Safety (data loss) | cycle.py:526-528, :1271-1275, :1533-1539, :1566-1568, :1576-1578; plan:179 | 9 (+6) |
| R2-01 | CONFIRMED | Medium | none | plan:56, :104, :221-222; plan:225 forces the fix | 12 |
| R2-02=R3-01 | CONFIRMED | BLOCKING | Missing | merged:407-411 vs plan:140, :156 | 7, 8 |
| R2-03 | CONFIRMED | BLOCKING | Decision | github.py:657-660, :855; predicates.py:401; plan:268, :272 | 15 (+6) |
| R2-04 | PARTLY | Medium | none | spec:339 vs plan:111; spec:348 vs plan:180; behaviour at plan:103 | 5, 9, 15 |
| R2-05=F-05 | CONFIRMED | Medium | none | plan:130 vs :205-210 | 11 |
| R2-06=F-06 | CONFIRMED | Medium | none | plan:221-222 vs :237, :241; first_run.py:230-245 | 12, 13 |
| R2-07(+F-10) | CONFIRMED | BLOCKING | Missing | merged:393; spec:388-389 vs plan:282 | 16 |
| R2-08=F-17 | CONFIRMED | BLOCKING | Missing | merged:288; spec:390; cycle.py:1957-1966 | new step after 10 |
| R3-02 | CONFIRMED | Medium | none | plan:221 vs :269, :273; spec:68 | 12 |
| R2-09 | PARTLY | Note | none | matrix rows only; not a plan defect | none |

Verdict: FAIL; BLOCKING F-01, F-02, F-03, R1-01, R2-02/R3-01, R2-03, R2-07, R2-08.

### Advocate 3 (variant-3, refactorer card)
**Position**: FAIL with six BLOCKING (F-01, F-02, R1-01, R2-02/R3-01, R2-03, R2-08). Card got the F-01 crash path and FR-024 mismatch right; missed R1-01, R2-03, R2-08; graded F-03 too high.

**Steelman of variant-1**: R1-01 holds in code (`cycle.py:1271-1275`, `:526-528`, `:1566-1568`, `:1536-1539`, `:1353-1358`→`:1576-1578`) against the defer contract (`:1551-1552`); careful grading that claims only what it checked.
**Steelman of variant-2**: only card to read merged-requirements against the plan (FR-024, `status`, R2-03). R2-03 holds: `claim_status` parses through `gh.events` (`claim_status.py:123`) where `_pos_int` rejects these ids (`github.py:657-660`); Task 6 keeps `actor_id > 0` ahead of the verdict (plan:125; `predicates.py:401`). Spec:389 owner-answer step is dropped at plan:282.

**Key strengths claimed**:
1. F-01 crash: `_warn`/`_decision` call the audit builders (`cycle.py:665-701`), which after Task 3 raise `ValueError` on `timeout`/`transient` (plan:73, :103; `github.py:489-507`); `_locked_body` catches only `_Stop` (`:762-767`) and `run` only `LockHeld`/`LockError` (`:756-759`), so the cycle ends with no `_commit`, breaking FR-018 ("never stops", merged:320).
2. R3-01 with AC-024.1 (merged:411); spec:408 says no deviation changes an acceptance criterion.
3. F-02: `github.py:519`, `:743-745`, clamp at `:568`.
4. R3-02: plan:221 "static ids minus exclusions" vs scan at plan:269, :273.
5. Import-boundary check and simplification options.

**Weaknesses identified in others**: V2's grading is ambiguous; V2 over-grades R2-07 as Safety (fails closed, plan:38; check-config warns `approver_roles_on_unreadable`, plan:221; generated configs start `enabled: false`, plan:250); V2's R2-01 not blocking (spec:415 says `--roles` is the off-key read; plan:225 forces a rules-on read); V1 `_NO_CALL` cite wrong; V1's "runbook sentence only" omits the owner-answer step at spec:389.

**Concessions**: missed R1-01, R2-03, R2-08 (R2-08 real: `cycle.py:1957-1966`, merged:288, spec:390). F-03 is real but its fix only adds a file to Task 10's edit list and only one fix fits plan:22, so Medium. F-05 raised from Note to Medium.

**Shared assumptions**: A-001 ACCEPT. A-003 QUALIFY (when the plan's own green gate forces the only fitting fix — F-03, F-05, R2-01, R2-06 — Medium). A-004 ACCEPT (merged:320-323 and `cycle.py:1551-1552`).

| Id | Status | Grade | Basis | Evidence | Fix task |
|---|---|---|---|---|---|
| F-01 | CONFIRMED | BLOCKING | Safety | github.py:489-507; plan:103; cycle.py:762-767 | 5 (+10 test) |
| F-02 | CONFIRMED | BLOCKING | Decision | github.py:519, :743-745, :568; plan:111, :195 | 4, 5 |
| F-03 | CONFIRMED | Medium | none | test_no_text.py:76-82, :211; plan:197 | 10 |
| F-04 | CONFIRMED | Medium | none | plan:151, :157 | 8 |
| R1-01 | CONFIRMED | BLOCKING | Safety | cycle.py:526-528, :1271-1275, :1566-1568, :1536-1539 | 9 |
| R2-01 | PARTLY | Medium | none | plan:104, :221, :225; spec:415 | 12 |
| R2-02=R3-01 | CONFIRMED | BLOCKING | Missing | plan:140, :156; merged:407-411 | 7, 8 |
| R2-03 | CONFIRMED | BLOCKING | Decision | plan:125, :268, :272; predicates.py:401; claim_status.py:123; github.py:657-660 | 6, 15 |
| R2-04 | PARTLY | Medium | none | spec:339, :342, :348; plan:111, :180 | 5, 9, 15 |
| R2-05=F-05 | CONFIRMED | Medium | none | plan:130, :203, :209 | 11 |
| R2-06=F-06 | CONFIRMED | Medium | none | plan:221-222, :237, :241 | 12, 13 |
| R2-07(+F-10) | CONFIRMED | Medium | none | plan:282; spec:388-389; merged:393 | 16 |
| R2-08=F-17 | CONFIRMED | BLOCKING | Missing | merged:288; spec:390; cycle.py:1957-1966 | 10 |
| R3-02 | CONFIRMED | Medium | none | plan:221, :269, :273 | 12 |
| R3-03..R3-07 | CONFIRMED | Note | none | plan:173/:188, :78, :209, :140; github.py:763/plan:87 | 9, 3, 11, 7, 4 |

Verdict: FAIL; BLOCKING F-01, F-02, R1-01, R2-02/R3-01, R2-03, R2-08.

### Round 1 omission check
All three advocates answered A-001, A-003 and A-004. No [OMISSION] flags.

### Round 1 convergence snapshot (orchestrator)
- Unanimous BLOCKING (6): F-01, F-02, R1-01, R2-02=R3-01, R2-03, R2-08.
- Unanimous Medium (6): F-04, R2-01, R2-04, R2-05=F-05, R2-06=F-06, R3-02.
- Split 2-1 (2): F-03 (A1, A2 BLOCKING; A3 Medium), R2-07 (A1, A2 BLOCKING Missing; A3 Medium). All three now reject Safety as the basis for R2-07.
- Verdict: unanimous FAIL.
- Per-point agreement on grade: 12 of 14 = 86%.

## Round 2: Rebuttals

Sequential, input order. Each advocate received every Round 1 statement and the rebuttals before it, and was asked to stress-test the unanimous blockers that rest on a judgment call (R2-08, R2-03, R1-01) as well as the two split points.

### Variant 1 Rebuttal (Advocate 1)
- Applies its own A-003 qualification to itself: F-03 -> Medium (plan:22 and plan:197 require the keys, so dropping them cannot pass; the only fitting fix is adding four keys at `test_no_text.py:76-82`, forced at Task 10 by plan:23 and `test_no_text.py:211`). R2-07 -> Medium (plan:282 meets AC-019.2's literal order, merged:335; a missing readable gate fails closed, plan:38 row 5, merged:380; check-config still warns, plan:221; the owner-answer step should be added but its absence grants no authority).
- R2-08 stays BLOCKING (Missing): `status_report` reads the audit tail only for the streak and skip reasons (`cycle.py:1953-1966`); its `healthy` flag and exit code (`cli.py:216-219`) stay green during a total role outage; no task, check or gate surfaces it, so the green-gate qualification does not apply.
- R2-03 stays BLOCKING (Decision): plan rests on G5 parity (plan:15; merged:65) and plan:272 demands every row; the fix is not unique (carve out rows, drop the mover's `actor_id > 0` precondition at plan:125/`predicates.py:401`, or loosen `_pos_int` at `github.py:657-660`, `:852-854`), and the third is harmful.
- R1-01 stays BLOCKING (Safety, with Missing/FR-018 as an equal second basis).
- **New evidence (R1-01 recoverability)**: once `retry_at` is set, `status_report` shows `retry_state` "closed" and stops building the resume argv (`cycle.py:1916`, `:1928-1937` `not closed`); the only recovery is `reset N --forfeit-guarantee` (`cli.py:349-355`, `record.py:880-894`), which deletes the entry and gives up the once-only launch guarantee (`cli.py:106`).
- Verdict: FAIL; BLOCKING F-01, F-02, R1-01, R2-02/R3-01, R2-03, R2-08.

### Variant 2 Rebuttal (Advocate 2)
- F-03 -> Medium: its Round 1 BLOCKING reason (an executor could drop keys) fails plan:197, so the suite gate forces the single fitting fix. Revised by its own A-003 qualification.
- R2-07 (+F-10) -> Medium: plan:282 meets AC-019.2's order (merged:335); unreadable + on grants nothing (merged:380); check-config warns (plan:221); a later readable roster grants what owner decision 1 already approved (plan:19). The merged:393 sentence and the spec:389 owner step still need adding to Task 16.
- R2-08 BLOCKING (Missing), R2-03 BLOCKING (Decision), R1-01 BLOCKING (Safety, data loss) held; R2-01 Medium; R2-09 Note (matrix only).
- **New evidence**: independently confirmed Advocate 1's recoverability chain (`cycle.py:1916-1919`, `:1928-1937`; `record.py:880-894`; `cli.py:349-355`).
- Verdict: FAIL; BLOCKING F-01, F-02, R1-01, R2-02=R3-01, R2-03, R2-08.

### Variant 3 Rebuttal (Advocate 3)
- F-01 basis revised Safety -> Decision: the `ValueError` escapes `_locked_body` before any candidate and `_commit` never runs, so nothing is lost and no authority widens; the defect is that plan:103/:105 and plan:146's expected `gh_timeout` cannot coexist with the closed set at plan:25 and the real kind `timeout` (`github.py:489-490`).
- F-03 Medium, R2-07 Medium (one runbook sentence from merged:393 missing), R2-01 Medium, F-08 PARTLY Note.
- R2-08 held BLOCKING (Missing) after stress test: FR-015 asks for two things, the audit line (delivered by Task 10) and "The status output shows the latest such line" (merged:288, relied on by spec:390); the second is absent entirely; it is "the weakest of the six" and the fix is small (the `_last_skip_reasons` audit-tail pattern, `cycle.py:1953-1956`).
- R2-03 held BLOCKING (Decision): plan:272 "passes for every row" is a named acceptance check that cannot pass (`claim_status.py:123` -> `github.py:657-660`; `predicates.py:401`); the fix is a choice the plan must make (reword rows to "refused before the verdict" as the bot row at spec:364 does, drop the precondition, or loosen `_pos_int`).
- R1-01 held BLOCKING (Safety, lost data); accepts the recoverability evidence.
- **New evidence**: `run` catches only `LockHeld`/`LockError` (`cycle.py:756-759`), so an F-01 crash leaves no cycle audit line and the outage also escapes the streak alert that drives the status exit code (`cli.py:216-219`). Strengthens F-01 as Decision, not Safety.
- Verdict: FAIL; BLOCKING F-01 (Decision), F-02 (Decision), R1-01 (Safety), R2-02/R3-01 (Missing), R2-03 (Decision), R2-08 (Missing).

### Orchestrator verification of Round 2 new evidence
Read in this run: watcher `cli.py:216-219` (exit code depends only on `healthy` and `cycle_streak.alert`), `cli.py:345-356` (`reset ISSUE --forfeit-guarantee` forfeits the launch guarantee), `cycle.py:1915-1937` (closed entry -> `retry_state` "closed", argv built only when `not closed`), `record.py:880-894` (`reset_entry` removes the entry). All four claims hold.

### Round 2 convergence
- All 14 adjudicated points now agree on grade across the three advocates (F-03 and R2-07 moved to Medium by Advocates 1 and 2).
- Remaining basis-level differences only: R1-01 (Safety for all; Advocate 1 adds Missing as an equal second basis); R2-07 basis ("none" vs "Missing-lite"), grade unaffected.

## Round 2.5: Invariant probe and follow-up
See invariant-probe.md. The fault-finder found no new BLOCKING defect. It raised one HIGH item: INV-001, which argues that R1-01 cannot run while `launch.AUTO_RETRY_ALLOWED` is False. The orchestrator verified that (`launch.py:107`, `cycle.py:1480-1481`, `test_auto_retry_gate.py:57-59`) and put it to Advocate 1, R1-01's author.

Advocate 1 REVISED R1-01 to Medium. It could name no path in shipped code: every `_close_unspent` call is inside `_replay`, whose only caller is `_recover_unknown`, which returns at once while the gate is closed (`cycle.py:1526`). The defect is still real and latent, so the fix stays in Task 9 with a test that monkeypatches the gate on.

The probe also showed that four agreed fixes are incomplete on their own: INV-002 (R1-01), INV-003 (F-02), INV-004 (F-01) and INV-006 (R2-08). It added one Medium finding, INV-005: the watcher role read has no total time budget.

## Round 3
Not run: `--depth standard`.

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| C-001 / F-01 | V3 (mechanism) | 95% | Crash path `cycle.py:756-767`; kind words plan:25/:103/:105/:146 vs `github.py:489-507`; basis Decision (Advocate 3's revision) |
| C-002 / F-02 | shared V1/V2/V3 | 95% | `github.py:517-535`, `:743-745`; plan:87, :111, :195; fix needs INV-003 |
| F-03 | V3 (grade) | 85% | Real; the single fitting fix is forced by plan:22/:23/:197, so Medium |
| C-014 / F-04 | shared | 95% | plan:151 vs :157; Medium |
| C-009 / R1-01 | V1 (found it) | 80% | Mechanism real (`cycle.py:526-528`, `:1271-1275`, `:1533-1539`); latent behind the gate, so Medium |
| C-010 / R2-01 | V2 | 85% | plan:56/:104/:221 vs :222; Medium (plan:222 states the behaviour; spec:415) |
| C-008 / R2-02=R3-01 | V2+V3 | 95% | merged:405-411 vs plan:140/:156; BLOCKING Missing |
| C-011 / R2-03 | V2 | 85% | `github.py:657-660`, `:852-855`; `predicates.py:401`; plan:268/:272; BLOCKING Decision |
| C-012 / R2-04 | V2 | 80% | spec:339/:342/:348 vs plan:111/:180/:268; Medium |
| C-003 / R2-05=F-05 | V1/V2 (grade) | 90% | plan:130 vs :205-210; Medium |
| C-004 / R2-06=F-06 | shared | 90% | plan:221-222 vs :237/:240-241; `first_run.py:230-245`; Medium |
| C-006 / R2-07(+F-10) | V3 (grade) | 85% | plan:282 vs spec:388-389, merged:393; fails closed (plan:38); Medium, Safety rejected |
| C-007 / R2-08=F-17 | V2 | 80% | merged:288; spec:390; `cycle.py:1957-1966`; `cli.py:216-219`; BLOCKING Missing; fix needs INV-006 |
| C-013 / R3-02 | V3 | 85% | plan:221 vs :269/:273; spec:68; Medium |
| X-003 | V1/V3 | 90% | V2's double grading conceded by Advocate 2 |
| A-001 | ACCEPT (3 of 3, A2 and A3 cite spec:408) | 95% | Requirement bullets not overridden still bind |
| A-003 | QUALIFY (3 of 3) | 90% | Literal execution makes it a defect; BLOCKING only when the fix is ambiguous or the defect can pass unnoticed |
| A-004 | ACCEPT 2, QUALIFY 1 | 85% | Holds in principle; INV-001 shows the retry path is gated off today |

## Convergence Assessment
- Points resolved: 14 of 14 on grade after Round 2; the R1-01 regrade from Round 2.5 was conceded by its author.
- Alignment: 100% on grade (93% counting the R1-01 regrade, with two advocates not polled again)
- Threshold: 80%
- Status: CONVERGED
- Unresolved points: none at grade level. One basis-level note remains: R2-07 is "none" vs "Missing-lite", with the grade Medium either way.
- Final BLOCKING set: F-01, F-02, R2-02=R3-01, R2-03, R2-08. Plan verdict: FAIL (unanimous).
