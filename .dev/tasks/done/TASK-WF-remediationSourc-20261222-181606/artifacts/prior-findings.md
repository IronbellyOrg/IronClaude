# Reflect Report: UC-1 pre-execution review of the issue 1620 remediation plan

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.83
citations_total: 83
citations_revalidated: 81
citations_dropped: 2
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

Paths used in citations. PLAN = `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-173103/TASK-WF-remediationSourc-20261222-173103.md`. SRC = `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-173103/source.md`. MF = `.dev/troubleshoot/bug-orca-reports-live-worker-agents-20261222160825/merged-fix.md`. Every citation below is written as `<path or legend name>:<line>` and was re-Read by the evidence validator; two citations failed and were dropped (see `evidence-validation.md` in this folder, and the notes under F10 and F14).

## In plain words

Background: this review checked the plan that /sc:workflow wrote for issue 1620 (make Orca's "exited" word a claim that is checked, and give a closed worker a way to report) against its source, before any code is written. Two reviewers on different model classes audited it, debated their findings, and a third pass probed the debate for hidden assumptions.
What each answer does: Repair the plan (recommended): two Blocking findings and six Medium findings are fixed in a new plan package before /sc:implement runs. Proceed without repair: the plan would implement the contract change while the hardening review (HC5) and the revert-proof for the sweep note are left to chance, and the closeout would not tell the owner that "Orca's positive proof" now means a confirmed exit. No owner answer is needed for the repair itself.
Risks: the review result is partial, not clean: the debate agreed on 18 of 19 points but two high-severity assumptions (where the HC5 requirement lives, and how the revert log is cited) stayed open, one grade (technical reference line 704) is disputed, and the second reviewer's own report names a different model than the one it was assigned, so its findings stand only on the lines it cited.

## Summary

Verdict: FAIL for the plan as written (Tier 2, heterogeneous ensemble plus adversarial merge). Counts: 2 Blocking, 6 Medium, 7 Note (`finding_counts` in the contract). The plan covers all contract, sweep, test and docs edits that the source names, and almost every cited line number, symbol and helper name is real; it fails because it drops the source's HC5 off-path-review acceptance and the "blocked, do not re-green" verdict (F1), and because its "negative witness" is a control that passes under a detector that always says no (F4).

## Coverage and tier decision

- Parsed requirement ids: 0; inferred rows (Pass 2): 19. `coverage_pct: null`, `coverage_pct_union: 0.8947` (17 of 19 matched by the containment rule), `S_dev_density: 0.1053`, unmapped union rows INF-017 and INF-019.
- The matcher is crude (it matched INF-010, INF-013 and INF-015 by word overlap to the wrong task; the validator also found INF-006, INF-014 and INF-016 loosely placed, which does not change the count); the semantic reading is in the table note column and in findings F1 and F7.
- Tier decision (tier_decision.yaml): Tier 2 forced by the parse-density guard (`coverage_degraded: parsed-sparse`, 0 parsed against 19 inferred) and by rule 4 (3 domains: code, docs, tests). Calibrated confidence of the Tier 1 card was 0.88, which alone would have stopped at Tier 1.
- Reviewers: reviewer 1 (analyzer, sonnet class, calibrated C 0.88), reviewer 2 (qa, haiku class pinned, calibrated C 0.78; its own report names "OpenAI GPT-5", so `identity_mismatch_suspected: true`). Calibrator: opus class, disjoint from both (`calibrator_diversity: full`). Executor class not resolved (`executor_class_resolved: false`): the anti-self-confirmation guarantee is weaker than intended.
- Debate: depth standard, 2 rounds, convergence 18 of 19 points (94.7 percent), status BLOCKED_BY_INVARIANTS.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | a new WC-6 bullet "The exit check (issue 1620)" with three live signs | source.md:11 | containment Task 1 (ratio 1.0) |
| INF-002 | the S8 row (line 180) reworded to run the exit check first | source.md:11 | containment Task 1 (ratio 0.889) |
| INF-003 | one sentence in the paragraph after the ladder (not between the table rows) | source.md:11 | containment Task 2 (ratio 1.0) |
| INF-004 | a coordinator per-type bullet for a status whose subject and first body line start `[REPORT-REFUSED]` | source.md:11 | containment Task 3 (ratio 1.0) |
| INF-005 | a new WC-22 for the worker | source.md:11 | containment Task 3 (ratio 1.0) |
| INF-006 | No pinned line is edited | source.md:11 | containment Task 1 (ratio 0.667); a Constraint, not Task 1 |
| INF-007 | the items that call exited durable proof of stop or release | source.md:12 | containment Task 9 (ratio 0.857) |
| INF-008 | a display only note NOTE_EXITED_CONTRADICTED | source.md:13 | containment Task 4 (ratio 0.667) |
| INF-009 | _rule_orca_exit_proof returns None when contradicted | source.md:13 | containment Task 4 (ratio 0.75) |
| INF-010 | a new pin group for the added sentences (no existing entry edited) | source.md:14 | containment Task 2 (ratio 0.625); matcher chose Task 2, the pin group is Task 8 |
| INF-011 | At least one test goes through classify_all with a negative witness | source.md:15 | containment Task 5 (ratio 1.0) |
| INF-012 | inbox_source.parse keeps a status whose subject starts `[REPORT-REFUSED]` | source.md:16 | containment Task 7 (ratio 0.889) |
| INF-013 | tests/skills/test_worker_contract.py passes with the new pin group and no existing pin edited. | source.md:20 | containment Task 1 (ratio 0.909); matcher chose Task 1 by word overlap, the real owner is Task 8 or Task 1 acceptance |
| INF-014 | tests/sweep/test_classify.py lines 788 to 855 and tests/coord_watch/test_observation.py lines 301 to 405 pass unchanged. | source.md:21 | containment Task 4 (ratio 0.938); the test_observation range belongs to Task 6 |
| INF-015 | tests/issue_pipeline/test_brief.py passes unchanged (the worker brief is not changed). | source.md:22 | containment Task 1 (ratio 0.778); matcher chose Task 1 by word overlap, the real owner is Task 8 or Task 1 acceptance |
| INF-016 | All of tests/sweep, tests/coord_watch and tests/skills pass. | source.md:23 | containment Task 3 (ratio 0.75); the owner is Task 9 acceptance |
| INF-017 | The change is limited to the files listed under Files plus the plan package | source.md:24 | none none (ratio 0.222); unmapped: the limit is only a Constraint, no acceptance check (F7) |
| INF-018 | No new lint or type errors are introduced (make lint) and make verify-sync passes after make sync-dev. | source.md:25 | containment Task 9 (ratio 0.867); covered by Task 9 acceptance (make lint, make verify-sync); its sync-dev reason is wrong (F10) |
| INF-019 | The final review of the plan performs the off path review required by the pipeline hardening check HC5. | source.md:26 | none none (ratio 0.333); unmapped: HC5 appears nowhere in the plan (F1) |

The `source.md:N` citations in the table are SRC lines. Dropped Pass 2 rows: none (every verbatim quote matched its cited line).

## Findings

Each finding: grade, evidence (file:line), classification note. Debate ids (C-NNN) are in the merged card at `.dev/reflect/pre-remediationSourc-20261222173403/adversarial/adversarial/merged-output.md`.

### Finding F1 (Blocking): HC5 off-path review and the blocked verdict are missing from the plan
- **Location:** PLAN:112-127
- **Spec section:** SRC:26 ("The final review of the plan performs the off path review required by the pipeline hardening check HC5.") and SRC:40-42 (verdict blocked, waiver none, "Downstream stages must not re-green a blocked/advisory closure")
- **Evidence:** a grep of the plan folder for HC5 matches only source.md (re-run by the validator, same result); the plan's Task 9 acceptance (PLAN:124-127) ends with tests, lint and sync checks. Under `src/superclaude/skills`, HC5 appears only in four sc-troubleshoot-protocol files, not in sc-implement-protocol or sc-workflow-protocol.
- **Classification rationale:** a required acceptance item named by the source is absent (Blocking: required deliverable missing).
- **Repair guidance (invariant INV-001, HIGH, unresolved):** the requirement cannot be a Task or a verification-only line (`src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:22`); carry it in the `## Pipeline Hardening` block and in a Task acceptance bullet the final review can check; no installed final-review step names HC5, and the managed final review does not read `.dev/troubleshoot/` (`src/superclaude/skills/sc-implement-protocol/refs/qa.md:311`). Any appended block must stay free of checkbox and numbered lines (`src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:29`). The troubleshoot handoff may own the carry of the two verdict lines (`src/superclaude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md:103`).

### Finding F4 (Blocking): the "negative witness" is a control, and no revert-and-record step exists
- **Location:** PLAN:77, PLAN:81
- **Spec section:** SRC:15 ("At least one test goes through classify_all with a negative witness")
- **Evidence:** Task 5 names as witness the same row without the contradiction (no note); it passes with the always-false detector too, so PLAN:81 ("fails if _exit_contradicted is reverted") cannot be met by it.
- **Classification rationale:** an acceptance check that cannot do what it says (Blocking: acceptance check would change).
- **Repair guidance (invariant INV-002, HIGH, unresolved):** the positive classify_all replay is the test that fails on revert; add a "revert, run, record FAIL, restore" step ordered between Task 4 and Task 5 (PLAN:75), keep the log under the plan's own `./artifacts/` path (`src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:22`) and cite it as the HC1 witness, never on the task's `complete` line, because the final review returns issues for a failure log cited there (`src/superclaude/skills/sc-implement-protocol/refs/qa.md:311`).

### Finding F2 (Medium): the Constraint "no rule result changes" contradicts Task 4
- **Location:** PLAN:21 against PLAN:65 and PLAN:77
- **Evidence:** `_rule_orca_exit_proof` returns None for a contradicted exit (PLAN:65), so rule 2 declines STALLED (`src/superclaude/cli/sweep/classify.py:278-286`, `src/superclaude/cli/sweep/classify.py:297-298`); invisible live because `fenced_evidence` defaults to unreadable (`src/superclaude/cli/sweep/models.py:185`).
- **Remediation:** reword the Constraint to name the rule-2 exception, give the expected class, rule and notes for the declined row (after the decline the row continues through the later rules, `src/superclaude/cli/sweep/classify.py:491-502`; the validator notes the tuple there has 10 entries, so "rules 3 to 9" follows the source's own numbering), and add a test for `last_activity` later than `ctx.now` (`src/superclaude/cli/sweep/classify.py:528-529`).

### Finding F3 (Medium): the contradiction predicate ignores how the Dispatch closed
- **Location:** PLAN:65
- **Evidence:** live settled rows are "exited, succeeded and completed" (`tests/sweep/test_classify.py:846-852`) and `dispatch_ended` is `completedAt` (`src/superclaude/cli/sweep/probes.py:678`), so a record more than 60 seconds after a normal close prints "exit contradicted".
- **Remediation:** state it as a known limit or ask for a spec change that requires a failed or circuit-broken status; the predicate is defined as "true only when" in SRC:13, so an added acceptance line cannot fix it.

### Finding F5 (Medium, grade open): technical-reference line 704 is missing from Task 9
- **Location:** PLAN:122-125
- **Evidence:** `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:704` calls exited "durable proof" (also lines 890 and 948); Task 9 names five other places and its acceptance can pass with line 704 unchanged. Variant 2 grades it Blocking, variant 1 Medium (this grading note has no file:line citation and the validator could not check it); recorded Medium because no coordinator rule reads the row.
- **Remediation:** add line 704 to Task 9; make the acceptance a search for "durable proof" next to an exited verdict.

### Finding F6 (Medium): the merged fix's "verify open facts before coding" step is not carried
- **Location:** PLAN:22-35
- **Evidence:** MF:113; the plan writes signs (b) and (c) as usable (PLAN:29) with no limit fallback; the failure is safe because unreadable sources give unknown (PLAN:29).
- **Remediation:** add a pre-step to Task 1 that checks the two reads and adds a one-sentence limit when either fails; add that a missing close time gives unknown for sign (c) (line 678 of `src/superclaude/cli/sweep/probes.py` only shows a lookup that may return nothing; `parse_time` was not read by the validator).

### Finding F7 (Medium): "limited to the listed files" is only a Constraint
- **Location:** PLAN:19
- **Evidence:** SRC:24 is an acceptance line; no task has a matching acceptance check; the plan does not say the upstream report draft is already written and must not be sent (SRC:36).
- **Remediation:** add a Task 9 acceptance line that the changed files are exactly the seven listed files plus the plan package; add the not-sent Constraint.

### Finding F8 (Medium): the owner is not told that "Orca's positive proof" now means a confirmed exit
- **Location:** PLAN:41-47, PLAN:124-127
- **Evidence:** MF:73 requires telling the owner; the plan implements the narrowing in Task 2 and has no closeout statement.
- **Remediation:** state the narrowed meaning in the closeout report.

### Finding F9 (Note): docs row 1715 is left unchanged on purpose
- **Evidence:** `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1715` concerns a sibling Dispatch; the plan says so at PLAN:122; SRC:12 listed it from a draft line map. Justified exclusion, no change.

### Finding F10 (Note): the sync-dev reason in Task 9 is wrong
- **Evidence:** PLAN:122 gives a reason for running sync-dev that does not hold for a change under `src/superclaude/core`. The Makefile citation originally given for this (`Makefile:125-137`) was dropped by the validator because the range shows only the start of the sync-dev recipe; the claim is therefore unverified in this report. Say "run make verify-sync; it passes because no synced primitive changed" only after reading Makefile lines 123 to 181 (sync-dev) and 191 onward (verify-sync).

### Finding F11 (Note): line numbers shift after Task 1
- **Evidence:** Task 1 inserts a bullet after line 94 (PLAN:29); Tasks 2 and 3 cite lines 216 and 145 (PLAN:41, PLAN:53). Say "anchor by text; line numbers are pre-edit".

### Finding F12 (Note): citation and dependency of Task 7
- **Evidence:** `src/superclaude/cli/coord_watch/changes.py:66-67` and `:80` are kind constants; the announcing code is at `src/superclaude/cli/coord_watch/changes.py:309-311`; Task 7's test (PLAN:98-100) only exercises `inbox_source.parse`, which drops only two senders (`src/superclaude/cli/sweep/inbox_source.py:103-106`; the two senders are named at `:37`), so it passes before any change and does not need Task 3.

### Finding F13 (Note): WC-22's status body carries an outcome field
- **Evidence:** PLAN:53 against `src/superclaude/core/WORKER-CONTRACT.md:69` (WC-5: a status is never a completion). Drop "outcome" or mark it context only.

### Finding F14 (Note): the test scope of the final run is narrow
- **Evidence:** PLAN:127 runs four directories, and other tests read the contract file. The line first cited for this (`tests/skills/test_confirmation_channels.py:560`) was dropped by the validator: it does not read the contract (the contract path is defined at `tests/skills/test_confirmation_channels.py:22`, and where it is read was not traced). Add tests/core only after confirming which tests read the contract.

### Finding F15 (Note): repair-shape guidance from the invariant probe
- **Evidence:** repair text must be bullets or prose (`src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:29`); a plan is never edited in place (`src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:3`); the exit check, the S8 row, the `[REPORT-REFUSED]` bullet and WC-22 can each reach L5 for one Dispatch (PLAN:29, PLAN:53; WC-22 reaches L5 only through the coordinator bullet), so add one sentence that they give one report per Dispatch.

## Recommendations

### Recommendation R-001: Carry HC5 and the blocked verdict in the plan
- **File:** PLAN (Task 9 acceptance and a `## Pipeline Hardening` block)
- **Change:** add an acceptance bullet that the final review performs and records HC5, and append the block with `pipeline_hardening_verdict: blocked` and `waiver_status: none`, free of checkbox and numbered lines.
- **Verifier:** a search of the plan for `HC5` and `pipeline_hardening_verdict` finds them; the workflow gate passes.
- **Linked deviation(s):** F1
- **Priority:** P0

### Recommendation R-002: Replace the control with a real witness and record the revert
- **File:** PLAN (Task 5)
- **Change:** name the positive classify_all replay as the witness, add the revert-run-record-restore step between Task 4 and Task 5, store the log under `./artifacts/`.
- **Verifier:** the recorded log shows the replay failing with the detector reverted and passing with it restored.
- **Linked deviation(s):** F4
- **Priority:** P0

### Recommendation R-003: Repair the Constraint, the predicate limit, the docs scope and the pre-step
- **File:** PLAN (Constraints, Task 1, Task 4, Task 5, Task 9)
- **Change:** reword the Constraint (F2), state the completed-row limit (F3), add line 704 and a grep acceptance (F5), add the open-facts pre-step (F6), add the file-limit acceptance and the not-sent Constraint (F7).
- **Verifier:** re-run `/sc:reflect --mode pre` on the repaired package; no Blocking finding remains.
- **Linked deviation(s):** F2, F3, F5, F6, F7
- **Priority:** P1

### Recommendation R-004: Tell the owner about the narrowed meaning and fix the notes
- **File:** PLAN (closeout statement in Task 9) and the notes F10 to F15
- **Change:** add the closeout sentence (F8), correct the sync-dev reason once verified, mark line numbers as pre-edit, fix the changes.py citation, drop the outcome field, add tests/core once confirmed.
- **Verifier:** the repaired plan carries each sentence; the re-review reports no Medium or Blocking finding.
- **Linked deviation(s):** F8, F10, F11, F12, F13, F14, F15
- **Priority:** P2

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 83` = 0.00

## Notes on the run (telemetry)

- Panel engine `panel` (default) with template `@wonsol`, resolution at `.dev/reflect/pre-remediationSourc-20261222173403/panel/resolution.json` (2 reviewers: sonnet, haiku); `executor_class_resolved: false`; `identity_mismatch_suspected: true` for reviewer 2; `panel_fallback_reason: null`.
- Evidence validation: 83 citations counted per occurrence, 81 verified, 2 dropped (F10 Makefile range, F14 test line), no Pass 2 row dropped. Detail in `.dev/reflect/pre-remediationSourc-20261222173403/evidence-validation.md`.
- The memory files were not written to the tracked `docs/memory/reflect/` folder because the issue's allowed file list does not include it; a gitignored copy of the last pass is kept under `.superclaude/memory/reflect/`.
- No code or test was run; this is a pre-execution review.
