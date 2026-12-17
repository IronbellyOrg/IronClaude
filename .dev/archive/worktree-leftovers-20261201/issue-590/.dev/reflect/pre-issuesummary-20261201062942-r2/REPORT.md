# Reflect report: pre-execution review of plan TASK-WF-issueSummary-20261201-052035 (redo, Tier 2)

```yaml
contract_version: 1.9.0
status: partial            # reasons: BLOCKED_BY_INVARIANTS (5 HIGH invariants carried into the findings, not debated further); evidence-validator drops, if any, are recorded below
mode: pre
tier_reached: 2
confidence_calibrated: 0.77   # Wave 1D calibration of the Tier 1 card; reviewer cards calibrated 0.79 and 0.86
citations_total: 172
citations_revalidated: 172
citations_dropped: 4
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

This report replaces the earlier Tier 1 review at `.dev/reflect/pre-issuesummary-20261201052312/REPORT.md` (kept on disk). Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md`. Tasklist: `.dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/TASK-WF-issueSummary-20261201-052035.md`.

## Run summary

- Verdict: **FAIL** (3 Blocking, 9 Medium, 10 Note). finding_counts: blocking 3, label_high 0, medium 9, note 10.
- Tier 2 ran: two reviewers (reviewer-1 analyzer on the haiku slot claude-gw-tier2, reviewer-2 qa on the opus slot claude-gw-tier1a); the executor's own class (sonnet slot claude-gw-tier1b) was removed from the rotation; the blind calibrator ran on the sonnet slot, the only class disjoint from the reviewers (it is also the executor's class: `executor_calibrator_class_collision`). Adversarial merge: advocates on the sonnet slot, fault-finder and judges on the opus slot, merge-executor on the opus slot.
- Tier decision: rule 5 (S_dev_density 0.6111 above 0.20) and the parse-density pre-filter (0 parsed IDs, 18 inferred rows) forced Tier 2. Artifact: `artifacts/tier_decision.yaml`.
- Convergence: 87.5 percent (21 of 24 promoted points), status BLOCKED_BY_INVARIANTS, so the adversarial status is partial. Details: `adversarial/adversarial/debate-transcript.md`, `adversarial/adversarial/invariant-probe.md`.
- Model identity is unverified: reviewer-1's self-report said "OpenAI model; exact runtime model identifier is not exposed"; reviewer-2's said claude-gw-tier1a[1m].
- Codegraph: fresh index (version 1.6.2, edges 188115 after the session-start build finished); lookups used for report.py outline, `_could_not_determine` callers (none: it is referenced through SECTIONS), `NOTE_NO_CONTRACT` impact, commands.py and `_settled`.

## Merged review (adversarial merge of reviewer-1 and reviewer-2)


# Merged review card (pre-execution review of plan TASK-WF-issueSummary-20261201-052035)

### Verdict

**FAIL.** 3 Blocking findings, 9 Medium findings, 10 Notes.

The plan reviewed is `.dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/TASK-WF-issueSummary-20261201-052035.md` ("plan:NN" below is a line of it; "source.md" is the `source.md` in the same folder).

### Findings

