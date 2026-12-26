```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.835
citations_total: 89
citations_revalidated: 89
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 89`: the checker re-read every citation (33 in the findings block of the merged card, 23 that appear only in its body, 33 inferred requirement rows), so the sample is the whole set.
> - `citations_dropped: 0`: no citation and no inferred row was dropped.
> - `citations_dropped_extrapolated: 0`.
>
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## In plain words

Background: This is the review of the second plan for issue 1646 (a repeated `superclaude asks decide build` makes a second, time-named run folder and never returns the first one). The first plan failed its review and was rewritten once. Two reviewers read the new plan against its source, their cards were debated and merged, and a third agent re-read every citation.
What each answer does: No answer needed. The verdict is FAIL with one blocking finding, so the planning step repairs that one finding on a copy of the plan and has the copy reviewed again. The four Medium findings are repaired afterwards in one separate pass.
Risks: The blocking finding is a test that does not prove what the plan says it proves: the planned test never builds twice in the same second, so code that still refuses an immediate repeat build could pass it. The other findings are wrong wording, a wrong exit code in rare states of the output folder, and two texts that disagree. None of them loses data.

## Verdict

FAIL. `finding_counts`: blocking 1, label_high 0, medium 4, note 4.

Reviewed plan: `/home/coder/workspaces/worktrees/IronClaude/issue-1646/.dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md` ("plan" below). Spec: `/home/coder/workspaces/worktrees/IronClaude/issue-1646/.dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/source.md` ("spec" below). Other paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1646`. "First-review M1" to "first-review M8" are the findings of the review of the first plan (spec lines 70-82), not the findings M1 to M9 below.

## Coverage

| Requirement | Plan tasks | Result |
|---|---|---|
| REQ-1646001 (a repeated build returns the first folder) | Task 1, Task 2, Task 4 | mapped; the same-second case is not proven by a test: M1 |
| REQ-1646002 (build after a recorded result stays refused) | Task 3 | mapped |
| REQ-1646003 (a damaged or half-written folder is reported, not reused) | Task 2, Task 3 | mapped |

Parsed coverage: 3 of 3 (1.0). Coverage over parsed plus inferred rows: 25 of 36 (0.6944). Rows not matched by wording: INF-001, INF-002, INF-003, INF-004, INF-005, INF-006, INF-010, INF-017, INF-024, INF-027, INF-028. The reviewers read these rows against the plan and raised no missing-requirement finding for them.

## Inferred requirements (Pass 2)

The 33 inferred rows (INF-001 to INF-033), each with its word-for-word quote and its line in the spec, are in `/home/coder/workspaces/worktrees/IronClaude/issue-1646/.dev/reflect/pre-regenSource-20261225051931/artifacts/inferred.json`; the match of each row to a task is in `/home/coder/workspaces/worktrees/IronClaude/issue-1646/.dev/reflect/pre-regenSource-20261225051931/artifacts/coverage-matrix.json`. The evidence validator found all 33 quotes word for word on their cited lines and dropped no row.

## Findings

### M1. Blocking (Decision): the same-second case is not tested

- **Location:** plan lines 35, 69 and 82
- **Requirement:** REQ-1646001
- **Evidence:** Task 1 builds, moves the pinned clock forward two seconds, builds, then builds a third time "without moving the clock" and calls that the same-second case (plan line 35). That third build is two seconds after the first folder's time, and the second build made no folder, so nothing exists under the current second. Task 3 moves the clock in every test that builds twice (plan line 82). Acceptance line 69 still says the test proves reuse "in a later second and in the same second", and claims "`reused` true, `result_present` false", which no assertion of line 35 checks.
- **Wrong outcome:** code that refuses because the newly calculated folder name already exists, before it searches older folders, passes the planned test and still refuses an immediate repeat build. Today's code has that make-first step (`src/superclaude/cli/asks/decide_commands.py:309-315`). (Wording corrected by the evidence validator: code that makes the new folder and keeps it would fail the "exactly one entry" check of line 35.)
- **Affected action:** the acceptance check of Task 2 (plan line 69) rests on a test that does not prove it.
- **Repair, both parts in plan line 35:** set the pinned clock back to the first build's time before the third build, keeping the order of the builds so the first failing run still fails for the reason plan line 43 names; and have the second and the third build also assert `reused` true and `result_present` false.

### M2. Medium: the coordinator instructions still say not to build again

- `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:34` ends "reuse the run folder `build` printed and do not build again". The repair serves a coordinator that lost that folder and builds again. Plan line 107 keeps the sentence and says it "now describes what `build` itself does"; it does not. The pinned test holds only the opening words of that line (`tests/skills/test_coordinator_decide_step.py:54`), so its end can change. Repair: reword the end of line 34 of `refs/watch.md`, and change plan lines 107 and 114 with it.

### M3. Medium: an output folder or lock file in an unexpected state gets the wrong refusal

- Plan line 54 refuses when the out-root "exists and is a symbolic link" and attaches "(a dangling one counts)" to the lock file only. A dangling out-root link passes an exists test; the lock helper then tries to create the folder and raises (`src/superclaude/cli/engine/state.py:46`), and `_finish` turns that into exit 3 `exception` (`src/superclaude/cli/asks/decide_commands.py:238-244`). An out-root that is a plain file, and a `build.lock` that is a folder, end the same way. Today's code gives exit 2 `run_dir_exists` for the dangling link and the plain file (`src/superclaude/cli/asks/decide_commands.py:311-315`); it never opens `build.lock`. Nothing is written in any of these cases, and no planned test covers them. [INFERRED] That `mkdir(exist_ok=True)` raises on a dangling link or a plain file is from Python's documented behaviour, not from a run. Repair: test the out-root with a link test that sees a dangling link; refuse `run_dir_exists` when the out-root exists and is not a folder, or `build.lock` exists and is not a regular file; add the cases to Task 3.

### M4. Medium: the link refusals give no next step

- The refusals for a linked out-root and a linked lock file name only the path (plan line 54). The next step of plan line 60 (move the folder out of the out-root) does not fit them, and the two link tests (plan lines 85-86) check no detail text. First-review M5 (spec line 79) asks that a refusal says what the person does. Repair: give those two refusals their own closing sentence and have their tests check it.

### M5. Medium: the detail words of Task 2 and Task 3 do not match

- Plan line 60 ends each refusal detail with "run `build` again", the command name in code marks. Plan line 84 has every case of the parametrized test assert that the detail "holds the words `run build again`". A detail written as line 60 shows it lacks that string, the cases of Task 3 fail, and Task 3 may change only the test file (plan line 99). Repair: give one exact string in both lines.

### M6. Note: the change checks name a command the executor does not run

- The acceptance lines "`git diff --stat` for this task names only ..." (plan lines 73, 99, 116, 132) name a command `/sc:implement` does not run; its reviewer gets the diff against the task's own start snapshot (`src/superclaude/skills/sc-implement-protocol/SKILL.md:131-147`). A correct run passes, so this is wording. Agreed rewording: "Apart from the saved log under `./artifacts/`, the changes this task makes since its start (the task-start snapshot of `/sc:implement`) are only in `<file>`." With that rewording, line 116 also needs an exception for the git-ignored copy under `.claude/` that `make sync-dev` writes.

### M7. Note: the reference documentation misses one refusal case

- Plan line 125 lists "built for another question" and omits a stored request of the same question that no longer equals what the question gives now, which plan line 59 refuses. Acceptance line 130 already requires the row to match `build_command`.

### M8. Note: an old docstring sentence becomes false

- `src/superclaude/cli/asks/decide_commands.py:285` says "Refusals (exit 2, nothing written)"; after the change a `run_dir_exists` refusal can create `build.lock`. Plan line 62 does not name this sentence, while the wording rule of plan line 26 forbids it.

### M9. Note: the link constraint is wider than the link checks

- Plan line 24 says "No path it opens is reached through a symbolic link", but only the out-root, the lock file, a run folder, `request.json` and `result.json` are checked; a linked parent folder such as `.dev` is followed. Narrow the sentence to the checked paths.

## First-review findings

All eight findings of the first review are answered in the new plan (first-review M1: plan lines 58, 59, 84; M2: plan line 25 and the `run-clock.json` check; M3: plan lines 54, 55, 85, 86; M4: plan line 107; M5: plan line 60; M6: plan line 56; M7: plan line 22; M8: followed in the plan). What is left of them is in M3, M4, M5 and M8 above.

## Follow-up candidates

- M2, M3, M4 and M5 (Medium). The planning step repairs them in its one Medium pass, so no separate issue is proposed here.

## Disclosures

- The blind calibration of the first card ran in parallel with reviewer dispatch; the tier was already fixed at 2 by the sparse parsed requirement list.
- The code graph index was treated as stale and not used; search and file reads were used instead.
- Reviewer identity: both reviewers were pinned to a model and reported gateway names instead. The identity is "requested, not observed", so no independence of the reviewers is claimed.
- The debate named no judge; both scoring passes were made by the orchestrating session. Each debate round used a fresh agent that read the earlier statements from files.
- Finding M5 and parts of M1, M2, M3 and M6 come from the debate's invariant probe, not from a reviewer card.
- The evidence validator corrected three sentences of the merged card (the wrong-outcome sentence of M1, two sentences of M3, the reach of the `.claude/` exception in M6). This report carries the corrected wording; the merged card is unchanged.
- The validator did not search the whole test suite for a test that expects a second new folder, and did not read `.gitignore` for the `.claude/` rule.
- Nothing was run: this is a review of a plan.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 89` = 0.01

