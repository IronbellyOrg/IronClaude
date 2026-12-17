# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (Round 1 parallel, Round 2 sequential rebuttals) + Round 2.5 invariant probe + 1 forced invariant-resolution round (both advocates)
- Convergence achieved: 90.9% (10 of 11 diff points agreed; S-001 split)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (Variant A advocate: haiku:analyzer; Variant B advocate: opus:qa)
- Judge / orchestrator class: sonnet (alias claude-gw-tier1b), different from both debater classes
- Calibration weights (blind calibrators): Variant A C=0.78, Variant B C=0.85

## Round 1: Advocate Statements

### Variant A Advocate (haiku:analyzer, reviewer 1 card)

**Position**: Variant A correctly identifies two Blocking defects: early refusals cannot use the writer as specified, and the preflight wrongly treats an automatic retry state as needing a person. Variant B adds a genuine Blocking defect in attended-path refusal handling, but its Medium grade for the retry-state defect does not follow the consequence-based rule.

**Steelman of Variant B**: Variant B follows the execution path rather than merely checking that a helper exists. Its strongest finding is that the exact refusal text exists in the parser, but the protocol loads that parser only when the unattended switch appears; the attended path lacks the refusal instruction (plan:37, 136-149; spec source.md:31 "before any work").

**Key strengths claimed**:
1. R1-1 finds an incompatible writer requirement. The writer requires a plan file and hashes its bytes, while every early refusal must call that writer; an invocation with no source cannot satisfy both (plan:72, 138). The spec requires a contract on every outcome after a usable directory is known and permits a null plan hash (source.md:41-50). Correcting the writer's inputs changes required behaviour: Blocking.
2. R1-2 distinguishes a stopped task from a retry still in progress. ledger.md:153-164 ("First match wins"): row P excludes tasks with a retry record; a blocked record after a retry continues the ladder (row B). The plan's broader condition (plan:106) loses that distinction; the spec preserves it (source.md:91).

**Weaknesses identified in Variant B**:
1. The "limited harm" argument does not justify Medium for the retry-state defect; correcting the preflight changes a named required result. B acknowledges both the misclassification and its repair (variant-2:99-111). Under the rule it is Blocking.
2. B undergrades its hash-boundary finding: plan:110 requires rejection whenever the pinned hash differs; managed-workspace.md:41-44 permits re-pinning before the first start. Repair changes an acceptance check: Blocking.
3. The quoted-switch finding (R2-F2) is speculation about disobedience: the parser already ignores quoted switches and says without the switch "nothing else changes" (plan:37, 42).

**Concessions**: Variant A misses the attended-path refusal defect and the hash-boundary defect; its shorter list is not evidence of completeness. Variant B has a more explicit requirement-to-task trail. The X-001 contradiction is overstated: B's scope statement concerns explanation-file inputs, not an assertion that every source-less refusal works. The writer defect remains Blocking.

**A-002**: QUALIFY. A plan need not repeat the whole spec. An omission is Blocking when it leaves required behaviour absent in substance or conflicts with a specified interface or acceptance check; ordinary implementation choices are not automatically defects.

**Per-point picks**: S-001 neither, not a defect. S-002 B, not a defect. S-003 B, not a defect. C-001 A, Blocking. C-002 A, Blocking. C-003 B, Blocking. C-004 B, Blocking. X-001 A, Blocking. X-002 A, Blocking. X-003 B, Blocking.

### Variant B Advocate (opus:qa, reviewer 2 card)

**Position**: Card B is the better review. It covers more ground, and each defect re-checked against the repository is real. It also catches two problems card A misses that rest on named spec requirements: the attended-run refusal (UI-02) and the false "plan changed" result in the preflight. B has one real hole: it misses R1-1.

**Steelman of Variant A**: Card A has two findings about how state carries through the run, and neither is a false alarm. R1-1: Task 3's `write` makes `--plan` and `--tasks-total` mandatory (plan:72) but Task 7 requires a `write` call on every refusal once a usable report directory is known, including pre-run refusals (plan:138). For E-NO-SOURCE (inline prompt) and E-SOURCE-MISSING there is no plan file to hash, and UI-07 allows `plan_sha256: <64 hex or null>` (source.md:50). R1-2: plan:106 treats any blocked line as a request for an operator review, but ledger.md:164 (row B) sends a blocked line with a retry record back through the retry ladder.

