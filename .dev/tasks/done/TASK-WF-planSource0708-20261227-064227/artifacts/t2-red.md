argv: uv run pytest .dev/eval-workspaces/exp-finding-followups/test_freeze.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=206 of=207 truncated=no
raw: .dev/evidence/TASK-WF-planSource0708-20261227-025559/t2-red-20261227T041553Z-17eb6164.log sha256=17eb616423f4eaefe2ffe7dbacff4e1201aa8f619e345f465ac73b7a3ab65934 bytes=16601 lines=207 redactions=0
@@ raw 2-207 sha256=08100ea78d482fcd7ffe99ab4d908b0c13ca2d02e928fc766243cd0af0f700a7
=================================== FAILURES ===================================
__________ test_the_helper_name_comes_from_the_model_of_the_pass_rule __________
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:120: in test_the_helper_name_comes_from_the_model_of_the_pass_rule
    assert freeze.helpers({"models": MODELS}) == HELPERS
           ^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'helpers'
______ test_the_freeze_holds_every_frozen_file_the_commit_and_the_helpers ______
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:167: in test_the_freeze_holds_every_frozen_file_the_commit_and_the_helpers
    got = make(frozen)
          ^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:150: in make
    return freeze.make_freeze(folder, repo, export_list, trial, HELPERS)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'make_freeze'
___________________ test_a_matching_freeze_passes_the_check ____________________
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:184: in test_a_matching_freeze_passes_the_check
    freeze_now(frozen)
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:156: in freeze_now
    (folder / "local" / "export-list.json").write_text(freeze.export_text(frozen[3]), encoding="utf-8")
                                                       ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'export_text'
___________ test_a_changed_or_missing_frozen_file_is_named[PLAN.md] ____________
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:191: in test_a_changed_or_missing_frozen_file_is_named
    freeze_now(frozen)
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:156: in freeze_now
    (folder / "local" / "export-list.json").write_text(freeze.export_text(frozen[3]), encoding="utf-8")
                                                       ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'export_text'
___________ test_a_changed_or_missing_frozen_file_is_named[steps.py] ___________
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:191: in test_a_changed_or_missing_frozen_file_is_named
    freeze_now(frozen)
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:156: in freeze_now
    (folder / "local" / "export-list.json").write_text(freeze.export_text(frozen[3]), encoding="utf-8")
                                                       ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'export_text'
__________ test_a_changed_or_missing_frozen_file_is_named[trial.json] __________
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:191: in test_a_changed_or_missing_frozen_file_is_named
    freeze_now(frozen)
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:156: in freeze_now
    (folder / "local" / "export-list.json").write_text(freeze.export_text(frozen[3]), encoding="utf-8")
                                                       ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'export_text'
__ test_a_changed_or_missing_frozen_file_is_named[local/packets/answer-p2.md] __
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:191: in test_a_changed_or_missing_frozen_file_is_named
    freeze_now(frozen)
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:156: in freeze_now
    (folder / "local" / "export-list.json").write_text(freeze.export_text(frozen[3]), encoding="utf-8")
                                                       ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'export_text'
__ test_a_changed_or_missing_frozen_file_is_named[local/issues/snapshot.json] __
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:191: in test_a_changed_or_missing_frozen_file_is_named
    freeze_now(frozen)
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:156: in freeze_now
    (folder / "local" / "export-list.json").write_text(freeze.export_text(frozen[3]), encoding="utf-8")
                                                       ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'export_text'
_______________ test_a_tracked_file_changed_outside_dev_is_named _______________
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:199: in test_a_tracked_file_changed_outside_dev_is_named
    freeze_now(frozen)
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:156: in freeze_now
    (folder / "local" / "export-list.json").write_text(freeze.export_text(frozen[3]), encoding="utf-8")
                                                       ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'export_text'
