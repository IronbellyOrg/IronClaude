# Refactoring Plan: Merge into Base (Variant 2)

## Overview
- Base: Variant 2 (reviewer-2 card, qa persona, opus slot), `variant-2-original.md`. "V2:NN" and "V1:NN" are lines of the two variant files; "plan:NN" is a line of `.dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/TASK-WF-issueSummary-20261201-052035.md`.
- Incorporating strengths from: Variant 1 (reviewer-1 card, analyzer persona): R3, R4, the Tier 1 F2 disposition, the plan-line-87 point, and the wording of two Note dispositions.
- Deliverable of the merge: **one merged review card for the plan**, starting from the Variant 2 text.
- Authority: the judge-adjudicated final findings (3 Blocking, 9 Medium, Notes) given to the orchestrator are applied as stated; nothing is re-graded here.
- Planned changes: **24**
- Risk level: Medium overall (many row-level edits in one table; each is local, but the verdict count, the IDs and the cross-references must stay consistent).

## Target shape of the merged card

```
<provenance header>
# Merged reflect review card: plan TASK-WF-issueSummary-20261201-052035
**Verdict: FAIL.** 3 blocking findings, 9 Medium findings, 9 Notes.
## 1. Findings
| # | Grade | Finding | Consequence | Citations |
  B1-B3 (Blocking), M1-M9 (Medium), N1-N9 (Note), in that order
Plan claims I checked and found correct: (base list, unchanged)
## 2. Unmatched rows INF-006 to INF-018 (reviewer's reading)   (corrected)
## 3. Recommended action                                         (rewritten)
Not checked: ...                                                 (updated)
```

## Finding-to-change map (every judge item has a change)

| Judge item | Card ID | Grade | Change # | Source |
|---|---|---|---|---|
| B1 owner gate | B1 | Blocking (Decision) | 4 | Base F1 (V2:15); C-001, A-001; INV-019, INV-026, INV-002 |
| B2 Task 6 command without `--run` | B2 | Blocking (Decision) | 5 | Base F2 (V2:16); C-002, X-002; INV-006, INV-007, INV-027; V1:24 (plan:87 context) |
| B3 Task 6 acceptance bullet 2 | B3 | Blocking (Decision), lower end | 6 | Variant 1 R4 (V1:18); C-004; INV-028 |
| M1 Constraints line 21 / Task 4 sentence | M1 | Medium | 7 | Variant 1 R3 (V1:17); C-003; Round 2 evidence; INV-020, INV-029 |
| M2 window and day | M2 | Medium | 8 | INV-008 (orchestrator disposition) |
| M3 tests never run | M3 | Medium | 9 | Base F5 (V2:19); C-006 |
| M4 two counts with no method | M4 | Medium | 10 | Base F3 (V2:17); C-007 |
| M5 no-write check has no command | M5 | Medium | 3 (ID only) | Base F4 (V2:18); C-008 |
| M6 design doc `min(D, 50)` | M6 | Medium | 11 | Base F6 (V2:20); C-009 |
| M7 Goal "every worker" | M7 | Medium | 12 | Base F10 (V2:24); C-011; INV-014 |
| M8 group size mixes causes | M8 | Medium | 13 | INV-009 |
| M9 bullet 1 accepts empty columns | M9 | Medium | 14 | INV-017 |
| C-005 Task 3 JSON test unnamed | N1 | Note | 15 | Base F7 (V2:21) + Variant 1 F2 disposition (V1:25); INV-025 |
| C-010 who runs the live sweep | N2 | Note | 16 | Base F9 (V2:23); E-7 |
| C-012 empty first table (F8) | N3 | Note | 17 | Base F8 (V2:22) + Variant 1 F4 disposition (V1:27); INV-016 |
| C-013 default-branch baseline | N4 | Note | 18 | Base F13 (V2:27) + Variant 1 F5 disposition (V1:28) |
| INV-023 explanation-line wording | N5 | Note | 19 | INV-023 |
| F11 matrix-row nit | N6 | Note | 3 (ID only) | Base F11 (V2:25) |
| F12 matrix-row nit | N7 | Note | 20 | Base F12 (V2:26) |
| `--root` disclosure | N8 | Note | 21 | Split out of base F2; C-002 sub-point; INV-010 |
| (base F14, not in the judge list) | N9 | Note | 3 (ID only) | Base F14 (V2:28): uncontested by both advocates (debate-transcript.md:35); kept as base content. Strike it and set Notes to 8 if the judge's list is meant to be exhaustive. |

