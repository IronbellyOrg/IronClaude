# Tier 1 reflection card (post-execution audit)

hypothesis_source: inline (orchestrator; no deviation candidate needed a separate investigation)
mode: post
spec: .dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/REPORT.md
tasklist: .dev/tasks/done/TASK-WF-remediationSourc-20261225-150430/TASK-WF-remediationSourc-20261225-150430.md
diff: working tree against commit 81a417daaff0919dfb62222eb0f9f1cbacde0e54 (14 files, 302 insertions, 35 deletions, 44 hunks at zero context)

## What the work had to do

Make two guard scripts treat the program name `orca-ide` like `orca`, without allowing any command that either guard refuses today. One named case must stay refused: a send under `orca-ide` whose quoted message text holds the words of a send under `orca`.

## Per-task verdicts

| Task | Verdict | Evidence |
|---|---|---|
| T1 tests for the launch guard | done | new helpers at tests/hooks/test_launch_level_guard.py:163-184; new tests at tests/hooks/test_launch_level_guard.py:5084-5120 and tests/hooks/test_launch_level_guard_worker.py:705-808; the quoted-text test at tests/hooks/test_launch_level_guard_worker.py:787 |
| T2 tests for the worktree guard | done | tests/hooks/test_require_orca_worktree_agent.py:210-273 |
| T3 version pins in the tests | done | tests/hooks/test_launch_level_guard.py:291; tests/skills/test_issue_orca_worktree.py:1491 and 2502 |
| T4 launch guard change | done | src/superclaude/hooks/scripts/launch-level-guard.sh:10, 584, 600, 628, 645; plugin copy byte-identical (cmp) |
| T5 worktree guard change and no-loss proof | done | src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145; compare log ends `compared=2040 changed=378 refused-today-now-allowed=0` (.dev/tasks/done/TASK-WF-remediationSourc-20261225-150430/artifacts/t5-compare.log) |
| T6 claim-time version check | done | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022 |
| T7 documents and pull request notes | done | docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:84, 230, 1494, 1496, 1696, 1698, 2021, 2033, 2044; docs/developer-guide/branch-protection.md:133; docs/developer-guide/release-pipeline.md:56; docs/user-guide/freshness-hooks.md:62-64 |

tasklist_completion_pct: 1.0 (task log: seven `complete verdict=compliant` lines and `FINAL: pass`).

## Verification run by this review

- Four changed test files: 5271 passed, exit 0 (verify-logs/pytest-four-files.stdout).
- Linter on the five changed Python files: exit 0. `make verify-sync`: exit 0.
- Not rerun here: the whole suite. The executor's two full runs ended with 10 and 9 failures; 9 of them fail the same way on the base commit (order dependence in tests/skills/test_issue_research_runner.py), 1 was a single miss of a speed test. [INFERRED from the executor's logs, not re-verified by this review]

## Deviations

- DEV-1, Necessary: `.dev/troubleshoot/diagnosability-rounds.json:14-16` gained a counter entry. It maps to no task. The debugging step wrote it and recorded it at .dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/diagnosability-tasklist.md:47. It contradicts no acceptance criterion.
- No Drift candidate and no Regression candidate found.

## Watch points for reviewers

1. Hard limit. The only allow-side risk is line 628 of the launch guard: `LL_PN` starts as `orca-ide` (line 584) and falls back to `orca` when a send or ask word sits under `orca`. Check that no command refused at the base becomes allowed. The executor's comparison of 2040 commands found 0.
2. The technical reference keeps statements that still name only `orca` (the final review listed lines 1028, 1036, 1512, 1718, 2030, 2045, 2157). They are recorded as a Medium follow-up, not edited.
3. Line 2033 of the technical reference was edited by T7 and is also named in a Medium follow-up of the final review.
4. The plan says the launch guard holds exactly one sed call and four tr calls. The working tree shows `| sed` at lines 546 and 892 and `| tr` at 548 (twice), 551, 552. Neither sed line is in the diff.
5. Process notes from the task reviews: T5 ran a folder of tests instead of the one named file, and ran `make sync-dev` earlier than T7 ordered; both are recorded as minor.
6. Near-duplicate test helpers: `_orca_as` (tests/hooks/test_launch_level_guard.py:167) and `_as_ide` (tests/hooks/test_require_orca_worktree_agent.py:214), each with its own `_ORCA_WORD`.

## Grounding gap

The two changed hook scripts are shell and are started through the hook registry (src/superclaude/hooks/hooks.json:67 and 110). The runtime-surface sweep cannot prove reachability statically, so it reports DEGRADE (grounding-gaps.yaml). The tests do execute the real scripts.

## Structural signals

S_scope: 14 files. S_domains: 4 (code, tests, docs, config). S_dev_density: 1/44 = 0.023. Regression candidates: 0.

## Recommendations

1. Ship the change; put DEV-1, the two Medium follow-ups, the 378 newly refused commands and the grounding gap in the pull request text. Verify: the pull request body names each.
2. Follow-up issue: share one name-swap helper between the two test files. Verify: one definition of `_ORCA_WORD` under tests/hooks.

self_reported_confidence: 0.88