## Recommendations

### Recommendation R-001: Repair plan line 35

- **File:** a copy of the plan, placed as a new package under `.dev/tasks/to-do/`
- **Change:** the two parts of the M1 repair.
- **Verifier:** a re-review of the placed plan marks M1 resolved.
- **Linked deviation(s):** none (pre-execution review; finding M1)
- **Priority:** P0

### Recommendation R-002: Repair the four Medium findings in one pass

- **File:** a copy of the repaired plan
- **Change:** the repairs named under M2, M3, M4 and M5.
- **Verifier:** one final review of the placed plan reports no blocking finding.
- **Linked deviation(s):** none (findings M2 to M5)
- **Priority:** P1

## Findings block

```findings-v2
{"id":"M1","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 1's third build runs two seconds after the first folder's time, so no test builds in the folder's own second, yet acceptance line 69 says the test proves it. Code that refuses because the new folder name exists, before searching older folders, passes the test and still refuses an immediate repeat.","refs":["REQ-1646001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":35,"line_end":35},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":69,"line_end":69},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":82,"line_end":82},{"role":"plan","path":"src/superclaude/cli/asks/decide_commands.py","line_start":309,"line_end":315}]}
{"id":"M2","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"refs/watch.md line 34 still ends with do not build again, the case the repair serves; plan line 107 wrongly says the line now describes what build does. A repair must change plan lines 107 and 114 together with the wording of line 34.","refs":["REQ-1646001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":107,"line_end":107},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":114,"line_end":114},{"role":"plan","path":"src/superclaude/skills/sc-coordinator-protocol/refs/watch.md","line_start":34,"line_end":34},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/source.md","line_start":40,"line_end":40}]}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"A dangling out-root link, a plain-file out-root or a folder at build.lock passes the planned link check; the lock helper then raises and build exits 3 exception, not exit 2 run_dir_exists. Nothing is written and no planned test covers it. [INFERRED] from documented Python behaviour.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":54,"line_end":54},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":86,"line_end":86},{"role":"plan","path":"src/superclaude/cli/engine/state.py","line_start":46,"line_end":46},{"role":"plan","path":"src/superclaude/cli/asks/decide_commands.py","line_start":238,"line_end":244},{"role":"plan","path":"src/superclaude/cli/asks/decide_commands.py","line_start":311,"line_end":315}]}
{"id":"M4","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The refusals for a linked out-root and a linked lock file name only the path; the next step of plan line 60 does not fit them, and their two tests check no detail text. Spec line 79 asks that a refusal says what the person does.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":85,"line_end":86},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":54,"line_end":54},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":60,"line_end":60},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/source.md","line_start":79,"line_end":79}]}
{"id":"M5","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Plan line 60 ends each refusal detail with run `build` again, the command in code marks; plan line 84 has all eleven cases assert the words run build again. A detail written as line 60 shows lacks that string, so Task 3 fails, and Task 3 may change only the test file.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":60,"line_end":60},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":84,"line_end":84},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":99,"line_end":99}]}
{"id":"M6","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The acceptance lines on git diff --stat for this task name a command the executor does not run: /sc:implement reviews the diff against the task's start snapshot. A correct run passes, so this is wording. Line 116 also needs an exception for the copy under .claude/.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":73,"line_end":73},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":99,"line_end":99},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":116,"line_end":116},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":132,"line_end":132},{"role":"plan","path":"src/superclaude/skills/sc-implement-protocol/SKILL.md","line_start":131,"line_end":147}]}
{"id":"M7","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The reference-row wording of plan line 125 omits the refusal where the stored request of the same question no longer equals what the question gives now (plan line 59). Acceptance line 130 already requires the row to match build_command.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":125,"line_end":125},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":59,"line_end":59},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":130,"line_end":130}]}
{"id":"M8","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The build docstring says Refusals (exit 2, nothing written); after the change a run_dir_exists refusal can create build.lock. Plan line 62 does not name this sentence, while the wording rule of plan line 26 forbids it.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":62,"line_end":62},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":26,"line_end":26},{"role":"plan","path":"src/superclaude/cli/asks/decide_commands.py","line_start":285,"line_end":285}]}
{"id":"M9","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Plan line 24 says no path is reached through a symbolic link, but only the out-root, the lock file, a run folder, request.json and result.json are checked; a linked parent such as .dev is followed. Narrow the sentence to the checked paths.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":24,"line_end":24},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenSource-20261225-051525/TASK-WF-regenSource-20261225-051525.md","line_start":54,"line_end":54}]}
```
