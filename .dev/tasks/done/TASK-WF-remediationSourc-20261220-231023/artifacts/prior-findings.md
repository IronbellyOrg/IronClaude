# Reflect report (UC-1 pre-execution review of the remediation plan)

```yaml
contract_version: 1.9.0
status: partial   # the evidence validator dropped 2 citations (both corrected in this report; see evidence-validation.md)
mode: pre
tier_reached: 2
confidence_calibrated: 0.83
citations_total: 87
citations_revalidated: 87
citations_dropped: 2
citations_inferred: 0
citation_budget_policy: sampled   # more than 20 citations; the validator re-read every one
finding_counts: {blocking: 0, label_high: 0, medium: 7, note: 6}
reviewer_isolation: disabled
executor_class_resolved: false
t2_vendor_diversity: single
identity_mismatch_suspected: true
coverage_degraded: parsed-sparse
merge_method: adversarial
convergence_score: 1.0
t2_engine_effective: panel
```

## In plain words

Background: This reviews the plan `TASK-WF-remediationSourc-20261220-223431` (six tasks that make the question relay decide "which project do these asks belong to" the same way from the main checkout and from a worker worktree) against its spec before anything is built. Two reviewers (an analyzer and a QA reviewer) audited it, a debate between them reached full agreement, and the merged verdict is PASS.
What each answer does: No answer needed. The plan has no blocking problem; its author repairs the seven Medium findings (one pass), which `/sc:workflow` runs next.
Risks: The plan would be built with seven small weaknesses if left as it is: an unpassable-as-worded symlink test, no check of the "no new type errors" line, a CI formatting check that its own closing step skips, no method for the "fails on the old code" claim, an unnamed test helper, an over-broad "any worker worktree" sentence, and an undocumented limit for removed worktrees.

## Review inputs

- Spec: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/source.md`; tasklist: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/TASK-WF-remediationSourc-20261220-223431.md`.
- Coverage: parsed 3 of 3 (`coverage_pct` 1.0000); union 7 of 9 (`coverage_pct_union` 0.7778); `unmapped_requirements_union`: INF-005, INF-006 (covered in substance by the Constraints bullet and Task 6; the string rule cannot see it); `S_dev_density` 0.2222; `coverage_degraded: parsed-sparse` (6 inferred rows against 3 parsed rows) forced Tier 2.
- Tier decision: `.dev/reflect/pre-remediationSourc-20261220223628/artifacts/tier_decision.yaml` (Tier 1 calibrated 0.84; Tier 2 forced by the pre-filter and by rules 5 and 6).
- Reviewers: reviewer-1 sonnet analyzer (PASS, calibrated 0.83), reviewer-2 haiku qa (FAIL, calibrated 0.75; its two Blocking grades were withdrawn in the debate). The merge base is reviewer-1 (debate-performance tiebreaker, margin 0.0094). Debate artifacts: `.dev/reflect/pre-remediationSourc-20261220223628/adversarial/adversarial/` (diff-analysis.md, debate-transcript.md, base-selection.md, refactor-plan.md, merge-log.md, invariant-probe.md, scoring-record.json, validated-scoring.json).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "replace the body of `own_project_keys` (lines 187-199) so the keys come from `project_scope(Path(root))`" | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/source.md:11` | Task 1 (containment) |
| INF-002 | "rewrite `test_only_the_destination_projects_asks_are_kept` (lines 71-101) with a real `.git` pointer layout" | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/source.md:12` | Task 2 (containment) |
| INF-003 | "a look-alike folder `IronClaude-tools` beside the main checkout and under `worktrees` is dropped" | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/source.md:19` | Task 5 (containment) |
| INF-004 | "Run `uv run pytest tests/asks tests/lifecycle/test_launch_paths.py tests/sweep/test_relay_contract.py tests/sweep/test_scope.py tests/engine/test_import_boundaries.py -q`" | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/source.md:20` | Task 6 (containment) |
| INF-005 | "The change is limited to the files listed under Files." | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/source.md:21` | none (below 0.6) |
| INF-006 | "No new lint or type errors introduced." | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/source.md:22` | none (below 0.6) |

## Merged verdict and findings (adversarial merge)

The merged card follows unchanged; its provenance comments are kept.

## Verdict

<!-- Source: Base (original, modified), Change #1: kept PASS, stated "no Blocking finding after the debate", dropped the "agrees with the Tier 1 card" framing -->