**Key strengths claimed**:
1. R2-F1 is real and Blocking. UI-02 requires an exact chat refusal "before any work" (source.md:31). The plan puts that text only in `parse` (plan:37); `parse` runs only from refs/unattended.md, loaded only "when the invocation carries `--unattended`" (plan:138, 149). The Wave 0 step 1 edit says only "valid only with `--unattended`" (plan:149): no stop, no text. Concrete harm: an attended `/sc:implement --plan-only plan.md` has no defined refusal, so it can build the whole plan when the user asked for a dry run. The checks of Tasks 1, 6, 8 and 11 all still pass.
2. R2-F5 / C-004: managed-workspace.md:44 "Before the first `T<id>: start` line a differing hash is re-pinned", but Task 5 says "a plan whose pinned hash differs returns `E-PLAN-CHANGED`" (plan:110).
3. R2-F7 is real. test_task_workspace_lifecycle.py:267 checks five file names `(?:SKILL|qa|ledger|retry|managed-workspace)\.md:\d+`; the plan bans only `SKILL.md:[0-9]` (plan:141); Task 7's pytest run does not select that test file, so the failure would surface only at Task 12.
4. R2-F4 is grounded: archive_workspace.py finds the checkout root from `--root` and requires `.git` (lines 128-133); check-dir may run no git command and the plan never says how it finds the checkout.
5. The evidence trail is auditable (M-1 to M-14 traced; five unverified items listed).

**Weaknesses identified in Variant A**:
1. R1-2 is over-graded. WORKER-CONTRACT.md:343 already freezes a plan whose first non-complete task has halt or blocked as its last record with no eligible Ruling, so the row-B misreport errs on the safe side. M-12 (source.md:341) scopes the preflight to rows P and H. The spec's own acceptance line uses the same loose "ends in `halt` or `blocked`" wording (source.md:177). Task 5's acceptance check tests a "halted ledger" (plan:110), which is correct, so fixing R1-2 adds a fixture without changing a named check: Medium.
2. A misses R2-F1 (named required behaviour UI-02).
3. A misses C-004 and the five-file ban (R2-F7).
4. A's scope claim "Two remaining defects affect required refusal reporting" is wrong; R2-F1 is a third.

**Concessions**:
1. B missed R1-1, a real defect. Correction to the diff analysis: X-001 mislabels M-3. M-3 is "blocked explanation text" (source.md:329), which the plan delivers; B's scope sentence is accurate. The gap is a conflict between M-2's mandatory `--plan` (source.md:327) and UI-06/UI-07.
2. B under-graded C-004. A concrete path: a real run opens the managed ledger header with its plan pin; it stops with E-NO-AC (UI-15 runs after the header opens); the plan is fixed; a preflight then returns a false E-PLAN-CHANGED `failed` contract, which under the freeze rule (WORKER-CONTRACT.md:343) re-freezes a plan the real run would simply re-pin. This violates UI-37 and fixing it changes a named acceptance check (plan:110): Blocking.
3. R2-F2 is tagged INFERRED and is weaker.

**A-002**: QUALIFY. Plan-text self-sufficiency decides a Blocking grade only when (a) the plan takes a position that narrows the spec (Task 3 making `--plan` mandatory; Task 8 loading the refusal only under `--unattended`), or (b) the plan's own acceptance checks can pass while the behaviour is absent. Pure silence an implementer would fill from the spec without help is Medium.

**Per-point picks**: S-001 B, not a defect. S-002 B, not a defect. S-003 B, not a defect. C-001 B, Medium (frozen by WC:343; same wording as spec line 177). C-002 A, Blocking. C-003 B, Blocking. C-004 B better but under-graded: Blocking. X-001 A on substance (gap exists), Blocking; B's M-3 statement is accurate. X-002 B, Medium. X-003 B (A's list incomplete); not itself a plan defect. Not checked beyond the card's own citations: R2-F3, F6, F8, F9, F10. The C-004 freeze scenario assumes a managed ledger header carries the PLAN pin before the first start line.

## Round 2: Rebuttals

### Variant A Rebuttal (haiku:analyzer)
**Response to criticisms**: Concedes Medium for the retry-state misreport (C-001/X-002). Plan:106 contradicts source.md:91 if read literally, but source.md:177 repeats the loose wording, source.md:341 (M-12) names only rows P and H, and plan:138 (Task 7) preserves the two operator-review cases correctly. Correcting plan:106 adds a negative fixture and need not change plan:110's halted-ledger check. WORKER-CONTRACT.md:343-346 already freezes that retry state and dispatches nothing, so the false explanation misdirects the person but does not newly stop dispatch. The earlier Blocking argument overstated the harm.

R1-1 (C-002) stays Blocking. Plan:72 requires a plan file, its byte hash and an enumerated task count; plan:138 requires the same writer on refusals before those exist. source.md:41 requires a contract; source.md:50 allows a null hash. The M-3 repair (explanation text, source.md:329) is delivered and is not this defect; the real conflict is M-2's inputs (source.md:327-328). An implementer can repair it but must qualify the stated interface, not fill an ordinary detail. If a compliant source-less case could be built without qualifying the interface, it would be Medium.

