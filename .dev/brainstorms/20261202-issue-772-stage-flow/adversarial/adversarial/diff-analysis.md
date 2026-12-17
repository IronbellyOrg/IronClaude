# Diff Analysis: spec Comparison (issue 772 stage flow)

## Metadata

- Generated: 2026-12-02T05:35:00+00:00
- Variants compared: 3
  - Variant 1: `variant-1-opus-architect.md` (opus:architect)
  - Variant 2: `variant-2-sonnet-analyzer.md` (sonnet:analyzer)
  - Variant 3: `variant-3-haiku-backend.md` (haiku:backend)
- Total differences found: 24
- Categories: structural (4), content (14), contradictions (3), unique (11), shared assumptions (3 promoted)
- Total diff points for convergence (S + C + X + A): 24

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|---|---|---|---|---|
| S-001 | Requirement identifiers | `R-A1`, `R-C1`... grouped per question | `A1`, `B1`, `C1`... per question | Sequential numbers 1 to 7 across questions | Low |
| S-002 | Fact baseline | Table of 10 input claims against code | Table of 10 claims plus a root-cause section | Prose paragraph, no per-claim table | Medium |
| S-003 | Citation form | Repo-relative `file:line` | Repo-relative `file:line` | Absolute paths with line ranges | Low |
| S-004 | Option presentation per question | A table of options with consequences | A numbered option list with one recommendation | Prose "Options" paragraph with one recommendation | Low |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|---|---|---|---|---|
| C-001 | (a) Stage chaining | Keep chains at full and full submit; add one `STAGE_CHAINS` table in `orca_worktree.py` held equal to `chains.md` by a test | Keep as is; add one design sentence (section 14.4) and a test that a claimed entry with live Status Plan ends `already_dispatched` | Keep bounded chains and Implement-only re-arm; extend `test_cycle.py` to all six table destinations, repeated cycles, day-cap and marker refusal | Low |
| C-002 | (b) Build step | Implement stage is the build step; no code | Same; level none stays no build | Same; adds tests for zero, one and many tasklists | Low |
| C-003 | (c) Where the check lives | Inside `orca_worktree.py prompt` (`cmd_prompt`), before the prompt is rendered | New module `cli/issue_pipeline/stage_steps.py`, called from `handoff-create` | Checker in the existing `orca_worktree.py`, called from claim Wave 5 for every stage claim including level none, and reused by governed rendering and coordinator adoption | High |
| C-004 | (d) Meaning of Full | Every step past the plan boundary incl. `/sc:implement`, no commit, push or PR; Full Submit adds gate, commit, push, `/sc:pr-submit --monitor 3` | Same sentence in substance | Chain through its last step, stages nothing, no commit, push or PR; says Research ends with a report and Debug with a package; does not define Full Submit | Medium |
| C-005 | Relaunch wording for Research, Spec, Plan, Debug | Relaunches nothing; at worktree and full the coordinator continues the stage in the existing session | Does not start a new run; "start a new claim by hand" | Remains claimed; coordinator continuation to an eligible idle agent | High |
| C-006 | Count of places holding the relaunch sentence | Three files: brief, contract (line 331), design (66, 80) | "Four places": brief, contract, design 66, design 80 | Three sources: brief, design, contract | Low |
| C-007 | Count of places describing Full | Six (incl. `SKILL.md:17`, `chains.md:31`) | Five (incl. `SKILL.md`) | Five named files | Low |
| C-008 | Stale `commands/issue.md:49` ("watcher always passes `--pipeline none`") | Found; requirement R-D4 | Found; requirement D2 | Not mentioned | Medium |
| C-009 | Worktree with Plan clash | Exact replacement sentence (R-W1), design `:197`, two tests named | Marked UNVERIFIED whether a clash remains; no fix requirement | Requirement D2 to remove the generic wait; no exact text | Medium |
| C-010 | Test that pins the single meaning of Full | New test: sentence present in six files and "one local commit" absent | Same test (D3) over the listed files | Pin wording and chain matrices in the two skill test suites | Low |
| C-011 | Source of the chain table for the check | `STAGE_CHAINS` data in code, equal to `chains.md` by test | Reads the `chains.md` table by value in the new module | Not specified | Medium |
| C-012 | Level none and the check | Runs only when `--stage` and `--source` are given and the prompt is not kept | Level none writes no handoff, so covered by fixtures only | Level none gets a standalone check call | Medium |
| C-013 | Failure behavior of the check | Closed reasons; `cmd_prompt` emits `failed` with `next-steps: <reason>`, writes nothing | `handoff-create` refuses, outcome not `ready`; code is the implementer's choice | Fixed failure reason, no prompt replacement, no dependent start | Medium |
| C-014 | Operations and limits | Not covered | Notes `WORKER-CONTRACT.md:338` still refuses full-submit pending A5 | Watcher caps (10 candidates, 50 launches a day), non-atomic completion, no budget service | Medium |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Variant 3 Position | Impact |
|---|---|---|---|---|---|
| X-001 | What a person gets after moving a claimed issue back to Research, Spec, Plan or Debug | Coordinator continues it in the existing session at worktree and full (`WORKER-CONTRACT.md:364`) | Nothing starts; start a new claim by hand | Coordinator continuation to an eligible idle agent | High |
| X-002 | Which code runs the stage-claim check | `orca_worktree.py prompt` | `handoff-create` in `cli.py` via a new module | `orca_worktree.py` called from claim Wave 5 | High |
| X-003 | Whether the contract still holds the relaunch sentence | Yes, `WORKER-CONTRACT.md:331` | Yes, same line | Yes, same line (all three contradict the issue summary and seed brief, which say it is gone) | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | 1 | One machine-readable `STAGE_CHAINS` table plus a coupling test to `chains.md` | High |
| U-002 | 1 | Exact replacement sentence for the Worktree with Plan clash (R-W1) | High |
| U-003 | 1 | Exact replacement sentence for the brief's relaunch line (R-T1) | High |
| U-004 | 1 | Closed failure reasons and a shortcut comment on flag checking | Medium |
| U-005 | 1 | Stale docstring at `launch.py:126` noted, not fixed | Low |
| U-006 | 2 | Root-cause section: why four descriptions of Full, why the sentence is wrong, why the check is prose | Medium |
| U-007 | 2 | Test that a claimed entry with live Status Plan ends `already_dispatched` | Medium |
| U-008 | 2 | Test that the old phrase is absent from all four files | Medium |
| U-009 | 3 | Watcher store state machine, adoption keyed by issue and stage, re-arm accounting | Medium |
| U-010 | 3 | Zero, one and many tasklist tests for Implement | Low |
| U-011 | 3 | Run the check also before accepting a kept prompt and at coordinator adoption | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | The behavior already built by issue 891 (chains at full, re-arm only for Implement) is what the owner wants | All three recommend keeping it (C-001) | Owner may want more re-arm; then (a) changes the code | UNSTATED, promoted |
| A-002 | Every stage claim passes through the one place the check is put, so a model-written `next-steps.md` cannot reach an agent unchecked (manual claims, level none and kept prompts may bypass it) | All three place one check (C-003) | A guard condition: a bypass leaves the check useless | UNSTATED, promoted |
| A-003 | The coordinator's continuation (`WORKER-CONTRACT.md:364`) reaches a live, idle worker for Research, Spec, Plan and Debug at worktree and full | Variants 1 and 3 state it; variant 2 omits it (X-001) | If false, the relaunch wording promises a continuation that does not happen | UNSTATED, promoted |
| (not promoted) | A real stage claim's `next-steps.md` follows the template (one command per numbered step) | All three | Check could reject a real file | STATED (all three mark it UNVERIFIED) |

## Summary

- Total structural differences: 4
- Total content differences: 14
- Total contradictions: 3
- Total unique contributions: 11
- Total shared assumptions surfaced: 4 (UNSTATED: 3, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-003, C-005, X-001, X-002, U-001, U-002, U-003
