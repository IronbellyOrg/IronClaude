# Summary: #1144 [BUG] Amendment A5 text: fix three stale sentences left by PR 1125 (follow-up of 771)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1144
- Type: bug
- Complexity: medium (rubric: `refs/claim.md`; coordinated corrections to three documents and related text contract tests)
- Effort estimate: 6 hours
- spec-route: design - Medium issue with a stated acceptance criterion: correct all three texts to agree with approved A5 behavior and update the tests that pin them.

## What the issue asks for

Correct three text defects left after PR #1125 enabled amendment A5. Explain the manual submit restriction accurately, make the design's evidence references consistent with its stated baseline, and narrow the worker prohibition so it does not contradict the approved full-submit agent exception. Update the related text contract tests without widening approval for other workers or the coordinator. The issue is current against origin/integration at commit `27e91dc2d3e70d3da4e1c62e165f54983313793e`; the old line numbers have moved but the defects remain.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/skills/sc-issue-protocol/refs/claim.md:191` | Manual-launch output still explains the ban only by saying the coordinator starts full-submit through handoff. |
| `docs/designs/issue-closeout-coordinator-route.md:3,26` | The opening declaration makes all citations baseline-relative, while F12 labels its evidence as this-branch lines. This is the previously unnamed design file. |
| `src/superclaude/core/WORKER-CONTRACT.md:300-301` | The full-submit exception sits beside an unconditional sentence saying a worker never types the run line. Preserve the coordinator's prohibition and limit the exception to the approved governed agent. |
| `tests/skills/test_worker_contract.py:93-116,4418-4443` | Existing tests pin the A5 exceptions and the push paragraph, including the stale blanket sentence. |
| `tests/skills/test_issue_handoff_agreement.py` and `tests/issue_pipeline/` | Related handoff and pipeline contract coverage to check. Exact pins for every reported sentence were not established. |
| `src/superclaude/cli/issue_pipeline/handoff.py:528,623` | A5 is enabled with `SUBMIT_AUTHORIZED = True`. This is behavior to preserve, not a requested code change. |
| PR #1125 and issue #771 | Approved A5 change and its three explicitly deferred findings. |
| PR #1136 | Only PR merged after issue creation; closeout filtering does not repair these texts. |

The 6-hour estimate allows for reconciling the approval wording, repairing the design references, updating or adding targeted text pins, and running affected tests. This is Medium under the over-4-to-16-hour rubric, not a new pipeline implementation or security-policy expansion. All citations refer to fetched integration content, not the older Coordinator checkout. Codegraph and Augment were unavailable; verification used Git searches, Read and read-only GitHub calls. No source files were changed and no tests or live launches were run.

## Analysis

None: the accuracy check found the issue current, so no analysis ran.

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261203-140923 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261203-140923/)
- Review report: .dev/reflect/pre-issueSummary-20261203141157/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