C-004 is Blocking: plan:110 demands rejection whenever the pinned hash differs; managed-workspace.md:38-44 permits re-pinning before the first start for both plan and source hashes. Correcting it changes a named acceptance check and restores the real-run equivalence of source.md:166. Unlike row B, it can create a new failed-contract freeze without a halted ledger.

**Updated assessment of Variant B**: stronger overall, but several findings confuse omitted implementation detail with absent behaviour. R2-F3 (ancestors): real, A grades Blocking (plan:39 direct-parent test misses deeper containment forbidden by source.md:33 and checked at source.md:174). R2-F4 (checkout root): not a defect (plan:44 forbids git calls, not filesystem discovery). R2-F6: Note. R2-F7: Note (plan:141 requires no forbidden pointer). R2-F8: Note. R2-F9: Note. R2-F10: Note.

**New evidence**: none. Concedes the card's completeness claim (X-003), its retry-state grade, and the M-3 mislabel.

**Final holds**: C-001 Medium, B wins. C-002 Blocking, A wins. C-003 Blocking, B wins. C-004 Blocking, B's finding with corrected grade. X-001 Blocking on substance (A), B on the M-3 mislabel. X-002 Medium, B wins. X-003 B wins, not itself a defect. A-002 QUALIFY: repairable silence alone is not Blocking.

### Variant B Rebuttal (opus:qa)
**Response to criticisms**
- R2-F3 (ancestor containment): conceded, grade up to Blocking. UI-03 says the directory must contain "neither the source nor the ledger" (source.md:33), at any depth; plan:39 refuses only "the parent of, or equal to". A report directory `.dev/stories/` with a source at `.dev/stories/1/plan.md` passes. The plan states a narrower rule than the spec; fixing it rewrites a refusal rule in plan:39 and the per-refusal test table in plan:43.
- R2-F4 (checkout root): Medium, not "no defect". Plan:44 forbids git calls and never says how the root is found; a helper run from a subfolder would accept `<cwd>/.dev/`. No named check changes (plan:43 tests pass whatever the anchor is), so not Blocking, but it is a safety rule, so not form only.
- R2-F6 (staging sentences): Medium. Plan:136 says the reference "replaces the named clauses", but plan:138 never names the three sentences; UI-20 (source.md:109) requires it. No acceptance check changes; managed-workspace.md:36 still says "always staged" unconditionally.
- R2-F7 (five-file pointer ban): Medium, not Note. Plan:141 bans only `SKILL.md:[0-9]`; test_task_workspace_lifecycle.py:267 bans five file names; Task 7's run (plan:143) does not select that file, so a `ledger.md:NN` pointer passes Task 7 and fails Task 12. Fixable at Task 12, so not Blocking. A misread plan:141.
- R2-F2: conceded to Note (plan:37 "unattended: false and nothing else changes").

**C-004**: strongest scenario. UI-15 runs the AC check after the ledger header is opened (source.md:97); ledger creation appends the PLAN pin right after the header (managed-workspace.md:38-41). E-NO-AC therefore leaves a pinned header and no start line. After the plan is fixed, a real run re-pins ("Before the first `T<id>: start` line a differing hash is re-pinned", managed-workspace.md:44; SKILL.md:48 raises E-PLAN-CHANGED only "after the first `T<id>: start`"); the preflight returns E-PLAN-CHANGED `failed` (plan:110), which breaks UI-37 (source.md:166) and under WORKER-CONTRACT.md:343 freezes the plan again. It needs no E-NO-AC path: any header-only ledger (killed run) triggers it. Keep separate from C-001: C-001 adds no new harm (WC:343 already freezes that state); C-004 creates a new false freeze, breaks a named acceptance check (plan:110) and needs a different fix.

**C-002 / R1-1**: conceded Blocking. Plan:138 requires one `write` call for every pre-run refusal "with the inputs of Task 3"; plan:72 makes `--plan <f>` and `--tasks-total` required (`[--ledger]` is bracketed, `--plan` is not) and hashes the file's bytes. An inline prompt (E-NO-SOURCE) or missing file (E-SOURCE-MISSING) has no file to hash; passing /dev/null writes a false hash where UI-07 allows null (source.md:50). A compliant build must change Task 3's stated interface.

**C-003 / R2-F1**: Blocking. For: UI-02 requires the exact refusal "before any work" (source.md:31); the text is only in `parse` (plan:37), which runs only from a reference loaded under `--unattended` (plan:136, 149); Task 8 allows "exactly these changes" and requires that "a `git diff` of the file shows only the four changes above" (plan:149, 154), so an implementer who adds the stop to SKILL.md fails that check; no Task 11 pin covers the refusal (plan:195). Against: the Wave 0 step 1 edit already says "valid only with `--unattended`" and could carry the stop. Final: Blocking, because neither the exact text nor the stop is required anywhere and the one place the plan lets the fix go does not mention it.