________ test_a_changed_added_or_removed_export_file_is_named[changed] _________
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:208: in test_a_changed_added_or_removed_export_file_is_named
    freeze_now(frozen)
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:156: in freeze_now
    (folder / "local" / "export-list.json").write_text(freeze.export_text(frozen[3]), encoding="utf-8")
                                                       ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'export_text'
_________ test_a_changed_added_or_removed_export_file_is_named[added] __________
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:208: in test_a_changed_added_or_removed_export_file_is_named
    freeze_now(frozen)
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:156: in freeze_now
    (folder / "local" / "export-list.json").write_text(freeze.export_text(frozen[3]), encoding="utf-8")
                                                       ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'export_text'
________ test_a_changed_added_or_removed_export_file_is_named[removed] _________
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:208: in test_a_changed_added_or_removed_export_file_is_named
    freeze_now(frozen)
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:156: in freeze_now
    (folder / "local" / "export-list.json").write_text(freeze.export_text(frozen[3]), encoding="utf-8")
                                                       ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'export_text'
_____ test_a_changed_helper_definition_and_another_served_model_are_named ______
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:215: in test_a_changed_helper_definition_and_another_served_model_are_named
    freeze_now(frozen)
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:156: in freeze_now
    (folder / "local" / "export-list.json").write_text(freeze.export_text(frozen[3]), encoding="utf-8")
                                                       ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'export_text'
____ test_every_gate_that_is_not_met_refuses_the_freeze[starter confirmed] _____
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:224: in test_every_gate_that_is_not_met_refuses_the_freeze
    make(frozen, dict(TRIAL, gates=dict(TRIAL["gates"], **{gate: False})))
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:150: in make
    return freeze.make_freeze(folder, repo, export_list, trial, HELPERS)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'make_freeze'
________ test_every_gate_that_is_not_met_refuses_the_freeze[lib search] ________
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:224: in test_every_gate_that_is_not_met_refuses_the_freeze
    make(frozen, dict(TRIAL, gates=dict(TRIAL["gates"], **{gate: False})))
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:150: in make
    return freeze.make_freeze(folder, repo, export_list, trial, HELPERS)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'make_freeze'
_______ test_every_gate_that_is_not_met_refuses_the_freeze[known match] ________
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:224: in test_every_gate_that_is_not_met_refuses_the_freeze
    make(frozen, dict(TRIAL, gates=dict(TRIAL["gates"], **{gate: False})))
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:150: in make
    return freeze.make_freeze(folder, repo, export_list, trial, HELPERS)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'make_freeze'
_______ test_every_gate_that_is_not_met_refuses_the_freeze[helper runs] ________
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:224: in test_every_gate_that_is_not_met_refuses_the_freeze
    make(frozen, dict(TRIAL, gates=dict(TRIAL["gates"], **{gate: False})))
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:150: in make
    return freeze.make_freeze(folder, repo, export_list, trial, HELPERS)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'make_freeze'
______ test_every_gate_that_is_not_met_refuses_the_freeze[replies parse] _______
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:224: in test_every_gate_that_is_not_met_refuses_the_freeze
    make(frozen, dict(TRIAL, gates=dict(TRIAL["gates"], **{gate: False})))
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:150: in make
    return freeze.make_freeze(folder, repo, export_list, trial, HELPERS)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'make_freeze'
______ test_every_gate_that_is_not_met_refuses_the_freeze[served models] _______
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:224: in test_every_gate_that_is_not_met_refuses_the_freeze
    make(frozen, dict(TRIAL, gates=dict(TRIAL["gates"], **{gate: False})))
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:150: in make
    return freeze.make_freeze(folder, repo, export_list, trial, HELPERS)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'make_freeze'
_________ test_every_gate_that_is_not_met_refuses_the_freeze[no leak] __________
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:224: in test_every_gate_that_is_not_met_refuses_the_freeze
    make(frozen, dict(TRIAL, gates=dict(TRIAL["gates"], **{gate: False})))
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:150: in make
    return freeze.make_freeze(folder, repo, export_list, trial, HELPERS)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'make_freeze'
