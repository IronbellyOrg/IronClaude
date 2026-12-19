# Diff Analysis: Reviewer-card Comparison (review of plan TASK-WF-issueSummary-20261201-052035)

## Metadata
- Generated: 2026-12-01T06:41:00Z
- Variants compared: 2 (Variant A = reviewer-1 card, analyzer persona, haiku slot; Variant B = reviewer-2 card, qa persona, opus slot)
- Total differences found: 37
- Categories: structural (2), content (14), contradictions (4), unique (12), shared assumptions (5)
- Note: both variants audit the same plan against the same source; each card's "plan:NN" or "plan line NN" means a line of `.dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/TASK-WF-issueSummary-20261201-052035.md`.

## Structural Differences

| # | Area | Variant A (reviewer-1) | Variant B (reviewer-2) | Severity |
|---|------|------------------------|------------------------|----------|
| S-001 | Grading scheme | A table of 4 rows R1-R4, all with Category "Drift"; each row carries both a text label (Blocking Missing or Blocking Decision) and a separate severity column (MEDIUM, MEDIUM, HIGH, MEDIUM), so the label and the column disagree | One table F1-F14 with a single grade per row (Blocking, Medium, Note) and a consequence column | Medium |
| S-002 | Relation to Tier 1 findings | Point-by-point disposition of Tier 1 findings F1-F9 (confirm, upgrade, dispute) | Its own numbering F1-F14; relation to Tier 1 only in prose ("agrees with T1 F3", "T1 F1 needs only a one-line fix") | Low |

## Content Differences

| # | Topic | Variant A approach | Variant B approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | Owner confirmation before Task 2 | R1: Blocking (Missing), severity MEDIUM; Task 2 depends only on Task 1 existing | F1: Blocking (Decision); adds that INF-002 and INF-005 are matched only by word overlap and a sub-table may not meet the issue's "not lumped into the unknown class" wording | High |
| C-002 | Task 6 command has no `--run` or `--root` | R2: Blocking (Decision); root scope "needs to be explicit or disclosed"; disputes that the plan always requires a matched comparison | F2: Blocking (Decision); fix `--run <id> --root /home/coder/workspaces/IronClaude`; says "names the Run id" can fail when the ledger supplies several Runs | High |
| C-003 | Plan says a settled worker without a parsed contract is "never reported as finished" | R3: contradicts the guard-refused exception in classify.py:273-279; narrow the claim | Not raised | High |
| C-004 | Task 6 acceptance when the sweep is blocked | R4: bullet 2 (Run id and report path) is unconditional, so a correctly blocked outcome fails it; Blocking (Decision) | F3: counts from the earlier analysis cannot be measured on the new run; F4: the no-write check names no command | Medium |
| C-005 | Task 3 "existing JSON test" | Disputes Tier 1 F2: `test_golden_v1_keys_and_types_at_every_level` (test_cli_contract.py:1021-1037) with `_captured_world` is a suitable existing test | F7 (Medium, [INFERRED]): the plan names neither the test nor a row that carries the note; fixtures are `succeeded` and probably have no contract, not confirmed | Medium |
| C-006 | Tests the plan does not run | F3: tests/commands/test_sweep_command.py omitted from Task 4; non-blocking | F5: test_sweep_command.py, tests/sweep/test_readonly.py and the whole tests/sweep suite are never run; Medium | Low |
| C-007 | Measuring the analysis-derived counts in Task 6 | Not raised | F3: "5 working-rule matches overridden" and "163 transcript rows" are not printed in the report | Medium |
| C-008 | Task 6 no-write check | Not raised | F4: "No file outside this package ... was written" has no command | Medium |
| C-009 | Obsolete `min(D, 50)` outside probes.py | Not raised | F6: docs/designs/orchestrator-mode.md:304 and :343 still say it; the Goal promises "without obsolete numbers" | Medium |
| C-010 | Who runs the live sweep | Not raised | F9 (Medium, [INFERRED]): `/sc:sweep` is on the worker contract's never-as-worker list; Task 6 may be run by a dispatched worker | Low |
| C-011 | What the new group covers | F9 (Tier 1 disposition): the note is added only by the fallback rule, so "every settled contract-free row" is too broad | F10: the Goal says "every worker it could not read a contract for"; rows forced to unknown by another rule keep their own notes | Medium |
| C-012 | Empty first table | F4: non-blocking clarification; either choice satisfies grouping | F8 (Medium): output varies on large Runs where every unknown row has the note | Low |
| C-013 | Default-branch baseline | F5: disputes it as a blocker; the source states it (source.md:11,34) | F13 (Note): met in practice (HEAD 2eba2d81f), never stated | Low |
| C-014 | Coverage matrix reading | Does not audit the matrix | Reads INF-006 to INF-018; says INF-002 and INF-005 do not hold; F11 matrix rows INF-003 and INF-004 point at Task 1; F12 missing spans | Medium |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Which consequence class makes the owner gate blocking | R1: Blocking (Missing), but severity column MEDIUM | F1: Blocking (Decision) | Low (both blocking) |
| X-002 | Is the missing `--run` mitigated by the plan's "not the original" label | R2 disputes that a matched comparison is always required (plan line 87 allows an unmatched label) | F2: the command cannot target the required Run, and the singular "names the Run id" check can fail | Medium |
| X-003 | Intra-variant (A): Task 4 adherence | Adherence summary lists Tasks 3, 4 and 5 as "fully adherent", but R3 targets plan line 64, which is in Task 4 | n/a | Medium |
| X-004 | Intra-variant (A): R3 is called a drift finding and also "a plan contradiction, not a report that classification has already regressed" | Category column "Drift" vs the closing sentence | n/a | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | A | R3: guard-refused branch finishes a row with no contract (classify.py:273-279, pinned by test_classify.py:627-635) | High |
| U-002 | A | R4: acceptance bullet 2 not conditional on a live run | Medium |
| U-003 | A | F8 evidence that `_could_not_determine` is reached dynamically through SECTIONS (report.py:547-559, 610-612) | Low |
| U-004 | A | Adherence summary per task (3 adherent, 3 with blocking deviations) | Low |
| U-005 | B | F6: stale design doc orchestrator-mode.md:304, :343 | Medium |
| U-006 | B | F3: two Task 6 counts have no measurement method | Medium |
| U-007 | B | F4: Task 6 no-write check is not runnable as written | Medium |
| U-008 | B | F5: test_readonly.py and the whole tests/sweep suite are never run | Medium |
| U-009 | B | F9: worker-contract question for who runs the live sweep | Low |
| U-010 | B | F10: Goal overstates what the group covers | Medium |
| U-011 | B | List of 13 plan claims checked and found correct (line numbers, helpers, test names) | Medium |
| U-012 | B | Per-row reading of INF-006 to INF-018 as covered, partly covered or not | Medium |