**Updated assessment of Variant A**: right on C-002 and C-004 (as a finding), wrong on R2-F7 (misreads plan:141), under-grades R2-F6.

**Final grades**: C-001 Medium; C-002 Blocking; C-003 Blocking; C-004 Blocking (separate from C-001); X-001 Blocking on substance, B's M-3 statement accurate; X-002 Medium; X-003 B wins, not a plan defect; A-002 QUALIFY; R2-F2 Note; R2-F3 Blocking; R2-F4 Medium; R2-F6 Medium; R2-F7 Medium; R2-F8, F9, F10 Note. Not re-read: SKILL.md lines 18-20, full stoprule script.

## Round 2.5: Invariant Probe (summary; full table in invariant-probe.md)
Fault-finder (opus class, independent) returned 14 entries: 2 HIGH UNADDRESSED (INV-006 inconsistent grading standard between R1-2 and R2-F3; INV-011 fixing C-002 by relaxing `write` inputs alone does not give every pre-source refusal a contract), 8 MEDIUM UNADDRESSED, 2 LOW UNADDRESSED, 2 ADDRESSED. Convergence status at this point: BLOCKED_BY_INVARIANTS (INV-006, INV-011).

## Round 3 (forced, invariant resolution only)
Judge proposed R-006 (apply one grading standard: merge R1-2/R2-F5 with C-004 into one Task 5 preflight finding graded Blocking; R2-F3 stays Blocking; R2-F4/F6/F7 stay Medium) and R-011 (C-002 stays Blocking with a widened consequence: nullable plan inputs for pre-source refusals, intake reorder so a parse refusal still writes a contract, a pre-source refusal fixture).
- Variant A advocate: ACCEPT R-006 (Blocking; merged finding keeps both corrections and both stored hashes); ACCEPT R-011.
- Variant B advocate: ACCEPT R-006 (drops the Round 2 Medium and the request to keep the findings separate; the merged finding must name two fixes and two fixtures: narrow plan:106 to rows P and H plus a blocked-after-retry fixture; apply E-PLAN-CHANGED only after the first start line plus a header-only-ledger fixture with a differing pinned hash). QUALIFY R-011: still Blocking; use `tasks_total: 0` not "null or 0"; state `plan_path: null` as a departure from UI-07 (source.md:49); on E-LEGACY, E-NO-RULING and E-NO-SOURCE `parse` fills `report_dir` when the flag was read, then the intake runs `check-dir` and `write`; the two missing/duplicate `--report-dir` refusals stay chat-only; fixture: E-NO-SOURCE with a valid `--report-dir` gives a `failed` contract with null `plan_sha256` and `tasks_total: 0`.
Judge adopts both qualifications. Both HIGH invariants are resolved in this round (see invariant-probe.md, Resolution).

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | Variant B | 55% | B's 1/6/3 grade spread tracks consequence; A advocate said "neither, not a defect", so no majority (unresolved) |
| S-002 | Variant B | 85% | B names the affected action and grade basis; both advocates agree |
| S-003 | Variant B | 85% | B traces M-1 to M-14 and lists unverified items; both agree |
| C-001 | Variant A | 80% | After Round 3 both accept Blocking for the merged Task 5 preflight finding (ledger.md:164 row B vs plan:106; UI-37 source.md:166); Round 2 consensus was Medium and was reversed by INV-006 |
| C-002 | Variant A | 95% | Only A found it; B conceded Blocking (plan:72 vs plan:138; source.md:50) |
| C-003 | Variant B | 90% | Only B found it; A advocate agreed Blocking (plan:37, 136, 149; source.md:31) |
| C-004 | Variant B | 90% | Only B found it; both Blocking; merged with C-001 (managed-workspace.md:44; SKILL.md:48; plan:110) |
| X-001 | Variant A | 85% | Gap is real on M-2 vs UI-06/UI-07 (plan:72, 138); the diff-analysis mislabeled M-3 (source.md:329 is the question-file item); erratum applied |
| X-002 | Variant A | 80% | Grade standard unified in Round 3: Blocking |
| X-003 | Variant B | 85% | A's "two remaining defects" claim is wrong; both agree; not itself a plan defect |
| A-002 | Neither (QUALIFY) | 90% | Both advocates: plan-text silence is Blocking only when the plan narrows the spec or its own acceptance checks pass without the behaviour; otherwise Medium |

## Convergence Assessment
- Points resolved: 10 of 11 (S-001 unresolved)
- Alignment: 90.9%
- Threshold: 80%
- Status: CONVERGED (after BLOCKED_BY_INVARIANTS cleared by the forced Round 3; taxonomy levels L1, L2, L3 all covered)
- Unresolved points: S-001 (presentation only; no effect on any finding)