______ test_every_gate_that_is_not_met_refuses_the_freeze[proof failures] ______
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:224: in test_every_gate_that_is_not_met_refuses_the_freeze
    make(frozen, dict(TRIAL, gates=dict(TRIAL["gates"], **{gate: False})))
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:150: in make
    return freeze.make_freeze(folder, repo, export_list, trial, HELPERS)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'make_freeze'
________________ test_the_gates_are_named_before_a_missing_file ________________
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:230: in test_the_gates_are_named_before_a_missing_file
    make(frozen)
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:150: in make
    return freeze.make_freeze(folder, repo, export_list, trial, HELPERS)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'make_freeze'
__________ test_a_usage_file_of_a_scored_stage_refuses_the_freeze[1] ___________
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:240: in test_a_usage_file_of_a_scored_stage_refuses_the_freeze
    make(frozen)
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:150: in make
    return freeze.make_freeze(folder, repo, export_list, trial, HELPERS)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'make_freeze'
__________ test_a_usage_file_of_a_scored_stage_refuses_the_freeze[2] ___________
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:240: in test_a_usage_file_of_a_scored_stage_refuses_the_freeze
    make(frozen)
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:150: in make
    return freeze.make_freeze(folder, repo, export_list, trial, HELPERS)
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'make_freeze'
_____________ test_void_moves_every_output_and_leaves_the_snapshot _____________
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:253: in test_void_moves_every_output_and_leaves_the_snapshot
    assert freeze.void(folder) == "void-1"
           ^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'void'
________ test_a_second_void_makes_an_empty_folder_and_voids_marks_each _________
.dev/eval-workspaces/exp-finding-followups/test_freeze.py:264: in test_a_second_void_makes_an_empty_folder_and_voids_marks_each
    assert freeze.void(folder) == "void-1" and freeze.void(folder) == "void-2"  # only packets, then nothing
           ^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'void'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_the_helper_name_comes_from_the_model_of_the_pass_rule
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_the_freeze_holds_every_frozen_file_the_commit_and_the_helpers
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_a_matching_freeze_passes_the_check
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_a_changed_or_missing_frozen_file_is_named[PLAN.md]
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_a_changed_or_missing_frozen_file_is_named[steps.py]
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_a_changed_or_missing_frozen_file_is_named[trial.json]
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_a_changed_or_missing_frozen_file_is_named[local/packets/answer-p2.md]
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_a_changed_or_missing_frozen_file_is_named[local/issues/snapshot.json]
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_a_tracked_file_changed_outside_dev_is_named
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_a_changed_added_or_removed_export_file_is_named[changed]
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_a_changed_added_or_removed_export_file_is_named[added]
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_a_changed_added_or_removed_export_file_is_named[removed]
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_a_changed_helper_definition_and_another_served_model_are_named
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_every_gate_that_is_not_met_refuses_the_freeze[starter confirmed]
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_every_gate_that_is_not_met_refuses_the_freeze[lib search]
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_every_gate_that_is_not_met_refuses_the_freeze[known match]
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_every_gate_that_is_not_met_refuses_the_freeze[helper runs]
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_every_gate_that_is_not_met_refuses_the_freeze[replies parse]
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_every_gate_that_is_not_met_refuses_the_freeze[served models]
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_every_gate_that_is_not_met_refuses_the_freeze[no leak]
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_every_gate_that_is_not_met_refuses_the_freeze[proof failures]
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_the_gates_are_named_before_a_missing_file
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_a_usage_file_of_a_scored_stage_refuses_the_freeze[1]
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_a_usage_file_of_a_scored_stage_refuses_the_freeze[2]
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_void_moves_every_output_and_leaves_the_snapshot
FAILED .dev/eval-workspaces/exp-finding-followups/test_freeze.py::test_a_second_void_makes_an_empty_folder_and_voids_marks_each
26 failed, 7 passed in 1.23s
