# Hypothesis: the publication gate is the right fix, but it is wrong in practice unless it reads only a package's own top-level `review_verdict` and `open_blockers` and fails closed. The ">6 always regenerates" rule also needs its cap tied to a counter that survives `place`.

**Agent**: quality-engineer (troubleshoot-analyst profile, Tier 2 edge cases and tests)
**Tier**: 2
**Timestamp**: 2026-12-03T15:05:03Z
**Cause class**: Missing gate, plus unbounded or unspecified edge handling in the proposed gate and route rule
**Claim class**: `mixed`. The parser shapes and the route table are static. The worker behaviour is runtime.
**Evidence class**: `source_static`. Contract shapes were read from the archived and live packages. The transcript facts come second-hand through `tier1-observation.md`, which is `log_evidence`.
**Verdict direction**: `AFFIRM` the Tier 1 gap, with `REFUTE` of two parts of the draft (the 881 chain-cap need and the ">6 ahead of regenerated_already" ordering).
**Consistency with docs**: aligned with `doc-context.md`. It adds no conflict, because the docs name only the `/sc:implement` refusal.
runs-in=unknown (the two worker sessions are the RUN-SITE and SAME-ENV is unknown)

## Claim

The defect class is a missing publish gate, as Tier 1 says. The draft gate would still misfire on real contract shapes unless four things hold. It must read only the package's own `<leaf>/return-contract.yaml`, never a recursive glob. It must decide on top-level `review_verdict` and `open_blockers` as text, accepting inline and block lists. It must skip paths deleted by the diff. It must treat an unreadable, duplicated or unknown-valued key as a refusal. The single most important fix is that gate with a strict text parser, so the analyst ranks the parser above the route change. The ">6 always regenerates" rule is safe only if its chain counter survives `place`, which writes a fresh contract with no counter. The 881 chain does not need a cap of 3 as evidence.

## Evidence

