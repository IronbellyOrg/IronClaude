# Reflect report: pre-execution review of plan 2 of issue 917 (merged design, regenerated after the owner's addenda)

## Header

- Mode: UC-1 (pre-execution), `--mode pre`
- Plan: `.dev/tasks/to-do/TASK-WF-mergedDesignSpec-20261217-195910/TASK-WF-mergedDesignSpec-20261217-195910.md` (30 tasks, 10 phases), regenerated from the merged design of Tracks A, B and C with the owner's addenda 1 and 2 built in; it replaces the package `TASK-WF-mergedDesignSpec-20261217-181700` (whose last scoped re-review passed)
- Spec: `.dev/tasks/to-do/TASK-WF-mergedDesignSpec-20261217-195910/source.md` (byte-identical copy of `.dev/issues/917/merged-design-spec.md` as it stood at 20:00 UTC; the spec was edited at about 20:10 UTC for the owner's changed wide margin, see M01)
- Tier reached: 2 (forced by `coverage_degraded: parsed-sparse`; rule 4 of the rubric also fires)
- Status: **partial** (verdict FAIL). Reasons: four claims narrowed at the evidence gate; three fault-finder items rated HIGH were graded Medium and carried as unaddressed invariants; the Tier 2 panel engine fell back to the legacy rotation with two model classes
- Calibrated confidence: 0.30 on the Tier 1 card (blind calibrator, sonnet class; the calibrator names the missing claim-class frontmatter as the cause and gives 0.75 as the figure with it declared); reviewer cards 0.80 (reviewer-1) and 0.80 (reviewer-2)
- Findings: **2 Blocking, 13 Medium, 11 Note** (ids M01 to M26); 2 dismissed
- Coverage: parsed `coverage_pct` 1.0 (7 of 7 REQ ids on `Covers:` lines); `coverage_pct_union` 0.6479 lexical (46 of 71 rows); 25 lexical misses, most of them plan-wide rules carried in the Constraints and not in a task body (the match reads task bodies only)
- Citations: 65 evidence items re-read by the merge agent (machine check, 65 of 65) and by an independent evidence validator; 0 dropped; 4 claims narrowed (M02, M04, M08, M14); inferred citations 0
- Reviewers: reviewer-1 analyzer on the haiku class (alias `claude-gw-tier2`; it could not name its own model), reviewer-2 qa on the opus class (alias `claude-gw-tier1a`); the plan author's class (sonnet, alias `claude-gw-tier1b`) was excluded; calibrators are sonnet class
- Engine: `--t2-engine panel` requested (default); effective `legacy` (same fallback as the earlier reviews of this plan: `@wonsol` with the sonnet class excluded raises ExclusionExhausted, gateway resolution `launch: null`, rule D4; not re-run in this pass)
- Adversarial merge: convergence 0.925 (37 of 40 diff points, two rounds, threshold 0.80), base variant B (0.8723 against 0.7091), status partial: the fault-finder rated INV-004, INV-010 and INV-013 HIGH and the orchestrator graded them Medium (M05, M04, M03)

## Verdict

FAIL. The plan covers all 7 acceptance ids and every file it edits or reads exists, and the owner's answers are built into it, but two defects stop it as written. (M01) It freezes, hashes and tests `wide_margin_ratio: 1.25` in Tasks 12, 28 and 30 although the owner changed the rule at 19:49 UTC to "count 25% fewer bad decisions" with consistency no lower and withdrew the 1.25 reading; no task computes the consistency share. (M02) Task 14 measures time per decision as the sum of the seat calls' `wall_s`, and `quick-t3` and `direct-t3` make the same call, so the panel's own overhead (resolve, frozen-value check, asserts; Track B's `timings.panel_s`) is outside the sum and the owner's 40 percent time test cannot detect it (the token half follows the source). The 13 Medium findings are counted and listed; the most likely hidden Blocking item among them is M03 (no entry point is named for the call ledger and the quick runner).

## Findings: Blocking

