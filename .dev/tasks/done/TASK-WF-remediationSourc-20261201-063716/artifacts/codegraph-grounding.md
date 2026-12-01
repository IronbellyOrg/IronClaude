# Codegraph grounding

Carried over from the archived package TASK-WF-remediationSourc-20261201-051840 (written in Wave 1 and Wave 4 of its generation; the repair of Wave 4R added nothing to it). Line numbers below are the ones of the repository at that time.

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed)
- checked_at: 2026-12-01T05:18:41Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-970
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-970
- access: mcp (lookup tools listed); codegraph 1.6.2 equals the guide pin
- tokens: graph:empty for settle.sh (bash is not an indexed language; the file has no indexed match)

## Resolved symbols

- src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh: not indexed. Definitions and call sites come from Grep and Read: cmd_check at line 122 (called at 1193), find_issue at line 243 (called at 787), verdict_load at line 544 (called at 812). The ten assignment-form sites and the five status-consuming pipelines are the lines listed in ./source.md and were each read in the diagnosis run.
- tests/skills/test_closeout_protocol.py: indexed, 252 symbols. Helpers the new tests reuse: make_world at line 1102, verdict_text at 1144, get_evidence at 1170, write_verdict at 1176, run_issue at 1182, issue_with_verdict at 1199, writes at 1208, _no_write_and_refused at 1553, add_extra_pr and cites (later in the file, near line 2164 and 2185), Scratch.add_pr at 664, _expect_line at 806, fields at 426. Constants PR_N = 34 (line 1068) and ISSUE_N = 12 (line 1067). Existing tests that must stay green: test_settle_script_source_scan at 1230, test_verdict_with_cited_facts_that_are_in_the_evidence_passes at 2246, test_verdict_cites_only_facts_in_the_evidence at 2201.
- tests/commands/test_closeout_command.py: indexed, 18 symbols; ROOT at line 9, COMMAND at 10, SKILL at 11, the last existing test is test_boundaries_match_the_skill_will_do_and_will_not_do at 114 (so a new test goes after it).
- tests/skills/test_worker_contract.py: found by the Wave 4 review, not by the grounding lookups. WRITE_VERB_CLASSIFICATION (key text of settle.sh line 616 at line 3589; tests test_every_write_verb_hit_is_classified and test_classification_table_has_no_stale_entries at lines 3636 and 3642 to 3648) pins the text of settle.sh line 616, which Task 4 rewrites; the repair of this package makes Task 4 replace that one row.

## Dependents

- verdict_load, find_issue and cmd_check each have one call site, inside settle.sh (impact report in the troubleshoot output directory, status partial, degraded graph:ambiguous and graph:empty). No test calls them by name: tests/skills/test_closeout_protocol.py runs the whole script as a subprocess through Scratch.run, so every changed line is exercised only through settle.sh subcommands (evidence, issue, check, entry, task).
- The codegraph index lists one other file that uses tests/skills/test_closeout_protocol.py: a throwaway probe under the troubleshoot output directory (not part of the repository suite).
- The Wave 4 review found one dependent that no lookup had named: tests/skills/test_worker_contract.py, which scans the skill folder for `gh pr` and `gh api` lines and keys its classification table on the stripped line text.

## Pre-check

Advisory pre-check (Grep, Glob and Read; no new readiness check):

- Files named by the tasks all exist: settle.sh, tests/skills/test_closeout_protocol.py, tests/commands/test_closeout_command.py, docs/designs/sc-closeout.md, tests/cli/test_issue_body_templates.py, plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md, src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh.
- The 15 settle.sh line anchors (130, 139, 140, 285, 286, 288, 304, 559, 572, 583, 586, 595, 616, 783, 1044) hold the text the tasks describe.
- Correction made during the pre-check: VERDICT_AWK starts at settle.sh line 389 (it ends before EVIDENCE_TABLE_AWK at line 524), not at line 424; the plan was changed to say lines 389 to 522.
- Helpers and tests named by the tasks exist at the stated lines: _expect_line 806, test_settle_script_source_scan 1230, _no_write_and_refused 1553, add_extra_pr 2164, cites 2185, test_verdict_cites_only_facts_in_the_evidence 2201, test_verdict_with_cited_facts_that_are_in_the_evidence_passes 2246, test_scripts_hold_none_of_the_forbidden_commands 3532; the last test of tests/commands/test_closeout_command.py is test_boundaries_match_the_skill_will_do_and_will_not_do at line 114. Make targets lint (48), build-plugin (69), sync-dev (109) and verify-sync (166) exist.
- docs/designs/sc-closeout.md line 530 already records that the plugin mirror holds no closeout command or skill beyond the routing guide copy, and tests/commands/test_routing_plugin_parity.py line 38 pins that copy; Task 6 was changed to extend that sentence instead of adding a new row.
- Dependents of the touched symbols that no task names: the pinned classification table of tests/skills/test_worker_contract.py (found by the Wave 4 review; handled by Task 4 of this package); otherwise none beyond the settle.sh subcommands the existing tests already run (evidence, issue, check, entry, task).
- Not checked: the make lint recipe body, and whether the existing test environment has jq, git and bash (the test module skips itself when one is missing, so a skipped run proves nothing).
