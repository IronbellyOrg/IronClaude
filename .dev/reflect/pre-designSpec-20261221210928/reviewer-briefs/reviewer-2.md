# Reviewer 2 brief (qa lens, read-only audit of supplied evidence)

## T1 card excerpt

# Tier 1 card: pre-review of TASK-WF-designSpec-20261221-210348 (second review, regenerated plan)

Hypothesis source: inline orchestrator card. Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261221-210348/TASK-WF-designSpec-20261221-210348.md` (15 tasks, 7 phases). Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261221-210348/source.md` (design text plus a final "Revision 1" section at `source.md:285-311` that lists the review findings the plan fixes).

Claim: the plan fixes the five blocking findings of the first review and avoids the nine Medium ones, and introduces no new blocking defect.

## Coverage (Step 1B)

- Parsed requirement ids: 4 of 4 mapped (`coverage_pct` 1.0). REQ-1347001 on Task 15 (plan:293 onward), REQ-1347002 on Tasks 1-12, REQ-1347003 on Task 13 (plan:253), REQ-1347004 on Task 14 (plan:276).
- Union: 47 inferred rows, `coverage_pct_union` 0.7255; 14 unmapped rows, 13 of them headings or notes (rows INF-004, 006, 013, 018, 019, 021, 027, 031 are section headings of the design; INF-002, 030, 034, 043 are statements the plan carries in its Constraints). Pre-filter `coverage_degraded: parsed-sparse` forces Tier 2.

## Findings of the first review, checked against the plan (Read on 2026-12-21)

- F1 fixture moves: plan:124-130 lists tests and a `t5-fixture-moves.md` artifact, moves fixtures to wake-now classes; plan:57-58 (Task 2) unchanged. Present.
- F2 paging: plan:203 `PR_LIST_LIMIT = 300`, one template, no paging; plan:205 `t10-gh-limit.md`. Present.
- F3 origin read: plan:221 names `_origin_repo` and the allowed config read, no widening of `ALLOWED_GIT`. Present.
- F4 Start state: Task 2 real bullet (plan:63), Task 8 opt-out (plan:181), Task 12 opt-out (plan:249). Present.
- F5 class rule exemption: plan:115 exempts `pr:` and `inbox:` rows. Present.
- F6 to F14: held record in baseline and snapshot (plan:122), red-green artifacts per task, `_isolated_orca` (plan:189), Q-D1 row (plan:299), same pull request (plan:267, :303), `sources` default (plan:97), gate reading in Constraints. Present.

## Risks not obviously closed (candidates for Tier 2)

- Task 5 now carries many duties (class rule, exemption, held record in two maps, fixture moves, seven new tests): blast radius is high and its acceptance lines depend on lines of existing tests that the executor must list first (plan:130).
- Task 11 sets a fixed class string for `pr:` rows and exempts them from the hold; whether `_parse_row` (`observation.py:146`) accepts an arbitrary class string is left to the executor (plan:225 region).
- Task 4 sets the source marker for every source in an old baseline (plan:97 region): this interacts with Task 11's "late source joins silently" rule, since a pull-request source added later is absent from an old baseline but a worker source is present.
- Task 12 depends on Tasks 8, 9, 10 and 11 but edits `engine status` only on its blocked branch.

[INFERRED] The plan's line references to existing tests (for example `tests/engine/test_quiet_tick.py` lines 199 to 241) were copied from the first review's validated cites and not reopened by this card.

Self-reported confidence: 0.80.


## Coverage matrix slice

`artifacts/coverage-matrix.json` (path: `.dev/reflect/pre-designSpec-20261221210928/artifacts/coverage-matrix.json`): parsed 4 of 4 mapped (`coverage_pct` 1.0); union 0.7255 over 51 rows; `coverage_degraded: parsed-sparse`. Unmapped union rows: INF-002, INF-004, INF-006, INF-011, INF-013, INF-017, INF-018, INF-019, INF-021, INF-027, INF-030, INF-031, INF-034, INF-043. Most are headings of design sections; the real candidates are INF-030 (the start-up read names `asks`), INF-034 (LC4 and LC8 rows are written from reported evidence) and INF-017 (unread_ticks and stuck_partial bookkeeping unchanged).

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-21T20:02:58Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1347-2 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1347-2

