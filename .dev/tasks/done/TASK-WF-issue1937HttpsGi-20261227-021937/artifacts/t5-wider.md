argv: uv run pytest tests/hooks/test_launch_level_guard_worker.py tests/cli/reflect/test_remediation_source_template.py tests/unit/test_cli_install.py tests/agents/test_workflow_reviser_readonly.py tests/commands/test_closeout_command.py tests/commands/test_workflow_command.py tests/review/test_reflect_consumer_inventory.py tests/review/test_review_cross_caller.py tests/review/test_review_loop_end_to_end.py tests/estimate/test_classify_paths.py tests/skills/test_issue_worker_agents.py tests/skills/test_plan_gate.py tests/skills/test_implement_commit_rules.py tests/skills/test_worker_contract.py tests/skills/test_decide_pipeline_suite.py tests/skills/test_task_workspace_lifecycle.py tests/skills/test_launch_prompt_handoff.py tests/skills/test_workflow_remediation.py tests/skills/test_plan_gate_record_schema.py tests/skills/test_issue_estimate_lookup.py tests/skills/test_plan_gate_head.py tests/skills/test_workflow_criteria_citation.py tests/skills/test_codegraph_adoption.py tests/skills/test_workflow_launch_context.py tests/commands/test_plain_language_rule.py -q -p no:cacheprovider --tb=short
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=12 of=69 truncated=no
raw: .dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/t5-wider-20261227T040854Z-9a7fa222.log sha256=9a7fa222f49b53fc8de91c57348a075a5c3776068c681f58a8350f24dd981eac bytes=5789 lines=69 redactions=0
@@ raw 52-60 sha256=f9fb707e35d14d5196b5ad04c4b19e3fb518c5d42c8467d85ff54201889663f8
=================================== FAILURES ===================================
_______________ test_instruction_text_has_no_refused_write_name ________________
tests/skills/test_issue_worker_agents.py:1025: in test_instruction_text_has_no_refused_write_name
    assert problems == [], "\n".join(problems)
E   AssertionError: src/superclaude/skills/sc-reflect-protocol/SKILL.md:380: report-template.md: **Step 5.1 (write the report draft, hand it to the evidence validator, publish it).** This is the Wave 5 step that writes the report. A help
E   assert ['src/supercl...port. A help'] == []
E     
E     Left contains one more item: 'src/superclaude/skills/sc-reflect-protocol/SKILL.md:380: report-template.md: **Step 5.1 (write the report draft, hand it to the evidence validator, publish it).** This is the Wave 5 step that writes the report. A help'
E     Use -v to get more diff
@@ raw 67-69 sha256=f8c8854cf1bf08b449564015a6f6c98c1019f477d681a82c2d3f958c1a932f10
=========================== short test summary info ============================
FAILED tests/skills/test_issue_worker_agents.py::test_instruction_text_has_no_refused_write_name
1 failed, 3609 passed, 2 xfailed, 1 warning in 79.66s (0:01:19)
