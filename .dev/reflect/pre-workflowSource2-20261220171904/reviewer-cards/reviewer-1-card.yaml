persona: analyzer
model_class: sonnet
model: claude-gw-tier1b[1m]
card: |
  # Reflect Reviewer - Deviation Findings

  **Reviewer persona**: analyzer (root cause, deviation, structure)
  **Grounding root**: /home/coder/workspaces/worktrees/IronClaude/issue-1479 (read only)
  **Diff scope**: none (pre-execution). Plan `.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-171408/TASK-WF-workflowSource2-20261220-171408.md` against its `source.md` and `.dev/issues/1479/design.md`.
  **Timestamp**: 2026-12-20
  **Total deviations**: 10 (4 Blocking, 4 Medium, 2 Note)

  I cross-checked each of D-001 to D-021 against a task and its acceptance check. Eighteen of the 19 listed are fixed by a task whose check can pass. D-003 is only half fixed (finding 1). All four blocking findings are acceptance checks the plan's own text would make fail.

  ## Deviations

  | # | Category | Location | What diverged | Evidence (file:line) | Severity |
  |---|----------|----------|---------------|----------------------|----------|
  | 1 | Drift | Task 4, plan line 72 | Blocking (Decision): Task 4 puts `live-session.sh` in G01's presence loop "after `scripts/build-template.sh`" and says `test_the_g01_presence_loop...` "requires" this. That test asserts the loop's last two entries are exactly `scripts/record.sh`, `scripts/build-template.sh`. After the planned edit the last two are `build-template.sh`, `live-session.sh`, so the test fails. Task 4's own pytest acceptance runs this file, and no task updates the test. Affected action: Task 4 acceptance. Fix: put the new entry before `scripts/record.sh`, or update the assert. The half of D-003 the plan did not fix. | plan:72, plan:75; `tests/skills/test_release_testing_build_template.py:1770`; `docs/testing/release/G01-routing-help.md:68` | HIGH |
  | 2 | Drift | Task 8 acceptance, plan line 137 | Blocking (Decision): the check `grep -n 'PERSON\|sandbox repository on the person' G01-routing-help.md` must print nothing. G01 line 28 holds `~/.claude/PERSONAS.md`, a legitimate command in a Tier A step, so `PERSON` always matches. The check can never pass and Task 8 does not touch line 28. Fix: anchor the grep, for example `\[PERSON\]`. | plan:137; `docs/testing/release/G01-routing-help.md:28` | HIGH |
  | 3 | Drift | Task 9, plan lines 145 and 148 | Blocking (Missing): Task 9 names lines 17 and 171 for the "person's step" wording and drops `[PERSON]` from Step 5. Its check `grep -n "PERSON\|person's step"` must print nothing. G06 line 5 also says "or is a person's step" and is not in the edit list, so the check fails when the plan is followed as written. Line 305 ("The row stays `MISSING` until the person pastes the evidence") is also stale. Fix: add line 5, and line 305 if it survives the Step 5 rewrite. | plan:145, plan:148; `docs/testing/release/G06-pr-git-closeout.md:5`, `:17`, `:171`, `:295`, `:305` | HIGH |
  | 4 | Drift | Task 5, `refs/run.md` line 12, plan line 87 | Blocking (Decision): Task 5 rewrites run.md line 12 so that only Tier C waits for `LIVE ready`, and lists the pins to delete as 1320-1321, 1032-1035 and 1086, "and only those". `test_skill_md_and_run_md_carry_the_same_once_per_cycle_rule` also pins the line-12 sentence "A `live` row waits for the ending line of the build of the head it runs on", which is not on the delete list. A line 12 that says what the plan says fails Task 5's own pytest acceptance. Fix: name the pin at 1048-1051 in the delete list, or keep that sentence and add the Tier A/B clause. | plan:87, plan:93; `tests/skills/test_release_testing_protocol.py:1048-1051`; `refs/run.md:12` | HIGH |
  | 5 | Drift | Task 5 and Task 12, G01 Step 8 | Medium: G01 Step 8 starts `claude` with a fresh `HOME=/tmp/d05/home`; D05 says it may ask for a login (UNVERIFIED). G17 already has a "SKIP when Claude Code asks for a login" rule for the same situation. Task 8 gives Step 8 no such rule, and Task 12 requires "Routing guide not found"; no session can answer a login screen. Add the SKIP-on-login rule to Step 8 and say so in Task 12. | `docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md:168,171`; `docs/testing/release/G17-session-ccsession.md:207`; plan:134, :182, :189 | MEDIUM |
  | 6 | Drift | Task 5, `SKILL.md` Wave 2 line 82 vs `refs/run.md` | Medium: a pin (`test_wave_2_reads_the_build...`, lines 1345-1347) forces the plan to keep "Before the first `live` row, read the line that ends the build script". Group rows are now `Runner: live`, so SKILL.md still tells the session to wait for the build before any live row, the behaviour D-017 forbids; only `run.md` is fixed. Reword as "before the first live part" and move the pin. | plan:87; `SKILL.md:82`; `tests/skills/test_release_testing_protocol.py:1345-1347` | MEDIUM |
  | 7 | Drift | Task 12, plan lines 181 and 189 | Medium: version names carry only 12 hex digits, but `ready --head` takes 40 and the check requires `head=` to equal the version's commit. The plan does not say how the 40-hex head is found, nor what "the version before" means. The G01 scripted-tier clone block (D-004) has no stated pass condition. | plan:181, :182, :189-190; design.md:47 | MEDIUM |
  | 8 | Drift | Task 4 and Task 12, `ready` guard | Medium (consumer-unknown): the `sessions_open` guard reads only this host's run file. `coder update` restarts the shared workspace and ends every session in it; another run, a worker or a person's terminal on `rt-staging-1478` is not seen. A line should say the workspace is used by one run at a time. | plan:65, plan:23; design.md:54 | MEDIUM |
  | 9 | Drift | Task 4, plan lines 76 and 72 | Note: if the script header repeats "Never `claude -p`, never `--surface chat`", the `grep 'claude -p\|--print\|surface chat'` check matches the comment. The fake-`coder` tests would log under the real `~/.local/state/rt-forward/` unless the test sets `HOME`. | plan:65, :72, :76 | LOW |
  | 10 | Drift | Plan against source | Note: INF-003 ("never follow the iteration skills") appears nowhere in the plan. A `LIVE timeout`, `blocked` or `exited` handle stays in the run file until `close`, so it blocks `ready` until closed. | source.md:1; plan:65, :70 | LOW |

  ## Adherence summary

  - Spec units audited: 19 (D-001 to D-008, D-011 to D-021) plus the 12 plan tasks. Fully adherent: 18 of 19 (D-003 the exception).
  - Authorized expansion: 0 | Necessary deviation: 0 | Drift: 10 | Regression: 0
  - Re-read to confirm: pins at test lines 1032-1035, 1086, 1320-1321; the 19 `G01C` sites in `test_release_testing_file_tests.py`; the seven in `test_release_testing_record.py`; `row_counts` (18 groups + 13 cross-cutting = 31); the `a5_problems` strings; the `coder update` span test (`.md` only); the branch-word, `main`-count and banned-flag scans.

  ## Notes

  - Not checked: the real Coder workspace and Orca (the `exited` field and the login behaviour stay UNVERIFIED); whether `live-session.sh` fits in about 200 lines (likely more).
  - Not checked: the full text of the G07, G10, G14, G15 and G09 Step 13 step files; relied on the design.
  - Grounding: Read and Grep only (shell and Markdown files).
calibration:
  calibrator_model_class: opus
  citation_grounding: 0.88
  coverage_completeness: 0.80
  deviation_classification_clarity: 0.70
  risk_surface_coverage: 0.85
  recommendation_actionability: 0.78
  C: 0.80
  rows: {"1": holds, "2": holds, "3": holds, "4": holds, "5": holds, "6": holds, "7": partly, "8": holds, "9": holds, "10": holds}
  notes: "Row 7 partly: plan:181 ties the version to a staging commit (the 40-hex head) but does not say which --head goes with the older version, and the G01 clone block has no pass condition (plan:189-190). Row 5's Location is Task 8 (plan:134), not Task 5. The summary '18 of 19 fixed' contradicts rows 4 and 6 (D-017 still broken at refs/run.md:12 and SKILL.md:82) and row 7 (D-004, D-008); rows 8 to 10 are risk-only yet labelled Drift."
