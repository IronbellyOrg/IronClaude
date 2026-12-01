# Re-review card (repair 2, one re-review, reflect-reviewer agent, sonnet class, read-only)

Candidate: `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/to-do/TASK-WF-designReport-20261201-000734/TASK-WF-designReport-20261201-000734.md`
Baseline: `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/tasks/archive/TASK-WF-designReport-20261130-204955/TASK-WF-designReport-20261130-204955.md`
Diff used: `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/issues/949/worker-plan/nested/reflect-3/diff-w.txt` (`diff -w baseline candidate`, 65 lines)
Scope: changed lines plus the 7 prior blocking findings. This is not a full re-review of the plan (no calibration, no adversarial merge, no evidence-validator pass: one reviewer, as the remediation reference prescribes for a re-review).

## Verdict: FAIL (1 Blocking open)

### Prior blockers
| id | status | evidence |
|---|---|---|
| M-F1 pinned tests | open | candidate adds edits for tests/skills/test_issue_protocol.py lines 574, 585-601, 722, 926, 1362-1393 and tests/skills/test_worker_contract.py:3710; the list is still incomplete (N-1) |
| M-F2 plugin mirror | resolved | plugins/superclaude/hooks/scripts/launch-level-guard.sh exists; tests/hooks/test_launch_level_guard_l2_tokens.py:150 compares it; candidate lines 21, 239, 249 add it to Constraints, Task 17 and a `cmp` acceptance line |
| M-F3 AC-10 ambiguity | resolved | diff lines 19-21 and 32-34: second mark at start-reserved returns conflict or a refusal; intent-exists only from the crash case |
| M-F4 handoff-create flags | resolved | diff lines 23-30: --first-tab, --worktree-status, repeatable --warning, with a CLI round-trip acceptance line; source.md:84 defines worktree as {status, first_tab, warnings} |
| M-F5 Task 13 edit list | resolved in text | candidate line 193 adds SKILL.md lines 3, 17, 131-132, 162, 187, 191; following the edit would break an unlisted test (N-1) |
| M-F6 forward check on Task 18 | resolved | candidate lines 197-198 check by grep; Task 18 is only named as the owner of the later text test |
| M-F7 null worktree_key | resolved | diff lines 10-17 and 26-29: ready handoff may have a null key, --match-key optional for ready; fixture and CLI acceptance lines |

### New findings
| id | claim | evidence | grade |
|---|---|---|---|
| N-1 (same defect as M-F1) | The test-edit lists still miss tests that pin the old claim wording; they would fail at the Task 12 or Task 13 checkpoint or at the Task 19 `uv run pytest` gate. | test_issue_protocol.py:612-621 (Wave 8 must contain "the hand command is printed"; warnings item must hold `hand_command` and `W-LAUNCH-FAILED`); :667-694 (return-contract keys must equal an exact list that includes `launch_status` and `launch_warning`; Task 13 turns SKILL.md lines 131-132 into the handoff result); :888 (Wave 8 must hold "`<L>` is the same level as in Wave 5."); :891-895 and :924-925 (`next()` needs a claim.md line starting `- \`launched\`:`; the Level text checks hang on it; only 926 is listed); :660 (issue.md must contain "`none` creates no worktree and launches no agent"; Task 14 rewrites issue.md line 43 without listing this test) | Blocking (Missing); affected actions: Task 12 and Task 13 checkpoints and the Task 19 whole-suite gate; the fix stays inside the two allowed test files |
| N-2 | Task 1 still names only `first_tab` for the `worktree` object; M-F4 now stores `status` and `warnings` there too (candidate line 35 against line 95) | | Note |

### Scope and format
- File list additions are only plugins/superclaude/hooks/scripts/launch-level-guard.sh, tests/skills/test_issue_protocol.py and tests/skills/test_worker_contract.py. No other new file. Scope clean.
- No checkbox or numbered lines; the diff changes no `Depends on` line.

finding_counts: blocking 1, label_high 0, medium 0, note 1
Self-reported confidence: 0.80 (the unchanged tasks were not re-read in full; no test was run).
