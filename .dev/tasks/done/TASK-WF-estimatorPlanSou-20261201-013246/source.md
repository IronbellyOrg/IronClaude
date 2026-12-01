---
title: "Build the claim estimator (#721): phase P1 in full, the switch prepared but not made"
type: feature
format: spec
status: approved by Clay for directed execution (his message of 30 Nov 2026, relayed by the supervising session)
input: .dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/source.md
created: 2026-12-01
---

# Build the claim estimator (#721)

## Approval and why this plan exists

The evidence phase (P0) of issue 721 is finished and archived at `.dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/`. Clay's words about the next step, sent through the supervising session on 30 Nov 2026: "once the evidence is gathered we have to also build the fucking estimator". The restart brief adds: write the plan for the estimator phases from the evidence and run it in the same run; do not stop to ask for another approval; the work is the claim effort and complexity estimate, its rubric, and the launch-level rule that depends on the 16-hour line. Requirement FR-66 of the design (nothing under `src/` before Clay approves) is therefore met for the work named here. Nothing in this plan merges to `master` or `integration`.

Clay's two requirements, which every part of the build keeps:

1. R2-1: projected time varies with complexity. The estimate the claim computes and records is looked up per class (issue type plus complexity), so a more complex class gives a larger projection. The class figures and their step ratios come from the evidence table.
2. R2-2: the projection allows for human reply wait, interruptions and downtime, measured separately (they are three components in the evidence), and the standard allowance is an owner value that Clay can change without a code change: stored in one constants block, null until Clay sets it, never chosen by the build.

## The design this plan builds

The design is `.dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/source.md` (sections 2 to 9; read it, it is the specification). It is built on `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` (FR-1 to FR-71, O-1 to O-21). The evidence it is built from is in `.dev/estimation/evidence/` (`proposal.md`, `findings.md`, `registry-per-claim.md`, `baseline-arm0.md`, `source-survey.md`, `README.md`), the snapshot `.dev/estimation/dataset/4ee616f7a807/` (`dataset.jsonl`, `table.json`, `table-report.md`, `manifest.json`), the draft registry `.dev/estimation/subsystems.json`, the draft pre-registration `.dev/estimation/preregistration.draft.json`, `.dev/estimation/policy.json` and the P0 tools in `.dev/estimation/tools/`.

## Scope of this plan

In scope (design phase P1 "Shadow", additive only; build steps 4 to 7 of section 8 of the design):

