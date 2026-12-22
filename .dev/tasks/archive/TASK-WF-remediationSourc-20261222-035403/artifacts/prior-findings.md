# Reflect report (pre-execution): regenerated plan for issue 1558, `asks outstanding` and a never-created Coordinator ledger

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.75
citations_total: 97
citations_revalidated: 92
citations_dropped: 0
citations_inferred: 2
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
reachability_gate_ran: false
reachability_ledger_path: null
reachability_requirements_scanned: 0
reachability_unreachable: 0
reachability_unproven: 0
reachability_real_boot_ran: false
reachability_skip_reason: null
```

Evidence validation: the evidence-validator agent checked 97 citations (57 line citations in the prose sections, 3 file citations, 32 inferred-requirement rows, 3 runtime observations passed through, 2 tagged inferred): 92 verified, 0 dropped (`artifacts/evidence-validation.md`). A zero-drop pass is recorded as `zero-drop-flag: true` in the audit log, not as a clean signal; the validator listed what it checked. One citation slip was corrected: the dev-extra line range is `pyproject.toml:54-55`.

## In plain words

Background: This is the review of the second plan that `/sc:workflow` wrote for issue 1558 (the command that lists unanswered questions fails with `missing_source` on a workspace whose coordinator ledger file was never created). The first plan failed its review with five blocking findings, so the plan was regenerated from a revised source. Two reviewers from different model classes read the new plan against that source, and `/sc:adversarial` merged their reviews.
What each answer does: No answer needed. The plan is not ready to run as written: two findings block it (Blocking) and three are real weaknesses (Medium); the workflow's repair step takes them next, and the owner's plan approval still has to cover the repaired plan, not this one.
Risks: If the plan ran unchanged, the first task could not record the type-check baseline it promises (the type checker is not installed in this checkout, and the installed formatter is not the pinned version), and the documentation task would be accepted against a list of error codes that the reference document does not hold.

## Verdict

**blocking_findings_present.** finding_counts: blocking 2, label_high 1, medium 3, note 1 (from the merged card, `adversarial/merged-verdict.yaml`).

Tier 2 ran: the coverage parse was sparse (0 labeled requirement ids, 32 inferred rows), which forbids a Tier 1 stop. Reviewer 1 (analyzer, class opus, calibrated C 0.84) and reviewer 2 (qa, class haiku, calibrated C 0.81) were merged by `/sc:adversarial` (convergence 0.95, status partial because one grade stayed split and the orchestrator adjudicated it; no HIGH probe item open). The blind calibration of the Tier 1 card gave C 0.75. Of the five blocking findings of the first plan's review, the reviewers confirmed three as repaired (command-list pins in Task 3, the two-revert hardening proof and the narrowed assertion in Task 2); the other two are repaired only in part: the final-check task exists as Task 6 but its tools are not set up (D-001 here), and the reference-doc note is placed correctly but Task 4's acceptance line still checks a token list the reference document does not hold (D-002 here).

## Deviations (merged card)

The full table with every evidence citation is `adversarial/merged-output.md` (rows 1 to 6). Each row is classified Drift (the plan adds or keeps text the source does not support).

### Deviation D-001: no step makes the pinned lint and type tools exist before the type-check baseline
- **Location:** plan Task 1 (plan lines 31 and 42) and Task 6 (plan lines 116, 119 and 120)
- **Grade:** Blocking (Missing)
- **Evidence:** `source.md:55` requires a before-and-after type-check comparison and the CI formatter check; plan line 31 runs `uv run mypy ...` before any edit and saves its output as the baseline; in this checkout `uv run mypy` ends with "Failed to spawn: `mypy`", `uv run ruff --version` prints 0.17.7 while `pyproject.toml:54` pins `ruff==0.15.20`, and `uv run ruff format --check src/ tests/` already reports 6 files that would be reformatted; both tools are in the optional dev dependencies (`pyproject.toml:54-55`) that `Makefile:7` and `.github/workflows/test.yml:96-106` install. A baseline log that holds only the spawn error satisfies plan line 42 as written, so Task 6 has nothing to compare, and the format acceptance (plan line 119) cannot reach exit 0 on the untouched tree.
- **Default remediation:** add a setup step before the Task 1 baseline that installs the dev extra (`uv pip install -e ".[dev]"`, the Makefile line), requires `uv run ruff --version` to print 0.15.20 and mypy to start, and requires the baseline log to end with mypy's own result line; record the pinned ruff's `format --check` result on the untouched tree in Task 1 and stop for an operator ruling there if it is not clean.

### Deviation D-002: Task 4 still checks a token list the reference document does not hold
- **Location:** plan Task 4 (plan line 98)
- **Grade:** Blocking (Decision)
- **Evidence:** plan line 98 says "The exit codes and tokens listed for `outstanding` in both files stay unchanged"; `source.md:56` says the docs acceptance checks are about `docs/user-guide/cli-groups.md` and the one new sentence, "not about a token list in the reference document"; `docs/reference/decision-ledger.md:103-127` and `:133-135` hold the `asks answer` and `asks decided` tables and line 139 sends readers to the user guide for the `outstanding` tokens, so the check is empty for that file; Task 4 itself edits the `missing_source` gloss at `docs/user-guide/cli-groups.md:145` (plan line 91).
- **Default remediation:** replace plan line 98 with a check that names only the user guide (its `outstanding` exit codes and token names unchanged apart from the `missing_source` gloss and the new `create-ledger` row) and says the reference document changes only by the one new sentence.

### Deviation D-003: Task 6 sends a lint failure to a task that has already finished
- **Location:** plan Task 6 (plan lines 116 and 122); acceptance lists of Tasks 1 to 3
- **Grade:** Medium
- **Evidence:** plan line 116 says a ruff failure or a higher mypy error count "is fixed in the file that caused it by the task that owns that file, not here" and plan line 122 says no file outside `./artifacts/` is changed by Task 6; no task follows Task 6, and no acceptance list of Tasks 1 to 5 runs ruff on its own edits, so a correct run with unformatted new code is likely to stop at Task 6 for an operator ruling (the implement protocol retries only the failing task: `refs/retry.md:7-14` of the implement skill).
- **Default remediation:** add `uv run ruff format` and `uv run ruff check` on the files edited, with exit 0, to the acceptance criteria of Tasks 1, 2 and 3, and reword plan line 116 to say that a failure stops the run for an operator ruling.

### Deviation D-004: Task 5's wording contradicts itself and its check would pass without the rule
- **Location:** plan Task 5 (plan lines 104 and 107)
- **Grade:** Medium
- **Evidence:** `source.md:19` asks the three requirement lines to "state that a never-created ledger reads as empty"; plan line 104 says "a never-created ledger is an empty ledger created at workspace creation by `asks create-ledger`", and plan line 107 checks only that the lines name the marker and `create-ledger`.
- **Default remediation:** word the three lines as: a never-created `Coordinator.jsonl` reads as an empty ledger (exit 0), workspace setup creates it once with `asks create-ledger`, one that existed and is now missing exits 3 `missing_source`; add "and state that a never-created ledger reads as empty" to plan line 107.

### Deviation D-005: the file limit is looser than the source's and no step checks it
- **Location:** plan Constraints (plan line 25); Task 6 acceptance (plan lines 119 to 122)
- **Grade:** Medium
- **Evidence:** `source.md:29` says "The change is limited to the files listed under Files" and `source.md:52` and `:60` add three files; plan line 25 says "Work only in the files named by the tasks", which also admits files a task names only as evidence (plan line 33 names `tests/worktree_cleanup/test_retire_copy.py` and `tests/observe/test_decision_adapter.py`; plan line 60 names `tests/asks/test_decision_authority.py`); plan line 122 checks only Task 6's own writes.
- **Default remediation:** replace the file clause of plan line 25 with the exact list (the nine source Files, `tests/asks/test_asks.py`, `tests/worktree_cleanup/conftest.py`, `tests/observe/conftest.py` and the package `./artifacts/`) and add to Task 6 a logged `git diff --name-only` against the starting commit that lists only those files.

### Deviation D-006: the new reference sentence sits between the token tables, not after them
- **Location:** plan Task 4 (plan line 93)
- **Grade:** Note
- **Evidence:** `source.md:56` puts the sentence "after its token tables"; plan line 93 puts it after the `Damage rule:` paragraph at `docs/reference/decision-ledger.md:129`, which comes before the `asks decided` paragraph and table (lines 131 to 135).
- **Default remediation:** place the sentence beside line 139, after the `decided` table.

## Correctness gaps (advisory, not gating)

No grounding gap was written (`grounding_gaps_path: null`). The invariant probe (`adversarial/adversarial/invariant-probe.md`, 18 items, no HIGH UNADDRESSED) found these risks that neither review card names; they are not graded rows:

- INV-010 (Medium): no test runs `asks answer` or `asks decided` on a marked, deleted Coordinator ledger, and the one test the plan cites for them (plan line 60) stops reaching `_damage` once the reader changes.
- INV-004 (Medium): a marker written under another HOME, user or `XDG_STATE_HOME` is never found by the reader, so a deleted ledger reads as empty without a message.
- INV-018 (Medium, documented as a limit at `source.md:62`): after the Coordinator checkout is removed and re-created at the same path, the stale marker also makes `asks create-ledger` refuse.
- INV-016 (Low): Tasks 2 and 3 both depend only on Task 1 (plan lines 48 and 69), and Task 3's deleted-ledger check (plan line 81) also passes with the old reader.
- INV-005, INV-006, INV-008 and INV-012 (Low): a transient false exit 3 between the file check and the marker check; `os.path.lexists` hides a permission error as "never created"; the narrowed assertion at plan line 52 drops the old catch-all "no state written" check; `tests/engine/test_cli.py:714-772` runs `asks outstanding` outside Task 6's three test folders (no break expected).

## Recommendations

### Recommendation R-001: Add the tool setup and the baseline rule (D-001)
- **File:** the plan, Task 1 body and acceptance, and Task 6 acceptance (plan lines 31, 42, 119 and 120).
- **Change:** a first step in Task 1 that installs the dev extra and checks `uv run ruff --version` and `uv run mypy --version`; the baseline log ends with mypy's own result line; the untouched tree's `ruff format --check` result is logged, and a non-clean result stops the run for an operator ruling.
- **Verifier:** `./artifacts/t1-mypy-baseline.log` ends with mypy's `Success:` or `Found N errors` line, and the Task 6 log shows both counts.

### Recommendation R-002: Remove the empty token check and fix the sentence position (D-002, D-006)
- **File:** the plan, Task 4 (plan lines 93 and 98).
- **Change:** name only the user guide in the unchanged-tokens check and say the reference document changes only by the one new sentence placed beside line 139.
- **Verifier:** `git diff docs/reference/decision-ledger.md` shows one added sentence and no changed table row.

### Recommendation R-003: Give a lint failure a route and tighten the file limit (D-003, D-005)
- **File:** the plan, Tasks 1 to 3 acceptance, Task 6 (plan lines 116, 119 and 122) and Constraints (plan line 25).
- **Change:** ruff format and check on each task's edited files in Tasks 1 to 3; Task 6 says a failure stops the run for an operator ruling; the exact file list replaces the file clause; Task 6 logs `git diff --name-only`.
- **Verifier:** `./artifacts/t6-final-checks.log` holds the changed-file list and it contains only the allowed files.

### Recommendation R-004: Word Task 5 so the reads-as-empty rule is stated (D-004)
- **File:** the plan, Task 5 (plan lines 104 and 107).
- **Change:** the three-clause wording of D-004's remediation, and the added words in the acceptance line.
- **Verifier:** the three lines of `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (175, 516, 685) each hold the phrase "reads as an empty ledger".

