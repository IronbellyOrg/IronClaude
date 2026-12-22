# Reviewer 2 card (qa lens, model class opus, agent type reflect-reviewer). Returned YAML, saved verbatim by the orchestrator.
card:
  reviewer: 2
  persona: qa
  model_class: opus
  verdict: FAIL
  confidence: 0.80
  checked:
    - "src/superclaude/cli/engine/cli.py:134-199: _health, _status, status_command and the text view are where Tasks 8 and 9 say. status_command takes only --root and --json (174-181)"
    - "src/superclaude/cli/engine/contract.py:29-36: Allowlist has only the orca and git families, as Task 10 says"
    - "src/superclaude/cli/engine/allowlist.py:1-61: FORBIDDEN_TOKENS at 20, ArgvRejected at 25, Policy at 30, check at 47. The docstring (6-7) says the sweep keeps its own matchers in probes"
    - "src/superclaude/cli/sweep/probes.py:99-111: ALLOWED_GIT holds status, config --show-origin --list -z, ls-files and check-attr. There is no 'remote get-url origin'. _origin_repo (1225-1239) returns a lower-cased owner/name"
    - "tests/engine/test_allowlist_sweep.py:20-24: pins the sweep allowlist to the probes objects with len(ALLOWED_GIT) == 4"
    - "src/superclaude/cli/coord_watch/policy.py:66 and asks/policy.py:23: 'remote get-url origin' is allowed only for coord_watch and asks, not for the sweep"
    - "src/superclaude/cli/sweep/module.py:153 QUIET_MAX_AGE_S, :212 quiet_step, :295-315 quiet branch, :388-395 SPEC with cadence_s=300 and timeout_s=100: Task 1 citations correct"
    - "src/superclaude/cli/coord_watch/module.py:145-158: SPEC at 145, needs=('sweep',). With the sweep cadence of 300 s, the 600 s grace sees two more scans, so the P0.4 premise holds"
    - "src/superclaude/cli/engine/worker.py:384-429: _worker_env does not drop the Orca identity. workspace.py:57 ORCA_IDENTITY, :123-143 _launch_env drops it. Task 2 is correct"
    - "tests/engine/test_worker.py:1333 and tests/engine/test_workspace.py:407: the tests Task 2 names exist"
    - "src/superclaude/cli/coord_watch/observation.py:62, 65-75, 78-112, 116, 192-262, 265-339: CUT_SHOW_REASONS, FINGERPRINT_FIELDS, CLEANUP_FIELDS (75), Row, Observation, _unread_rows and observe match Task 3"
    - "src/superclaude/cli/coord_watch/changes.py:19-23 decision mute, :47-57 BOOTSTRAP_LINES and KIND_ORDER, :62 DetectorState, :128 _sorted, :173 _seed, :225 detect, :286-300 new-row and frozen-ask branches. The frozen ask row goes into BOTH baseline and snapshot (:291)"
    - "src/superclaude/cli/coord_watch/pending.py:81 _lines, :108-160 build_event (:121 id, :130-131 'and N more', :140 changes, :144-146 supersedes), :163-175 _accept sets baseline = slot snapshot, :196-199 refusal counter, :202-210 _wire, :436-485 tick with not_seeded at :467-472"
    - "src/superclaude/cli/coord_watch/state.py:153-174: _from_json requires every _TYPES key, so a field added without a default makes an old watch.json invalid"
    - "tests/engine/test_quiet_tick.py:3-8 stand-in sweep. Fixtures :37-39 use class 'working' for NEW_ROW and 'waiting' for ASKING. Test :300 expects a new_row wake for a 'working' row; :342 expects exactly one send after NEW_ROW"
    - "tests/coord_watch/test_changes.py:38 row() defaults cls='working'. :84 and :102 expect immediate new_row. :650 pins the module constants"
    - "tests/coord_watch/test_module.py:412-437: the issue 1443 live-shaped tests exist as cited"
    - "tests/skills/test_worker_contract.py:2220-2227 _WC16_SENTENCES, :2224 the clause, :2236 _check_wc16_parity: as Task 13 says. The phrase 'decision first became outstanding' appears only in WORKER-CONTRACT.md:167 and :390, orchestrator-mode.md:686, cli-groups.md:177 and the test (repo grep excluding .dev)"
    - "docs/designs/issue-watcher-chain-map.md: every line that cites 757 also names #1347, so REQ-1347004 is already met"
    - "docs/developer-guide/sweep-engine-runbook.md:20, 24-30, 96, 100, 102: the rows Task 15 cites exist. LC3 is already recorded at :27. LC8 at :30 reads 'not run (not part of the go)'"
    - "src/superclaude/cli/engine/discover.py:118-123, 189-211: discover calls 'orca repo list --json'. workspace.py:117-118, 267-270: the tick passes _isolated_orca (filtered env, worker cwd)"
    - "src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:29-33, 42: plan grep shows REQ ids only on Covers lines (plan 30-264), no numbered or checkbox lines, tasks 1-15 contiguous, every Depends on names a lower task"
    - "source.md:99 (held row 'not in snapshot, like the frozen ask row'), :105 (3.3 design), :141-142, :177, :217-225 (I1-I7), :279-282 (REQ block): all read"
  findings:
    - id: Q1
      grade: "Blocking (Decision)"
      claim: "Task 5 makes a new row first seen as 'working' (or the stand-in class 'waiting') join the baseline without a wake. The existing single-wake tests use exactly those classes. Task 5 requires test_quiet_tick.py:300 to 'pass unchanged', Task 1 requires :342 to keep passing, and the final gate runs both. Both must fail after Task 5, as must :199, :216, :232 and test_changes.py:84, :102. Adding GRACE_S also touches the constants pin at :650."
      evidence: ["tests/engine/test_quiet_tick.py:37-39", "tests/engine/test_quiet_tick.py:199-241", "tests/engine/test_quiet_tick.py:300-314", "tests/engine/test_quiet_tick.py:342-353", "tests/coord_watch/test_changes.py:38", "tests/coord_watch/test_changes.py:84-124", "tests/coord_watch/test_changes.py:650-652", ".dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md:106-118", ".dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md:43", "source.md:193"]
      why_it_matters: "Task 5 cannot meet its own acceptance criteria. An executor will either weaken the grace rule or edit the REQ-1347002 single-wake and no-model tests with no rule for how."
      fix: "In Task 5, list each existing test whose fixture or expectation changes. Move the single-wake and process-allowlist fixtures (NEW_ROW, :300's d3, test_changes row()) to a WAKE_NOW class such as 'finished', or assert the hold. Extend the :650 constants pin to GRACE_S. Replace 'pass unchanged' for :300 and :342 with 'pass after the fixture moves to a wake-now class, still asserting one send and no model process'."
    - id: Q2
      grade: "Blocking (Decision)"
      claim: "The spec puts the held record in baseline only, 'like the frozen ask row', but the frozen ask row is written to both baseline and snapshot. _accept replaces the baseline with the slot snapshot, so every accepted wake for another row drops each held record. The row is then held again with a new held_at, and a stuck 'could not determine' row can be postponed forever. That breaks I6 ('a held row announces at 600 s at the latest'). Task 5 does not say where the record goes, and its 599/600 test covers no accepted send in between."
      evidence: ["source.md:99", "source.md:224", "src/superclaude/cli/coord_watch/changes.py:286-294", "src/superclaude/cli/coord_watch/pending.py:163-175", ".dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md:111-113"]
      why_it_matters: "Following the spec passes test_unknown_599_600_and_restart while invariant I6 is broken on any host that receives other wakes."
      fix: "Task 5: write the held record into both baseline and snapshot, and keep it through _combined_snapshot. Add an acceptance test: a row held at t=0, another row's wake accepted at t=300, the held row still announces new_row at t=600."
    - id: Q3
      grade: "Blocking (Decision)"
      claim: "Task 11 takes the repository name from 'the already-allowed git remote get-url origin read', but that argv is not in the sweep's ALLOWED_GIT, and test_allowlist_sweep.py pins that list at 4 entries. The sweep's only origin helper, _origin_repo, returns a lower-cased owner/name, so the required equality to 'IronbellyOrg/IronClaude' never holds. The source would always be recorded as unscanned."
      evidence: ["src/superclaude/cli/sweep/probes.py:99-111", "src/superclaude/cli/sweep/probes.py:1225-1239", "tests/engine/test_allowlist_sweep.py:20-24", "src/superclaude/cli/coord_watch/policy.py:66", ".dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md:195"]
      why_it_matters: "As written, the pull-request source either never runs or forces an unaudited widening of the sweep's git allowlist that breaks a pinned test."
      fix: "Task 11: take owner/name from the allowed 'config --show-origin --list -z' read through _origin_repo and compare it to 'ironbellyorg/ironclaude' (lower case). Add a test that a real IronbellyOrg/IronClaude origin URL gives a scanned source and a fork URL gives unscanned. State that ALLOWED_GIT is not widened."
    - id: Q4
      grade: "Blocking (Missing)"
      claim: "Launch-context gate (a) requires a Start state bullet on any task that changes a CLI command. Task 2 changes how 'superclaude engine tick' treats the launching terminal's Orca runtime ids, and Task 8 changes 'engine status' output. Neither has a Start state bullet. For Task 2 the opt-out 'reads no runtime id at start' would also be false."
      evidence: ["src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:32", ".dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md:46-59", ".dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md:151-159"]
      why_it_matters: "The plan fails its own gate (STOP E-GATE). Task 2's whole point is a launch-context difference (hand tick in an Orca terminal against cron), and nothing pins it."
      fix: "Task 2: add '- Start state:' for a hand tick from an Orca terminal with both identity variables set, ending with the worker env lacking both. Task 8: add '- Start state: none, launch path unchanged: src/superclaude/cli/engine/cli.py:181'."
    - id: Q5
      grade: Medium
      claim: "The spec says the plan records both the failing and the passing run of each new test. Only Task 1 has an artifact for that. Tasks 4, 6, 7, 8, 9, 10, 11 and 12 have no fail-before acceptance check at all. Task 10's rejection tests pass before the change, because no gh argv is accepted today."
      evidence: ["source.md:177", ".dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md:24", ".dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md:184"]
      why_it_matters: "A test that never failed proves nothing, and the record the spec asks for is never made."
      fix: "Add to each listed task: 'each new test fails before the change and passes after; both runs (or the mutation, for tests of behaviour that already exists) recorded in ./artifacts/t<N>-red-green.md'."
    - id: Q6
      grade: Medium
      claim: "Task 10 teaches engine/allowlist.py and expects ArgvRejected. But the sweep runs its children through probes' own matchers, which raise ValueError, and Task 11 never names the runner or check that guards the gh call inside the sweep. The spec rejects a sweep-local runner outside the engine contract."
      evidence: ["src/superclaude/cli/engine/allowlist.py:6-7", "src/superclaude/cli/sweep/probes.py:312-330", "tests/engine/test_allowlist_sweep.py:1-5", ".dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md:181-184"]
      why_it_matters: "pr_source could start gh with no audited check, and the call-site tests may not catch it."
      fix: "Task 11: name the check pr_source calls before it starts gh (Allowlist.check_gh with the Task 10 Policy). Add a test that a rejected argv starts no process."
    - id: Q7
      grade: Medium
      claim: "Task 9 reuses the tick's discovery, which runs 'orca repo list'. The tick runs that call through _isolated_orca with a filtered environment and the worker's folder, so an Orca executable sitting in the workspace is never run. Task 9 does not require the isolated runner, so 'engine status --workspace' could start an Orca from the caller's unfiltered PATH and cwd. That also cuts against I3's read-only status. Unverified safety point, left open."
      evidence: ["src/superclaude/cli/engine/discover.py:118-123", "src/superclaude/cli/engine/discover.py:189-211", "src/superclaude/cli/engine/workspace.py:117-118", "src/superclaude/cli/engine/workspace.py:267-270", "docs/developer-guide/sweep-engine-runbook.md:100", ".dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md:167"]
      why_it_matters: "A read-only status command could run a planted executable."
      fix: "Task 9: call discover with _isolated_orca(workspace) (or no Orca source at all), and add a test that a fake orca in the cwd or the workspace is never run by status --workspace."
    - id: Q8
      grade: Medium
      claim: "The coverage matrix leaves out requirement-bearing spans that tasks deliver: the 3.3 wire-cap design (source.md:105), the guide and runbook corrections (:140), the single-writer rule (:157), live steps L0 to L6 (:165-171), every section 6 test row except :183 and :187 (:181-196), and invariants I1 to I4 and I6 (:219-222, :224). The matrix also cites REQ-1347003 and REQ-1347004 at the design bullets :141 and :142 instead of the criteria lines :281 and :282."
      evidence: ["source.md:105", "source.md:140", "source.md:141-142", "source.md:219-225", "source.md:279-282"]
      why_it_matters: "coverage_pct_union (0.6875) is measured over an incomplete row set, so it does not show the true coverage."
      fix: "Re-run inferred extraction over sections 3.3, 4, 5, 6 and 8, and cite :281 and :282 for the two REQ rows."
    - id: Q9
      grade: Medium
      claim: "Four spec items are delivered by no task: the second half of I5 (durable watcher state is never reset to turn health green); the Q-D1 default 'Record this in the runbook'; the 3.7 rule that the start-up read does not exclude the asks module; and the read-only D-1 / P0.8 check, which L1 says any agent may run, while Task 15 defaults the D-1 row to 'not run'."
      evidence: ["source.md:223", "source.md:217", ".dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md:266", ".dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md:233"]
      why_it_matters: "Section 8 says each invariant has a test, and the runbook ends without the Q-D1 record."
      fix: "Task 7: add a bullet that a not_seeded or failed tick never deletes or resets watch.json or fault.json. Task 15: add a Q-D1 runbook row. Task 13: the start-up sentence names sweep, coord_watch and asks. Task 15: run the read-only D-1 sequence and record its output."
    - id: Q10
      grade: Medium
      claim: "REQ-1347003 needs the WC-16 wording in the same pull request as the cutover record. Task 13 covers it, but no acceptance criterion ties Task 13 and Task 15 to one pull request."
      evidence: ["source.md:141", "source.md:281", ".dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md:226", ".dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md:264"]
      why_it_matters: "If the work is split, REQ-1347003 is silently lost."
      fix: "Task 15: add 'the Task 13 contract edits and these rows ship in the same pull request'."
    - id: Q11
      grade: Note
      claim: "Task 4's sentence 'a file written by the new code is rejected cleanly by nothing older than this change' is garbled. The real risk is that _from_json requires every _TYPES key, so adding sources to _TYPES without a default would make the live hand-seeded watch.json invalid and silence the watcher. Task 4's 'loads with an empty mapping' bullet does guard this."
      evidence: ["src/superclaude/cli/coord_watch/state.py:153-174", ".dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md:91"]
      why_it_matters: "The wording hides the actual upgrade and rollback rule."
      fix: "Reword: 'an existing watch.json without sources loads as valid; the previous frozen build still loads a file that has sources'."
    - id: Q12
      grade: Note
      claim: "Regressions no task guards against: (1) the gh pages run inside the sweep's 100 s timeout, and the sweep already used 81 to 92 s of its 90 s budget on this host. (2) The new events/ subfolder sits in the watcher state folder, which tests iterate with read_bytes. (3) runbook:102 says '--module sweep stays', which may contradict the stage-two line form Task 15 records, and Task 14 reads only :96 and :100."
      evidence: ["src/superclaude/cli/sweep/module.py:392-393", "docs/developer-guide/sweep-engine-runbook.md:25", "tests/engine/test_quiet_tick.py:244-253", "docs/developer-guide/sweep-engine-runbook.md:102"]
      why_it_matters: "Each can fail quietly after merge."
      fix: "Task 11: add a test that the sweep with a slow gh source still finishes inside its budget. Task 6: keep events/ out of folder-equality helpers or test it. Task 14: also read and fix runbook:102."
  inferred:
    - "[INFERRED] Task 4's count of '33 tests' calling detect was not counted. test_changes.py has 41 test functions, and not all of them call detect."
    - "[INFERRED] Whether _slot_ok in coord_watch/state.py accepts new payload keys (full_event, omitted) in a stored pending slot was not read."
    - "[INFERRED] Whether 'orca orchestration check --help' output alone can settle peek scoping for Task 12 was not checked."
  reviewer_model_self_report: "claude-gw-tier1a (Claude Opus class), read-only reviewer"