PASS: no Blocking finding after the debate; both advocates graded the plan PASS with Medium findings in Round 2, and each Medium is a one-line repair that changes no requirement, acceptance outcome or implementability.

## Findings

<!-- Source: Base (original, modified), Changes #2 to #10: Variant 1 findings re-ordered and merged with Variant 2, the debate and the invariant probe; citations corrected per Change #10 -->

### F1: Medium, the symlink acceptance wording cannot hold under strict equality

<!-- Source: Base (original, modified) V1 F3, merged with Variant 2, F1, per Change #2 (C-001, X-002); citations corrected per Change #10 -->

- Claim: Task 5 says a symlink to the worker worktree used as the root "yields the same keys as its real path" and also that "the raw key of the symlink is kept too" (tasklist:98). Both cannot hold under literal equality. Task 1 keeps the raw `_project_key(root)` (tasklist:42) while `project_scope` resolves the root (scope.py:76), so the symlinked root's set is the real path's set plus the link's own key whenever the link's path differs from its real path. Equality holds only if the link sits inside `worktrees/<Project>/`, where `iterdir()` lists it; the plan never says where the link is created. A test written as literal equality fails against the correct Task 1 code. source.md:19 has the same wording.
- Evidence: tasklist:42, :98, :101 (Task 5 acceptance); scope.py:76 (root resolved), scope.py:67 (worktree folder resolved); source.md:19.
- Why Medium: tasklist:98 (the parenthetical) and tasklist:42 fix the intent; only the assertion shape is wrong. No requirement changes.
- Fix/Effect: Assert that (the symlinked root's keys minus the link's key) equals the real path's keys, and that the link's key is present; name where the link is created. Effect: Task 5's acceptance becomes passable.

### F2: Medium, no closing check for the type half of source.md:22

<!-- Source: Variant 2, F2, merged per Change #3 (with Variant 1 F5; C-002, X-003); citations as in the debate -->

- Claim: source.md:22 says the change adds no lint or type errors. Task 6 closes on `make lint` (tasklist:116), which is the architecture checks plus ruff only; nothing in the plan checks types, and the repo has no type gate, so a type regression would pass the plan's acceptance. Graded Medium, not Blocking: source.md:22 is an unnumbered line, the spec's own verification method is `make test` and `make lint` (source.md:20), the correction is one added closing line, and no task, test or REQ changes. The new body is about nine lines (tasklist:32-39), so the type risk is small (reasoned, mypy not run).
- Evidence: source.md:20, :22; tasklist:116; Makefile:48-50 (`lint` is `lint-architecture` plus `uv run ruff check .`); Makefile:399-530 (no type step in the architecture checks); test.yml:100-106 (CI lint job runs ruff only); pyproject.toml:55 (mypy is a dev dependency only) and pyproject.toml:210 (`[tool.mypy]` block, `check_untyped_defs = true`); no mypy hit in the Makefile, `.pre-commit-config.yaml` or `.github`.
- Fix/Effect: Add a closing line to Task 6: a mypy comparison on `src/superclaude/cli/asks/relay.py` against an error baseline taken from `git show HEAD:<file>` in a scratch copy, or record that `make lint` is the repository's type check, per source.md:20. A reviewer cannot delete a spec acceptance line, so "drop the wording" is not offered. Effect: the type line gets evidence that separates old errors from new ones.

### F3: Medium, CI runs `ruff format --check`, but `make lint` and Task 6 do not

<!-- Source: Debate Round 2 (round2-advocate-1.md new evidence, verified in round2-advocate-2.md), merged per Change #4 -->

- Claim: CI runs `ruff format --check src/ tests/` (test.yml:104-106); `make lint` has no format check (Makefile:48-50); Task 6 closes only on `make lint` (tasklist:116). A badly formatted new test would pass the plan's acceptance and fail CI. Mitigation exists only if hooks are installed: `.pre-commit-config.yaml:126-133` has a ruff-format hook. It is also a spec-level gap, because source.md:20 prescribes `make lint`; it is not a named requirement.
- Evidence: test.yml:100-106; Makefile:46-50; tasklist:116; .pre-commit-config.yaml:126-133; source.md:20.
- Fix/Effect: Add `uv run ruff format --check src/superclaude/cli/asks/relay.py tests/asks/test_asks.py` to Task 6's acceptance (mirrors test.yml:104-106). Effect: the plan's closing check matches the CI format step.