| Grade | ID | Finding | Consequence | Citations | Source |
|---|---|---|---|---|---|
| **Blocking (Decision)**. Affects starting Tasks 2, 3, 4 and Task 6's group-size column. | B1 | The source makes the unread-result wording depend on an owner decision. It says the requirement "needs an explicit decision rather than an assumption" and budgets the wording work only "if retained". The source's own analysis says to reconcile with the owner "before implementing anything" (analyze-sweep.md:50) and to resolve the wording decision before wording changes (:89). Task 1 records the choice as UNRESOLVED (plan:30), but Task 2 depends only on Task 1 existing (plan:40), not on the owner's answer. So the plan builds its own choice before the owner decides. Tasks 3 and 4 depend on Task 2 (plan:51, :62) and Task 6 depends on Task 2 and asks for the size of the new group (plan:85, :87), so the plan has no path when the wording is not retained. Task 1's acceptance (plan:34) pins a line starting `Decision (unresolved, owner to confirm):` and no step says where the confirmed decision is written, so after the gate the record still reads "unresolved" or Task 1's acceptance breaks. Supporting reason for the gate, not a separate finding: the analysis says an unread finished result should be "not lumped into the unknown class" (analyze-sweep.md:48), while Task 3 keeps `class` = `could not determine` (plan:53) and the JSON class and the summary counts still lump these rows together, so the chosen layout may not meet that wording. | Tasks 2 to 4 can ship a layout the owner rejects, and Task 6 can demand a column that does not exist. Fix: Task 2 starts only after the owner confirms in chat; the agent records the confirmed decision (name the place, e.g. a `Decision (confirmed by the owner in chat on <date>):` line in Task 1's output) and Task 1's acceptance accepts that line; add a "wording not retained" branch that says what happens to Tasks 3 and 4 (skipped, or replaced) and drops Task 6's group-size column. | source.md:11, :13; plan:30, :34, :40, :51, :53, :62, :85, :87; .dev/issues/590/analysis/analyze-sweep.md:48, :50, :89 | Base F1 (V2:15), modified per Change 4; INV-019, INV-026, INV-002 |
| **Blocking (Decision)**, broken plan check. Affects the Task 6 live run. | B2 | The command `uv run superclaude sweep run` has no `--run`. Without it, `commands.py` uses the Run bound to the terminal, or the Run ledger, which can hold several Runs. So the command cannot target `run_93bfa00cae2b` or "the largest available Run" as the task itself requires. The baseline was a single explicit Run. The acceptance check "names the Run id" (singular) can fail when the ledger supplies several Runs. "Says whether the Run is the original" passes even when an unmatched comparison was avoidable: plan:87 allows a non-original Run labelled unmatched, but that label only discloses a mismatch after the fact and cannot make an untargeted command select the Run. A Run Orca does not list still yields a published report and exit 0, with the `worker-list` source row reading `unscanned`, so a wrong or dead Run looks like a successful measurement. The plan names no way to find "the largest available Run"; `--run` takes ids only (commands.py:224-227). The `--root` point is N8; the empty-column case is M9. | The live comparison can measure the wrong Run, several Runs, or a Run Orca no longer lists, and still look successful. Fix: pass `--run <id>`; say how the Run is chosen (the original if Orca lists it; otherwise how "largest" is found, e.g. from an Orca Run listing); require the chosen Run's `worker-list` source row to read `read` before any count is tabled, else write the `blocked:` outcome. | plan:87, :91; commands.py:222-227, :266-280, :283-292; probes.py:1325-1335; source.md:23; baseline 20261117-065633-sweep.md:2 | Base F2 (V2:16), modified per Change 5; Variant 1 Disposition F1 (V1:24) for the plan:87 context; INV-006, INV-007, INV-027 |
| **Blocking (Decision)**, lower end. | B3 | Task 6 allows a blocked outcome: the body says write the file with outcome `blocked` and the reason (plan:87), and bullet 1 accepts "a single `blocked:` line with the reason" (plan:90). Bullet 2 (plan:91) still requires, with no exception, that the file names the Run id, the sweep report path and the date. A correctly blocked file cannot meet it: if no sweep ran there is no report path. Debate split (C-004, unresolved; recorded here as text, not as a second grade): the Variant 1 advocate held Medium (retry and ruling path); the Variant 2 advocate and the fault-finder held Blocking (that path is a halt). | A literal reviewer rejects a correctly blocked outcome; the retry path ends in `E-HALT-QA` (retry.md:107), or the worker is pushed to invent a Run id or report path, which the plan forbids ("do not substitute invented numbers"). Fix: make bullet 2 conditional on a live sweep having run. | plan:87, :90, :91; sc-implement-protocol refs/retry.md:72, :107 | Variant 1 R4 (V1:18), merged per Change 6; INV-028 |
| Medium | M1 | Constraints (plan:21) says a settled worker without a parsed contract "stays classed could not determine and is never reported as finished"; Task 4 (plan:64) puts the same claim into `sweep.md`. Both are false for guard-refused workers: they settle with outcome `failed` (`classify.py:99`; WORKER-CONTRACT.md:275), have no contract, and `_rule_finished` returns finished on a `guard refused:` first line (`classify.py:273-279`), pinned by `test_classify.py:627-635` and `test_report.py:1310-1313`. The Task 2 and Task 3 group logic is correct, because the missing-contract note is set only at `classify.py:342`, so a guard-refused row never joins the group. | A false sentence goes into an installed command file and reaches every Task reviewer as a global constraint. Fix: restrict both sentences to rows in the new group (or add "except a guard refusal"). No task, test or acceptance check changes. | plan:21, :64; classify.py:99, :273-279, :342; test_classify.py:627-635; test_report.py:1310-1313; WORKER-CONTRACT.md:275 | Variant 1 R3 (V1:17), merged per Change 7, with Round 2 evidence (debate-transcript.md:180, :205-229); graded Medium per C-003 |
| Medium | M2 | Task 6 treats the comparison as like-for-like if the Run id matches. Transcript rows are sessions in the activity window (sweep.md:14), the default window is 6h (commands.py:27), and the baseline was taken on 2026-11-17. The window decides which transcript rows count as historical rather than visible (classify.py:929), and sessions that began after 2026-11-17 did not exist for the baseline, so the transcript-derived rows and the total cannot match the baseline even for the original Run. Only the Orca-row counts are comparable. | The comparison can present unmatched transcript counts as matched. Fix: Task 6 says only the Orca-row counts compare with the baseline; it may pass `--window` and must print the window used. | commands.py:27; sweep.md:14; classify.py:929; analyze-sweep.md:27; plan:87 | INV-008 (invariant-probe.md:16, :55), merged per Change 8 |
| Medium | M3 | The source lists `tests/sweep/test_readonly.py` (read-only boundaries) for regression validation, but no task runs it, and no task runs the whole `tests/sweep/` suite. Task 4 does not run `tests/commands/test_sweep_command.py` either, the test file for the very file Task 4 edits. | The read-only and command-text guards are never run. The risk of a break is low: `test_sweep_command.py:162-168` pin the no-`src/superclaude/`-path rule and the no-forbidden-advice rule; `:523-532` pin the two exact sentences. The new sentence collides with none of them (INV-024), but nothing runs them. Fix: add `uv run pytest tests/commands/test_sweep_command.py` to Task 4's acceptance and `uv run pytest tests/sweep/` (including `test_readonly.py`) to the final validation. | source.md:27; plan:56, :68, :79; test_sweep_command.py:162-168, :523-532 | Base F5 (V2:19), modified per Change 9 |
| Medium | M4 | Task 6 acceptance asks for "a new-run column for each count above". That list includes "5 working-rule matches overridden" and "163 transcript rows", which come from the earlier analysis and are not printed in the report. No method is given for measuring them on the new run. | The plan names no method for these two cells, so the acceptance check cannot be decided as written (the baseline analysis counted them with a read-only parser, analyze-sweep.md:27, so a method exists). Fix: name the method, e.g. the read-only parser the analysis used on the baseline (analyze-sweep.md:27, :29-37), or drop the two rows from the comparison. | plan:87, :90; source.md:11, :29; analyze-sweep.md:27, :29-37 | Base F3 (V2:17), modified per Change 10 |
| Medium | M5 | Task 6 acceptance "No file outside this package ... was written ... no worktree or terminal was closed" names no command or check, such as git status or a worktree list before and after the run. | As written, it names no way to confirm it. | plan:92 | Base F4 (V2:18), ID only (Change 3) |
| Medium | M6 | The Goal says the bounds will be "documented without obsolete numbers". But `docs/designs/orchestrator-mode.md:304` and `:343` still say `min(D, 50)`, and `:300` says "one page each". The docstring Task 5 rewrites cites that design ("DESIGN 7.1"). The Task 5 grep only checks probes.py. | The Goal claim is false after the plan runs, and the design stays out of date. Either narrow the Goal or add the design doc. Scope (plan:19) excludes docs/, so narrowing the Goal is the smaller fix. | plan:15, :19, :77; probes.py:1317; orchestrator-mode.md:300, :304, :343 | Base F6 (V2:20), modified per Change 11 |
| Medium | M7 | The Goal promises a group for "every worker it could not read a contract for". The note is only set by `_rule_fallback` for a settled Orca row with no contract. Rows forced to unknown after another rule matched keep their own notes and do not join the group. Workers whose show was skipped have `outcome` None (probes.py:555-571), so they are never settled (classify.py:114-115) and never carry the note. | The Goal overstates what the group covers. Fix: narrow the Goal to settled workers whose show was read and that reached the fallback rule. | plan:15; classify.py:114-115, :342, :359-367; probes.py:555-571 | Base F10 (V2:24), modified per Change 12; INV-014 |
| Medium | M8 | Task 6 reports the size of the new group as the effect of this change. On the original Run, that number can also contain contracts lost when worktrees were removed (analyze-sweep.md:48; issue 766's different Run had 194 accepted as lost, analyze-sweep.md:56, shown only as a reference point) and the effect of PRs 945 and 948. The plan asks for no split. | The group size can be read as the effect of this change alone. Fix: Task 6 says the group size is not the effect of this grouping alone, and names the other causes. | analyze-sweep.md:48, :56; plan:87 | INV-009 (invariant-probe.md:17), merged per Change 13 |
| Medium | M9 | Acceptance bullet 1 (plan:90) checks only that the columns exist. A Run with zero workers, or one whose worker list was refused, gives an empty group and empty Orca counts that pass. Evidence as in B2. | An empty measurement passes acceptance. Fix: bullet 1 requires the `worker-list` source row to read `read` (the same check as B2's fix), else the blocked outcome. | plan:90; probes.py:1325-1335 | INV-017 (invariant-probe.md:25), merged per Change 14 |
| Note | N1 | Task 3 says "add an assertion in the existing JSON test" but names neither the test nor a fixture row that carries the no-contract note. Its acceptance only requires pytest to pass, so a missing assertion goes unnoticed. A suitable test exists: `test_cli_contract.py:1021-1037` uses `_captured_world`, which loads captured worker-show replies (`:816-834`) and writes no contract; the first captured worker is settled and succeeded (`fixtures/captured-worker-show-1.json:125-133`). Its assertion is only `any(r["notes"] ...)` (`:1032`), so no row with the note is pinned. | Task 3 should name the test and assert the note on a named row; not run. | plan:53, :56; test_cli_contract.py:816-834, :1021-1037, :1032; fixtures/captured-worker-show-1.json:125-133 | Base F7 (V2:21) regraded per C-005; Variant 1 Disposition F2 (V1:25), merged per Change 15; INV-025 |
| Note | N2 | Task 6 does not say who runs the live sweep. `/sc:sweep` is on the never-as-worker list and coordinator sweeps keep a 5-minute minimum. Task 6 calls the CLI directly from a worktree whose agent may be a dispatched worker. Owner authorization is required (plan:87), which reduces this risk. Task 6 runs the CLI `uv run superclaude sweep run`, not the `/sc:sweep` slash command that WORKER-CONTRACT.md:23 keeps from workers, and plan:87 requires owner authorization. | Say who runs Task 6. | WORKER-CONTRACT.md:23; source.md:28; plan:22, :87 | Base F9 (V2:23) regraded per C-010, modified per Change 16 |
| Note | N3 | Task 2 does not say what happens when every unknown row carries the note: does the first table print `NO_RECORDS`, an empty table, or nothing? None of the acceptance checks covers this case. `report.py:331-333` prints `NO_RECORDS` only when the whole section is empty; either an empty first table or omitting it satisfies grouping. | State one behaviour for repeatable output. | plan:42, :45; report.py:328-351, :331-333 | Base F8 (V2:22) regraded per C-012; Variant 1 Disposition F4 (V1:27), merged per Change 17; INV-016 |
| Note | N4 | INF-007 (validate against the default-branch fixes) is met in practice: the worktree HEAD `2eba2d81f` is the source's baseline SHA. The plan just never says so. The source already states the baseline (source.md:11, :34); the plan does not repeat it. | None. | source.md:11, :34; reviewer-2's session evidence: git status at session start | Base F13 (V2:27); Variant 1 Disposition F5 (V1:28), merged per Change 18 |
| Note | N5 | The existing test forbids "admitted" and "accepted" in a rendered report, but its input has no settled no-contract row (`test_report.py:457-472`, `:1310-1319`), so it would not catch either word in the new explanation line (plan:42). Task 3's tests do not check that line's wording. | Add the new row to that test's input, or assert the line's text. | test_report.py:457-472, :1310-1319; plan:42 | INV-023 (invariant-probe.md:31), merged per Change 19 |
| Note | N6 | Matrix rows INF-003 ("add regression checks") and INF-004 ("record before/after live counts") name Task 1 as the best task. Task 1 only lists them; the real work is in Task 3 and Task 6. | The rows point at the wrong task, though the plan does cover both. | plan:30, :53, :87 | Base F11 (V2:25), ID only (Change 3) |
| Note | N7 | Requirement spans missing from the matrix: "Extend or revise only after the wording decision" (source.md:26; met: no Task edits `test_classify.py`, and Task 3 requires it to pass unchanged, plan:58); "do not reimplement the former fixed-50/single-page behavior" (source.md:30; covered by plan:20); "finishing #590 does not close the parent tracker" (source.md:32; harmless); "Explicit `--run` bypasses the newer ledger fallback" (source.md:23; feeds B2). | See each span. | see each span | Base F12 (V2:26), modified per Change 20 |
| Note | N8 | `--root` defaults to the checkout found from the current folder (commands.py:235-238). The baseline root was `/home/coder/workspaces/IronClaude` (baseline header lines 2 and 4). The root adds one scanned path to a list of 18 (probes.py:1543-1545, :1701-1702), and the report is kept under `<root>/.dev/sweeps/` (commands.py:99-123), so a pinned main-checkout root writes into another checkout. | Disclose the root used in the comparison file, or pin it; neither is required for B2. | commands.py:99-123, :235-238; probes.py:1543-1545, :1701-1702; baseline 20261117-065633-sweep.md:2, :4 | Split out of base F2 (V2:16, :46) per Change 21; INV-010 |
| Note | N9 | Task 2's heading `(N)` does not say whether N counts rows or distinct ids. | Cosmetic. | plan:42 | Base F14 (V2:28), ID only (Change 3); not on the judge's list |
| Note | N10 | Task 4 says `SKILL.md` "does not describe the classes" (plan:64); `SKILL.md:26` states the Phase-1 caveat for stalled and fenced and requires the mark `(not observed in Phase 1)`. The conclusion (do not edit SKILL.md) still holds, because the new group sentence belongs in the command text. | The plan's rationale is slightly overbroad. | plan:64; src/superclaude/skills/sc-sweep-protocol/SKILL.md:26 | Found by the evidence validator (uncited-claim check), added after the merge |

### Proposed plan changes

Before execution fix the three Blocking findings. Fix M1 to M9 in the same pass; each row states its fix or the missing check. Notes are optional.

- B1: Task 2 starts only after the owner confirms in chat; record the confirmed decision in a named place (e.g. a `Decision (confirmed by the owner in chat on <date>):` line in Task 1's output) and let Task 1's acceptance accept it; add a "wording not retained" branch covering Tasks 3, 4 and Task 6's group-size column.
- B2: Task 6 passes `--run <id>`, states the Run-choice rule (the original if Orca lists it, otherwise how "largest" is found), and checks that the chosen Run's `worker-list` source row reads `read` before any count is tabled, else writes the `blocked:` outcome.
- B3: Make Task 6 acceptance bullet 2 conditional on a live sweep having run.
- M1: Restrict the Constraints sentence (plan:21) and Task 4's `sweep.md` sentence (plan:64) to rows in the new group, or add "except a guard refusal".
- M2: Task 6 says only the Orca-row counts compare with the baseline; it may pass `--window` and must print the window used.
- M3: Add `uv run pytest tests/commands/test_sweep_command.py` to Task 4's acceptance and `uv run pytest tests/sweep/` (including `test_readonly.py`) to the final validation.
- M4: Name the measurement method for "5 working-rule matches overridden" and "163 transcript rows" (e.g. the read-only parser used on the baseline), or drop the two rows from the comparison.
- M5: Name the check behind Task 6's no-write bullet, such as git status or a worktree list before and after the run.
- M6: Narrow the Goal's "documented without obsolete numbers" claim (plan:19 excludes docs/), or add the design doc.
- M7: Narrow the Goal to settled workers whose show was read and that reached the fallback rule.
- M8: Task 6 says the group size is not the effect of this grouping alone, and names the other causes.
- M9: Acceptance bullet 1 requires the `worker-list` source row to read `read` (the same check as B2), else the blocked outcome.

### Plan claims checked and found correct

- `COULD_NOT_JOIN` at report.py:40 and `NOTE_NO_CONTRACT` at classify.py:87.
- `_could_not_determine` is called only from `SECTIONS` (report.py:547-560).
- The `block`, `tables`, `crow` and `result_of` helpers exist. `block` does not stop at `###`, so test (a) can see the new subsection (test_report.py:480-489).
- test_sp16 is at :1272. The JSON key spec is at test_cli_contract.py:960-967. The no-contract tests are at test_classify.py:645-673.
- `min(D, 50)` at probes.py:1317, the bounds constants at :108-112 and `Budget` at :160-169.
- The default and explicit-cap tests at :1224 and :1242. The 101 and 250 worker tests at :1311 and :1614.
- sweep.md:14 names the classes; SKILL.md:26 names only the stalled and fenced Phase-1 caveat, not the classes in general.
- No existing test_report test uses the no-contract note, so moving rows into the second table breaks no current test.

#### Unmatched rows INF-006 to INF-018 (reviewer-2's reading)

INF-006 covered (plan:19, Task 1). INF-007 covered in practice, not stated (N4). INF-008 covered (plan:22; see N2). INF-009 mostly covered (Task 2 explanation, Task 3 JSON note, Task 4). INF-010 covered (plan:23). INF-012 covered (plan:20, :79). INF-014 partly covered (Task 5 and Task 1; design doc left out of date, M6). INF-015 covered because no task touches ledger.py, never stated. INF-016 covered (plan:19). INF-017 covered in intent, command broken (B2). INF-018 covered (plan:23). The Tier 1 card's "understates coverage" claim holds for the Constraints rows; this card does not re-test the Tier 1 matrix's INF-002 and INF-005 matches; the matrix is not in the plan file. The missing `--run` is more than a one-line fix: B2 also needs the Run-choice rule and the `read` check.

### Debate record

- Convergence: 87.5 percent agreement, 21 of 24 promoted diff points resolved (threshold 80 percent).
- Status: **BLOCKED_BY_INVARIANTS**. Agreement is above the threshold, but five HIGH invariants from the fault-finder were not addressed in the debate. The orchestrator re-checked each against the files and carried it into the findings; no further debate round ran.
- Where each HIGH invariant was carried:
  - INV-006 (a Run Orca no longer lists still publishes a report and exits 0): B2.
  - INV-027 (the `--run` fix alone does not make the measurement sound): B2.
  - INV-008 (the 6h default window changes the transcript population): M2.
  - INV-019 (Tasks 3, 4 and 6 depend on Task 2, so the "not retained" branch must cover them): B1.
  - INV-026 (the proposed fixes, as drafted, do not carry the gate through Tasks 3, 4 and 6): B1.
- Unresolved points:
  - S-002: Variant 1's full disposition of the Tier 1 findings was not debated in Round 2. It is not carried as a section; the dispositions the debate verified are absorbed into rows (N1, M3, N3, N4, M1, M7).
  - C-004: recorded as B3's debate split. B3 carries the judge's grade, Blocking (Decision), lower end.
  - A-005: whether a Constraint can carry coverage (Variant 2 accept, Variant 1 qualify) was not revisited in Round 2. N7 stays a Note; its corrected line-26 span is met by plan:58 either way.

### Limits

- Not checked: whether the captured fixture world produces a row with the no-contract note when the test runs (N1); which Run the Orca terminal is bound to; whether `run_93bfa00cae2b` is still listed by Orca. No tests, live sweeps or writes were run.
- Model identity: reviewer-1's self-report said "OpenAI model; exact runtime model identifier is not exposed" (haiku slot, a gateway alias); reviewer-2's said `claude-gw-tier1a[1m]` (opus slot). Neither is verified.
- N9 is not on the judge's list of findings; it is kept as uncontested base content. If that list is meant to be exhaustive, strike N9 and the Note count becomes 8.
- The merge copied citations from the two cards, the debate transcript and the invariant probe. The merge re-opened only plan lines 28-92 and `analyze-sweep.md` lines 44-91 (confirming plan:34, :40, :51, :53, :58, :62, :85, :87, :90, :91 and analyze-sweep.md:48, :50, :89); it did not re-run any other file check.

reviewer_model_self_report: merged from reviewer-1 (haiku slot) and reviewer-2 (opus slot), judged by the opus slot

## Inferred requirements (Pass 2)

Pass 1 (ID regex) found 0 labeled IDs, so every row is inferred. Each quote was checked verbatim against its cited line by script; deterministic containment (threshold 0.6, one task item, Constraints not counted as a task item) matched 7 of 18: coverage_pct_union 0.3889, S_dev_density 0.6111, unmapped INF-006 to INF-010, INF-012, INF-014 to INF-018. The reviewers read the unmatched rows as mostly covered by the plan's Constraints (see the matrix reading above), so the number understates coverage.

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | read workers beyond the old 50-detail limit or explain every skip | .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md:11 | containment (Task 1, ratio 0.7) |
| INF-002 | handle finished workers whose contracts were not read without hiding them in the general unknown group | .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md:11 | containment (Task 2, ratio 0.6) |
| INF-003 | add regression checks | .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md:11 | containment (Task 1, ratio 0.667) |
| INF-004 | record before/after live counts | .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md:11 | containment (Task 1, ratio 1.0) |
| INF-005 | the separate wording requirement needs an explicit decision rather than an assumption that the issue is done | .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md:11 | containment (Task 1, ratio 0.6) |
| INF-006 | open #954 covers preserving future contracts and must not be silently folded into this issue | .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md:11 | none (Task 1, ratio 0.444) |
| INF-007 | Validate or implement against the default-branch fixes, not the stale local source. | .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md:34 | none (Task 3, ratio 0.222) |
| INF-008 | retain the five-minute minimum and no autonomous cleanup or retry from a label | .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md:28 | none (Task 5, ratio 0.125) |
| INF-009 | Any retained unread-result wording must be consistent across outputs without implying admission or safe closure. | .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md:22 | none (Task 2, ratio 0.333) |
| INF-010 | Keep accepted FIN-F7/D-01 limitations outside this change | .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md:32 | none (Task 5, ratio 0.222) |
| INF-011 | One docstring still quotes the obsolete fixed cap. | .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md:19 | containment (Task 5, ratio 0.714) |
| INF-012 | should be reused, not duplicated | .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md:25 | none (none, ratio 0.0) |
| INF-013 | A matched new live run for #590's original Run is Not known yet. | .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md:13 | containment (Task 6, ratio 0.7) |
| INF-014 | 2 hours for bounds/acceptance documentation | .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md:13 | none (Task 1, ratio 0.4) |
| INF-015 | Preserve its legitimate separate persistence. | .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md:24 | none (Task 1, ratio 0.25) |
| INF-016 | #590 remains a bounded sweep-only follow-up, not a new contract-storage implementation | .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md:13 | none (Task 1, ratio 0.333) |
| INF-017 | 2 hours for an authorized live comparison and evidence review | .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md:13 | none (Task 6, ratio 0.571) |
| INF-018 | its accepted historical losses are not recoverable work here | .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/source.md:31 | none (none, ratio 0.0) |

## Recommendations

### Recommendation R-001: Add an owner-confirmation gate before Task 2

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/TASK-WF-issueSummary-20261201-052035.md
- **Change:** Task 2 depends on the owner's confirmation; Task 1's acceptance accepts a `Decision (confirmed by the owner in chat on <date>):` line; a 'wording not retained' branch says what Tasks 3, 4 and Task 6's group-size column do
- **Verifier:** Read the plan: Task 2's dependency line names the confirmation and the branch names Tasks 3, 4 and 6
- **Linked findings:** B1
- **Priority:** P0

### Recommendation R-002: Make the Task 6 command select its Run

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/TASK-WF-issueSummary-20261201-052035.md
- **Change:** Pass `--run <id>`, state the Run-choice rule, and require the chosen Run's `worker-list` source row to read `read` before tabling counts (else the blocked outcome)
- **Verifier:** Read Task 6: the command line contains `--run` and the `read` check is stated; bullet 1 requires it too
- **Linked findings:** B2, M9
- **Priority:** P0

### Recommendation R-003: Make Task 6 acceptance bullet 2 conditional

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/TASK-WF-issueSummary-20261201-052035.md
- **Change:** Start bullet 2 with 'When a live sweep ran:'
- **Verifier:** Read Task 6 acceptance: bullet 2 is conditional and the blocked outcome satisfies the acceptance list
- **Linked findings:** B3
- **Priority:** P0

### Recommendation R-004: Narrow the never-finished claim

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/TASK-WF-issueSummary-20261201-052035.md
- **Change:** Restrict Constraints line 21 and Task 4's sentence to rows in the new group
- **Verifier:** Search the plan for 'never reported as finished'; each hit names the new group
- **Linked findings:** M1
- **Priority:** P1

### Recommendation R-005: State what the live comparison can match

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/TASK-WF-issueSummary-20261201-052035.md
- **Change:** Task 6 says only Orca-row counts compare with the baseline and prints the window used
- **Verifier:** Read Task 6: the window and the other causes of the group size are named
- **Linked findings:** M2, M8
- **Priority:** P1

### Recommendation R-006: Run the pinned tests

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/TASK-WF-issueSummary-20261201-052035.md
- **Change:** Add `uv run pytest tests/commands/test_sweep_command.py` to Task 4's acceptance and `uv run pytest tests/sweep/` to the final validation
- **Verifier:** Read Tasks 4 and 6 acceptance for both commands
- **Linked findings:** M3
- **Priority:** P1

### Recommendation R-007: Give the two analysis counts a method or drop them

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/TASK-WF-issueSummary-20261201-052035.md
- **Change:** Name the read-only parser used on the baseline, or remove the two rows
- **Verifier:** Read Task 6: each tabled count has a stated method
- **Linked findings:** M4
- **Priority:** P2

### Recommendation R-008: Name the no-write check

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/TASK-WF-issueSummary-20261201-052035.md
- **Change:** Name a before-and-after working-tree and worktree-list check
- **Verifier:** Read Task 6 acceptance bullet 3 for the named check
- **Linked findings:** M5
- **Priority:** P2

### Recommendation R-009: Fix the Goal wording

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/TASK-WF-issueSummary-20261201-052035.md
- **Change:** Narrow 'documented without obsolete numbers' (docs/ is out of scope) and the group-coverage wording
- **Verifier:** Read the plan Goal (line 15) for both narrowed claims
- **Linked findings:** M6, M7
- **Priority:** P2

## Evidence validation

Two evidence-validator agents (haiku slot) re-read every citation (full re-read, no sampling): part A (summary, B1 to B3, M1 to M5) 62 citations, 3 dropped; part B (M6 to M9, N1 to N9, checked claims, matrix reading, debate record, the 18 Pass 2 quotes, recommendation links) 110 citations, 1 dropped; one more uncited clause was flagged. All four dropped citations were corrected in this report before it was finalized (the merged card `adversarial/merged-review-card.md` still carries the pre-validation wording):

- M2: `classify.py:929` only sets `stale` against the window; it does not by itself show the population differs. Reworded to say the window decides historical versus visible, and that sessions started after the baseline are not in it.
- M4: the consequence "guesswork or empty" was stronger than the cited analysis supports (a read-only parser did count them). Reworded to "no method named".
- M5: "this check cannot be run" was stronger than plan:92 supports. Reworded to "names no way to confirm it".
- M8: `analyze-sweep.md:56` attributes the 194 accepted losses to issue 766's different Run, not to the original Run. Reattributed.
- Uncited clause "the skill does not describe the classes": SKILL.md:26 names the stalled and fenced caveat. Corrected, and recorded as Note N10.

Totals: citations_total 172, citations_revalidated 172, citations_dropped 4, status partial.

## Plan remediation (Wave 4R; added after the evidence validation and not re-validated)

Route: surgical (3 Blocking, 0 label HIGH, 9 Medium). Cycle 1 repaired B1 to B3 on a copy (reviser `workflow-reviser`, integrity check passed); review 2 of 3 (`re-review-2.md`): B3 resolved, B1 and B2 open as F1 and F2 (the repair's own wording). Cycle 2 repaired F1 and F2; review 3 of 3 (`re-review-3.md`): both resolved, one new Blocking finding R3-1 (Task 6 acceptance bullet 1 still requires the group-size column that the wording-not-retained branch drops). The cap of two fix cycles is reached, so the last placed package `TASK-WF-issueSummary-20261201-073231` stays in `.dev/tasks/to-do/` with `review_verdict: FAIL` and `open_blockers: [R3-1]`, and the open blocker goes to the owner. Archived: `.dev/tasks/archive/TASK-WF-issueSummary-20261201-052035` and `.dev/tasks/archive/TASK-WF-issueSummary-20261201-072658`.

## Update after the owner's answers (2026-12-01 07:45; added after the evidence validation and not re-validated)

The owner approved the one-clause fix for R3-1 and gave a fresh repair budget. A new `--revise` pass repaired R3-1 on a copy (package `TASK-WF-issueSummary-20261201-074621`), archived the FAIL-marked package `TASK-WF-issueSummary-20261201-073231`, and re-reviewed the result (`re-review-4.md`, review 2 of 3 of the new loop): R3-1 resolved, no new Blocking finding, two Notes (R4-1, R4-2). The FAIL mark is cleared: the final package has `fix_cycles: 1` and no `review_verdict`. The section above this one, "Plan remediation", describes the earlier state in which R3-1 was open.

## Inferred-claim audit

- `citations_inferred: {CI}`
- Inferred-fraction: `{CI} / {CT}`

## Limits of this report

- The tracked memory file `docs/memory/reflect/deviation-patterns-issue-590.md` was not written, to keep the plan-stage diff to the package; only gitignored per-machine files were written.
- No tests, live sweeps or product-code changes were run or made.
