# Summary: #446 WC-9: retry index.lock for about 10 s before a worker reports blocked

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/446
- Type: feature
- Complexity: simple (rubric: `refs/claim.md`; at most 4 hours in one area: worker-contract wording and its regression checks)
- Effort estimate: 2 hours
- spec-route: design — Simple change with explicit acceptance criteria: four bounded waits, no lock mutation, persistent-lock path plus age, and contract regression coverage.

## What the issue asks for

Change the worker contract so a brief git index lock does not immediately stop a worker. A worker should wait 1, then 2, then 3, then 4 seconds, re-checking after each wait and continuing as soon as the lock disappears; if it remains after about 10 seconds, report `blocked` with its actual path and its age from modification time. Never delete, move or edit the lock, and do not increase the bound for long hooks or add environment changes to Orca calls. Add a contract test for those requirements, align the technical reference's repeated rule, and perform the requested sync, lint and targeted-test checks during implementation. The retry is still missing on integration; outdated details are source locations and PR/review context, not the requested behavior.

## Relevant files and systems (cheatsheet)

Source locations refer to integration at `6cc2e8291258e25d6fce531a72137ee8a7b0002e`, not this older Coordinator checkout.

| Path or system | Why it matters |
|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md:42–46` | Canonical WC-9; immediate index-lock blocking is at :46. Replace that sentence with the bounded observational wait and safe reporting rule, preserving existing git-write restrictions. |
| `src/superclaude/core/WORKER-CONTRACT.md:61` | WC-5 maps a blocked worker to a failed lifecycle outcome; explains the cost of a brief false block. Keep mapping unchanged. |
| `tests/skills/test_worker_contract.py` | Static contract tests. :124 pins only the WC-9 heading; `_check_rule` (:891–902), positive checks (:1047–1049) and mutation-negative checks (:1276–1283) are the pattern to extend. No index-lock pin exists. |
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:713` | Repeats immediate blocking and old contract-line citations. Align the lock sentence and affected citations with the revised rule. |
| `src/superclaude/core/HOW-WE-WORK.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | Listed conditionally; neither mentions `index.lock`, so no retry edit is currently needed. Avoid unrelated routing-guide changes. |
| `.dev/issues/339/analysis/inv-005-orca-index-lock.md` | Historical evidence now available on integration as well as the original branch. :49–61 records git experiments; :99–113 explains impact and the separate contract retry. It does not independently establish the body's pre-commit-hook experiment. |
| `.dev/issues/339/handoff-brainstorm.md:8` | Records the confirmed 10-second follow-up and #446. |
| Worker session and linked-worktree git directory | Normative worker instruction, not a lock service or Orca patch. Report the real lock path; linked worktrees need not store the index under a literal `.git/` directory. Age is a hint, not proof a writer has crashed. |
| `src/superclaude/skills/sc-git-protocol/refs/safety.md` and `scripts/vcs.py` in that skill | Adjacent lock safety/helper on integration, not this feature's target. Preserve lock refusal; do not expand into helper retry or attended commit recovery. |
| `Makefile` and `tests/skills/test_worker_contract.py` | Implementation verification: `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/skills/test_worker_contract.py`. No command is reported as already passing. Follow repository rules for canonical edits and generated copies. |
| Issues #339 and #534 | Both remain open; #534 excludes this retry. No open blocked-by relationship was returned for #446. No need to wait for the whole orchestration feature. |
| PRs #584, #585 and #861 | #584/#585 changed approval wording, not locks. #861 contains review artifacts but is CLOSED and unmerged, contrary to scout; its findings file is absent from integration. None completes #446. |

The two-hour estimate covers canonical wording, focused positive/negative regression checks, reference alignment and requested verification. It assumes the normative-rule approach is retained: no new lock manager, git helper changes or live Orca experiments. This is one area of work, not a multi-subsystem implementation, security change or data migration.

## Analysis

- [Scoped analysis of WC-9, contract tests and repeated documentation](analysis/analyze-WORKER-CONTRACT.md)
- [Accuracy check, corrected PR #861 status and verification limits](accuracy-check.md)

Analysis followed the installed `/sc:analyze` command without a depth flag. Codegraph/Auggie MCP tools were unavailable; the pass used Grep, Read and immutable git objects. No source edits, tests, builds, synchronization or GitHub writes ran.

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261201-082915 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261201-082915/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-446/.dev/reflect/pre-issueSummary-20261201083116/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