## Shared Assumptions

| # | Assumption | Source agreement | Classification | Impact | Status |
|---|-----------|------------------|----------------|--------|--------|
| A-001 | The source's "needs an explicit decision" (source.md:11) binds the order in which the plan's tasks may run, not only the issue record | C-001 (both Blocking) | UNSTATED | High: it is the only finding both cards grade blocking for the same reason | Promoted |
| A-002 | The "Blocking" test (Decision, Missing, Safety) applies to plan acceptance defects whose consequence is a misdirected or falsely rejected live measurement | C-002, C-004 | UNSTATED | High | Promoted |
| A-003 | Task 6 is run from this worktree with default arguments (cwd is the worktree, no bound Run) | C-002 | UNSTATED | Medium | Promoted |
| A-004 | The line numbers each card cites belong to the current plan file (input tree hash e05327fd... recorded before the review) | all plan:NN citations | STATED | Low | Not promoted |
| A-005 | `/sc:implement` reviews each Task alone together with the Constraints, so a plan-wide Constraint can satisfy a requirement that no Task mentions | C-014, matrix reading | UNSTATED | Medium: the template comment says "its reviewer sees only that task and the Constraints" | Promoted |

## Taxonomy tagging (debate_topic_taxonomy, highest signal wins)

| Level | Points |
|-------|--------|
| L1 surface | S-001, S-002, C-006, C-013, X-001, X-004 |
| L2 structural | C-001, C-005, C-007, C-008, C-009, C-010, C-011, C-014, X-003, A-001, A-005 |
| L3 state-mechanics (guard, state, boundary, transition) | C-002 (bound Run and ledger fallback state), C-003 (guard condition in the finished rule), C-004 (acceptance guard when blocked), C-012 (empty collection boundary), X-002, A-002, A-003 |

## Evidence annex (read in this run, for advocates to cite)

- E-1: classify.py:273-279 `_rule_finished`: a body_text first line starting `_GUARD_REFUSED` returns finished before any contract check; tests/sweep/test_classify.py:627-635 `test_fr009_case_1_guard_refused_body_is_finished_with_the_note` pins it with `liveness_verdict="exited"` and no contract.
- E-2: plan Constraints line 21 reads: `... A settled worker without a parsed contract stays classed "could not determine" and is never reported as finished.` Task 4 (plan line 64) says the same of the new group.
- E-3: commands.py:222-244, 266-280: `--run` repeatable, default is the bound Run, else the Run ledger, else exit 2; `--root` defaults to the checkout found from the current folder; `--output` must be under `<root>/.dev/sweeps/`.
- E-4: plan Task 6 acceptance bullets: (1) file exists with columns "or a single `blocked:` line with the reason", (2) "The file names the Run id, the sweep report path and the date, and says whether the Run is the original", (3) the no-write statement. Task 6 body names the original Run `run_93bfa00cae2b` "if Orca still lists it, otherwise the largest available Run" and allows labelling a non-original Run unmatched.
- E-5: tests/sweep/test_cli_contract.py:1021-1040 builds `_captured_world` and asserts `any(r["notes"] for r in payload["rows"])`; fixture workers are settled and succeeded and the helper writes no contract.
- E-6: docs/designs/orchestrator-mode.md:300 "(one page each, <= 100 rows)", :304 `worker-show min(D, 50), split across Runs`, :343 `min(D, 50)` when time allows. Plan line 19 scope excludes docs/.
- E-7: src/superclaude/core/WORKER-CONTRACT.md:23 never-as-worker list includes `/sc:sweep`; plan Task 6 runs the CLI `uv run superclaude sweep run`, not the slash command.
- E-8: template comment of the workflow plan template: "Each Task must stand alone (its reviewer sees only that task and the Constraints)".

## Summary
- Total structural differences: 2
- Total content differences: 14
- Total contradictions: 4
- Total unique contributions: 12
- Total shared assumptions surfaced: 5 (UNSTATED: 4, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-003
- Debate denominator (S + C + X + A): 24 (corrected: A-004 is not promoted; first written as 25)