calibration:
  calibrator_model_class: sonnet
  calibrator_diversity: full
  self_reported_confidence: 0.80
  per_dimension: {citation_grounding: 0.92, coverage_completeness: 0.88, deviation_classification_clarity: 0.85, risk_surface_coverage: 0.90, recommendation_actionability: 0.90}
  C: 0.89
  citations_checked: 38
  citations_failed:
    - "Q9 evidence source.md:217 for the Q-D1 default 'Record this in the runbook': the default is at source.md:239; line 217 holds the section 8 sentence 'each has a test'"
    - "Q9 sub-claim that the 3.7 start-up read must not exclude asks: rule is at source.md:134, not cited by the card (claim holds)"
  finding_checks:
    - "Q1: supported"
    - "Q2: partly. detect (changes.py:246-247) starts the snapshot as a copy of the baseline, so a held record persisted at t=0 is still in the snapshot at t=300; only a hold first seen in the same tick as an accepted wake loses it, and then it is delayed once, not postponed forever. Blocking is overgraded and the proposed acceptance test would not fail against the spec as written."
    - "Q3: supported (the plan does not name _origin_repo, so 'never holds' depends on the helper chosen)"
    - "Q4: supported (firm for Task 8, softer for Task 2: whether an env change counts as changing a CLI command is arguable)"
    - "Q5: supported"
    - "Q6: supported"
    - "Q7: supported (card labels it unverified)"
    - "Q8: supported (coverage_pct_union 0.6875 equals 33 of 48 rows)"
    - "Q9: supported (two evidence line numbers off, see citations_failed)"
    - "Q10: supported"
    - "Q11: supported"
    - "Q12: supported with a stretch: the events/ point is speculative, the read_bytes helper at test_quiet_tick.py:244-253 runs after a seed-only tick that creates no events/ folder"
  calibrator_note: "Every Blocking citation opens to real text, but Q2 draws a wrong mechanism. Q1, Q3 and Q4 are solid blockers, so the FAIL verdict stands; 0.80 is slightly under what the evidence supports."
