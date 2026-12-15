card_for: reviewer-1
mode: pre
persona: analyzer
model_class: sonnet
model: claude-sonnet-5-5
model_observed: claude-gw-tier1b[1m] (the reviewer's own self-report; the sonnet alias of this workspace)
source: panel/cards/reviewer-1.md
card: "**Verdict.** The plan covers all 17 findings and the grounding hunks mostly check out. Two edits it asks for would\
  \ break existing pinned tests that it never names, so two of its own acceptance checks cannot pass as written. Task 11 breaks\
  \ the exact key-set pin on `rebuild_state`. Task 9's Error Handling row edit breaks a whole-row pin, and that edit goes\
  \ beyond what the spec's CR-11 asks for. I also found one under-specified design point in Task 12 and a few minor wording\
  \ and test-design issues. I did not re-open the spec's own findings.\n\n**What I checked**\n- The brief, the full plan (lines\
  \ 1-320) and the full spec (sections 1-9, lines 1-274).\n- `scripts/staging_parity.py`: lines 42, 56, 65-82, 139-141, 404-433,\
  \ 531-557, 560-655 and 688. The `--hooks-dir` option and the `~/.claude/hooks` default exist. `_check_names` is called only\
  \ from `ci_checks`. No 2xx-with-empty-body endpoint is read, so Task 4's rule is safe on that point.\n- `tests/identity/conftest.py:48-205`,\
  \ `tests/identity/test_staging_parity.py` (greps) and `tests/docs/test_branch_protection_rulesets.py` (greps and lines 140-219).\n\
  - `docs/developer-guide/branch-protection.md:60-145`: the R0-R8 rows, the proof paragraph and rows P1-P8.\n- `src/superclaude/pr_submit/fsm.py`\
  \ (lines 60-190, 955-1033, 1170-1220), `run_log.py` (lines 100-160 and 196-221), and the imports of `recovery.py` and `fsm.py`.\n\
  - `tests/pr_submit/test_run_log.py:331-356` and `:437-450`, `test_merge_guard.py:473-494`, and `test_crash_recovery.py:575-586`.\n\
  - `tests/pr_submit/test_conflict_sync_protocol.py:432-513`, `test_static_grep.py` (lines 100-147, 270-290, 720-735, 900-960),\
  \ and `test_merge_guard_protocol.py:1020-1095`.\n- `SKILL.md` lines 374-387, `auggie-review.md` lines 8 and 53-54, `loop-guard.md:90-101`,\
  \ and `augment-poll.md:119`.\n- `src/superclaude/commands/issue.md` options and the `origin_repo.py` rule at `sc-issue-protocol/SKILL.md:90`.\
  \ Task 14's issue is filed on `origin`, so it does not default to the upstream repository.\n- The `L2_RE_BR` copies in the\
  \ source and plugin hooks, and the existence of the developer guide file.\n\n**Not checked.** The `git show origin/clayphi/...`\
  \ design texts used by Tasks 14-16, because no commands are allowed. The \"23 callers\" and \"50 callers\" counts, taken\
  \ from the codegraph artifact. Live GitHub state.\n\n**Gaps**\n\n1. **Task 11 breaks an exact key-set pin it does not name\
  \ (blocking).**\n   - `tests/pr_submit/test_run_log.py:442-443` asserts `set(state) == set(_LEGACY_EXPECTED) | set(_NEW_KEY_DEFAULTS)`\
  \ and `state == {**_LEGACY_EXPECTED, **_NEW_KEY_DEFAULTS}`. `_NEW_KEY_DEFAULTS` (`:350-356`) lists exactly the five keys\
  \ `rebuild_state` has today, so the new `frozen_head` key makes `test_fold_old_log_without_kind_rebuilds_identically` fail.\n\
  \   - Task 11's acceptance (plan lines 209-211) requires all of `test_run_log.py` to pass and says \"every key that existed\
  \ before is rebuilt exactly as before\". It never says to add `frozen_head: False` to `_NEW_KEY_DEFAULTS`.\n   - Following\
  \ the plan literally leaves a named acceptance check failing, or forces an unlisted edit to a pinned test.\n   - The `rebuild_state`\
  \ docstring (`run_log.py:214-217`) also states \"no other key\" semantics and would need a matching update.\n\n2. **Task\
  \ 9's Error Handling row edit breaks a pin and goes beyond the spec (blocking).**\n   - Plan line 179 tells the executor\
  \ to append the level-0 rebase sentence to the row `Behind base branch (create path at L1+, or --pr)`.\n   - `tests/pr_submit/test_conflict_sync_protocol.py:444-445`\
  \ pins that whole row, ending `At L0 the create path still rebases. |`. `test_skill_edit_present` asserts each fragment\
  \ is in `SKILL.md` (`:509-513`). Any text added before the closing pipe breaks it.\n   - The spec's CR-11 change names only\
  \ `SKILL.md:376` and `commands/pr-submit.md:127` (`source.md:203` and `:231`), not the `:387` row. Task 9's acceptance,\
  \ \"the whole `tests/pr_submit` folder passes\" (plan line 183), fails as written.\n   - The fix is to drop the row from\
  \ Task 9's edit list. Alternatively the plan must say to update the E12 fragment.\n\n3. **Task 12 does not say how the recorded\
  \ freeze reaches the reference model (MAJOR, non-blocking).**\n   - `fsm.py` is a pure core. It imports neither `run_log`\
  \ nor `recovery`, and `RunConfig.resume` (`fsm.py:983`) is an unused string. `run_skill` never reads it, and `_effective_ordinal(config)`\
  \ sees only the config.\n   - The `_resume` helper the plan points to (`test_crash_recovery.py:575-586`) drives `conflict_resume_plan`\
  \ on a rebuilt state. It does not drive `run_skill`, so it is not a pattern for the tests Task 12 wants.\n   - The plan\
  \ needs to say where `rebuild_state()[\"frozen_head\"]` is read. One option is a new `RunConfig` field supplied by the caller.\
  \ The other is a read of the log inside `run_skill`, which departs from the module's purity design.\n   - Nothing blocks,\
  \ but the executor has to invent the mechanism the whole task rests on.\n\n4. **Task 5's fake world cannot tell two heads\
  \ apart as described (MINOR).**\n   - `fake_world` returns the same runs for any `head_sha` (`tests/identity/conftest.py:157-158`).\
  \ A new `actions/runs/<id>/jobs` answer keyed only by run id cannot give the proof head an extra job unless run ids differ\
  \ per sha.\n   - The plan's \"extra job on the proof head only\" and \"missing job\" cases need ids that depend on the sha,\
  \ or overrides keyed on it. The plan is silent on this. It is solvable.\n\n5. **Task 9 carries a dead conditional (MINOR).**\n\
  \   - `--no-remediation-offer` is declared at `auggie-review.md:8` and `:54`. The \"if it is not declared\" branch (plan\
  \ line 175) and the matching \"whether it was available\" item in Task 18 can never apply.\n\n6. **One Task 12 acceptance\
  \ criterion cannot fail (MINOR).**\n   - \"The result of the reference model is not described anywhere in the plan's output\
  \ as proof of a live model run\" (plan line 226) has no test or check that could fail. Task 13's \"five edited files\" (plan\
  \ line 246) also lists six files in the edit list.\n\n**Contradictions between tasks.** I found none that would break a\
  \ later pin. Task 9 and Task 13 both edit the Wave 0 frozen bullet, but Task 13 depends on Tasks 10 and 12, so they run\
  \ in order. The pins at `test_static_grep.py:900-927` and `test_merge_guard_protocol.py:1065-1095` survive the plan's stated\
  \ edits.\n\n## Findings block\n\n```findings-v2\n{\"id\":\"F1\",\"severity\":\"MAJOR\",\"blocking\":true,\"category\":\"\
  unpassable-check\",\"lens\":\"reflect-pre\",\"claim\":\"Task 11 adds a rebuild_state key but test_run_log.py:442-443 pins\
  \ the exact key set (_NEW_KEY_DEFAULTS); the plan never says to update it, so its acceptance 'all of test_run_log.py passes'\
  \ fails as written.\",\"refs\":[\"CR-02\"],\"citations\":[{\"role\":\"plan\",\"path\":\".dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md\"\
  ,\"line_start\":205,\"line_end\":211,\"quote\":\"every key that existed before is rebuilt exactly as before\"},{\"role\"\
  :\"plan\",\"path\":\"tests/pr_submit/test_run_log.py\",\"line_start\":350,\"line_end\":356},{\"role\":\"plan\",\"path\"\
  :\"tests/pr_submit/test_run_log.py\",\"line_start\":442,\"line_end\":443,\"quote\":\"assert set(state) == set(_LEGACY_EXPECTED)\
  \ | set(_NEW_KEY_DEFAULTS)\"}]}\n{\"id\":\"F2\",\"severity\":\"MAJOR\",\"blocking\":true,\"category\":\"unpassable-check\"\
  ,\"lens\":\"reflect-pre\",\"claim\":\"Task 9 appends text to the Error Handling row 'Behind base branch', which test_conflict_sync_protocol.py:444-445\
  \ (E12) pins whole; spec CR-11 names only SKILL.md:376 and pr-submit.md:127, so the row edit is out of spec and breaks 'whole\
  \ tests/pr_submit passes'.\",\"refs\":[\"CR-11\"],\"citations\":[{\"role\":\"plan\",\"path\":\".dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md\"\
  ,\"line_start\":179,\"line_end\":183},{\"role\":\"spec\",\"path\":\".dev/tasks/to-do/TASK-WF-review-20261215-055612/source.md\"\
  ,\"line_start\":231,\"line_end\":231,\"quote\":\"add \\\"the local checkout may be rebased at level 0; the pull request\
  \ head is not\\\" to `SKILL.md:376` and `commands/pr-submit.md:127`\"},{\"role\":\"plan\",\"path\":\"tests/pr_submit/test_conflict_sync_protocol.py\"\
  ,\"line_start\":444,\"line_end\":445,\"quote\":\"At L0 the create path still rebases. |\"}]}\n{\"id\":\"F3\",\"severity\"\
  :\"MAJOR\",\"blocking\":false,\"category\":\"other\",\"lens\":\"reflect-pre\",\"claim\":\"Task 12 does not say how the recorded\
  \ freeze reaches the pure reference model: fsm.py has no run-log access, RunConfig.resume is an unused string, and the cited\
  \ _resume helper drives conflict_resume_plan, not run_skill.\",\"refs\":[\"CR-02\"],\"citations\":[{\"role\":\"plan\",\"\
  path\":\".dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md\",\"line_start\":219,\"line_end\"\
  :221},{\"role\":\"plan\",\"path\":\"src/superclaude/pr_submit/fsm.py\",\"line_start\":975,\"line_end\":983},{\"role\":\"\
  plan\",\"path\":\"tests/pr_submit/test_crash_recovery.py\",\"line_start\":575,\"line_end\":585}]}\n{\"id\":\"F4\",\"severity\"\
  :\"MINOR\",\"blocking\":false,\"category\":\"other\",\"lens\":\"reflect-pre\",\"claim\":\"Task 5's fake-world design returns\
  \ the same runs for any head_sha, so a jobs answer keyed only by run id cannot give the proof head an extra job; ids must\
  \ depend on the sha or overrides must key on it.\",\"refs\":[\"CR-05\"],\"citations\":[{\"role\":\"plan\",\"path\":\".dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md\"\
  ,\"line_start\":107,\"line_end\":107},{\"role\":\"plan\",\"path\":\"tests/identity/conftest.py\",\"line_start\":155,\"line_end\"\
  :158}]}\n{\"id\":\"F5\",\"severity\":\"MINOR\",\"blocking\":false,\"category\":\"other\",\"lens\":\"reflect-pre\",\"claim\"\
  :\"Task 9's conditional 'if --no-remediation-offer is not declared' is dead: the flag is declared at auggie-review.md lines\
  \ 8 and 54.\",\"refs\":[\"CR-03\"],\"citations\":[{\"role\":\"plan\",\"path\":\".dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md\"\
  ,\"line_start\":175,\"line_end\":175},{\"role\":\"plan\",\"path\":\"src/superclaude/commands/auggie-review.md\",\"line_start\"\
  :53,\"line_end\":54}]}\n{\"id\":\"F6\",\"severity\":\"MINOR\",\"blocking\":false,\"category\":\"unpassable-check\",\"lens\"\
  :\"reflect-pre\",\"claim\":\"Task 12's third acceptance criterion (plan output never calls the reference-model result proof\
  \ of a live run) has no check that could fail; Task 13 also says 'five edited files' while listing six.\",\"refs\":[\"CR-02\"\
  ],\"citations\":[{\"role\":\"plan\",\"path\":\".dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md\"\
  ,\"line_start\":226,\"line_end\":226},{\"role\":\"plan\",\"path\":\".dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md\"\
  ,\"line_start\":246,\"line_end\":246}]}\n```\n\nreviewer_model_self_report: claude-gw-tier1b[1m] (Claude Code agent, reflect\
  \ reviewer, analyzer lens)\n\n```yaml\ncalibration:\n  per_finding:\n    F1: 0.88\n    F2: 0.87\n    F3: 0.80\n    F4: 0.70\n\
  \    F5: 0.85\n    F6: 0.75\n```\n"
calibrated_confidence: 0.87
calibrator_model_class: opus
calibrator_agent: confidence-calibrator
