# Tier 1 reflection card: estimator plan for issue 721 (UC-1, pre-execution)

- Mode: pre. Tier 1, pinned by `--tier 1`. Self-reported confidence: 0.88.
- Spec: `/home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-003358/source.md` (57 lines).
- Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-003358/TASK-WF-estimatorPlanSou-20261201-003358.md` (204 lines, 15 tasks). Plan line numbers below are lines of that file; spec line numbers are lines of `source.md`.
- Design: `.dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/source.md`. Requirements: `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`.
- Checked: 30 `path:line` claims of the plan against the real code (list in `artifacts/citation-checks.md`): 27 verified, 1 off by one (note), 2 false (B1, B2), 1 blind (M2), 1 not run.

## Coverage

- Pass 1 labelled ids: 0 (the spec uses FR-, R2-, DD- labels, which `ID_REGEX` does not match). Pass 2: 42 inferred rows, each quote verified verbatim on its cited line (`artifacts/inferred-rows.json`).
- Matcher (containment 0.6): 31 of 42 matched, `coverage_pct_union` 0.7381, `S_dev_density` 0.2619, `coverage_degraded: parsed-sparse`.
- The 11 matcher-unmapped rows, by reviewer reading (not by the matcher): INF-001 (nothing merges, plan:26), INF-027 and INF-030 (deferred on purpose, plan:20 and Task 15), INF-005 and INF-032 (allowance an owner value, Tasks 4 and 8), INF-035 (public data only, plan:25 and Task 5), INF-037 (no `.claude/` staging, plan:24 and Task 15), INF-039 (feature branch, plan:26) are covered by a Constraint or a task. INF-040 (Orca link flags never used) and INF-042 (`.dev/tasks/` always staged) are not stated in the plan (N3). INF-025 (the test list FR-15 to FR-23, FR-27 to FR-31, FR-37 to FR-44) is covered in part only (M3).
- Every deliverable of spec lines 29 to 36 maps to a task: lookup and filter scripts (Tasks 6 to 9), `refs/estimate.md` (Task 4), table (Task 5), registry (read by Tasks 5, 7, 8), agent and guard (Tasks 10, 11), existing-file edits (Tasks 4, 10, 12, 13), shadow records and `collect` (Task 14), promotion and command group (Tasks 1 to 3), deferred work on record (Task 15).

## Findings

Grades: `Blocking (<kind>)` means the plan, run as written, gives a wrong result, misses a required outcome, or breaks a test or a safety boundary. `Medium:` is a real weakness nothing rests on. `Note:` is wording or a small gap. Labels: HIGH, MED, LOW.

### F-B1. Blocking (Decision): Task 1 moves `transcripts.py`, which imports a module that only Task 2 moves. Label HIGH.

- Plan:32 puts `transcripts.py` among the Task 1 modules ("modules `visibility.py`, `survey.py`, `acquire.py`, `adapters.py` and `transcripts.py`") and plan:44 puts `build_dataset.py` in Task 2 ("Move `records.py`, `active_time.py`, `classify_paths.py`, `build_dataset.py`, `rebuild.py`, `table.py` and `backtest_baseline.py`").
- `.dev/estimation/tools/transcripts.py:30`: `from tools import adapters, build_dataset, visibility`, and `:163`: `build_dataset.jsonl(intervals, adapters.FIELDS), root)` (a real call, not only an import).
- Plan:35 requires `uv run pytest tests/estimate -q` to pass for the five moved test files, which include `test_transcripts.py` (plan:32). With package imports (plan:32) the module cannot import `build_dataset` before Task 2 creates it, so Task 1's own acceptance cannot be met.
- `.dev/estimation/tools/build_dataset.py:19` imports `active_time, records, visibility`, never `transcripts`, so moving `transcripts.py` and `test_transcripts.py` into Task 2 removes the cycle.

### F-B2. Blocking (Missing): Task 2 promotes `backtest_baseline.py` but keeps `findings_figures.py` out of the package, and `backtest_baseline.py` depends on it. Label HIGH.

- Plan:44: "The tools that stay as the frozen evidence generators are `findings_figures.py`, `proposal_figures.py`, `per_claim.py` and `scope_check.py`".
- `.dev/estimation/tools/backtest_baseline.py:33`: `from tools import findings_figures as ff`. It calls `ff.side` (`:107`), `ff.load_json` (`:202`), `ff.fig` (`:420`), `ff.pct` (`:431`), `ff.status` (`:451`), `ff.table_lines` (`:458`), `ff.floors_text` (`:482`), `ff.LINE_HOURS` (`:488`), `ff.render` (`:627`) and `ff.check` (`:632`); the docstring `:20-22` says `findings_figures.check` is its machine check.
- A module in `src/superclaude/cli/estimate/` cannot import from `.dev/estimation/tools/` (the wheel ships `src/**`, `.dev/` is not shipped, and plan:44 itself moves the dependency direction the other way with `sys.modules` stubs). Plan:48 still requires "the promoted `backtest.py` renders `baseline-arm0.md` byte-identical to the stored one". The plan names no shared module for the ten helpers, so Task 2 cannot be done as written.

### F-B3. Blocking (Wrong): the Task 13 acceptance test reads the pre-change text from `git show HEAD:`, which holds the label once the change is committed. Label HIGH.

- Plan:180: "the text of step 3 after the label equals the text before this change (... read from the file at its previous commit through `git show HEAD:` in the test, skipped when git is unavailable)".
- `claim.md:82` at HEAD begins "3. Resolve the level `<L>`." (no label). After the Task 13 change is committed, or in the CI checkout of the pull request that `/sc:pr-submit` opens, `HEAD` already contains "Launch level rule:", so "text after the label" no longer equals "HEAD text" and the test fails; before the commit it passes. A test that is green only until the change lands cannot serve as the acceptance line. Use a pinned literal (the six sentences of the digest, section 2.3) instead.

### F-B4. Blocking (Decision): Task 8's `working_time` and `projected_hours` cannot be computed under the shipped constants without breaking FR-23 or choosing an owner value. Label HIGH.

- Plan:115: "`working_time` (the class p50 of active hours and of elapsed hours at both ends, with n) ... and `projected_hours` equal to the class working time plus the allowance when `allowance_form` and `allowance` ... are both non-null, else equal to the working time with `allowance not set` stated (R2-2)". The same task states (plan:115) "the floor is `null`, meaning every class is thin, FR-23".
- `merged-requirements.md:557` (FR-23): "No thin class shows a median or a quantile, and none supplies the headline. With the floor unset, every class is thin." With the floor `null` as shipped (plan:68), no class has a p50 to put in `working_time`.
- Even for a class that has one, `working_time` is up to five figures (active hours at three idle thresholds, elapsed hours at two clock ends: `table.json` and `table-report.md:193-206`), and `projected_hours` is one number. Choosing which one is choosing the idle threshold or the clock end, both owner values (`policy.json:7-9`, `:22-24`; plan:22 "No value that Clay owns is chosen: idle threshold, ..., clock end"). `primary_idle_s` is `null` (plan:68).
- So a real claim in phase 1 records either a breach of FR-23 or no projection; R2-1 and R2-2 are met only on test fixtures that set a floor. The plan must say what `projected_hours` is when the floor, `primary_idle_s` or the clock end is null (for example: not computed, with the basis naming the missing owner value, and `working_time` listed as observed min-max for thin classes) and state which figure is used when they are set. The same unresolved field is written by Task 14 (plan:186) and read by Task 15 (plan:199).

### F-M1. Medium: path anchors and the gh-scan scope of the moved tests are not in Tasks 1 and 2. Label MED.

- Plan:32 and plan:44 ask only for import rewrites. Eight test files anchor on `__file__` with a depth that changes when they move to `tests/estimate/`: `test_acquire.py:13` (`Path(__file__).resolve().parents[1] / "policy.json"`), `test_active_time.py:8`, `test_build_dataset.py:12`, `test_records.py:10`, `test_survey.py:11`, `test_table.py:13`, `test_classify_paths.py:17`, `test_backtest_baseline.py:16`; `backtest_baseline.py:642` anchors `root` the same way. After the move `parents[1]` is `tests/`.
- `test_gh_calls.py:16`: `TOOLS = Path(__file__).resolve().parent`; its `tool_files()` scans that folder. After the move it scans `tests/estimate/`, finds no tool, and `test_every_gh_tool_has_a_driver` and `test_no_tool_names_a_write_subcommand_or_a_mutation` pass vacuously, while plan:37 says the test "still proves that every `gh` call in the package names its repository". Point `TOOLS` at the package folder and add a non-empty-scan assertion.

### F-M2. Medium: the data every new test reads is untracked, and one acceptance line cannot see changes. Label HIGH.

- `git ls-files .dev/estimation` prints 0 files and `git status --short .dev/estimation` prints `?? .dev/estimation/` (run in this review). Tests that will sit in tracked `tests/` read it: plan:48 (Task 2 rebuild comparison), plan:82 (Task 5 table comparison), plan:104 (Task 7 cross-check "on every record of `.dev/estimation/dataset/4ee616f7a807/dataset.jsonl`"), plan:85 (registry hash), plan:202 (Task 15 reads `.dev/estimation/evidence/`). The CI job `.github/workflows/test.yml:47` runs `pytest ... -n auto --maxfail=3` over `tests/`; with the folder absent those tests fail.
- The plan never says that `.dev/estimation/` (without `local/`) is staged with this change, and gives the tests no skip. Spec line 57 says only that `.dev/estimation/local/` is never committed; `visibility.py:10-11` documents the dataset folder as "(committed)".
- Plan:38 "`git diff --stat` shows no change to any file under `.dev/estimation/evidence/` or `.dev/estimation/dataset/`" is blind for the same reason: `git diff` never lists untracked files. Use the SHA-256 values of `proposal.md` (plan:49 already does for Task 2).

### F-M3. Medium: tests that the spec lists have no task. Label MED.

- Spec line 36: "unit tests under `tests/skills/test_issue_estimate_*.py` for FR-15 to FR-23 and FR-27 to FR-31, FR-37 to FR-44 including one real spawn if the host allows it, FR-25, FR-26, FR-46 fixtures".
- Not in any task (searched the plan for `Estimate check`, `FR-19`, `FR-22`, `invariance`, `real spawn`: no hit): FR-22 (`merged-requirements.md:556`: a Total outside the class range adds exactly one `Estimate check:` line); FR-19 (`:553`: "The estimate agent's input list contains no table path" and changing only the table leaves every piece unchanged); FR-27 (`:564`: a grep test that `refs/claim.md`, `refs/create.md`, the workers and the estimate agent do not restate the subsystem or complexity definitions); FR-37 over the agent's input list (`:577`: the grep covers "no file on the estimate agent's input list", and `refs/estimate.md` is on it; plan:144 tests the agent body only); FR-39 (`:579`: the invariance fixture; plan:128-133 has no such case); FR-42 real spawn (`:582`).

### F-M4. Medium: Task 5's table header lists fewer fields than the lookup validates. Label MED.

- Plan:79: "a header with the schema version, the snapshot identifier, the SHA-256 of the registry (`registry_sha256`) and of the definitions file (`definitions_sha256`), the idle thresholds as the illustrations of `.dev/estimation/policy.json`". Design section 3.2 (design `.dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/source.md:74-78`) also has `snapshot_date`, `source_commit`, `dataset_sha256`, `repositories_covered`, `policies` and `adopted_arm`.
- Task 8 (plan:115) validates "the schema, the hashes, the repository and the header fields (FR-65)" and the basis must print "the table's snapshot date and source commit" (`merged-requirements.md:555`, FR-21); FR-65 (`:614`) says a table missing a header field "counts as no table". With the Task 5 list the `repository not covered` cause (plan:118) has no field to test. Name the header fields in Task 5 (the design list), and say what `source_commit` is, since it must not break the byte-identical rebuild of plan:82.

### F-M5. Medium: `definitions_sha256` covers the file that holds the owner values, so every edit by Clay invalidates the table. Label HIGH.

- Plan:79 stores `definitions_sha256` of `refs/estimate.md`; plan:68 puts the constants block (`floor`, `allowance_form`, `allowance`, `primary_idle_s`, `band_simple_medium_h`) in that same file; plan:118 lists `definitions changed since the table` as a `no table:` cause; plan:85 adds a test that fails on a mismatch.
- Spec line 19: the allowance is an owner value "that Clay can change without a code change". Setting it changes the hash, so every claim records `no table: definitions changed since table` and the test fails until the table is rebuilt and committed. Hash the definitions text outside the constants block, or state in Task 4 and Task 8 that each owner-value edit is followed by `superclaude estimate build-table`.

### F-M6. Medium: the guard has no channel to learn the run identifier. Label MED.

- Plan:151: "the allowlist is built from the run identifier and the repository root (the run's own `input.md`, ...)". The hook is declared once in the agent's frontmatter (design `.dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/source.md:161`, "declared in the agent's own frontmatter"), so it receives only the tool input on stdin. Nothing in Tasks 9, 11 or 12 says how `<run-id>` or `<D>` reaches the script (an environment variable cannot be set per spawn by the orchestrator; a pointer file needs a fixed path). Task 11's acceptance (plan:154) passes payloads, not a spawn. Decide the channel in Task 11, or the allowlist is either empty or a wildcard (FR-43 forbids one).

### F-M7. Medium: `isolation: instruction-only` has a reader and no writer. Label MED.

- Plan:151 and plan:190 require `isolation: instruction-only` "when the guard flag is set" or "cannot run". The `apply` argument list (plan:115) has no such flag, Task 12 (plan:164) does not say how the orchestrator learns that the hook did not run, and Task 14 (plan:186) writes the field from nowhere. A guard-less run would then be recorded as guarded, which DD-3 (design `.dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/source.md:219`) exists to prevent.

### F-M8. Medium: "a more complex class gives a larger projection" (R2-1) is not what the evidence shows, and the plan calls R2-1 met. Label MED.

- Spec line 18: "so a more complex class gives a larger projection". `table-report.md:205`: Bug / complex (n 3) p50 elapsed at merge 10.651 against Bug / medium (n 4) 15.928, ratio 0.669, thin at 5, 10, 15; lines 195-204 show every simple and medium active-hours row as `n only`.
- Plan:119 tests only "different `working_time` and a stated `step_ratio`", and Task 15 (plan:199) reports R2-1 "in the table, the lookup `working_time` and `step_ratio`". The status file should say that the evidence does not show monotone growth with complexity and that the projection follows the class figures, not a rule.

### F-M9. Medium: the Task 4 constants block is open-ended and inconsistent with Task 15. Label LOW.

- Plan:68 ends the block with "`"band_simple_medium_h": null, ...}}`" and plan:72's test requires that "no other owner value in the block has a non-null value", without listing the owner values; spec line 56 lists twelve. Plan:68 also puts `.dev/estimation/subsystems.json` and a pointer to `.dev/estimation/evidence/proposal.md` in the block, while plan:199 forbids any `.dev/` path in `refs/estimate.md` ("no path of `.dev/`, because installed primitives are used in other projects"). List the owner keys in Task 4 and drop the contradiction.

### F-N1. Note: Tasks 6, 9, 11 and 14 do not end with `make sync-dev`, `make verify-sync` and the `src/superclaude` grep.

- Spec line 36: "every step ends with `make sync-dev` and `make verify-sync`, and `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` is checked". Plan:96-98 (Task 6), plan:131-133 (Task 9), plan:154-156 (Task 11, which writes a file under `hooks/`, outside `test_no_source_tree_path_in_skill_files`) and plan:189-191 (Task 14) omit it; only Task 15 (plan:204) runs it once at the end.

### F-N2. Note: the FR-46 and FR-16 fixtures are narrower than the requirements.

- Plan:169 checks that "`Effort estimate:` and `Complexity:` lines are byte-identical"; `merged-requirements.md:589` (FR-46) also names `spec-route`, the tier line, the chain row and `Level`. Plan:115 refuses two `Effort estimate:` lines; `:550` (FR-16) also fails two `Complexity:` lines. Plan:164 says `issue-summary.md` has 25 lines; the file has 24.

### F-N3. Note: the plan's Constraints leave out three spec constraints.

- Spec line 55: "`--issue` and `--pr` Orca link flags are never used", and the pull request goes through `/sc:pr-submit --monitor 3`; spec line 57: "`.dev/tasks/` is always staged". Plan:19-26 states the branch, the fork and "Nothing merges" but not these (searched `Orca`, `pr-submit`, `always staged`: no hit outside Task 14's read-only `orca worktree list`).

## Dependency order

Tasks 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15 follow their `Depends on` lines without a cycle. Task 1 and Task 2 do not (F-B1, F-B2). Task 4 does not need Task 3 (harmless).

## Design versus code (grounding digest section 10)

Nine of the ten items are handled by the plan (the tenth is F-M2): Wave 4 has no numbers (Task 12 adds a lettered step and `SKILL.md:88`), the `== 5` and five-refs tests are edited (Task 4), the new pin goes into `ISSUE_WORKER_PINS` (Task 10), the plugin tree has no issue skill (nothing mirrored), `SKILL.md` has no 16-hour copy (P2 only), the label is new text (Task 13), `_FRESHNESS_SCRIPTS` is the one registration (Task 11), the write-verb scan is named (Tasks 4, 6), `.dev/estimation/` is untracked (not handled: F-M2), the duplicated `tiers.md` heading is not copied.

## Rubric self-grade (0.00 to 1.00)

Citation grounding 0.90; coverage completeness 0.80 (matcher 0.7381, reviewer reading about 0.95, three real gaps: FR-19/22/27/37/39/42, Orca ban, staged rule); deviation-classification clarity 0.90; risk surface coverage 0.85; recommendation actionability 0.90. Mean 0.87.

## Corrections after calibration and the evidence gate (added by the orchestrator; the text above is left as the gate and the calibrator read it)

- The blind calibration gave C 0.81 (`artifacts/calibration.md`), not the self-reported 0.88 or 0.87. The evidence gate (`artifacts/evidence-validation.md`) dropped 2 of 152 citations.
- Dropped 1: the "(committed)" wording of the dataset folder is at `.dev/estimation/tools/visibility.py:9`, not `:10-11` (F-M2).
- Dropped 2 (F-N1): Task 11 does run `make sync-dev` and `make verify-sync` (plan:155) and lacks only the `grep -rn 'src/superclaude'` step; Tasks 6 (plan:96-98), 9 (plan:131-133) and 14 (plan:189-191) omit the make steps. Task 15 (plan:204) has `make lint`, `make sync-dev` and `make verify-sync` but no grep. The sentence "only Task 15 runs it once at the end" is withdrawn.
- F-B2 counts eleven `ff.` helpers, not ten (`backtest_baseline.py:486` also calls `ff.counted`), and the same defect reaches the moved tests: `.dev/estimation/tools/test_classify_paths.py:13` imports `per_claim` and `test_backtest_baseline.py:13` imports `findings_figures`, both tools that stay in `.dev/`.
- F-M6: "an environment variable cannot be set per spawn by the orchestrator" is `[INFERRED]` (no source read).
- F-B3: the six step-3 sentences are at `.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-003358/artifacts/grounding-digest.md:67-73`.
- Label meaning: HIGH marks a finding that, left alone, fails CI or breaks a stated owner requirement (it is separate from the grade); MED a real weakness; LOW wording or a small gap.
- The count line "30 claims: 27 verified, 1 off by one, 2 false, 1 blind, 1 not run" is 30 rows of `artifacts/citation-checks.md`: row 14 is the off-by-one (inside the 27 verified) and row 28 is the one row that covers B1 and B2.
- Union coverage fields are unchanged by the gate: no inferred row was dropped (42 of 42 verified), so `coverage_pct_union` 0.7381, `unmapped_requirements_union` and `S_dev_density` 0.2619 stand.