## Planned Changes

### Change 1: Provenance header and title (base, restructure)
- **Source**: Base V2:1-7.
- **Target**: Base header and H1 (restructure).
- **Rationale**: The merged card is no longer a verbatim reviewer reply; V2:7 says "verbatim reviewer reply". Provenance must name both cards.
- **Integration point**: Replace V2:1-7 with a provenance block (`<!-- Provenance: /sc:adversarial merge -->`, `<!-- Base: Variant 2 (reviewer-2, qa) -->`, `<!-- Incorporates: Variant 1 (reviewer-1, analyzer) R3, R4, F2/F4/F5 dispositions -->`) and the H1 `# Merged reflect review card: plan TASK-WF-issueSummary-20261201-052035`. Keep the two personas and model slots as provenance lines, not as a single persona.
- **Risk**: Low. Metadata only.

### Change 2: Verdict line (base, replace)
- **Source**: Judge list.
- **Target**: V2:9 (replace).
- **Rationale**: Counts must match the rows: 3 Blocking, 9 Medium, 9 Notes (C-005, C-010, C-012, C-013, INV-023, F11, F12, `--root`, F14).
- **Integration point**: `**Verdict: FAIL.** 3 blocking findings, 9 Medium findings, 9 Notes.` (8 Notes if F14 is struck; see the map.)
- **Risk**: Low, but it must be re-checked after every other change (the base's IC of 1.000 rests on this line matching the rows).

### Change 3: Findings table order and IDs (base, restructure)
- **Source**: Base V2:13-28; judge list order.
- **Target**: Section 1 table (restructure).
- **Rationale**: The judge list numbers the findings B1-B3, M1-M9 and Notes; ordering by grade makes the verdict count checkable. Keep the base's five columns and one grade per row (base strength; S-001 and X-001 won by Variant 2 at 80% and 85%).
- **Integration point**: Re-ID and reorder rows as in the map. Rows carried with their text unchanged except the ID: M5 (was F4), N6 (was F11), N9 (was F14). Do **not** add a Category column or a separate severity column (see "Changes NOT being made"). Update every in-text F-number cross-reference to the new IDs (V2:26 "feeds F1", "feeds F2"; V2:42 "(F13)", "(F9)", "(F6)", "(F1)", "(F2)"; V2:46, V2:48).
- **Risk**: Medium. Stale cross-references are the main failure; rollback is the base order.

### Change 4: B1, owner gate (base F1, replace)
- **Source**: Base F1 (V2:15); debate C-001 and A-001 (debate-transcript.md:162-166, :259-262, :409, :427); INV-019, INV-026, INV-002 (invariant-probe.md:10, :27, :34, :56-57).
- **Target**: Row B1 (replace F1's text).
- **Rationale**: Judge B1. Both advocates graded it Blocking; the fault-finder showed the base fix stops at Task 2 and leaves Tasks 3, 4 and 6 and the decision record undefined.
- **Integration point**:
  - Grade: `Blocking (Decision). Affects starting Tasks 2, 3, 4 and Task 6's group-size column.`
  - Finding: keep the source quotes from source.md line 11 ("needs an explicit decision rather than an assumption") and line 13 ("if retained"), and the analysis "before implementing anything" (analyze-sweep.md:50) with :89 (resolve the wording decision before wording changes). Keep "Task 1 records the choice as UNRESOLVED (plan:30), but Task 2 depends only on Task 1 existing (plan:40)". Add: Tasks 3 and 4 depend on Task 2 (plan:51, :62) and Task 6 depends on Task 2 and asks for the size of the new group (plan:85, :87), so the plan has no path when the wording is not retained. Add: Task 1's acceptance (plan:34) pins a line starting `Decision (unresolved, owner to confirm):` and no step says where the confirmed decision is written, so after the gate the record still reads "unresolved" or Task 1's acceptance breaks. Keep, as a supporting reason only, that `analyze-sweep.md:48` says an unread finished result should be "not lumped into the unknown class" while Task 3 keeps `class` = `could not determine` (plan:53), so the chosen layout may not meet the wording: a reason for the gate, not a separate finding.
  - Remove: the source.md line 26 quotation and citation (withdrawn by both advocates as support, debate-transcript.md:166, :259); the sentences "The matrix marks INF-002 (Task 2) and INF-005 (Task 1) as matched only because the words overlap" and "INF-002 and INF-005 are not really covered" (withdrawn as speculative, debate-transcript.md:91, :274); "The JSON class and the summary counts still lump these rows together" may stay only as part of the supporting reason above.
  - Consequence/fix: "Tasks 2 to 4 can ship a layout the owner rejects, and Task 6 can demand a column that does not exist. Fix: Task 2 starts only after the owner confirms in chat; the agent records the confirmed decision (name the place, e.g. a `Decision (confirmed by the owner in chat on <date>):` line in Task 1's output) and Task 1's acceptance accepts that line; add a 'wording not retained' branch that says what happens to Tasks 3 and 4 (skipped, or replaced) and drops Task 6's group-size column."
  - Citations: `source.md:11, :13; plan:30, :34, :40, :51, :62, :85, :87; analyze-sweep.md:48, :50, :89`.
- **Risk**: Medium. The fix text is longer; it must not reintroduce line 26.

### Change 5: B2, Task 6 command without `--run` (base F2, replace)
- **Source**: Base F2 (V2:16); C-002, X-002 (debate-transcript.md:137, :264, :410, :424); INV-006, INV-007, INV-027 (invariant-probe.md:14-15, :35, :54, :58); Variant 1 R2/F1 disposition point on plan:87 (V1:24).
- **Target**: Row B2 (replace F2's text).
- **Rationale**: Judge B2. The `--run` omission alone carries the Blocking grade (both advocates). The fault-finder showed `--run` by itself is not enough: an unlisted Run still gives a published, exit-0 report, and "the largest available Run" has no selection method.
- **Integration point**:
  - Grade: `Blocking (Decision), broken plan check. Affects the Task 6 live run.`
  - Finding: keep "The command `uv run superclaude sweep run` has no `--run`. Without it, `commands.py` uses the Run bound to the terminal, or the Run ledger, which can hold several Runs. So the command cannot target `run_93bfa00cae2b` or 'the largest available Run'." Keep the singular "names the Run id" point (true of the plan as written). Add V1's context: plan:87 allows a non-original Run labelled unmatched, but that label only discloses a mismatch after the fact and cannot make an untargeted command select the Run (X-002). Add: a Run Orca does not list still yields a published report and exit 0, with the `worker-list` source row reading `unscanned` (probes.py:1325-1335; commands.py:283-292), so a wrong or dead Run looks like a successful measurement. Add: the plan names no way to find "the largest available Run"; `--run` takes ids only (commands.py:224-227).
  - Remove: "`--root` also defaults to this worktree, not the main checkout the baseline used, and the root decides which transcript folders are read" (the second half was withdrawn as overstated, debate-transcript.md:255, :273); the root point moves to N8.
  - Consequence/fix: "The live comparison can measure the wrong Run, several Runs, or a Run Orca no longer lists, and still look successful. Fix: pass `--run <id>`; say how the Run is chosen (the original if Orca lists it; otherwise how 'largest' is found, e.g. from an Orca Run listing); require the chosen Run's `worker-list` source row to read `read` before any count is tabled, else write the `blocked:` outcome."
  - Citations: `plan:87, :91; commands.py:222-227, :266-280, :283-292; probes.py:1325-1335; source.md:23; baseline 20261117-065633-sweep.md:2`. Move `probes.py:1544, :1701-1702` to N8.
- **Risk**: Medium. Overlaps M9 and N8; keep each point in one row and cross-reference.

### Change 6: B3, Task 6 acceptance bullet 2 (from Variant 1 R4, insert)
- **Source**: Variant 1 R4 (V1:18, Deviations table).
- **Target**: New row B3 (insert after B2).
- **Rationale**: Judge B3: Blocking (Decision), lower end. U-002 (Medium value), unique to Variant 1. The V2 advocate showed the "recovery path" is a halt: a dispute ends in `E-HALT-QA` (retry.md:72, :107). INV-028 shows the conditional bullet resolves it.
- **Integration point**:
  - Finding: "Task 6 allows a blocked outcome: the body says write the file with outcome `blocked` and the reason (plan:87), and bullet 1 accepts 'a single `blocked:` line with the reason' (plan:90). Bullet 2 (plan:91) still requires, with no exception, that the file names the Run id, the sweep report path and the date. A correctly blocked file cannot meet it: if no sweep ran there is no report path."
  - Consequence/fix: "A literal reviewer rejects a correctly blocked outcome; the retry path ends in `E-HALT-QA` (retry.md:107), or the worker is pushed to invent a Run id or report path, which the plan forbids ('do not substitute invented numbers'). Fix: make bullet 2 conditional on a live sweep having run."
  - Grade cell must record the split in one line: `Blocking (Decision), lower end. Debate split: Variant 1 advocate Medium (retry and ruling path); Variant 2 advocate and fault-finder Blocking (that path is a halt).` One grade per row; the split is text, not a second grade column.
  - Citations: `plan:87, :90, :91; sc-implement-protocol refs/retry.md:72, :107`.
- **Risk**: Low. Additive; the only coupling is Change 2's count.

### Change 7: M1, Constraints line 21 and Task 4 sentence (from Variant 1 R3, insert)
- **Source**: Variant 1 R3 (V1:17) plus Round 2 evidence (debate-transcript.md:114, :180, :205-229, :320-321).
- **Target**: New row M1 (insert first among the Medium rows).
- **Rationale**: Judge M1. C-003 won by Variant 1 at 85%, graded Medium by both advocates. The base's checked-claims list never tested plan line 21 (debate-transcript.md:61, :86).
- **Integration point**:
  - Finding: "Constraints (plan:21) says a settled worker without a parsed contract 'stays classed could not determine and is never reported as finished'; Task 4 (plan:64) puts the same claim into `sweep.md`. Both are false for guard-refused workers: they settle with outcome `failed` (`classify.py:99`; WORKER-CONTRACT.md:275), have no contract, and `_rule_finished` returns finished on a `guard refused:` first line (`classify.py:273-279`), pinned by `test_classify.py:627-635` and `test_report.py:1310-1313`. The Task 2 and Task 3 group logic is correct, because the missing-contract note is set only at `classify.py:342`, so a guard-refused row never joins the group."
  - Consequence/fix: "A false sentence goes into an installed command file and reaches every Task reviewer as a global constraint. Fix: restrict both sentences to rows in the new group (or add 'except a guard refusal'). No task, test or acceptance check changes."
  - Citations: `plan:21, :64; classify.py:99, :273-279, :342; test_classify.py:627-635; test_report.py:1310-1313; WORKER-CONTRACT.md:275`.
  - Do not carry V1's "Blocking (Decision)", "HIGH", or "Drift" for this row.
- **Risk**: Low. Additive.

### Change 8: M2, window and day (from INV-008, insert)
- **Source**: INV-008 (invariant-probe.md:16, :55).
- **Target**: New row M2.
- **Rationale**: Judge M2. Verified by the orchestrator: `DEFAULT_WINDOW = "6h"` (commands.py:27); the baseline was a 6h window on 2026-11-17 (analyze-sweep.md:27).
- **Integration point**:
  - Finding: "Task 6 treats the comparison as like-for-like if the Run id matches. Transcript rows are sessions in the activity window (sweep.md:14), the default window is 6h (commands.py:27), and the baseline was taken on 2026-11-17. A run on another day reads a different transcript population, so the transcript-derived rows and the total cannot match the baseline even for the original Run. Only the Orca-row counts are comparable."
  - Consequence/fix: "The comparison can present unmatched transcript counts as matched. Fix: Task 6 says only the Orca-row counts compare with the baseline; it may pass `--window` and must print the window used."
  - Citations: `commands.py:27; sweep.md:14; classify.py:929; analyze-sweep.md:27; plan:87`.
- **Risk**: Low. Additive.

### Change 9: M3, tests never run (base F5, replace)
- **Source**: Base F5 (V2:19); C-006; citation re-check (debate-transcript.md:296).
- **Target**: Row M3.
- **Rationale**: Judge M3 and the correction of the base's cited-line slip.
- **Integration point**: Keep the finding (no task runs `tests/sweep/test_readonly.py` or the whole `tests/sweep/` suite; Task 4 does not run `tests/commands/test_sweep_command.py`). Replace "since those tests check that sentences are present (test_sweep_command.py:162-168, :523-532)" with: "`test_sweep_command.py:162-168` pin the no-`src/superclaude/`-path rule and the no-forbidden-advice rule; `:523-532` pin the two exact sentences. The new sentence collides with none of them (INV-024), but nothing runs them." Drop "(this agrees with T1 F3)" or define it ("Tier 1 finding F3"). Fix: add `uv run pytest tests/commands/test_sweep_command.py` to Task 4's acceptance and `uv run pytest tests/sweep/` (including `test_readonly.py`) to the final validation.
- **Risk**: Low.

### Change 10: M4, two counts with no method (base F3, replace)
- **Source**: Base F3 (V2:17); C-007; V2 advocate sycophancy item 4 (debate-transcript.md:310).
- **Target**: Row M4.
- **Rationale**: Judge M4. The base row states no fix; the debate showed a method exists.
- **Integration point**: Keep the finding text. Add to the consequence: "Fix: name the method, e.g. the read-only parser `analyze-sweep.md:27-37` used on the baseline, or drop the two rows from the comparison."
- **Risk**: Low.

### Change 11: M6, design doc still says `min(D, 50)` (base F6, replace)
- **Source**: Base F6 (V2:20); C-009; citation re-check (debate-transcript.md:287); E-6.
- **Target**: Row M6.
- **Rationale**: Judge M6 and the line-number correction.
- **Integration point**: Replace "`docs/designs/orchestrator-mode.md:304` and `:343` still say `worker-show min(D, 50)` and 'one page each'" with "`docs/designs/orchestrator-mode.md:304` and `:343` still say `min(D, 50)`, and `:300` says 'one page each'". Keep the fix ("narrow the Goal, or add the design doc; plan:19 excludes docs/, so narrowing the Goal is the smaller fix"). Citations: `plan:15, :19, :77; probes.py:1317; orchestrator-mode.md:300, :304, :343`.
- **Risk**: Low.

### Change 12: M7, Goal says "every worker it could not read a contract for" (base F10, replace)
- **Source**: Base F10 (V2:24); C-011 (debate-transcript.md:419); INV-014 (invariant-probe.md:22).
- **Target**: Row M7.
- **Rationale**: Judge M7. The INV-014 reading adds a second excluded population.
- **Integration point**: Keep "The note is only set by `_rule_fallback` for a settled Orca row with no contract. Rows forced to unknown after another rule matched keep their own notes and do not join the group." Add: "Workers whose show was skipped have `outcome` None (probes.py:555-571), so they are never settled (classify.py:114-115) and never carry the note." Fix: "Narrow the Goal to settled workers whose show was read and that reached the fallback rule."
- **Risk**: Low.

### Change 13: M8, group size mixes causes (from INV-009, insert)
- **Source**: INV-009 (invariant-probe.md:17).
- **Target**: New row M8.
- **Rationale**: Judge M8.
- **Integration point**: Finding: "Task 6 reports the size of the new group as the effect of this change. On the original Run, that number also contains contracts lost when worktrees were removed (194 accepted as lost on issue 766; analyze-sweep.md:48, :56) and the effect of PRs 945 and 948. The plan asks for no split." Fix: "Task 6 says the group size is not the effect of this grouping alone, and names the other causes." Citations: `analyze-sweep.md:48, :56; plan:87`.
- **Risk**: Low.

### Change 14: M9, bullet 1 accepts empty columns (from INV-017, insert)
- **Source**: INV-017 (invariant-probe.md:25).
- **Target**: New row M9.
- **Rationale**: Judge M9.
- **Integration point**: Finding: "Acceptance bullet 1 (plan:90) checks only that the columns exist. A Run with zero workers, or one whose worker list was refused, gives an empty group and empty Orca counts that pass." Fix: "Bullet 1 requires the `worker-list` source row to read `read` (the same check as B2's fix), else the blocked outcome." Cross-reference B2 rather than repeating its evidence. Citations: `plan:90; probes.py:1325-1335`.
- **Risk**: Low; overlap with B2 handled by the cross-reference.

### Change 15: N1, Task 3 "existing JSON test" unnamed (base F7 regraded, with Variant 1 F2 disposition)
- **Source**: Base F7 (V2:21); Variant 1 F2 disposition (V1:25); C-005 (won by Variant 1, 80%); INV-025.
- **Target**: Row N1 (replace).
- **Rationale**: Judge Note (C-005); the base's correction list makes F7 a Note.
- **Integration point**: Grade `Note`. Replace the [INFERRED] guess with V1's evidence: "A suitable test exists: `test_cli_contract.py:1021-1037` uses `_captured_world`, which loads captured worker-show replies (`:816-834`) and writes no contract; the first captured worker is settled and succeeded (`fixtures/captured-worker-show-1.json:125-133`). Its assertion is only `any(r["notes"] ...)` (`:1032`), so no row with the note is pinned." Consequence: "Task 3 should name the test and assert the note on a named row; not run." Keep "not run" honesty.
- **Risk**: Low.

### Change 16: N2, who runs the live sweep (base F9 regraded)
- **Source**: Base F9 (V2:23); C-010 (Variant 1, 75%); E-7.
- **Target**: Row N2 (replace).
- **Rationale**: Judge Note.
- **Integration point**: Grade `Note`. Add: "Task 6 runs the CLI `uv run superclaude sweep run`, not the `/sc:sweep` slash command that WORKER-CONTRACT.md:23 keeps from workers, and plan:87 requires owner authorization." Consequence: "Say who runs Task 6." Remove [INFERRED].
- **Risk**: Low.

### Change 17: N3, empty first table (base F8 regraded, with Variant 1 F4 disposition)
- **Source**: Base F8 (V2:22); Variant 1 F4 disposition (V1:27); C-012 (Variant 1, 75%); INV-016.
- **Target**: Row N3 (replace).
- **Rationale**: Judge Note.
- **Integration point**: Grade `Note`. Keep the question. Add: "`report.py:331-333` prints `NO_RECORDS` only when the whole section is empty; either an empty first table or omitting it satisfies grouping." Consequence: "State one behaviour for repeatable output."
- **Risk**: Low.

### Change 18: N4, default-branch baseline (base F13, light edit)
- **Source**: Base F13 (V2:27); Variant 1 F5 disposition (V1:28); C-013.
- **Target**: Row N4.
- **Rationale**: Judge Note C-013 ("default-branch baseline unstated though source.md:11,34 states it").
- **Integration point**: Keep the text; append "The source already states the baseline (source.md:11, :34); the plan does not repeat it." Remove the "git status at session start" citation if the merged card is read outside that session, or keep it labelled as session evidence.
- **Risk**: Low.

### Change 19: N5, explanation-line wording not tested (from INV-023, insert)
- **Source**: INV-023 (invariant-probe.md:31).
- **Target**: New row N5.
- **Rationale**: Judge Note.
- **Integration point**: "The existing test forbids 'admitted' and 'accepted' in a rendered report, but its input has no settled no-contract row (`test_report.py:457-472`, `:1310-1319`), so it would not catch either word in the new explanation line (plan:42). Task 3's tests do not check that line's wording." Consequence: "Add the new row to that test's input, or assert the line's text."
- **Risk**: Low.

### Change 20: N7, requirement spans missing from the matrix (base F12, replace)
- **Source**: Base F12 (V2:26); A-001 correction (debate-transcript.md:166, :259).
- **Target**: Row N7.
- **Rationale**: Judge Note (F12 matrix nit). Line 26 no longer feeds B1, so the base's "feeds F1" is wrong after Change 4.
- **Integration point**: Replace "(source.md:26; feeds F1)" with "(source.md:26; met: no Task edits `test_classify.py`, and Task 3 requires it to pass unchanged, plan:58)". Replace "feeds F2" with "feeds B2".
- **Risk**: Low.

### Change 21: N8, `--root` disclosure (split from base F2, insert)
- **Source**: Base F2 (V2:16, :46); C-002 sub-point (V1 advocate "Medium-at-most", V2 advocate Note; judge: Note); INV-010; debate-transcript.md:126-135, :251-257.
- **Target**: New row N8.
- **Rationale**: Judge Note ("disclose it or pin it"). Corrects the base's claim that `--root /home/coder/workspaces/IronClaude` is required.
- **Integration point**: "`--root` defaults to the checkout found from the current folder (commands.py:235-238). The baseline root was `/home/coder/workspaces/IronClaude` (baseline header lines 2 and 4). The root adds one scanned path to a list of 18 (probes.py:1543-1545, :1701-1702), and the report is kept under `<root>/.dev/sweeps/` (commands.py:99-123), so a pinned main-checkout root writes into another checkout." Consequence: "Disclose the root used in the comparison file, or pin it; neither is required for B2."
- **Risk**: Low.

### Change 22: Section 2, matrix reading (base, replace)
- **Source**: Base V2:42; C-014 (Variant 2, 70%); withdrawal at debate-transcript.md:274.
- **Target**: Section 2 paragraph (replace sentences, keep the per-INF readings).
- **Rationale**: The base's matrix reading is a preserved strength, but two sentences no longer hold.
- **Integration point**: Update IDs (F13 to N4, F9 to N2, F6 to M6, F2 to B2). Replace "its INF-002 and INF-005 matches do not hold (F1)" with "this card does not re-test the Tier 1 matrix's INF-002 and INF-005 matches; the matrix is not in the plan file". Replace "Its view that the missing `--run` needs only a one-line fix is right on substance, but that defect blocks" with "The missing `--run` is more than a one-line fix: B2 also needs the Run-choice rule and the `read` check".
- **Risk**: Low.

### Change 23: Section 3, recommended action (base, replace)
- **Source**: Base V2:46; judge list; scoring gap (Risk Coverage 2: the base gave no fix for several Medium rows).
- **Target**: Section 3 (replace).
- **Rationale**: The base action names a `--root` the debate withdrew and leaves Medium fixes optional without stating them.
- **Integration point**: "Before execution fix the three Blocking findings: B1 (owner gate before Task 2, a 'wording not retained' branch covering Tasks 3, 4 and Task 6's group-size column, and a named place for the confirmed decision with Task 1's acceptance adjusted); B2 (`--run <id>`, a stated Run-choice rule, and a `read` check on the `worker-list` source row before any count is tabled); B3 (make acceptance bullet 2 conditional on a live sweep having run). Fix M1 to M9 in the same pass; each row states its fix. Notes are optional." No `--root` in the command.
- **Risk**: Low.

### Change 24: "Not checked" line (base, replace)
- **Source**: Base V2:48; Variant 1 V1:40; E-5.
- **Target**: Closing line (replace).
- **Rationale**: The fixture state is now evidenced (Change 15); the run limits must stay disclosed.
- **Integration point**: "Not checked: whether the captured fixture world produces a row with the no-contract note when the test runs (N1); which Run the Orca terminal is bound to; whether `run_93bfa00cae2b` is still listed by Orca. No tests, live sweeps or writes were run."
- **Risk**: Low.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach (or rejected option) | Rationale for Not Making It |
|------------|----------------------------------------|----------------------------|
| S-001, X-004 | Variant 1's Category column ("Drift" on every row) | Judge: do not carry. V1 advocate conceded the label/column mismatch and that R3 is "a plan contradiction, not ... regressed" (debate-transcript.md:42, :120). This is a pre-execution plan review; the post-execution deviation taxonomy does not fit. |
| S-001, X-001 | Variant 1's separate MEDIUM/HIGH severity column | Judge: one grade per row. S-001 won by Variant 2 (80%); X-001 (85%): the MEDIUM column on Blocking rows is wrong. |
| X-003 | Variant 1's adherence summary calling Tasks 3, 4, 5 "fully adherent" | Judge: do not carry. Conceded self-contradiction with R3 on plan line 64 (debate-transcript.md:40, :120). M1 shows Task 4 is not adherent. |
| S-002 | Variant 1's full "Disposition of Tier 1 findings F1-F9" section | S-002 unresolved (50%, not debated in Round 2). The dispositions the debate verified are absorbed into rows instead: F2 into N1, F3 into M3, F4 into N3, F5 into N4, F9 into M1 and M7. |
| C-003 | R3 graded Blocking (Decision) / HIGH | Both advocates graded Medium (debate-transcript.md:190, :330); scoring matrix C-003 Medium at 85%. |
| C-001, X-001 | R1's "Blocking (Missing)" label | Both classes fit (debate-transcript.md:116); the base's Decision label and fix text won C-001 (90%). No grade change. |
| C-001, A-001 | Citing source.md line 26 as support for the owner gate | Withdrawn by both advocates; it binds no Task (debate-transcript.md:166, :259, :307). |
| C-001, C-014 | Base claim that INF-002 and INF-005 are "not really covered" | Withdrawn as speculative; the matrix is not in the plan file (debate-transcript.md:91, :274). |
| C-002 | Base fix `--root /home/coder/workspaces/IronClaude` as required | Withdrawn by the V2 advocate (debate-transcript.md:257, :273, :301); the root is a Note (N8). |
| C-002 | Base claim that "the root decides which transcript folders are read" | Withdrawn as overstated: the root adds one path of 18 (debate-transcript.md:255). |
| C-002 | Variant 1 advocate's "the root is the stale Coordinator checkout" | Withdrawn by its author (debate-transcript.md:126-129, :176); never in either card. |
| C-002 | Raising the `--root` point to Medium ("Medium-at-most", V1 advocate) | Judge: Note. The V2 advocate's Note grade was adopted (scoring matrix C-002). |
| X-002 | Treating plan line 87's "not the original" label as mitigating the missing `--run` | Both advocates finally reject it (debate-transcript.md:137, :264; X-002 90%). Kept only as context in B2. |
| C-004 | R4 graded Medium (V1 advocate, Round 2) | Judge: Blocking (Decision), lower end. The "recovery path" ends in `E-HALT-QA` (retry.md:107); the fault-finder sides with Blocking. The Medium view is recorded in B3 as the debate split, not as a grade. |
| C-005, C-010, C-012 | Keeping base F7, F9, F8 at Medium | V2 advocate conceded F7 and F9 to Note and lowered F8 (debate-transcript.md:87-88, :270-271, :277); scoring matrix Notes. |
| C-009 | Raising the stale design doc to Blocking | V2 advocate's sycophancy check kept it Medium: nothing else rests on the design doc (debate-transcript.md:312). |
| INV-003 | Adding a second owner gate before Task 6 | ADDRESSED: the blocked branch handles a missing authorization once bullet 2 is conditional (B3). |
| INV-018 | Removing B2's "names the Run id (singular)" point | It is true of the plan as written; it only goes away once the `--run` fix is applied. |
| INV-012, INV-013 | Correcting the debate denominator or the 21-of-24 count in the card | These concern the debate artifacts, not the plan; they do not belong in a plan review card. |
| A-005 | Changing F12 (N7) because of the unresolved A-005 split | A-005 unresolved (55%); N7 stays a Note on the judge's list, and its corrected line-26 span is met by plan:58 regardless. |
| (base F14) | Striking F14 | Not in the judge list but uncontested (debate-transcript.md:35); kept as N9 and flagged in the map. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | Provenance wrong or claims "verbatim" | Revert to base V2:1-7 and add provenance comments only |
| 2 | Low | Verdict count disagrees with rows (new IC defect) | Recount rows after all changes |
| 3 | Medium | Stale F-number cross-references in Sections 2 and 3 | Revert to base order and IDs; apply row edits in place |
| 4 | Medium | Gate fix still stops at Task 2, or line 26 reappears | Revert to base F1 text minus line 26 and INF claims |
| 5 | Medium | Overlap with M9 and N8 duplicated or lost | Revert to base F2 minus the `--root` sentences |
| 6 | Low | Split recorded as a second grade | Keep one grade; move split text to the finding cell |
| 7 | Low | V1's HIGH/Drift carried in | Remove the row's extra labels |
| 8, 13, 14 | Low | Additive rows duplicate B2 evidence | Replace duplicated evidence with a cross-reference |
| 9-12 | Low | Line-number fixes misapplied | Revert to base row text |
| 15-21 | Low | Regraded rows keep Medium labels or [INFERRED] tags | Re-apply the Note grade |
| 22-24 | Low | Withdrawn claims survive in prose | Re-run the withdrawn-claims check below |

Post-merge checks for the merge-executor:
- No `--root /home/coder/workspaces/IronClaude` as a required fix; no "the root decides which transcript folders are read"; no "INF-002 and INF-005 are not really covered"; no `source.md:26` cited for B1.
- `test_sweep_command.py:162-168` is described as the no-path and no-forbidden-advice pins; "one page each" is cited at `orchestrator-mode.md:300`.
- No Category column, no second severity column, no adherence summary calling Task 4 adherent.
- Verdict counts equal the rows: 3 Blocking, 9 Medium, 9 Notes (8 if N9 is struck).

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-01 (date only; no clock was read)
