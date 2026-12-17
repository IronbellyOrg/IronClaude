reviewer: 2
persona: qa (coverage and acceptance lens)
model_class: opus (alias claude-gw-tier1a)
model_note: claude-gw-tier1a
self_confidence: 0.75

Spec: .dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/source.md
Plan: .dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/TASK-WF-designSpec-20261204-055333.md
All paths below are relative to /home/coder/workspaces/worktrees/IronClaude/issue-770. "plan" is the plan file above; "source" is the spec file above.

**Verdict: FAIL.** Four findings are blocking (D1 to D4). Every spec requirement has a task, but several acceptance checks are too weak to catch the defects they guard. One check (D4) cannot pass as written.

## Deviations

| id | grade | label | claim | evidence | consequence | fix |
|---|---|---|---|---|---|---|
| D1 | Blocking (Decision): affects the read-only acceptance test of Task 5 | HIGH | The read-only test is weaker than the spec requires. The spec wants the **command** run with `subprocess`, `socket` and **file-write functions** patched to fail. The plan runs only `build` and patches `os.rename`, `os.replace`, `os.remove` and `os.unlink`, which delete or move files but do not write them. `open` for writing, `os.open`, `Path.write_*` and `os.mkdir` are not patched. The plan also does not say whether the directory snapshot is recursive, though the files sit nested under `.dev/issues/N/`. | source:131 "runs the command with `subprocess`, `socket` and file-write functions patched to fail"; plan:76 "runs `build` with `subprocess.run`, … `os.rename`, `os.replace`, `os.remove` and `os.unlink` patched" | Code that writes a cache or a nested file with `open(...,'w')`, or writes from the CLI layer, would still pass the test. That breaks safety property 1 (read-only). | Run the verb through `CliRunner` as well as `build`. Add `builtins.open` (write modes), `os.open` (write flags), `Path.write_text`, `Path.write_bytes`, `os.mkdir` and `os.makedirs` to the patch list. Make the snapshot recursive. |
| D2 | Blocking (Missing): affects the Task 7 contract pins and the Task 6 CLI tests | | Safety property 5 ("each pinned by a test") has no pin. No Task 7 test asserts that the new wake step says it authorizes nothing. No Task 6 test asserts that the output holds no `approved` word. | source:129 "each pinned by a test"; source:135 "The instruction text says so in the wake pass, and the verb prints no `approved` word"; plan:104 pins only the `pending-list` name, the options and the step position; plan:90 has no `approved` check | Someone could drop "authorizes nothing" from the contract, or add an approval-like word to the output, and still pass every check. | Add a contract pin for "authorizes nothing" in the Wake order bullet, with the mutation check. Add a CLI assertion that `approved` does not appear in stdout. |
| D3 | Blocking (Decision): affects the Task 4, 5 and 6 output acceptance | | The spec fixes the output schema ("name, flags and schema are decided here"), but no acceptance check pins most of it. Unpinned: the `schema` value `sc-pending-list/v1`; the `counts` keys `claimed`, `unadopted`, `report` and `files`; `approval_event_id` and `claimed_at` on `unadopted` rows; the row state, `updated_at` and `claimed_at` on `--all` adopted rows; and the sort order. | source:74, 80, 83, 93, 101, 117; plan:64 tests only stage, source and `ready`; plan:75 and plan:90 check only that the arrays exist ("`--all` adds the `adopted` and `governed` arrays") | An output missing `counts.files` or using a wrong schema string passes every check. The coordinator relies on this schema. | Add one golden-output test of the whole JSON object (all keys, the schema string, counts, row fields and order), plus one `--all` golden test. |
| D4 | Blocking (Decision), a check that fails as written: affects the Task 8 acceptance | | The Task 8 check says a search of `src/` and `docs/` finds `/sc:sweep` mentions only for WC-16, WC-19 and the never-as-worker list. Many other legitimate mentions exist, so the check fails today and will keep failing. | plan:114 "the only remaining `/sc:sweep` mentions are the ones that describe what the sweep reads (WC-16, WC-19 and the never-as-worker list)"; docs/designs/orchestrator-mode.md:1 "`/sc:sweep` architecture design"; orchestrator-mode.md:13 | Task 8 can never pass its check. The executor either loops through fix cycles or waives the check. | Limit the check to sentences that mention `result.md` or `stage.md` together with `/sc:sweep`, in the contract and the two named designs. |
| D5 | Medium | | Task 8 depends only on Task 6, but its first check needs Task 7's contract edit, because `src/` is searched for the sweep sentences. | plan:109 "Depends on: Task 6"; plan:114 "A search of `src/` and `docs/`"; the sentences are in WORKER-CONTRACT.md:445 and :454 | An executor that orders tasks only by declared dependencies could run Task 8 before Task 7, and Task 8 would fail. | Change Task 8 to "Depends on: Task 7". |
| D6 | Medium | | Task 3 says to "choose a line the same way `check_next_steps` does", but `check_next_steps` never chooses: it refuses unless there is exactly one line. Behaviour with duplicate `Stage:` or `Level:` lines is undefined and untested. That matters because the kept line is trusted only when it agrees with these lines (confirms T1 F1). | src/superclaude/cli/issue_pipeline/stage_steps.py:109-114 `if len(stages) != 1 … return STAGE_MISMATCH`; plan:48; plan:51 has no duplicate case | If `declared` returns `None` for duplicates, the "absent" path is taken and a stale kept line could become `unadopted` without the agreement check. | State the rule (for example, duplicates give a `level-conflict` report row) and add a test for it. |
| D7 | Medium | | The Constraints claim that the import-boundary scan covers the new module. It covers only `issue_watch`. Task 4's "imports no `subprocess`, `socket` or network module, calls no writing function" therefore has no mechanical check. | tests/issue_watch/test_module_boundaries.py:33-34 `PACKAGE = "superclaude.cli.issue_watch"`; plan:22; plan:63 | Nothing checks the static claim. Only the runtime test in D1 does, and it is weak. | Correct the Constraint, and add an AST import check for `discover.py` in `test_discover.py`. |
| D8 | Medium | | Task 1's grep check is easy to trip by accident. A natural test name such as `test_read_prompts_missing_file` contains the substring `_read_prompts`. | plan:33 "finds no remaining reference to `_read_prompts`"; plan:34 adds tests "for the public name" | Correct work can fail the check. | Grep for `\b_read_prompts\b` or `cycle\._read_prompts`, or name the tests differently. |
| D9 | Medium | | `worktree-too-large` report rows carry `worktree` and no `issue`, yet every list must be sorted by issue, kind and path. A report list holding both row shapes has no defined sort key, and no test mixes them. | plan:23 "A `worktree-too-large` row carries the `worktree` path in place of an `issue`"; plan:72 "Sort every list by issue, kind and path" | A sort on a missing key, or on mixed `None` and `int` values, can raise at runtime [INFERRED]. | Define the report-row sort key and test one report list that holds both row shapes. |
| D10 | Note | | Task 9 holds the whole-plan regression run but depends only on Task 6. | plan:121, plan:128 | The final regression may not cover the changes of Tasks 7 and 8 if tasks run out of order. | Make Task 9 depend on Tasks 7 and 8. |
| D11 | Note | | The plan corrects a fourth place, `issue-closeout-coordinator-route.md:34`, where the spec says "three places". This expansion is in line with the spec's intent, and the sentence exists. | source:11; plan:111; issue-closeout-coordinator-route.md:34 "noticed through the `/sc:sweep` report as in the Completion duty" | None. | None needed. |
| D12 | Note | | The `worktree-too-large` word is tested only at `build` level, not in the CLI (agrees with T1 F2). | plan:75, plan:90 | Small. | Optional CLI case. |