- M01 Blocking (Decision): Tasks 12, 28 and 30 freeze, hash and test `wide_margin_ratio: 1.25` (score at least 1.25 times the best other), but the owner's current text (19:49 UTC) withdraws that reading and sets "25% fewer bad decisions" plus consistency no lower; no task computes the consistency share. (origin A+T1, C-001, confidence 0.93)
  - Evidence: `plan:25` "`wide_margin_ratio: 1.25` (copied from plan 1's analysis plan)" ; `plan:176` "a different value or a missing field stops the task" ; `plan:391` "whether the ratio is at least the frozen `wide_margin_ratio` of 1.25" ; `.dev/issues/917/owner-direction-20261217-addendum-2.md:31` "count 25% fewer bad decisions"
  - Repair: Replace the field in plan:25, 176, 180, 371, 374, 391 and 395 (and source:182, 304, 377, 385) by frozen fields for the owner's rule (bad = worse + failed, `wide_margin_bad_ratio: 0.75` against the best other arm on the same cases, and `deep-opus` consistency no lower), define them in the study 2 and 3 analysis plans without the copy-or-stop clause, and have Task 30's `b6-margin.md` report both bad counts and both all-repeats-agree shares.
- M02 Blocking (Decision): Task 14 measures time and tokens as sums over seat-call rows, and quick-t3 and direct-t3 make the same single call, so the ratio is about 1.0 by construction and the owner's 40 percent reversal test (B7) can never fire; the panel's own time (`timings.panel_s`) is written by no task. (origin A+B, C-004, confidence 0.78)
  - Evidence: `plan:198` "the sum of the four token counters and the sum of `wall_s` of that decision's `models.jsonl` rows" ; `plan:125` "no resolve, no frozen-value check and no panel asserts, the same smoke call and the same decider brief" ; `.dev/issues/917/tracks/track-b/merged-requirements.md:409` "timed as `timings.panel_s`" ; `source:183` "in median wall time or in median tokens per decision"
  - Repair: In Tasks 12 and 14 define time per decision as call time plus `timings.panel_s` (0 for a direct run), add to Task 8 the writing of `timings.panel_s` in `result.json` with a test, and state in `b7-reversal.md` that the token ratio comes from call rows.

## Findings: Medium

