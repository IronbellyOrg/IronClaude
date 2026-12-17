# Summary: #1143 Full-submit guard: bind pushes to the issue's own branch and refuse forced adds

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1143
- Type: bug
- Complexity: complex (rubric: `refs/claim.md`; security-sensitive enforcement change, regardless of hours)
- Effort estimate: 12 hours
- spec-route: brainstorm - Complex work routes through brainstorm, then design, to settle how the recorded branch reaches both guard layers without widening other levels.

## What the issue asks for

A full-submit session must push only to the branch recorded for its issue, rather than any non-protected branch on origin. It must also refuse forced addition of ignored files, or check committed paths against an approved list, so an injected instruction cannot publish local secrets through that route. Keep the existing main, master and integration refusals and all lower-level restrictions. Add tests for the two refusals and a successful approved-branch push, then answer and resolve the Codex security thread on PR #1125.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/hooks/scripts/launch-level-guard.sh:720-727,739-745,813-819` | First-layer command decisions: add has no forced-add check, full-submit allows commits and pushes, and destination checks protect only three branch names. This is the main enforcement gap. |
| `src/superclaude/hooks/scripts/launch-level-pre-push.sh:17,155-161,196-199` | Second-layer push hook checks actual destination refs, but only refuses the three protected refs. Branch binding needs to account for this layer too. |
| `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1664-1694` | Creates the pending record for worker binding. Its content is only a level word, not an issue branch or path grant. |
| `src/superclaude/cli/issue_pipeline/handoff.py:67-76,167-170,528,623-624` | The handoff stores the branch. The full-submit authorization switch is enabled at line 528; it permits start reservation but does not restrict individual git commands. |
| `src/superclaude/core/WORKER-CONTRACT.md` | A5 and the full-submit worker exception describe permission to publish only the worker's own feature branch. The mechanical enforcement must match that narrow permission. |
| `tests/hooks/test_launch_level_guard.py` and `tests/hooks/test_launch_level_guard_worker.py` | Existing integration-reference test locations for first-layer command classification and worker behavior. Candidate regression coverage for forced adds, off-branch pushes and unchanged lower levels. |
| `tests/hooks/test_launch_level_pre_push.py` and `tests/hooks/test_launch_level_pre_push_records.py` | Existing integration-reference test locations for second-layer push behavior and input records. Candidate coverage for destination binding and protected-ref preservation. |
| `tests/skills/test_issue_orca_worktree.py` and `tests/issue_pipeline/test_handoff.py` | Existing integration-reference tests for record publication and handoff state. Relevant if branch data is carried into the guard grant. |
| https://github.com/IronbellyOrg/IronClaude/pull/1125#discussion_r4782991563 | Original Codex security finding, attached to handoff.py line 528. Current resolution state is Not known yet. |

Estimate breakdown: 2 hours to choose the smallest trusted branch-grant representation, 4 hours to carry and enforce it across the two guard layers, 2 hours for forced-add refusal or the chosen path check, and 4 hours for regression coverage and review follow-up. This is a planning estimate, not measured work. Prefer the issue's narrower forced-add refusal option unless analysis shows it cannot meet the stated acceptance criteria; a general path-permission system is not assumed.

All code evidence is from fetched `origin/integration` at `27e91dc2d3e70d3da4e1c62e165f54983313793e`. The Coordinator checkout's source is older and must not be treated as that reference. Codegraph and Augment were unavailable; Git reference inspection, Grep and Read were used. Tests were located but not executed, and no real add, commit or push was attempted.

## Analysis

None: the accuracy check found the issue current, so no analysis ran.