- `/home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks/archive/TASK-WF-createACheckedIm-20261123-195709/artifacts/reflect-pre-20261123200829/return-contract.yaml:5,73` has `review_verdict: FAIL` and `open_blockers: [F1]` (unquoted inline list). `.../adversarial/adversarial/return-contract.yaml:12` has an indented `  review_verdict: FAIL`. A recursive `**/return-contract.yaml` scan, or an unanchored regex, would flag these nested reflect contracts. Only the leaf's own contract may count. `mark` writes `["F1"]` via `json.dumps` (`remediate.py:581`).
- `/home/coder/workspaces/worktrees/IronClaude/issue-881/.dev/tasks/archive/TASK-WF-regenerateSource-20261203-121217/return-contract.yaml:20-22` has `finding_counts` blocking 4 beside `open_blockers` with six ids. Line 16 admits the counts are stale. `/home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks/archive/TASK-WF-designSpec-20261203-133402/return-contract.yaml:4-6` has `finding_counts` blocking 4 beside `open_blockers: ["N1"]`. Neither the counts nor their order carry any information about `open_blockers`.
- `/home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks/to-do/TASK-WF-regenerateSource-20261203-121217/return-contract.yaml:20-21` is a live FAIL package in `to-do/` (it came in with PR 1132's merge). It is the only `to-do/` or `done/` hit for FAIL under the 706 checkout. After a later repair places a replacement and archives it, the diff shows that path deleted. The gate must skip deleted paths.
- `/home/coder/workspaces/worktrees/IronClaude/issue-881/.dev/tasks/archive/TASK-WF-regenerateSource-20261203-133034/return-contract.yaml:2,17-19` is the passing replacement (listed by the analyst under archive/; the observation file has it in to-do/). It has `status: success`, no `review_verdict` and no `open_blockers`. Its predecessors with FAIL sit in `archive/`. Absence passes.
- `remediate.py:683` shows `place` writes only `contract_version`, `supersedes`, `remediation_route` and `finding_counts`. A fresh placed package carries no verdict until Wave 5 merges into it. It also carries no regeneration counter. `mark` (`:569-606`) creates a minimal contract when none exists.
- `remediate.py:224-226` and `:265-270`: `_key_idx` matches `^key:(\s|$)` and `_set_key` fails on duplicates, so the existing helpers already express the top-level and duplicate rules. A block-list key reads as `open_blockers:` with nothing after the colon, followed by `- ` lines. A naive "value after the colon is empty means empty" test would pass a non-empty block list.
- `tests/skills/test_workflow_remediation.py:31-42`. Every pinned count is 5 or lower: (4,0,0), (1,0,0), (5,0,0), (2,0,0). None exceeds 6, so a clamp at 7 changes none of these cases and the new cases are pure additions.
- `tier1-observation.md` L1422: `route --blocking 10 --regenerated-already` gave `escalate`. The draft's ordering (>6 ahead of `regenerated_already`) turns that exact input into `regenerate`. 1129's escalate would not have stopped the in-run loop. The analyst's cap must carry that load.

## Proposed Fix

Ship one gate, `remediate.py gate`, with a strict text parser. Make the route change smaller than drafted.

Gate rules:
1. Check only `<root>/.dev/tasks/{to-do,done}/<id>/return-contract.yaml`, one level deep. Never recurse into `artifacts/`.
2. Check only ids touched by the branch, and skip ids whose directory no longer exists.
3. Refuse when top-level `review_verdict` has any value other than an absent key or an exact `PASS`, after stripping quotes, comments and case. Refuse when `open_blockers` has any element, as an inline `[a]` or `["a"]` list or a `- ` block list. A FAIL with an empty list and a non-empty list without FAIL are both refused.
4. Refuse on a duplicated key, a missing contract on a touched live package, or a scalar `open_blockers` that is not `[]`, `null` or `~`.
5. Never read `finding_counts`.

Route: apply the >6 clamp only against a forced `none` or `surgical`, so a forced route with more than six blockers regenerates. Keep `regenerated_already` ahead of the clamp, so `(10,..., regenerated_already)` stays `escalate` and the gate stops the push. Do not add a chain cap yet. If the owner wants the unbounded-chain protection, the counter must be written by `place` too (as `regenerations: <old>`, with `place` copying it forward), otherwise a surgical step resets it.

(Orchestrator note: the issue text requires more than six blockers to regenerate "even after an earlier regeneration"; this card's choice to keep `regenerated_already` ahead of the clamp contradicts that requirement. The route table is therefore an open point for the debate and the owner, not settled.)

Files: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, plus the draft proposal's C4 to C7 text changes.

## Test matrix

File A: `tests/skills/test_plan_gate.py` (new). Use a temporary git repo and write contracts as text.

| # | Case | Expected |
|---|---|---|
| A1 | FAIL with `open_blockers: ["F1"]` | refused |
| A2 | FAIL with `open_blockers: []` | refused |
| A3 | no verdict with `open_blockers: ["F1"]` | refused |
| A4 | `open_blockers:` followed by `  - F1` block list | refused |
| A5 | unquoted inline `[F1]`, and `["F1", "F2"]` | refused |
| A6 | `open_blockers: []`, `null`, `~`, or key absent, no verdict | pass |
| A7 | counts blocking 4 with six blockers and FAIL (121217 shape) | refused |
| A8 | counts blocking 0 and FAIL | refused |
| A9 | counts blocking 9 and no FAIL and no blockers | pass |
| A10 | `review_verdict: "FAIL" # note` and lowercase `fail` | refused |
| A11 | unknown value `PARTIAL` | refused |
| A12 | nested `artifacts/reflect-pre/return-contract.yaml` with FAIL and `[F1]`, clean leaf | pass |
| A13 | indented `  review_verdict: FAIL` inside a leaf (nested map) | pass |
| A14 | duplicated `review_verdict`; missing contract on a touched live package | refused (`E-PLAN-CONTRACT`) |
| A15 | passing replacement in `to-do/` with FAIL predecessors in `archive/` | pass |
| A16 | FAIL package on integration, branch does not touch it | pass |
| A17 | branch edits a live FAIL package already on integration | refused |
| A18 | branch moves the FAIL package from `to-do/` to `archive/` (path deleted) | pass |
| A19 | `done/` package with FAIL | refused |
| A20 | no `.dev/tasks` change | pass |
| A21 | symlinked contract | refused |
| A22 | freshly placed contract (no verdict) | pass, and records "unreviewed" |

File B: `tests/skills/test_workflow_remediation.py` (additions only): `(7,0,0)` and `(10,0,0)` give `regenerate`; `(7,0,0)` with `forced=surgical` or `forced=none` gives `regenerate`; `(7,0,0)` with `regenerated_already=True` gives `escalate` (pins the 1129 input, per this card's ordering); `(6,0,0)` and the lines 31-42 cases unchanged; `(7,0,0)` with `forced="regenerate"` and `regenerated_already` gives `escalate`; CLI `route --blocking 8 --forced surgical` prints `regenerate`; if a counter is added, `place` keeps `regenerations` and a missing key counts as 0.
File C: `tests/skills/test_issue_orca_worktree.py`: the full submit prompt contains the gate step before `git commit`; the worktree-level prompt is unchanged.
File D: `tests/pr_submit/test_pre_pr_checks.py`: `plan_gate_ok` refuses refused and malformed JSON, and accepts ok.

## Confidence

Self-reported confidence: 0.6
- Evidence grounding: 0.5. Contract shapes and `remediate.py` lines were read. The transcript facts are second-hand.
- Runtime check: 0.5. No test was run. The analyst cannot run commands.
- Symptom coverage: 1.0. It covers all three pushes and the false-positive and false-negative shapes.
- Reproducibility fit: 0.5. The shapes are real, but the gate was not run against them.
- Fix directness: 0.5. One new subcommand, plus text edits.
- Domain coherence: 1.0. It matches the helper conventions in `remediate.py`.

## Risks

- A strict fail-closed parser blocks a push when a contract has an odd shape. Mitigation: the refusal names the package and key.
- Keeping `regenerated_already` ahead of the clamp keeps the old once-per-run cap. 881's chain (10, 6, 8, 6, 3) regenerates only at 10 and 8 under the new rule. 6 stays on today's table. That chain never reaches a cap of 3, so the cap is speculative unless the owner wants loop protection.
- The clamp overrides the owner's "fix on a copy" forced `surgical` when blockers exceed six. The owner must decide whether that order may override the clamp.
- The unreviewed-plan hole (A22) is not closed by this gate. A package with no verdict at all passes.

## If I'm wrong, it's probably because...

Workers reach `git push` through paths that bypass the launch prompt and `/sc:pr-submit`, such as a coordinator pushing in a worker's session, so only the pre-push hook would catch them.

## Falsification standard

Run the gate against `/home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks` and expect exactly one refusal (to-do `TASK-WF-regenerateSource-20261203-121217`) and no hits from `artifacts/reflect-pre*` contracts. If a nested reflect contract is refused, or the 121217 contract is accepted, the parser claim is wrong. Separately, `route(10,5,11,regenerated_already=True)` must stay `escalate` under this card's ordering; if it returns `regenerate`, the ordering claim is wrong.

## Evidence classification

- **Claim class**: `mixed`. Parser and route behaviour are static. Worker behaviour is runtime.
- **Evidence class**: `source_static`. Contract files and `remediate.py` were read. The transcript digests are `log_evidence`.
- **Runtime check performed?**: no. The analyst has no execution capability, and the tests above are proposed, not run.
- **If REFUTE verdict, coverage statement**: The REFUTE is limited to the cap need and the clamp ordering. Inspected: `route()`, `mark`, `place`, `_key_idx`, `_set_key`, the pinned cases at lines 31-42, and the archived and live contracts under issues 881 and 706. Not read: the other archived contracts, or `test_issue_orca_worktree.py` and `test_pre_pr_checks.py` in full. The pre-push hook shape for a governed push could flip the A17 and A18 expectations.

## Alternatives considered

- Fix only the instruction text ("FAIL means stop"). Rejected: 706's explicit stop line worked (E7 of the Tier 1 card), but a relayed order without one still pushes, so the instruction alone does not cover the next order.
- Add the chain cap of 3 now. Deferred: the 881 chain never reaches it, and the counter is lost at `place` unless `place` also copies it.

## Grounding gaps

- None of the tests above was run.
- The raw worker transcripts were not read by this analyst. All transcript facts come from `tier1-observation.md`.
- Only the first 100 of about 150 archived 881 contracts and the first 100 `done/` listings were seen. The FAIL search over `done/` and `to-do/` in 706 covered all packages and found only the one hit.