## Inferred requirements (Pass 2)

Parsed requirement ids: 0 (no `R-`, `REQ-`, `SPEC-` or `T-` token in the source or plan). Inferred rows: 32, each a verbatim quote of the source with its citation (full quotes in `artifacts/coverage-matrix.json`, produced by `artifacts/coverage_calc.py`); `coverage_pct_union` is 0.9375, `S_dev_density` 0.0625, and `coverage_degraded` is `parsed-sparse`.

| INF id | Verbatim quote (start) | Citation | Match result |
|---|---|---|---|
| INF-001 | `superclaude asks outstanding` and `superclaude asks outstanding --if-changed` exit 0 on a Coordinator checkou... | source.md:23 | Task 2 (0.8) |
| INF-002 | After the ledger was created through `create-ledger` or any write, deleting it (or the whole `.dev/decisions/`... | source.md:24 | Task 2 (0.8235) |
| INF-003 | `asks create-ledger` run twice exits 0 both times and changes nothing the second time; it never recreates a de... | source.md:25 | Task 3 (0.8125) |
| INF-004 | A crash or failure between creating the file and writing the marker leaves a state that reads normally, and a... | source.md:26 | Task 3 (0.7647) |
| INF-005 | `tests/asks/test_decision_view.py::test_a_deleted_coordinator_source_exits_3_with_missing_source` and `tests/a... | source.md:27 | Task 2 (1.0) |
| INF-006 | Hardening proof for the persisted-state boundary: the new never-created and deleted cases run the real `asks o... | source.md:28 | Task 2 (0.7826) |
| INF-007 | The change is limited to the files listed under Files. | source.md:29 | Task 4 (0.75) |
| INF-008 | No new lint or type errors are introduced, and `uv run pytest tests/asks -q` passes. | source.md:30 | Task 1 (0.6364) |
| INF-009 | The fix keeps a creation marker outside the checkout, sets it wherever the Coordinator ledger is written, make... | source.md:7 | none by containment (0.5357); carried by the plan Goal (plan line 15) and Tasks 1 to 3 in substance |
| INF-010 | Writers that recreate a deleted file (`asks answer`) keep that behaviour, and `asks answer` and `asks decided`... | source.md:7 | Task 2 (0.6) |
| INF-011 | `src/superclaude/cli/asks/decision_store.py` — add `created_marker(ledger, state_home=None)` returning `state_... | source.md:11 | Task 1 (0.9412) |
| INF-012 | `src/superclaude/cli/asks/decision_commands.py` — in `_read_world` make the file-absent override fire only whe... | source.md:12 | Task 3 (0.6667) |
| INF-013 | `src/superclaude/cli/asks/commands.py` — register the new command beside lines 299-303 | source.md:13 | Task 3 (0.9231) |
| INF-014 | `tests/asks/test_decision_view.py` — make the `Cmd.coordinator` fixture (lines 1042-1045) also mark the ledger... | source.md:14 | Task 2 (0.8182) |
| INF-015 | `tests/asks/test_decision_store.py` — marker set by `append`, `_append_batch` and `_put` for `Coordinator.json... | source.md:15 | Task 1 (0.7619) |
| INF-016 | `tests/asks/conftest.py` — an autouse fixture pointing `XDG_STATE_HOME` at a temporary folder so no test write... | source.md:16 | Task 1 (0.9333) |
| INF-017 | `docs/user-guide/cli-groups.md` — narrow line 145 from "absent" to "deleted after creation" and add a row for... | source.md:17 | Task 4 (0.8824) |
| INF-018 | `docs/reference/decision-ledger.md` — add a clarification to the `missing_source` row at line 124 | source.md:18 | Task 4 (0.9091) |
| INF-019 | `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` — narrow the wording at... | source.md:19 | Task 5 (0.9048) |
| INF-020 | Command-list pins (D-001). Adding the tenth command `create-ledger` breaks two existing tests in `tests/asks/t... | source.md:52 | Task 3 (0.7381) |
| INF-021 | Hardening proof (D-002). The old reader fails on every absent file, so a deleted-after-creation test passes un... | source.md:53 | Task 2 (0.814) |
| INF-022 | Fixture assertion (D-003). Marking the ledger in the `Cmd.coordinator` fixture creates the state folder `tmp_p... | source.md:54 | Task 2 (0.8649) |
| INF-023 | Final checks (D-004). The line "No new lint or type errors are introduced, and `uv run pytest tests/asks -q` p... | source.md:55 | Task 6 (0.7692) |
| INF-024 | Reference doc note (D-005). The `missing_source` row at line 124 of `docs/reference/decision-ledger.md` belong... | source.md:56 | Task 4 (0.614) |
| INF-025 | Test state isolation (D-006). The autouse fixture that sets `XDG_STATE_HOME` to a temporary folder lives in `t... | source.md:60 | Task 1 (0.8571) |
| INF-026 | Pipeline hardening (D-007). The plan's Constraints state: the pipeline hardening verdict of this work is advis... | source.md:61 | none by containment (0.2222); carried by the Constraints (plan line 22), not by a task body |
| INF-027 | Stale marker after recreation (D-008). A Coordinator checkout removed and recreated at the same path keeps the... | source.md:62 | Task 4 (0.7647) |
| INF-028 | Upgrade window (D-009). A ledger written before this change has no marker until its next write or its next `cr... | source.md:63 | Task 4 (0.8) |
| INF-029 | `asks create-ledger` runs from the Coordinator checkout as `asks answer` does: `coordinator_checkout` finds it... | source.md:67 | Task 3 (0.95) |
| INF-030 | `asks create-ledger` decides the refusal and no-op outcomes from `os.path.lexists` of the file and `was_create... | source.md:68 | Task 3 (1.0) |
| INF-031 | `asks outstanding --json` also exits 0 for a never-created ledger; a test covers it, and the docstring of `_re... | source.md:69 | Task 2 (0.9091) |
| INF-032 | The never-created tests delete the ledger, the marker file and the `decisions-created` folder, so that "no mar... | source.md:70 | Task 2 (0.75) |

## Notes

- Tier decision: `artifacts/tier_decision.yaml` (selected tier 2 by the table-wide `coverage_degraded` pre-filter; the Tier 1 card's calibrated C 0.75 also escalates). The panel engine (the default) could not resolve a panel with the sonnet class excluded (`ExclusionExhausted`, checked twice at 2026-12-22T03:01Z and in the earlier run), so the legacy rotation ran (rule D4).
- Reviewer 2 reported itself as "GPT-5.2" against its pinned class model `claude-gw-tier2` (`identity_mismatch_suspected: true`); both of its rows held on disk and the merge kept them.
- The two environment facts of D-001 are the orchestrator's observations (`uv run ruff --version`, `uv run ruff format --check src/ tests/`, `uv run mypy ...`), not commands any reviewer ran; what the pinned ruff 0.15.20 reports on the untouched tree was not checked by anyone.
- [INFERRED] The merged card's statement that the implement protocol halts for an operator ruling on a failing Task 6 rests on its reading of `refs/retry.md` and `refs/qa.md` of the implement skill, not on a run.
- [INFERRED] Probe item INV-004 (a marker under a different HOME or `XDG_STATE_HOME`) is reasoned from `state_base` in `src/superclaude/cli/engine/state.py:129-136`; no test ran.
- Not checked: no test, lint or type check was run by anyone for this review; codegraph was not used (index stale, `graph:stale`).

## Inferred-claim audit

- `citations_inferred: 2` (the lines of this report that start with `[INFERRED]`)
- Inferred-fraction: `2 / 97`