- M03 Medium: Tasks 5, 8 and 19 build modules that write `models.jsonl` rows, reserve calls and enforce the call cap, but plan:21 closes `commands.py` after Tasks 1 and 2 and none of the sixteen registered names is a call-ledger or quick-run entry, so how a live session invokes them is not stated (UNVERIFIED whether skill prose and plan 1's `finalize` are meant to cover it); the rows that Tasks 13 and 14 read would then have no producer. The fault-finder graded this HIGH; the orchestrator keeps it Medium because the spec itself names no entry (spec section 11 lists `run` as reserved) and the point is unverified, and flags it as the most likely hidden Blocking item. (origin FF, INV-013, confidence 0.5)
  - Evidence: `plan:21` "`commands.py` and `contract.py` are edited by Tasks 1 and 2 only" ; `plan:83` "durable reservation of a call before dispatch against `call_cap`" ; `plan:125` "`quick.py` builds each call's brief" ; `plan:191` "every attempt has a `models.jsonl` row with a served model or `unknown`"
  - Repair: State which command or skill step calls the ledger writer and `quick.py` and add a test that runs it (not repaired by this review, Medium).
- M04 Medium: Tasks 13 and 29 require each arm's call count to equal the planned count less prevented calls, but a duo or trio run adds a reconciliation only when seat picks differ and standard and deep add data-dependent repairs, so no planned count exists for those arms and a correct run can fail the check or the count can be written after the fact. The fault-finder graded this HIGH; kept Medium because the planned count is "stated in the run notes" and can be defined as a cap. (origin FF, INV-010, confidence 0.58)
  - Evidence: `plan:29` "the planned count less the calls a stop rule prevented" ; `plan:130` "plus at most one reconciliation per decision" ; `plan:385` "Each arm's call count equals the planned count less the calls its stop rules prevented"
  - Repair: Define the planned count as the call cap or as a range for arms with data-dependent calls (not repaired by this review, Medium).
- M05 Medium: Task 6 gives exit 22 for frozen-value outcomes and the run order has a frozen-value check for eval arms, but no task body or test builds the comparison of the resolved panel with the arm's frozen values, so a tier-file change between freeze and run would not be caught. The fault-finder graded this HIGH; kept Medium because Task 6 builds from the Track B run order that holds the check. (origin FF, INV-004, confidence 0.58)
  - Evidence: `plan:97` "Exit 22 for resolver and frozen-value outcomes" ; `source:252` "resolve, frozen-value check (eval arms), preflight asserts" ; `plan:102` "Each assert has a test that makes it fail with the named exit code"
  - Repair: Add the frozen-value comparison and one test per mismatch to Task 6 (not repaired by this review, Medium).
- M06 Medium: Task 7 maps a finished run to a worker status only for READY, PARTIAL and exits 1 and 22; EMPTY (exit 21), a usage error (exit 2) and AWAITING_OWNER have no status although the contract has four. (origin B, C-017, confidence 0.7)
  - Evidence: `plan:118` "`failed` for exit 1 or 22 (the mapping is tested)" ; `src/superclaude/core/WORKER-CONTRACT.md:34` "one of `succeeded`, `partial`, `failed`, `blocked`"
  - Repair: Add the three missing outcomes to the mapping and its test (not repaired by this review, Medium).
- M07 Medium: Task 11 (LR-6) sends a `standard` request but depends only on Tasks 8 to 10, while `standard` goes to the full pipeline of Tasks 15 to 19; the run can reach preflight and the smoke calls only, and the task does not say that end is expected. (origin A+B, C-002, confidence 0.72)
  - Evidence: `plan:162` "Depends on: Task 8, Task 9, Task 10" ; `plan:164` "Run `quick-t3` and one `standard` request on an invented decision" ; `plan:113` "`standard` and `deep` to the full pipeline (Tasks 15 to 19)"
  - Repair: Say the standard request ends at preflight and the smoke calls and that a "not built" stage is not a failed probe (not repaired by this review, Medium).
- M08 Medium: On its else branch Task 12 runs `eval calibrate` before `eval freeze`, while plan 1 calibrates with probes frozen in the scorers group after the freeze; the default path (reuse) is unaffected, and no rule says whether a copied calibration file stays valid for a study whose scorers hash differs (UNVERIFIED). (origin A+FF, C-003, confidence 0.68)
  - Evidence: `plan:176` "else run `eval calibrate`" ; `plan:176` "then `eval freeze`" ; `.dev/tasks/to-do/TASK-WF-designSpec-20261217-195918/TASK-WF-designSpec-20261217-195918.md:183` "probes frozen in the scorers group"
  - Repair: Order the calibrate branch after the freeze and say when a copied calibration file counts (not repaired by this review, Medium).
- M09 Medium: The re-opened-ask rule S4 (step 1 drops a known ask id except `ledger-closed-unknown-reply`) is cited in Tasks 21 and 23 but stated and tested in neither, so the coordinator could still drop the ask that Task 21 re-relays; carried only by reference. A re-handled ask also maps to the same hash-named run folder, which may collide (UNVERIFIED). (origin A+B+T1+FF, C-006, confidence 0.68)
  - Evidence: `plan:315` "sections 4.3 and 5 (S4, S7)" ; `source:240` "that id is handled again from step 2" ; `.dev/issues/917/tracks/track-c/merged-requirements.md:111` "a known id is logged and dropped" ; `plan:302` "a stable folder name `<run_id>` from the hash of the ask id"
  - Repair: State the exception and what a second handling does in `relay-handling.md` and add a test (not repaired by this review, Medium).
- M10 Medium: Task 23 turns the placement checks into requests to the coordinator but nothing says the coordinator must return evidence or that decision Tasks wait for it, though the source calls for a verify-first task. (origin A, C-007, confidence 0.65)
  - Evidence: `plan:319` "lists the three coordinator requests with the fallback Track C names for each" ; `source:359` "A verify-first task"
  - Repair: Add a hold on launching decision Tasks until the answers are recorded (not repaired by this review, Medium).
- M11 Medium: Task 25 builds the file-question detector now on fixtures with a stop-gap format, while the source says rows S2 to S4 are built after the sweep engine runs and that the file format is one format with issues 1298 and 989, not built twice. (origin B, C-009, confidence 0.66)
  - Evidence: `source:105` "S2 to S4 built after the sweep engine runs (OD-4 answered yes; issue 1399)" ; `source:228` "this is a requirement placed on those issues and not built twice" ; `plan:333` "Depends on: Task 21"
  - Repair: Mark the format as provisional or hold the detector until the engine runs (not repaired by this review, Medium).
- M12 Medium: The shadow record keeps only the picked option id or `failed`, so PARTIAL, EMPTY, BLOCKED and a timeout look the same, though the source says a failed or timed-out run is recorded with its state. (origin B, C-011, confidence 0.7)
  - Evidence: `source:201` "A Decide run that fails or times out is recorded with its state" ; `plan:347` "the `pick_option_id` of the first decision row, or `failed`"
  - Repair: Add a `state` field to the record (not repaired by this review, Medium).
- M13 Medium: Nobody says how the coordinator maps the person's chat words to an option id or `other`, so the `answer_human` column and the agreement counts can be filled inconsistently. (origin B+T1, C-023, confidence 0.55)
  - Evidence: `plan:347` "the person's answer (an option id or `other`)" ; `plan:358` "the coordinator writes the records with `shadow-record`"
  - Repair: Add a coordinator rule for mapping and for an unclear answer (not repaired by this review, Medium).
- M14 Medium: Task 27's coordinator step names only classes P, D and H and its test checks three timing rules, so classes F and N need not get the row with empty pipeline columns that the source says keeps the table counting them; if such rows are counted toward the 30 asks of the exit rule, the phase can end with fewer than 30 compared asks. (origin A+B+FF, C-008, confidence 0.72)
  - Evidence: `plan:358` "for each ask of class P, D or H" ; `source:199` "get a row with empty pipeline columns, so the table still counts them" ; `plan:347` "the number of asks with a human answer"
  - Repair: Add the F and N rows to the step and the test, and count only asks with a pipeline pair toward SH-3 (not repaired by this review, Medium).
- M15 Medium: Task 11 probes only `quick-t3` and one `standard` request, so no step finds out before the study 2 and study 3 freezes whether the other quick, direct, deep and deep-opus models are served; a missing model shows only in the paid run after the freeze. (origin B+FF, C-016, confidence 0.66)
  - Evidence: `plan:371` "An arm whose picker id is not served is left out with the reason in `analysis-plan.md`." ; `plan:164` "Run `quick-t3` and one `standard` request" ; `plan:180` "`arms.json` holds only arms whose picker ids were served"
  - Repair: Probe every picker id of the study before its freeze (not repaired by this review, Medium).

## Findings: Note

- M16 Note: The single-writer line says other tasks create only new files, but Task 25 edits files that Task 21 edits (ordered by Depends on, so safe). (origin B, C-018, confidence 0.7)
  - Evidence: `plan:21` "Other tasks create their own new files."
  - Repair: Reword the line (form only).
- M17 Note: Task 11's stop conditions leave out an orchestrating model that is not served, though the source says the owner is then asked (covered in substance by the Constraints stop rule). (origin B, C-021, confidence 0.6)
  - Evidence: `source:282` "if it is not served the owner is asked" ; `plan:168` "A failed canary, a seat file not found, or a permission rule that does not deny the read ends the task"
  - Repair: Add the case to the stop list (form only).
- M18 Note: No task retires the four `decide-eval-*` templates after study 2; the source's "retired" means the arm stops running, which study 2's arm list already does. (origin B, C-013, confidence 0.58)
  - Evidence: `source:187` "are retired when study 2 has measured the quick arms (FR-A-040)" ; `plan:198` "Run `eval judge`, `eval score` and `eval report` for study 2"
  - Repair: Say in Task 14 that the interim arms stop with study 1 (form only).
- M19 Note: Task 14 leaves quick's path unchanged when the 40 percent rule fires and hands the change to the coordinator by a `DECISION NEEDED:` line, the same hand-off Task 30 uses for B6; only the words "a separate change" are missing. (origin A, C-005, confidence 0.6)
  - Evidence: `plan:202` "does not change quick's path" ; `source:183` "Either one over 40 percent reverses the path for quick (quick becomes `v0`)"
  - Repair: Name the reversal as a separate change (form only).
- M20 Note: Task 23 does not spell out the coordinator's "unverified, no evidence checks run" line or the rule that it never selects quick, though it builds from section 4.3 and the quick pack header already says it. (origin B, C-015, confidence 0.58)
  - Evidence: `plan:315` "the depth rule of source section 4.3" ; `source:166` "The coordinator never selects `quick` in v1."
  - Repair: Add one sentence and a test (form only).
- M21 Note: Task 23's acceptance checks only that the launch brief forbids `CLAUDE_CODE_SUBAGENT_MODEL`, while its body says the brief states all S7 constraints and Task 6 enforces the spawn-hook check. (origin B, C-014, confidence 0.6)
  - Evidence: `plan:318` "the launch brief forbids setting `CLAUDE_CODE_SUBAGENT_MODEL`" ; `source:243` "and it starts after the seat files are installed"
  - Repair: Extend the acceptance sentence (form only).
- M22 Note: Task 24 points the OD-5 edit at Contract lines 190 and 192, which already allow one typed copy to an idle worker; the exception belongs to the S14 row (line 183) that row C7 names, so the pointer is loose. (origin T1, C-022, confidence 0.6)
  - Evidence: `plan:325` "(Contract lines 190 and 192)" ; `.dev/issues/917/tracks/track-c/merged-requirements.md:294` "S14 row (C:183)"
  - Repair: Name the S14 row as the edit target (form only).
- M23 Note: Task 27 does not say where the human time comes from, though the source defines it from the ask's `first_seen` to the answer record. (origin B, C-010, confidence 0.6)
  - Evidence: `source:202` "the ask's `first_seen` in the ask ledger" ; `plan:347` "the times asked and answered"
  - Repair: Name the ledger field (form only).
- M24 Note: The record file name uses a hash of the ask id while the source says `<ask_id>.json`, and Task 27 never says the table goes to `scoring-table.csv`. (origin B, C-019, confidence 0.6)
  - Evidence: `source:203` "`.dev/decide/shadow/<ask_id>.json`" ; `plan:347` "writes `<folder>/<ask-id hash>.json`"
  - Repair: State the name and the table path (form only).
- M25 Note: Task 26 prints two counts but its acceptance expects a verdict, and the one test (29 asks over 8 days) checks only the asks condition of the phase exit rule. (origin B, C-012, confidence 0.58)
  - Evidence: `plan:352` "for 29 asks over 8 days it reports the count rule as not met (a test)" ; `source:206` "at least seven days have passed and at least 30 asks have a human answer"
  - Repair: Align text and test (form only).
- M26 Note: No check asserts that no `decide-decider` agent file exists; the plan creates none, so only the negative check is missing. (origin B, C-020, confidence 0.6)
  - Evidence: `source:146` "There is no `decide-decider` agent file in v1."
  - Repair: Add a one-line test (form only).

## Dismissed

- C-024 (Tier 1 F5, Task 27 has two end states): dismissed, already covered: the acceptance names the one expected failure while G-769 is open and the task closes with one `DECISION NEEDED:` line, which is one ending in two parts, not a conflict (plan:363).
- C-025 (Tier 1 F6, shadow-run model calls are uncounted): dismissed, already covered: the one-week run is a host step outside the plan (plan:24), the per-run call cap still applies (source:364) and cost is not a concern.
- Grade reductions, not dismissals: reviewer 1's F2, F3, F5, F6, F7 and F8 and reviewer 2's F2 and F3 were labelled Blocking and are graded Medium or Note above (the matter rests on no named number, check or required behaviour, or the rule is carried by a cited source section); reviewer 2's F1 is kept Blocking (M02) on its time half, since the source gives no sum and the plan's choice makes the test blind.
- Fault-finder observations not graded (kept in `adversarial/adversarial/invariant-probe.md`, none Blocking, none repaired): INV-003 (term "same session group" undefined), INV-008 (no outcome for a missing arm), INV-009 (no noise floor on the 25 percent rule), INV-015 (paid runs counted as three), INV-016 to INV-019 (empty-collection and single-pair boundaries), INV-022 (judge family overlap with arms), INV-026 (Task 11 runs before the holdback is proven while real keys may exist; mitigated by invented text only), INV-027 (run folders with verbatim questions inside a checkout have no ignore rule). INV-026 and INV-027 were not re-read against plan 1 and `.gitignore` by the orchestrator and are not graded.

## Claim tested

Claim: "fixing the Blocking findings of this review makes the plan executable and safe." The invariant probe did not falsify it on safety: it found no Safety-kind defect that reaches Blocking (Task 12 copying keys, Task 27 committing records, the pin-table edits and Task 11's live calls are bounded by owner-gated, private-root and invented-text rules; INV-026 and INV-027 are ungraded residual risks). It did challenge it on executability: the fault-finder reads three gaps (INV-004 no run-time frozen-value check, INV-010 a call-count check that duo, trio, standard and deep runs cannot meet as worded, INV-013 no entry point for the call ledger and quick runner) as Blocking, so that after M01 and M02 are repaired the numbers of Task 14 would still read `models.jsonl` rows that nothing writes. The orchestrator graded all three Medium (M05, M04, M03) because the first is carried by Task 6's "Builds from" run order, the second is an under-defined count that the executor states in the run notes, and the third is unverified and inherited from a spec that names no such command; none was raised by either reviewer, the Tier 1 card or the two advocates. The claim therefore holds under the grading rule but is weak: a coordinator should read M03 (the most likely hidden Blocking item) before releasing the plan to `/sc:implement`, and the repairs of M01 and M02 are necessary, not by themselves proof of an end-to-end executable plan.

## Evidence gate

An independent `evidence-validator` agent (fresh context) re-read all 26 findings against their cited lines: 26 checked, 0 unfounded, 4 narrowed. M02: the finding holds for the time half only (the token half follows the source) and "can never fire" is "cannot detect panel overhead"; M04: the claim that standard and deep add data-dependent repairs has no support in the plan and rests on the spec's repair limits; M08: that calibration runs after the freeze is an inference from plan 1; M14: the repair "count only asks with a pipeline pair toward SH-3" would change SH-3, an open owner item, so only the missing F and N rows and the test gap stand. No grade change recommended; the validator would not raise M03 or M05 to Blocking.

## Coverage matrix (Step 1B.0)

Parsed rows (Pass 1, `ID_REGEX`): REQ-917001 to REQ-917007 each matched by exact id on `Covers:` lines (7 of 7). Inferred rows (Pass 2): 64, of which 39 matched at containment 0.6 and 25 did not. Union coverage `coverage_pct_union` 0.6479; `S_dev_density` 0.3521.

## Inferred requirements (Pass 2)

Each row is a verbatim quote of the spec with its `source.md` line; a quote that does not occur at its line is dropped at emission (none dropped; one quote carried over from the earlier run and one new quote no longer occur in the revised spec and were omitted before the pass). Match = case-folded content-word containment of at least 0.6 against one task body.

| id | spec line | quote | match |
|---|---|---|---|
| INF-001 | 19 | `contract.md` as amended by section 4.1 of this document; this document; the track files | none (best Task 1, 0.571) |
| INF-002 | 93 | Each plan 2 task owns its files; no file has two owners. | none (best Task 9, 0.571) |
| INF-003 | 97 | one plan 2 scaffold task adds every new subcommand name: `contract`, `preflight`, `from-relay`, `reply-text` | Task 2 (0.833) |
| INF-004 | 122 | None renames or removes a field or changes a field that already had defined behaviour, so under contract section 1 the formats stay `/1`. | none (best Task 1, 0.385) |
| INF-005 | 126 | with both and they disagree, intake exits 2 | Task 1 (0.667) |
| INF-006 | 127 | Still `null` for EMPTY and `v0` | Task 1 (1.0) |
| INF-007 | 128 | `PARTIAL`, exit 20, when any row is `failed` or BLOCKED | Task 1 (1.0) |
| INF-008 | 132 | 22 for resolver and frozen-value outcomes; 1 for a missing seat file, a failed smoke call, or `CLAUDE_CODE_SUBAGENT_MODEL` set or a remapping spawn hook; 2 for disagreeing `config` and `depth` | Task 6 (0.889) |
| INF-009 | 133 | When it is valid (same panel hashes, same session group) the run skips its own smoke calls and writes `preflight_calls: 0` and echoes the ref. | Task 6 (0.8) |
| INF-010 | 137 | `contract.md` is not edited now: plan 1's tasks and its review were built on the current text. | Task 7 (0.667) |
| INF-011 | 146 | There is no `decide-decider` agent file in v1. | none (best Task 4, 0.5) |
| INF-012 | 148 | A Decide run writes nothing outside its `output_dir` | Task 8 (0.667) |
| INF-013 | 148 | Plan 2 adds a test that lists the repository tree before and after a stubbed run and fails on any new path outside `output_dir`. | Task 8 (0.867) |
| INF-014 | 166 | **The coordinator never selects `quick` in v1.** | Task 23 (0.6) |
| INF-015 | 170 | Track A's study 1 (plan 1) is unchanged and does not wait for Track B | Task 12 (0.6) |
| INF-016 | 187 | Track A's four `decide-eval-*` templates serve study 1 only and are retired when study 2 has measured the quick arms (FR-A-040). | none (best Task 14, 0.455) |
| INF-017 | 189 | Any change means a rerun, not a rescore. | none (best Task 7, 0.25) |
| INF-018 | 237 | One decision per prompt. | Task 4 (0.667) |
| INF-019 | 238 | Every Decide run smoke-calls each picker id it will use, serially, at `effort: high` | Task 6 (0.778) |
| INF-020 | 239 | Seats are read-only (`Read`, `Grep`, `Glob`). | Task 4 (0.8) |
| INF-021 | 240 | Step 1 drops an ask id the coordinator has already seen, except an id whose run notes say `ledger-closed-unknown-reply` | none (best Task 27, 0.5) |
| INF-022 | 241 | Defined as a flag of the command that takes a request file instead of free text. | none (best Task 7, 0.444) |
| INF-023 | 242 | the command writes `worker_status` and `report_path` (to `result.json`) so a launched Task maps to the worker contract | Task 7 (1.0) |
| INF-024 | 243 | It never sets `CLAUDE_CODE_SUBAGENT_MODEL` or a remapping spawn hook, and it starts after the seat files are installed. | none (best Task 4, 0.364) |
| INF-025 | 244 | None required. | none (best Task 1, 0.5) |
| INF-026 | 246 | Track C's two open measurements (ask delivery time, transcript size) are plan 2 tasks that run before the tasks that depend on them | Task 21 (0.857) |
| INF-027 | 252 | Track B's run order applies to every panel configuration | Task 1 (0.667) |
| INF-028 | 274 | one-shot Task per run (option I3), no standing session (S0), no back-and-forth while a decision is made, no worker-facing agent | none (best Task 8, 0.385) |
| INF-029 | 278 | The design replaces it with controls that plan 2 must prove before any scored `decide` call: | none (best Task 12, 0.556) |
| INF-030 | 280 | the keys, the study key and the case keys are never under that HOME or the working folder. | Task 9 (0.875) |
| INF-031 | 281 | Read access to the private data root is denied by a permission rule. | Task 9 (0.625) |
| INF-032 | 282 | A model that no seat of the study uses (Track B risk 7), default `muse-spark-1.3` | Task 9 (0.75) |
| INF-033 | 283 | A failure stops the study (`DECISION NEEDED:`) | Task 12 (0.8) |
| INF-034 | 285 | The runner reads only contract sections 4 and 5 (`result.json`, `decisions[]`) | Task 7 (0.667) |
| INF-035 | 287 | Plan 2 starts with a task that verifies both and stops if either fails. | none (best Task 27, 0.5) |
| INF-036 | 311 | Treated as public: real cases and keys stay outside every checkout | none (best Task 12, 0.25) |
| INF-037 | 349 | plan 2's panel task copies and re-validates them (`superclaude review panel validate`) rather than trusting the copy | Task 9 (0.636) |
| INF-038 | 369 | it names the live (paid) runs that plan 1 left to it: LR-5 (the Phase 3 quick run, study 2) and a closing run (study 3) | none (best Task 7, 0.417) |
| INF-039 | 371 | one scaffold task registers the new subcommands; copy and validate the panel files. | none (best Task 3, 0.5) |
| INF-040 | 383 | Tasks that can run in parallel write separate files; the shared files of 3.3 have one owner each. | none (best Task 30, 0.545) |
| INF-041 | 386 | A guard added to one command must be read against every earlier task that calls that command | none (best Task 5, 0.556) |
| INF-042 | 387 | A replacement or retry path gets every check the main path has. | none (best Task 8, 0.286) |
| INF-043 | 388 | Every command entry has an owner and a test that runs the command, not only its module | Task 19 (0.667) |
| INF-044 | 389 | Live runs are named, ordered after their audits, and list the count-recount task in `Depends on:`. | none (best Task 6, 0.5) |
| INF-045 | 390 | the leak guard's matcher is defined before any task relies on it | none (best Task 9, 0.429) |
| INF-046 | 391 | Contract amendments are one task with one edit session. | Task 1 (0.833) |
| INF-047 | 159 | Handled as class D (**`standard`**; OD-3 answered "Not yet") | Task 23 (1.0) |
| INF-048 | 135 | Decide uses the engine's existing whitespace-normalising check | Task 15 (0.833) |
| INF-049 | 135 | There is no `strict` option. | none (best Task 15, 0.5) |
| INF-050 | 245 | the grader, the reader and the collector (the gate instruments) are exempt from the collision warning | Task 19 (1.0) |
| INF-051 | 291 | Plan 2 builds everything in this section that the owner has answered | Task 4 (0.667) |
| INF-052 | 158 | The worker that receives it validates that the cited evidence exists and says what is claimed | Task 24 (0.875) |
| INF-053 | 182 | wide_margin_ratio: 1.25 | Task 12 (1.0) |
| INF-054 | 183 | `reversal_time_ratio: 1.40`, `reversal_tokens_ratio: 1.40` | Task 12 (1.0) |
| INF-055 | 183 | Either one over 40 percent reverses the path for quick | Task 14 (0.667) |
| INF-056 | 199 | Every ask the coordinator classifies P, D or H starts two decision Tasks after the relay has been shown to the person | Task 27 (0.909) |
| INF-057 | 200 | A deterministic rule with no model call | Task 9 (0.75) |
| INF-058 | 201 | The shadow results are not shown to the person until the person has answered | Task 27 (1.0) |
| INF-059 | 204 | `ask_id`, `complexity`, `answer_quick`, `answer_default`, `answer_deep`, `answer_human` | Task 26 (1.0) |
| INF-060 | 206 | The phase ends when at least seven days have passed and at least 30 asks have a human answer | none (best Task 26, 0.4) |
| INF-061 | 215 | Do not wait for 531. | none (best Task 27, 0.5) |
| INF-062 | 231 | The coordinator posts the context and instructions the owner asked for on issues 989 and 1298 | none (best Task 22, 0.444) |
| INF-063 | 227 | One decisions and answers file per worktree (CSV or JSON) | Task 25 (0.714) |
| INF-064 | 384 | Items still open (G-769, A-1, A-2, SH-1 to SH-3) are separate tasks or recorded defaults | Task 27 (0.75) |

Disposition of the unmatched rows: the Tier 1 card read them against the plan. Plan-wide rules that live in the Constraints and in no task body (INF-001, 002, 004, 016, 017, 025, 029, 035, 036, 038, 039, 040, 041, 042, 044, 045) are covered in substance, since the match reads task bodies only; INF-049, INF-060, INF-061 and INF-062 are covered in substance by Tasks 15, 26 and 27; the real gaps are the re-opened-ask rule (INF-021, M09) and the missing negative check for the decider agent file (INF-011, M26).

## Grounding gaps

None written (`grounding_gaps_path: null`). Not checked in this run: whether Track B's Opus seat file can be loaded from the private HOME (M15); the entry point of the call ledger and quick runner (M03, unverified in the spec); INV-026 and INV-027 of the invariant probe (private-key folders and run folders with verbatim questions inside a checkout) against plan 1 and `.gitignore`.

## Process notes

- Calibrators saw the cards only and verified the citations they could; every claim was re-read by the merge agent and again by an independent evidence validator.
- Reviewer-1 (haiku class) labelled all 8 findings Blocking; the merge regraded six of them. Its F1 rests on the addendum text updated at 19:49 UTC, after the plan and its source snapshot were written; the plan was therefore stale against the owner's current direction when it was reviewed.
- Messaging running agents is blocked in this environment, so each debate round 2 advocate was a fresh agent that continued from its round 1 file.
- The merge agent applied the merge to `merged-output.md` itself because the caller fixes its shape; the merge-executor agent only verified it.
- Remediation route for these counts (2 Blocking, 0 label-high, 13 Medium, no regeneration run in this chain): see Wave 4R in the workflow output.