## Coverage verdict (the ten unmapped rows)

- INF-004 (pure functions return a plain dict): covered. Task 4, plan:60 "pure functions over paths … that return plain dicts".
- INF-006 (approvals directory required and must exist): covered. Task 5 plan:72 and plan:75 (lstat refusal and its test); Task 6 plan:86 and plan:90 (required option, refusal word, exit 1).
- INF-008 (data, not authorization): covered in the task text (Constraints plan:20; Task 7 plan:100) but not pinned by any test. See D2.
- INF-019 (no state between wakes): covered. Task 5 plan:75 (two `build` calls give the same output; a renamed file vanishes); Task 4 plan:64 (adopted rows are not listed).
- INF-020 (read-only test with patched functions): covered, but weaker than the spec. Task 5 plan:76. See D1.
- INF-028 (`wake.md` unchanged): covered. Task 8 plan:111 and plan:115. A Grep of `wake.md` for discover, `result.md` and `stage.md` found nothing, so there is no discovery step that would need the extra line.
- INF-029 (sweep sentence removed from the contract): covered. Task 7 plan:104, which checks both the "noticed through" and the "found through" wording.
- INF-030 (registration test): covered. Task 6 plan:89, extending tests/cli/test_issue_pipeline_registered.py:15 (the existing `plan-hash` assertion).
- INF-036 (read-only property list): covered. plan:20, plan:63 and plan:76, with the gaps in D1 and D7.
- INF-037 (`copies` above 1 means report and act on none): covered. Task 5 plan:72 and plan:75 (`copies` of 2); Task 7 plan:100 and plan:104 (contract clause and its pin).

