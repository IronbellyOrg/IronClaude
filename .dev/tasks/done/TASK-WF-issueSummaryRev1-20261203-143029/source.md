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

## Revision 1: blocking review findings the new plan must fix

The first plan for this issue was reviewed (report: `.dev/reflect/pre-issueSummary-20261203141209/REPORT.md`) and failed with four blocking findings. The new plan must fix each and must not repeat the faults named after them.

- B1, plugin mirrors and hash pins. The three hook scripts `launch-level-guard.sh`, `launch-job-identity.sh` and `launch-level-pre-push.sh` each have a byte-identical copy under `plugins/superclaude/hooks/scripts/`, required equal by `tests/cli/test_install_hooks.py` (lines 977, 1145 and 1163). The same file pins the L2 hook version line `# launch-level-pre-push-version: 2` and its sha256 (lines 1151-1152 and 1169-1175), and `tests/hooks/test_launch_level_pre_push.py` (lines 1108-1113) reads those pins. Several tests hard-code guard version 3: `tests/hooks/test_launch_level_guard.py` lines 265 and 4756-4758, and `tests/skills/test_issue_orca_worktree.py` lines 1426, 2192, 2198 and 2356. Every task that edits a hook script must update its plugin mirror and these pins, or the existing tests fail.
- B2, detached HEAD scope. `cmd_launch` writes the launch record for every level. Reading the worktree branch and refusing a detached HEAD must apply only to `--submit` (full-submit); launches at worktree and full must behave exactly as today, and a test must show it.
- B3, forced-add bypass forms. The guard flattens the command text (`launch-level-guard.sh:436`), so `git add -{f,f} .env`, `git add $F .env` with `F=-f`, a command substitution, or a glob that matches a file named `-f` can still reach git as a real `-f`. At full-submit, an `add` or `apply` command whose text holds `$`, a backtick, or a glob or brace character (the guard already sets `LL_GLOB`, line 465) must be refused as a forced add. `git apply` options `--index`, `--cached`, `-3` and `--3way` (and unambiguous abbreviations) stage without consulting ignore rules and must be refused at full-submit too. The acceptance checks must include `git add -{f,f} .env`, `git add $F .env` and `git apply -3 p.patch`.
- B4, the branch must come from a checked source on both routes. On the coordinator route the claim agent types the branch into `handoff-create` (`src/superclaude/skills/sc-issue-protocol/refs/claim.md:157-161`) after reading the issue text, and `handoff.py:170` checks only that it is printable text. So `pending --level full-submit` must read the branch itself from the worktree (`git -C <worktree path> symbolic-ref --short HEAD`), or refuse a `--branch` that differs from it; the launch route reads the same way. The plan must not claim that the agent never supplies the branch unless that is true on both routes.

Faults the new plan must not repeat (counted toward the route, not blocking by themselves):

- The declared limits note understated the forced-add gap. It must also say that copying or renaming an ignored secret to a non-ignored name and then running a plain `git add` is not caught by a forced-add refusal, and name the approved-path list as the follow-up.
- The Codex thread reply had no named owner. The reply text is prepared by the plan; posting it and resolving the thread is the coordinator's step after merge, and the plan must say so.
- The first-layer guard must say how it treats a record whose second line the identity script refuses (an invalid branch line makes the record unreadable: full-submit with no usable branch, so every push is refused).

## Revision 2

- Replaces package: TASK-WF-issueSummaryRev1-20261203-141926 (archived under .dev/tasks/archive/TASK-WF-issueSummaryRev1-20261203-141926/)
- Review report: .dev/reflect/pre-issueSummaryRev1-20261203142031/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-issueSummaryRev1-20261203-142454 (archived under .dev/tasks/archive/TASK-WF-issueSummaryRev1-20261203-142454/)
- Review report: .dev/reflect/pre-issueSummaryRev1-20261203142031/rereview-2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