### F4: Medium, "fails against the old code" names no way to check it

<!-- Source: Base (original, modified) V1 F1, per Change #5 (C-004): kept as Medium with the method added -->

- Claim: Tasks 3 and 4 require the new tests to "fail against the old code" (tasklist:75 and tasklist:88) but name no method. After Task 1 the old body is gone, and a bare `git stash` is barred in this environment. A weak helper layout could make a new test pass on the old code too, unnoticed. The old body at relay.py:187-199 lists `Path(root).parent` (relay.py:190), so from a main-checkout root it keeps `OtherProject`, which is why the Task 3 test should fail there.
- Evidence: tasklist:75, :88; relay.py:187-199, relay.py:190.
- Fix/Effect: Name a method in the Task 3 and Task 4 acceptance: run the new tests against a scratch copy of `git show HEAD:src/superclaude/cli/asks/relay.py`, or run them before applying Task 1. Effect: the "fails against the old code" line becomes checkable; no requirement changes.

### F5: Medium, the Task 3 helper has no name or return shape, and Task 5 needs layouts it does not build

<!-- Source: Base (original, modified) V1 F2, merged per Change #6 with C-005 and the Variant 2 advocate's Round 2 point -->

- Claim: Task 3 says "a small helper" (tasklist:72) with no name, parameters or return shape, yet Tasks 4, 5 and 6 depend on it (tasklist:85, :98, :111). The helper builds one fixed layout. Task 5 needs variants it does not build: no `worktrees/<name>` folder, no `.git`, a malformed `.git`, an external linked worktree and a symlink; Task 6 needs the main and worker roots plus the key functions. The missing name alone is a Note; the mismatch with Task 5 is the Medium part.
- Evidence: tasklist:72, :85, :98, :111.
- Fix/Effect: In Task 3, state the helper's name and return value (the paths it returns). In Task 5, say the variant layouts are built inline from `tmp_path`. Effect: Tasks 4 to 6 can be written without guessing the helper.

### F6: Medium, "any worker worktree" is true only for a worker inside the worktree folder

<!-- Source: Invariant probe INV-003 (fault-finder, MEDIUM, unaddressed), merged per Change #7 -->

- Claim: The Goal (tasklist:15) says the same key set comes from the main checkout and from "any worker worktree", and REQ-1238001 (source.md:16) says the same of "a worker worktree of the project" without a limit. Task 5 says an external linked worktree keeps its own root key outside the worktree folder (tasklist:98), so its set is a strict superset. Equality holds only for a worker that is a direct child of the worktree folder, the only case Task 4 builds.
- Evidence: tasklist:15, :98; source.md:16; INV-003.
- Fix/Effect: Narrow the Goal and REQ wording to a worker worktree inside the project's worktree folder. Effect: the stated outcome matches what Tasks 4 and 5 test.

### F7: Medium, workers whose worktree folder is already removed are not in the key set

<!-- Source: Invariant probe INV-017 (fault-finder, MEDIUM), with INV-016 as a reading note, merged per Change #8 -->

- Claim: The sweep reads transcripts of in-scope worker folders "whether or not it still exists" (probes.py:2063; the comment at probes.py:2002-2003 says the same), and a joined row carries `project_key` equal to the transcript folder name (report.py:1098-1102), so the `orca:` exemption does not apply. If the worktree folder is removed, `iterdir()` no longer lists it and the ask is dropped. This is the same as before the fix, but it makes "keeps worker asks" untrue for removed worktrees.
- Reading note (INV-016): rows already stored are not touched. `pending_relays` and `send` have no key filter (store.py:274-296, relay.py:543); the plan excludes migration on purpose (tasklist:21) and Task 6 pins "stays pending". Read "drops foreign-project asks" as "for newly scanned asks".
- Evidence: probes.py:2063 and :2002-2003; report.py:1098-1102; store.py:274-296; relay.py:543; tasklist:21.
- Fix/Effect: Document it as a known limit in Task 1's docstring text (tasklist:42) and in Task 1's acceptance (tasklist:45). Effect: the limit is stated, not hidden.

### F8: Note, Task 5 lists six layouts but says "five tests"

<!-- Source: Debate Round 2 (round2-advocate-1.md item 4; round2-advocate-2.md final grades), merged per Change #9; INV-008 agrees -->

