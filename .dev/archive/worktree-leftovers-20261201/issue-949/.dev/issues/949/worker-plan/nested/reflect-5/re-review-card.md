# Re-review card (repair 4, one re-review, reflect-reviewer agent, sonnet class, read-only)

Candidate: `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/to-do/TASK-WF-designReport-20261201-011053/TASK-WF-designReport-20261201-011053.md`
Baseline: `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/archive/TASK-WF-designReport-20261201-003646/TASK-WF-designReport-20261201-003646.md`
Diff used: `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/issues/949/worker-plan/nested/reflect-5/diff-w.txt` (25 lines)
Scope: changed lines plus prior findings F1 to F4 and N-1; the reviewer also made its own search of tests/ for pinned text. One reviewer, no calibration or adversarial merge.

## Verdict: PASS (0 Blocking)

| id | status | evidence |
|---|---|---|
| F1 | resolved | Task 14 now names tests/commands/test_issue_command.py:229 and 235-236 with a checkpoint line (diff-w 21-25); pins confirmed at those lines |
| F2 | resolved | Tasks 12 and 13 rewrite both sides of test_issue_protocol.py:604-609, each with a checkpoint line (diff-w 6, 17, 19) |
| F3 | resolved | Task 12 keeps the `--pipeline none` Final output line and names :645 as its guard (diff-w 8) |
| F4 | resolved | Lines 929-930 named in Task 12 with a checkpoint line (diff-w 8, 12); 924-926 read and match |
| N-1 | resolved | Every launch / Wave 8 / already_launched / launch_status / hand-command pin found in test_issue_protocol.py is named: 574-575, 585-601, 604-609, 612-621, 645, 658-660, 667-694, 722, 888-895, 924-930, 1362-1393 |

## New findings (none Blocking)
| id | claim | evidence | grade |
|---|---|---|---|
| N1 | Tasks 12, 13 and 14 add text that could trip two scans in test_issue_protocol.py the plan never names: `test_st4_markdown_orca_command_lines_have_no_forbidden_flag` (:519-532; any line matching `orca (status\|worktree\|agent\|terminal\|repo)` must hold none of `--issue`, `--branch`, `--model` and similar, and none of `--agent`, `--prompt`, `--surface` unless it says `orca agent launch`) and the AST test at :486-516 (no function other than `cmd_launch` may hold the strings `--agent`, `--prompt`, `--surface`; Task 10's helper and `cmd_enforce` must not). | test_issue_protocol.py:479, 497-516, 519-531 | Medium: the failure depends on line layout the plan does not set; it shows at the Task 12 checkpoint if left unnamed |
| N2 | Task 16 adds one sentence at the Full Submit rule (WORKER-CONTRACT.md line 263), but test_worker_contract.py:3629-3666 requires several exact multi-sentence strings from that line and that every sentence holding both "Pipeline" and "push" carries one of two fixed phrases; Task 16 names only tests/issue_pipeline/test_brief.py:252-296. | WORKER-CONTRACT.md:263; test_worker_contract.py:3632-3666 | Medium: a sentence inserted mid-string or holding both words would fail at Task 16 or Task 19; avoidable |
| N3 | The new paragraph after the line 101 paragraph must not start with "Coordinator handoff for `--pipeline none`:" (exactly one paragraph per file may begin with that text). | test_issue_protocol.py:1124-1129 | Note |

Other checks: no new file in the plan's list except test files and the plugin guard mirror added earlier; no checkbox or numbered lines; `Depends on` only names lower tasks; no forward check; keeping the Coordinator handoff paragraph byte-identical in three files does not contradict the Task 12, 13 or 14 acceptance lines. Clean (plan leaves pinned text alone): test_issue_worker_agents.py:409-492, test_issue_t1_fallback.py, test_launch_level_observations.py:260, test_issue_l2_install.py, test_worker_contract.py:3710 (named) and 3740-3743, 3826-3829.

finding_counts: blocking 0, label_high 0, medium 2, note 1
Self-reported confidence: 0.72 (pinned lines read; no test run; not every hit read in test_issue_orca_worktree.py (68) or test_worker_contract.py (26)).