Files to Read (do not rely on this brief for their text):
- Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261221-210348/TASK-WF-designSpec-20261221-210348.md` (about 310 lines; read in pieces of at most 80 lines).
- Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261221-210348/source.md` (about 311 lines; the design is lines 1-283, the issue criteria 277-283, and the section `## Revision 1` at lines 285-311 lists the findings the plan was rewritten to fix).
- The first review of the earlier plan: `.dev/reflect/pre-designSpec-20261221200802/REPORT.md` (findings F1 to F14, N1 to N4) and `.dev/reflect/pre-designSpec-20261221200802/adversarial/adversarial/merged-output.md` (same findings with evidence and fixes). The earlier plan is archived at `.dev/tasks/archive/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md`.
- Plan gate rules the plan must satisfy: `/home/coder/.claude/skills/sc-workflow-protocol/refs/quality-gates.md` and the template `/home/coder/.claude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` (line 19-20 on Start state bullets).
- Code the plan names (src/superclaude/cli/coord_watch/{changes,observation,pending,state,policy}.py, src/superclaude/cli/engine/{worker,workspace,discover,cli,contract,allowlist}.py, src/superclaude/cli/sweep/{probes,module,models}.py, and the tests under tests/engine, tests/coord_watch, tests/sweep, tests/skills/test_worker_contract.py).

## Task for this second review

The first review of the earlier plan failed with 5 blocking findings (F1 to F5) and 9 Medium findings (F6 to F14). The plan under review was written again to fix them. For each of F1 to F14, check by Reading that the new plan fixes it and that the fix is itself correct against the code and tests it names (a fix that cannot pass its own acceptance lines is a defect). Then look for NEW defects the rewrite introduced and for any first-review finding not fixed. Grade each finding by what changes if the text is corrected: `Blocking (Decision)` (a named decision, behaviour, acceptance check or number the plan rests on changes), `Blocking (Missing)` (a required item is absent), `Blocking (Safety)`, `Medium` (a real weakness nothing named rests on), `Note` (wording or a wrong line on a true statement). Label unverified or read-not-run claims plainly. Do not repeat a finding of the first review that the new plan already fixes.

## Output format

Return ONLY this YAML card (you have no Write tool; the orchestrator saves it):

```yaml
card:
  reviewer: <1 or 2>
  persona: <your lens>
  model_class: <haiku or opus>
  verdict: PASS | FAIL        # FAIL when any Blocking finding stands
  confidence: <0-1>
  checked:
    - "file:line: what you read and found"
  findings:
    - id: <A1.. for reviewer 1, Q1.. for reviewer 2>
      grade: "Blocking (Decision)" | "Blocking (Missing)" | "Blocking (Safety)" | Medium | Note
      claim: "..."
      evidence: ["file:line", ...]
      why_it_matters: "..."
      fix: "..."
  fixed_checks:        # one line per first-review finding F1..F14: fixed | partly | not fixed, one reason with a cite
    - "F1: fixed (plan:124-130 ...)"
  inferred:
    - "[INFERRED] ..."
  reviewer_model_self_report: "<your model>"
```

Every finding needs file:line evidence you Read yourself. A zero-finding result is valid only with a statement of what you checked.

Your lens: qa. Audit the coverage matrix against the spec body: surface any requirement-bearing span absent from the matrix as a finding. Check that every task has observable acceptance criteria that would fail before the change, that the plan honours the gate rules of its own template (Covers lines, Start state bullets, no numbered or checkbox lines, every REQ id only on Covers lines), and that each fix claimed for F1 to F14 is really in the plan text. Audit only what is supplied here plus what you can Read, Grep and Glob.