- Claim: tasklist:98 lists six layouts (look-alike folders, no worktree folder, no `.git`, malformed `.git`, symlink, external worktree) with "one test each"; tasklist:101 says "each of the five tests". "Five" is consistent only if no-`.git` and malformed-`.git` are one test with two cases, which the plan does not say.
- Evidence: tasklist:98, :101.
- Fix/Effect: Say six tests, or one parametrized test for the no-`.git` and malformed-`.git` layouts.

### F9: Note, key sets assume `tmp_path` has no symlinked ancestors

<!-- Source: Base (original, modified) V1 F4, per Change #9; citation lines corrected per Change #10 -->

- Claim: `project_scope` and `_known` resolve paths (scope.py:76, scope.py:67), so key sets assume `tmp_path` has no symlinked ancestors. Existing tests use `tmp_path.resolve()` (test_decision_cursor.py:116, test_asks.py:598).
- Evidence: scope.py:67, :76; test_decision_cursor.py:116; test_asks.py:598.
- Fix/Effect: The Task 3 helper should use `tmp_path.resolve()`.

### F10: Note, a stale "keep the comment" instruction and an untouched Start-state line

<!-- Source: Base (original, modified) V1 F6, per Change #9 -->

- Claim: Task 1 says to keep the comment that the folder encoding is lossy and that keys are compared against real folders (tasklist:42). The old comment (relay.py:185-186) says "compare against the real sibling folders instead"; after the change the folders are no longer siblings of the root, so the comment needs rewording. The "Start state" line (tasklist:49) points at relay.py:306 (`discover_project_run`), which this change does not touch (harmless).
- Evidence: relay.py:185-186, :306; tasklist:42, :49.
- Fix/Effect: Reword the comment instruction in Task 1; the Start-state line needs no change.

### F11: Note, the coverage inventory is incomplete (defect is in the working file, not the plan)

<!-- Source: Variant 2, F3, merged per Change #9 and graded Note (C-003); the plan's INF-005/INF-006 labels are carried as named there -->

- Claim: The reflect coverage matrix represents only the look-alike-folder clause of the spec's edge-case list. It omits missing worktree folders, absent and malformed Git metadata, stored-row closure, symlink roots and externally linked worktrees, and its nine-unit denominator is incomplete (INF-005, INF-006 in the refactor plan). The plan covers these items: every source.md:19 item has a test in Task 5 or Task 6. The defect sits in the orchestrator's `coverage-matrix.md`, not in the plan.
- Evidence: source.md:7-11, :19-20; `.dev/reflect/pre-remediationSourc-20261220223628/artifacts/coverage-matrix.md:22-38`; tasklist:98-116.
- Fix/Effect: No plan edit. Effect when the orchestrator regenerates the matrix: a complete inventory and denominator.

### F12: Note, a developer guide line outside the two-file limit still says "sibling folders"

<!-- Source: Invariant probe INV-014, merged per Change #9 -->

