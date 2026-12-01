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