- `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py` (validate-breakdown, classify, apply; stdlib only, Python 3.10, JSON on stdout; the phase 2 and phase 3 headline logic of section 3.5 is built and tested but not used while the constants block says phase 1), and `scripts/estimate_filter.py`.
- `refs/estimate.md` (definitions of subsystem, complexity and time basis, and the one machine-read constants block with `phase: 1`, `floor: null`, `registry_path`, `table_path`, `primary_idle_s: null`, `band_simple_medium_h: null`; this plan adds to that block the owner value for the standard allowance of R2-2: `allowance_form: null` and `allowance: null`, meaning no allowance is applied until Clay sets it).
- `data/estimate-table.json`: the aggregate-only reference table built from the snapshot `4ee616f7a807` (public repositories only, counts and quantiles per class with n, no per-record data, no issue numbers), carrying the per-class working time (active hours and elapsed hours at both clock ends), the overhead components per class (human wait, interruption, downtime, kept apart) and the class step ratios, so R2-1 and R2-2 are answerable from it; and the `Estimate basis:` forms of section 3.5 of the design, extended so the basis names the class, its n and the allowance state (none set, or form and value).
- The draft registry placed where the design says (`.dev/estimation/subsystems.json`, a proposal that Clay reviews with the per-claim table `registry-per-claim.md`; nothing routes by it in phase 1).
- `src/superclaude/agents/issue-estimator.md` (new agent, tier pin equal to `issue-worker-t2`, tools Read, Grep, Glob, Write, no Bash) and the guard hook `src/superclaude/hooks/scripts/estimate-agent-guard.sh` with its install entry; the first act of that step is to read the hook input reference to fix the UNVERIFIED field names of the design (section 10) and to check whether a frontmatter hook runs under `bypassPermissions`; design decision DD-3 (record `isolation: instruction-only` when the guard cannot run) applies.
- Changes to existing files exactly as the P1 column of section 6 of the design: `refs/claim.md` Wave 4 (step 4b: filter, spawn the estimate agent, `validate-breakdown`, `classify`, `apply`, shadow record; a failure never stops the claim) and Wave 5 step 3 (add the label "Launch level rule" at its start, keep every pinned sentence and the order), `refs/tiers.md`, `templates/issue-summary.md`; `tests/skills/test_issue_protocol.py:895-927` must stay unedited and green (FR-46).
- Shadow records and `superclaude estimate collect`, and the promotion of the P0 tools into the package `src/superclaude/cli/estimate/` behind one new command group `superclaude estimate` registered in `src/superclaude/cli/main.py` (build-dataset, build-table, backtest, collect); the P0 tests move with the code. Shadow records go to `.dev/estimation/shadow/`, which this plan adds to the estimation `.gitignore` until Clay decides whether they are tracked (the design names that as Clay's call).
- Tests as in section 8 of the design (unit tests under `tests/skills/test_issue_estimate_*.py` for FR-15 to FR-23 and FR-27 to FR-31, FR-37 to FR-44 including one real spawn if the host allows it, FR-25, FR-26, FR-46 fixtures); every step ends with `make sync-dev` and `make verify-sync`, and `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` is checked against the allowed list.

Out of scope, blocked, and to be listed in the plan as deferred on purpose (not dropped):

- The P2 "switch commit" (flip `phase` to 2, move the new definitions into the launch inputs, remove the guess from the accuracy worker, change the 16-hour cutoff text and every restated copy of it, edit `tests/skills/test_issue_protocol.py`). Its design precondition is that issue 772 has merged ("one commit after #772 merges"); on 1 Dec 2026 (read-only `gh api` read of `IronbellyOrg/IronClaude`) issue 772 is open, as are 773, 774, 899, 918, 923 and 930, and issue 891 is closed. FR-48 also needs Clay's approval of a before-and-after route table, which this plan produces the inputs for but does not decide. The plan must name this as the single blocker and record what unblocks it.
- P3 adoption: it needs prospective shadow records that do not exist yet (the evidence has 7 of 55 public records with measured active hours, and almost every class is thin at the floors 5, 10 and 15).

## Facts from the evidence the plan must respect

- The estimate agent is not trusted for complexity; the registry decides it (structural word: `complex` when two or more registry entries are touched or a security or data-migration label is present). The labels `security` and `data-migration` do not exist in the acquired data, so that flag is UNVERIFIED and never fires today.
- Recorded complexity and the structural word differ in 16 of 50 public claims with a linked merged pull request (`registry-per-claim.md`).
- Active hours exist for 7 of 55 public records; elapsed hours exist for 48 (merge end) and 55 (close end). Overhead at the 7 records is large (the pooled share is above 100 percent of working time at each idle threshold in `findings.md`), so the allowance is reported as measured and stays an owner value, never a default.
- The figures in `proposal.md`, `findings.md`, `table-report.md` and `baseline-arm0.md` are the only numbers the table and the new documents may copy; thin classes (n of 2 or less are `n only`) must be marked, and no single floor is applied: the floor is an owner value stored as `null` (every class thin) until Clay sets it.
- Non-public repositories (<non-public repository> is private) contribute counts only; the table holds public data only.

## Constraints

- Installed primitives never name `src/superclaude/...` paths (see the repository `CLAUDE.md`, "Never Hardcode `src/superclaude/` Paths in Installed Primitives"); edit under `src/superclaude/` then `make sync-dev` and `make verify-sync`; never stage `.claude/` contents (only `.claude/settings.json` is tracked).
- Python only through `uv run`; scripts that a claim runs are stdlib only and run as `uv run --no-project python "<skill base>/scripts/<name>.py"`.
- Work stays on the feature branch `clayphi/issue-721`; no push to `master` or `integration`; the pull request is opened by `/sc:pr-submit --monitor 3` against the fork `IronbellyOrg/IronClaude`; nothing from `SuperClaude-Org/SuperClaude_Framework` is touched; `--issue` and `--pr` Orca link flags are never used.
- No value that Clay owns is chosen (idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound, standard allowance and its form); each is stored as `null` or as a labelled illustration in the constants block or the pre-registration draft.
- `.dev/tasks/` is always staged; `.dev/estimation/local/` is never committed.

## Revision 1: findings of the pre-execution review that the plan must fix

The first plan for this source (package `TASK-WF-estimatorPlanSou-20261201-003358`, archived once replaced) was reviewed with `/sc:reflect --mode pre` (report in `.dev/reflect/pre-TASK-WF-estimatorPlanSou-20261201-003358-20261201010000/REPORT.md`): 4 blocking, 6 labelled HIGH, 9 medium and 3 note findings, so the route is a regeneration. The new plan keeps the scope above and must fix the blocking findings and must not repeat the others.

### Blocking findings to fix

- B1 and B2, promotion order and scope. The promotion tasks must follow the real import graph of `.dev/estimation/tools/` (read from the modules, not assumed). Non-test imports are: `visibility`, `adapters`, `classify_paths` and `scope_check` import no sibling; `survey` and `acquire` import `visibility`; `records` imports `acquire`; `active_time` imports `adapters` and `records`; `build_dataset` imports `active_time`, `records` and `visibility`; `transcripts` imports `adapters`, `build_dataset` and `visibility`; `table` imports `active_time`, `build_dataset`, `classify_paths` and `records`; `rebuild` imports `acquire`, `build_dataset`, `classify_paths`, `table` and `visibility`. No task may move a module before every module it imports is moved (a moved module may meanwhile keep a `sys.modules` stub under `.dev/estimation/tools/`). Test files cross-import: `test_gh_calls.py` imports `conftest`, `test_acquire`, `test_survey` and `visibility`; `test_build_dataset.py` imports `test_classify_paths` and `test_records`; `test_classify_paths.py` imports `per_claim` and `rebuild`. The evidence generators `findings_figures.py`, `proposal_figures.py`, `per_claim.py` and `scope_check.py` stay under `.dev/estimation/tools/` and are NOT promoted; `backtest_baseline.py` imports `findings_figures` (eleven helpers) and so is NOT promoted either, and the `superclaude estimate` group therefore has no `backtest` subcommand in this plan (the design lists `backtest` for the CLI; it is deferred until its helpers move, and the plan says so). The group has `survey`, `acquire`, `build-dataset`, `rebuild`, `table`, `build-table` and `collect`. `test_classify_paths.py` is split: the classifier cases move to `tests/estimate/`, and the cases that use `per_claim` stay under `.dev/estimation/tools/` in a file of their own, so `test_build_dataset.py`'s imports of shared helpers keep working.
- B3, a test that goes green only until the commit. Any test that pins unchanged text must pin literals (the six sentences of Wave 5 step 3 in `refs/claim.md:82`, written in full in the test), never `git show HEAD:`.
- B4, the lookup cannot give a figure under the shipped constants. While `floor`, `primary_idle_s` or `clock_end` is `null` (they ship `null`), every class is thin (FR-23), no median or quantile is shown, and `projected_hours` is `null` with the basis naming each missing owner value. The constants block therefore also holds `clock_end` (`null`, `merge` or `close`). When Clay sets them and a class reaches the floor, the working time is the class p50 of active hours at the primary idle threshold, and the elapsed hours at the chosen clock end are shown beside it; no other figure is chosen. Clay's two requirements are met in the structure (per class, step ratio with both n, three overhead components kept apart, the allowance as an owner value) and are shown working only on fixtures that set the owner values; the status document must say so plainly and must say that the evidence does not show projected time growing with complexity for every issue type (for Bug the complex class has a lower median than the medium class, ratio 0.669, thin, in `.dev/estimation/dataset/4ee616f7a807/table-report.md`).

### Findings the new plan must not repeat

- M1: moved tests must not anchor on `__file__` parents of their old location; they resolve the repository root explicitly, and the test that scans for `gh` calls asserts that it scanned at least one file.
- M2 (HIGH): `.dev/estimation/` is untracked in the worktree; it is staged and committed with the pull request (never `local/`), the plan says so, tests that need `.dev/estimation/local/` skip when it is absent, and checks that "nothing changed" compare file hashes or `git status --porcelain`, not `git diff --stat`.
- M3: the spec-listed tests each get a task or an acceptance criterion: FR-19 (`Total:` equals the sum of the pieces and changing only the table leaves every piece unchanged; the estimate agent's input list holds no table path), FR-22 (a Total outside the class range adds exactly one `Estimate check:` line and never changes the headline), FR-27 (a grep test that the subsystem definition and complexity rules appear only in `refs/estimate.md`), FR-37 (no worker or estimate-agent definition and no file on the agent's input list contains `First guesses`, "sizes the issue", "complex claim" or the routing reason), FR-39 (the invariance fixture), and FR-42 (the guard unit tests, plus one real spawn that shows an allowed read succeeding and a denied escape failing, run only when the host can spawn it, otherwise recorded as not run with the reason).
- M4: the table header carries every field of design section 3.2: `schema_version`, `snapshot_date`, `source_commit`, `dataset_sha256`, `registry_sha256`, `definitions_sha256`, `repositories_covered`, `policies` (gap rule, idle thresholds, `primary_idle_s`, `clock_end`, range quantiles) and `adopted_arm`; the lookup validates exactly those.
- M5 (HIGH): `definitions_sha256` is computed over `refs/estimate.md` with its constants block removed, so that Clay changing an owner value never invalidates the table; a test proves it.
- M6: the guard hook learns the active run from a pointer file: `estimate_filter.py` writes `.dev/estimate-active-run.json` at the repository root (run identifier, the run's `input.md` and `output.md` paths, the definitions file, the repository root) and the hook reads it, found from the `cwd` field of its input; no environment variable is assumed.
- M7: `apply` takes `--isolation guarded|instruction-only` and writes it to `result.json`; the claim passes `instruction-only` when the guard did not run.
- M8: the status document does not call R2-1 shown by the evidence (see B4).
- M9: the constants block is written in full as valid JSON, with no `...`; `refs/estimate.md` may name project data paths (the registry path is a data path of the repository the claim runs in) but never a `src/superclaude/...` path.
- N1 to N3: every task that changes `src/` ends with `make sync-dev` and `make verify-sync` and the `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` check against the allowed list; the plan's Constraints state that Orca link flags (`--issue`, `--pr`) are never passed for this repository, that the pull request is opened by `/sc:pr-submit --monitor 3`, and that `.dev/tasks/` is always staged; the `issue-summary.md` template has 24 lines.

## Revision 2

- Replaces package: TASK-WF-estimatorPlanSou-20261201-010852 (archived under .dev/tasks/archive/TASK-WF-estimatorPlanSou-20261201-010852/)
- Review report: .dev/reflect/pre-TASK-WF-estimatorPlanSou-20261201-010852-20261201012000/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