- Claim: `docs/developer-guide/orchestration-cli-internals.md:48` says "its sibling folders", the rule the change replaces. The file limit (tasklist:19, source.md:21) forbids editing it.
- Evidence: docs/developer-guide/orchestration-cli-internals.md:48; tasklist:19; source.md:21.
- Fix/Effect: Record it as a follow-up, or widen the file list (a decision for the plan's owner).

### F13: Note, optional assertions and a key-encoding pin

<!-- Source: Invariant probe INV-013, INV-018 and INV-011, merged per Change #9; INV-011 is placed here because the refactor plan lists it as a source for the Notes without naming a finding -->

- Claim: (a) No assertion covers `expired_asks` (relay.py:229) or `record_scan` (decision_ingest.py:335) from both layouts; the shared single function is the argument for skipping them, and `record_scan` is indirectly covered by test_decision_cursor.py:114-129 (INV-013). (b) The new tests build keys with `relay._project_key`, the function under test; the real key comes from `probes._project_key` (probes.py:1326-1328) and `transcript_path.parent.name` (report.py:1098-1102). The regexes are identical today and nothing pins them together (INV-018). (c) The key encoding is lossy (relay.py:171): a child `tools-issue-5` of the worktree folder and a foreign `worktrees/IronClaude-tools/issue-5` can encode alike (INV-011); document it as a known limit.
- Evidence: relay.py:171, :229; decision_ingest.py:335; test_decision_cursor.py:114-129; probes.py:1326-1328; report.py:1098-1102.
- Fix/Effect: Optional: assert `expired_asks` and `record_scan` from both layouts, and add one test that pins `relay._project_key` to `probes._project_key`.

## Finding counts

<!-- Source: Base (original, modified), counts recomputed for the merged set F1 to F13 -->

finding_counts: blocking=0 medium=7 note=6 label_high=0

## Checks and limits

<!-- Source: Base (original, modified), "What was checked" of Variant 1 with Variant 2's checks and the debate's limits; scope.py citations corrected per Change #10 -->

Checked against the live files (read-only):

- Task 1 against the live code: relay.py:32 imports `project_scope`; old body relay.py:187-199; docstrings relay.py:175-177 and :205-206; dependents relay.py:210, :229, :469 and decision_ingest.py:335; `_in_project` relay.py:220-224; expiry relay.py:213-214; no-root rule relay.py:95-96; store.py:262-264 sets `coverage_excluded` from a stored `expired_at`; test_import_boundaries.py:43 already lists `superclaude.cli.sweep.scope`.
- Task 1's snippet against scope.py: an unknown scope gives `folders == (root,)` (scope.py:37-38); a missing `.git` raises `OSError` and gives unknown (scope.py:83-86); a malformed pointer gives unknown (scope.py:90-91); for a known worktree, `main` and `worktree_folder` come out as the layouts expect (scope.py:102-110). The root is resolved at scope.py:76 and the worktree folder at scope.py:67. These line numbers were re-read at merge time (scope.py has 134 lines).
- Tasks 2 to 6 against other tests: Task 2's layout resolves to a known scope with order A, B, D; existing tests with a root under `tmp_path` (test_asks.py:104-122, :598-606, :1893-1921; test_decision_cursor.py:60-129; test_module_relay.py:295-303) are not broken by Task 1 (raw root key kept, or a main checkout with a `.git`). Task 6 works as written (store.py:249-254, :268; relay.py:491).
- Requirement coverage: REQ-1238001, REQ-1238002 and REQ-1238003 map to Tasks 4, 3 and 6; every item in the source.md:19 "also cover" list has a test in Task 5 or Task 6, apart from the F1 wording problem.
- Variant 2's checks: all six tasks, the three numbered requirements, the remaining spec obligations, the coverage matrix, scope resolution, ownership and stored-row tests, and the test and lint target definitions.
- Debate checks: no repo type gate (Makefile, `.pre-commit-config.yaml` and `.github` have no mypy hit; only test.yml, boundary-guard.yml and contract3-generator-constraint-lint.yml exist as workflows); CI runs `ruff format --check` (test.yml:104-106). tasklist:47 already puts `git diff --stat` in Task 1's acceptance, so the file limit at source.md:21 is partly covered and no finding is raised for it.

Not checked, and limits:

- Nothing was run (the brief requires read-only): no tests, mypy or ruff. Runtime pass or fail results are unverified.
- Whether relay.py already has mypy errors is unknown; the `ProjectScope` field annotations were not read; the `_project_key` signature for the `str(f)` calls was not checked.
- The symlink placement case (F1) was reasoned, not executed.
- tests/coord_watch, tests/engine and tests/sweep were not read exhaustively. Codegraph was stale and is used for no claim.
- Variant 1's claim that every cited line was checked is not carried: four of its scope.py citations pointed past the end of the 134-line file; the corrected lines are scope.py:76, :67, :83-86, :90-91 and :102-110.

## Repair list for the plan's author

<!-- Source: Variant 2 advocate "Repairs the plan's author must make" (round2-advocate-2.md) and Variant 1 advocate final grades, merged per Changes #2 to #8; the F6 and F7 repairs come from the invariant probe INV-003 and INV-017 -->

The Medium findings F1 to F7 only. Line numbers are those of the plan file at the time of this review.

1. F1, Task 5 (clause at tasklist:98 and acceptance at tasklist:101).
   - Replace the symlink clause with: "a symlink to the worker worktree, created at <a named place, for example `tmp_path/link-to-issue-7`, outside the worktree folder>, used as the root yields the real path's keys plus the link's own key".
   - Add to the acceptance: "The symlink test asserts that the symlinked root's keys minus `_project_key(str(link))` equal the real worker root's keys, and that `_project_key(str(link))` is in the symlinked root's keys."
2. F2, Task 6, acceptance line at tasklist:116. Add: "For source.md:22: run mypy on `src/superclaude/cli/asks/relay.py` before and after the change (the baseline from a scratch copy made with `git show HEAD:src/superclaude/cli/asks/relay.py`) and show no new error; or record that `make lint` is the repository's type check, per source.md:20."
3. F3, Task 6, acceptance (next to tasklist:116). Add: "`uv run ruff format --check src/superclaude/cli/asks/relay.py tests/asks/test_asks.py` reports nothing to reformat."
4. F4, Task 3 acceptance (tasklist:75) and Task 4 acceptance (tasklist:88). Add to each: "To show the new tests fail against the old code, run them before applying Task 1, or against a scratch copy of `git show HEAD:src/superclaude/cli/asks/relay.py`, and record which assertion fails."
5. F5, Task 3 body (tasklist:72) and Task 5 body (tasklist:98).
   - In Task 3, name the helper (for example `_build_project_layout(tmp_path)`) and say what it returns (the paths of the main checkout, the worker worktree, `OtherProject` and the foreign worker).
   - In Task 5, add: "Variant layouts (no `worktrees/<name>` folder, no `.git`, malformed `.git`, symlink, external worktree) are built inline from `tmp_path`, not by the Task 3 helper."
6. F6, Goal (tasklist:15) and Task 4 acceptance (tasklist:89).
   - In the Goal, replace "any worker worktree of the project" with "a worker worktree inside the project's worktree folder".
   - Add to the Task 4 acceptance: "The equality holds for a worker that is a direct child of the worktree folder; the set from an external linked worktree is a superset (Task 5)."
   - REQ-1238001 (source.md:16, "a worker worktree of the project") has the same unrestricted reading; flag it for the spec's owner, since source.md is not edited in this review.
7. F7, Task 1 body (docstring text at tasklist:42) and Task 1 acceptance (tasklist:45). Add to both: "The keys cover only worktree folders that still exist; an ask from a worker whose worktree folder is already removed is not in the set (known limit, unchanged by this change); for rows already stored, read the outcome as 'for newly scanned asks'."

## Provenance

<!-- Source: Base (original, modified), a per-finding source map written at merge time -->

| Merged item | Source | Plan change |
|---|---|---|
| Verdict | Variant 1 Verdict (modified), X-001 (both advocates, Round 2) | #1 |
| F1 | Variant 1 F3 + Variant 2 F1; C-001, X-002 | #2 |
| F2 | Variant 2 F2 + Variant 1 F5; C-002, X-003 | #3 |
| F3 | Debate Round 2 new evidence (round2-advocate-1.md), verified in round2-advocate-2.md | #4 |
| F4 | Variant 1 F1; C-004 | #5 |
| F5 | Variant 1 F2; C-005; Variant 2 advocate Round 2 | #6 |
| F6 | Invariant probe INV-003 | #7 |
| F7 | Invariant probe INV-017; INV-016 as a reading note | #8 |
| F8 | Debate Round 2 (Task 5 six versus five); INV-008 agrees | #9 |
| F9 | Variant 1 F4 | #9 |
| F10 | Variant 1 F6 | #9 |
| F11 | Variant 2 F3; C-003 | #9 |
| F12 | Invariant probe INV-014 | #9 |
| F13 | Invariant probe INV-013, INV-018, INV-011 | #9 |
| Citations in F1, F9 and Checks | scope.py:76, :67, :83-86, :90-91, :102-110 (corrected from four Variant 1 citations that pointed past the end of the 134-line file), CORR-1 of base-selection.md | #10 |
| Repair list | round2-advocate-2.md "Repairs the plan's author must make", round2-advocate-1.md final grades, INV-003, INV-017 | #2 to #8 |

Not carried, per the refactor plan: Variant 2's FAIL verdict and its two Blocking grades (withdrawn in Round 2); its Blocking grade for the type line; its above-Note grade for the matrix gap; Variant 1's "drop the type wording" remedy; Variant 1's "every cited line checked" claim. Variant 2's model self-report (GPT-5.5) is recorded as identity_mismatch_suspected and is not merged into the verdict.

## Findings block

<!-- Machine-readable copy of F1 to F13 above, added after the merge so that `remediate.py medium-ids` can read the Medium ids (the merged report had no findings-v2 block). Same grades and claims as the sections above; no new finding. The `anchor` of a MAJOR row is a string that occurs in the plan. -->

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 5 wants a symlinked root to yield the same keys as its real path and also keeps the link's raw key; both cannot hold under strict equality.","refs":["REQ-1238001"],"anchor":"yields the same keys as its real path","citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/TASK-WF-remediationSourc-20261220-223431.md","line_start":98,"line_end":98,"quote":"yields the same keys as its real path"},{"role":"spec","path":"src/superclaude/cli/sweep/scope.py","line_start":76,"line_end":76}]}
{"id":"F2","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"No closing check covers the type half of source.md:22; make lint is architecture checks plus ruff and has no type step.","refs":[],"anchor":"`make lint` reports no new finding in the two changed files","citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/TASK-WF-remediationSourc-20261220-223431.md","line_start":116,"line_end":116,"quote":"make lint` reports no new finding"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/source.md","line_start":22,"line_end":22}]}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"CI runs ruff format --check on src and tests, but make lint and Task 6's closing check do not.","refs":[],"anchor":"`make test` reports no new failure","citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/TASK-WF-remediationSourc-20261220-223431.md","line_start":116,"line_end":116,"quote":"make test` reports no new failure"},{"role":"spec","path":".github/workflows/test.yml","line_start":104,"line_end":106}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Tasks 3 and 4 say the new tests fail against the old code but name no way to check it after Task 1 removes the old body.","refs":["REQ-1238001","REQ-1238002"],"anchor":"Both tests pass against the Task 1 code and fail against the old code","citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/TASK-WF-remediationSourc-20261220-223431.md","line_start":88,"line_end":88,"quote":"fail against the old code"},{"role":"spec","path":"src/superclaude/cli/asks/relay.py","line_start":187,"line_end":199}]}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The Task 3 helper has no name or return shape, and Task 5 needs layout variants the helper does not build.","refs":["REQ-1238002"],"anchor":"add a small helper that builds one project layout","citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/TASK-WF-remediationSourc-20261220-223431.md","line_start":72,"line_end":72,"quote":"add a small helper that builds one project layout"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/TASK-WF-remediationSourc-20261220-223431.md","line_start":98,"line_end":98}]}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"The Goal says the same key set from any worker worktree; that holds only for a worker inside the project's worktree folder.","refs":["REQ-1238001"],"anchor":"any worker worktree of the project","citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/TASK-WF-remediationSourc-20261220-223431.md","line_start":15,"line_end":15,"quote":"any worker worktree of the project"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/TASK-WF-remediationSourc-20261220-223431.md","line_start":98,"line_end":98}]}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Workers whose worktree folder is already removed are not in the key set; the limit is not documented in Task 1.","refs":["REQ-1238001"],"anchor":"it returns the keys of the root, the main checkout, the worktree folder and each real child directory of the worktree folder","citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/TASK-WF-remediationSourc-20261220-223431.md","line_start":45,"line_end":45,"quote":"each real child directory of the worktree folder"},{"role":"spec","path":"src/superclaude/cli/sweep/probes.py","line_start":2063,"line_end":2063}]}
{"id":"F8","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 5 lists six layouts but its acceptance says five tests.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/TASK-WF-remediationSourc-20261220-223431.md","line_start":98,"line_end":101}]}
{"id":"F9","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Key sets assume tmp_path has no symlinked ancestors; the helper should use tmp_path.resolve().","refs":[],"citations":[{"role":"spec","path":"src/superclaude/cli/sweep/scope.py","line_start":76,"line_end":76}]}
{"id":"F10","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 1 says keep the lossy-encoding comment, but its wording about real sibling folders goes stale after the change.","refs":[],"citations":[{"role":"spec","path":"src/superclaude/cli/asks/relay.py","line_start":185,"line_end":186}]}
{"id":"F11","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The reflect coverage inventory is incomplete; the defect is in the orchestrator's working file, not in the plan.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-223431/source.md","line_start":19,"line_end":20}]}
{"id":"F12","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"A developer guide line outside the two-file limit still says sibling folders; record it as a follow-up.","refs":[],"citations":[{"role":"spec","path":"docs/developer-guide/orchestration-cli-internals.md","line_start":48,"line_end":48}]}
{"id":"F13","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Optional assertions for expired_asks and record_scan, a pin between the two key functions, and the lossy-encoding limit are not covered.","refs":[],"citations":[{"role":"spec","path":"src/superclaude/cli/asks/relay.py","line_start":171,"line_end":171}]}
```