Spec spans that the matrix itself misses: the output schema and counts keys (source:80, 93), sort order (source:117) and the no-`approved` rule (source:135). These are D3 and D2. Also absent from the matrix: "not added to any allowlist as a write verb" (source:51). The plan adds it to no allowlist, and the launch-level guard pattern does not match `pending-list` (src/superclaude/hooks/scripts/launch-level-guard.sh:577), so no action is needed there.

## Checked and found sound

- Task 1: `_read_prompts` has exactly two callers, at src/superclaude/cli/issue_watch/cycle.py:2008 and :2128. Its behaviour at cycle.py:1993-2001 matches the planned tests.
- Task 2: the forms match `PROMPT_PATTERN` and `NO_STAGE_PROMPT_PATTERN` (src/superclaude/cli/issue_watch/launch.py:33-52): four levels by five stages, plus Ready forms with no `none`. The boundary rule for `launch` (test_module_boundaries.py:62-66) allows the change, since it adds no import.
- Task 3: `_STAGE_LINE`, `_LEVEL_LINE` and `normalize_level` exist at stage_steps.py:68-76, and `MAX_BYTES` at :36.
- Task 4: `adopt_show` and `_read_row` behave as the plan says: `None` for a missing file, `row-invalid` for a non-regular or bad row, `no-row` when absent (src/superclaude/cli/issue_pipeline/approval_record.py:206-222, 301-307; states at :44). `FileStore.load` never writes (src/superclaude/cli/issue_watch/record.py:422-443). `Entry.updated_at` is a datetime (record.py:89). `predicates.format_utc` exists (predicates.py:53).
- Write-sign and membership scans: both cover `issue_pipeline` (test_security_invariants.py:1140-1147; test_membership_single_path.py:17, 48).
- Task 7 against the pinned contract tests: adding a step (0) before "(1) read `claim-status`" breaks none of them. Checked: `_leftover_rule_holds`, the step-swap mutation, the claim-stop ordering and the parity test (tests/skills/test_worker_contract.py:4853-4974), the adoption-source check (:4375-4379) and the "terminal send" rule (:4400-4405). The git and gh write-verb audit does not scan `core/` (:2801-2805).
- Task 6: the `claim_status_command` argument pattern exists to copy (src/superclaude/cli/issue_pipeline/cli.py:795-808, 885-901), as do `_DEFAULT_CONFIG` and `_config_for_repo` (:719-722).
- Task 8: the closeout-design test reads only line 3 and the F12 row (test_worker_contract.py:4666-4679), so editing line 34 is safe. The "found through" hit in issue-watcher-zero-setup-coder-handoff.md:27 is about `gh` and `PATH`, not the sweep.
- Task 9: the planned position exists in docs/designs/issue-watcher-live-test.md (Part B at :118, `Not observed` at :136), and line 3 holds the "has NOT been run" statement the plan keeps.

## Could not verify

- The contents of tests/skills/test_coordinator_startup_contract.py and tests/skills/test_issue_handoff_agreement.py (named in Task 7's dependents).
- The scope of tests/issue_watch/test_no_text.py.
- Whether `cycle.load_config` reads anything beyond the config file (only its signature and the approvers validator were seen). The D1 point that the CLI layer is untested still stands either way.
- Results of `make lint`, `make verify-sync` and the full pytest runs (no commands were run).
- That a mixed-key sort actually raises (D9 is [INFERRED]).

## Calibration (blind, confidence-calibrator, class sonnet; appended by the orchestrator)

```yaml
calibrator_model_class: sonnet
calibrator_diversity: full        # sonnet is not a reviewer class (reviewers: haiku, opus); it is the executor class (partition degraded)
C: 0.74
per_dimension: {citation_grounding: 0.85, coverage_completeness: 0.80, deviation_classification_clarity: 0.55, risk_surface_coverage: 0.70, recommendation_actionability: 0.80}
per_finding_confidence: {D1: 0.50, D2: 0.50, D3: 0.45, D4: 0.45, D5: 0.85, D6: 0.70, D7: 0.75, D8: 0.70, D9: 0.60, D10: 0.80, D11: 0.85, D12: 0.80}
calibrator_notes:
  D1: "Real; but a snapshot compare would still catch a new file in the watched directories, so Blocking is overgraded."
  D2: "Real; plan line 104 says each new sentence's removal fails its pin, which partly covers it."
  D3: "Real test-strength gap, not a decision or data loss; Blocking overgraded."
  D4: "Plan line 114 read literally cannot pass; real defect, Blocking a stretch."
  D5_to_D12: "Real; grades fit (D5-D9 Medium, D10-D12 Note)."
```
