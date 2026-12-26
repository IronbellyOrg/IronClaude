# Reviewer 2 brief (persona: qa)

## T1 card excerpt

### What the work had to do

Make two guard scripts treat the program name `orca-ide` like `orca`, without allowing any command that either guard refuses today. One named case must stay refused: a send under `orca-ide` whose quoted message text holds the words of a send under `orca`.

### Per-task verdicts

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

### Deviations

- DEV-1, Necessary: `.dev/troubleshoot/diagnosability-rounds.json:14-16` gained a counter entry. It maps to no task. The debugging step wrote it and recorded it at .dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/diagnosability-tasklist.md:47. It contradicts no acceptance criterion.
- No Drift candidate and no Regression candidate found.

### Watch points for reviewers

1. Hard limit. The only allow-side risk is line 628 of the launch guard: `LL_PN` starts as `orca-ide` (line 584) and falls back to `orca` when a send or ask word sits under `orca`. Check that no command refused at the base becomes allowed. The executor's comparison of 2040 commands found 0.
2. The technical reference keeps statements that still name only `orca` (the final review listed lines 1028, 1036, 1512, 1718, 2030, 2045, 2157). They are recorded as a Medium follow-up, not edited.
3. Line 2033 of the technical reference was edited by T7 and is also named in a Medium follow-up of the final review.
4. The plan says the launch guard holds exactly one sed call and four tr calls. The working tree shows `| sed` at lines 546 and 892 and `| tr` at 548 (twice), 551, 552. Neither sed line is in the diff.
5. Process notes from the task reviews: T5 ran a folder of tests instead of the one named file, and ran `make sync-dev` earlier than T7 ordered; both are recorded as minor.
6. Near-duplicate test helpers: `_orca_as` (tests/hooks/test_launch_level_guard.py:167) and `_as_ide` (tests/hooks/test_require_orca_worktree_agent.py:214), each with its own `_ORCA_WORD`.

### Grounding gap

The two changed hook scripts are shell and are started through the hook registry (src/superclaude/hooks/hooks.json:67 and 110). The runtime-surface sweep cannot prove reachability statically, so it reports DEGRADE (grounding-gaps.yaml). The tests do execute the real scripts.

## Grounding hunks

- Codegraph run state: index_state=fresh checked_at=2026-12-25T20:59:56Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1853 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1853 (pass projectPath on every codegraph call; shell scripts and Markdown are not indexed, so use Grep and Read for them).
- Full diff (651 lines, pre-computed, read it with the Read tool): /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/reflect/post-TASK-WF-remediationSourc-20261225-150430-20261225205456/artifacts/diff.patch
- Hunk to task map: /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/reflect/post-TASK-WF-remediationSourc-20261225-150430-20261225205456/artifacts/hunk-to-declaration-map.yaml
- Spec (the diagnosis with the proposed fix and the tests to verify): /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/REPORT.md
- Tasklist (7 tasks with acceptance criteria and a Constraints block): /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/tasks/done/TASK-WF-remediationSourc-20261225-150430/TASK-WF-remediationSourc-20261225-150430.md
- Task log: /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/tasks/done/TASK-WF-remediationSourc-20261225-150430/progress.md
- Changed launch guard lines (src/superclaude/hooks/scripts/launch-level-guard.sh; the plugin copy under plugins/superclaude/hooks/scripts/ is byte-identical):
  - line 10: `# launch-level-guard-version: 7`
  - line 584: `LL_CL=0 LL_CF=0 LL_SA=0 LL_PN=orca-ide`
  - line 600: `orca | orca-ide)`
  - line 628: `'orchestration send' | 'orchestration ask') LL_SA=1; [ "$b" = orca ] && LL_PN=orca ;;`
  - line 645: `LL_RE_CALL="^ *([A-Za-z0-9_.@+/-]*/)?${LL_PN} +orchestration +(send|ask)(( +${LL_RE_TOK})*) *\$"`
- Changed worktree guard line (src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145): `if (b == "orca" || b ~ /^\$/ || (b == "orca-ide" && !isorca[o])) { isorca[o] = 1; ... }`
- Changed claim check (src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022): `GUARD_VERSION_LINE = "# launch-level-guard-version: 7"`
- Hard limit set by the owner's order: the fix may not make any command allowed that either guard refuses today; a send under `orca-ide` whose quoted message text holds the words of a send under `orca` stays refused.
- Verification results (run by the orchestrator, not by you): /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/reflect/post-TASK-WF-remediationSourc-20261225-150430-20261225205456/verify-logs/invocations.yaml. Four changed test files: 5271 passed, exit 0. Linter on the changed Python files: exit 0. Copy check (`make verify-sync`): exit 0.
- Runtime-surface ledger: /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/reflect/post-TASK-WF-remediationSourc-20261225-150430-20261225205456/artifacts/runtime-surface-ledger.yaml (both hook scripts DEGRADE: shell, reached through the hook registry).
- Executor's comparison of 2040 commands, old guard against new: /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/tasks/done/TASK-WF-remediationSourc-20261225-150430/artifacts/t5-compare.log (last line `compared=2040 changed=378 refused-today-now-allowed=0`).

## Coverage slice

Your rows: T1, T2, T3 (the tests) plus the verification results. Check each acceptance criterion of those tasks: the stay-refused and stay-allowed rows, the quoted-text test (it must assert that the `orca` form is allowed and the `orca-ide` form is refused), the stale version 6 case, that no test asserts the pinned worktree refusal text changed, and that the tests failed on the old scripts (fail-first logs t1-fail-first.log, t2-fail-first.log, t3-fail-first.log in the package artifacts folder).

Return one YAML document as your whole answer (you write no file): `reviewer`, `persona`, `reviewer_model_self_report`, `per_task_verdicts` (T1..T7: status success|partial|failed, deviation_class authorized|necessary|drift|regression|none, evidence file:line), `deviations` (each: hunk file:line, mapped task or unmapped, deviation_class, signals matched, evidence you re-read), `findings` (each: id F1.., grade `Blocking (Decision|Missing|Safety)` or `Medium:` or `Note:`, file:line, what is wrong, what changes if it is corrected), `grounding_gaps`, `inferred_claims` (claims you could not ground, tagged [INFERRED]), `self_confidence` (0 to 1). Classify by the four classes only (precedence Regression > Drift > Necessary > Authorized). Audit only the supplied hunks, files and matrices; re-read every file:line you cite. A zero-finding answer is valid when you say what you checked.
