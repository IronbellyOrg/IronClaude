# Summary: #787 Coordinator C6: Each step names the Orca verbs it may call, checked against the refusal list

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/787
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`; over 4 and up to 16 hours in one skill/test area)
- Effort estimate: 6 hours
- spec-route: design — The reduced scope states a concrete acceptance criterion: one allowed-command table and a shared skill-text scan rejecting unlisted or forbidden commands.
- Plan exists: no — No issue-specific C6 tasklist/package was identified in the issue or searched integration task-package entry files. The shared unification spec and completed #782/#785 packages are background and prerequisites, not a #787 execution plan.

## What the issue asks for

Add one table of allowed Orca commands to the coordinator skill and extend the existing skill-text tests so commands anywhere in that skill folder must be listed and must not violate a short deny list. The owner selected the smaller option C: no per-step lists and no new `refuse(argv)` function. The deny list covers worker-stop, terminal send to a worker, run-create without the owner's line, and task-create or worker-start from a worker; it must not reject legitimate coordinator-side worker-start. The issue is partly stale: #782 and #785 have merged and the skill and STOP-code scanner already exist, while C6's table and command check do not.

## Relevant files and systems (cheatsheet)

Paths below are repository-relative and were checked against fetched `origin/integration` commit `d069282115aff1fa55c341a5182660a022f1fc75`, not this older checkout.

| Path or system | Why it matters |
|---|---|
| `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` | Add the one table here; already owns file, wave and STOP-code tables. Ten waves are named, but only bodies 0 and 9 are built. |
| `src/superclaude/skills/sc-coordinator-protocol/refs/` | Scan command examples and preserve scaffolding; no per-step policy lists are requested. |
| `src/superclaude/skills/sc-coordinator-protocol/scripts/load-guide.sh` | Real `orca skills get orchestration` invocation inside a timeout wrapper; a Markdown-only scan would miss it. |
| `src/superclaude/skills/sc-coordinator-protocol/templates/` | Part of the skill folder covered by existing readers and the requested scan. |
| `tests/skills/test_coordinator_protocol.py` | Reuse `_files`, `_section` and the `check_codes` text-reading pattern; extend positive and negative-copy tests rather than create a second scanner. |
| `tests/skills/test_coordinator_guide_load.py`, `tests/skills/test_coordinator_startup_contract.py` | Neighboring regressions for the merged loader and startup policy. |
| `src/superclaude/core/WORKER-CONTRACT.md` | Actor/approval/target rules and latest standing orders; policy context, not an extra scan target. |
| `src/superclaude/hooks/scripts/launch-level-guard.sh` | Existing command classification for a different runtime purpose; reference only. |
| `src/superclaude/cli/observe/adapter.py`, `src/superclaude/cli/sweep/probes.py` | Separate observer/sweep lists; sweep defaults to `orca-ide`, unlike this skill's `orca` examples. Do not copy their restrictions wholesale. |
| `.dev/issuecleanup/c-items-review-20261203/787.md` | Owner-selected shrink: whole-skill table/check, no refusal-function build or per-step lists. Its missing-skill status is now stale. |
| `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` and related decisions | Historical FR-26/S14 context. R38 superseded adoption rows; this is not a current implementation tasklist. |
| #782/#785; #783; #786; #801 | First two prerequisites closed/merged; #783's code scan is available; open #786 will add Run verbs later. #801 closed with escalation text/tests, not `refuse(argv)`. |

Estimate assumption: 1 hour for extraction/context conventions and table, 3 hours for shared scanning and negative fixtures, 2 hours for regressions and sync checks. This is a static policy check, not a runtime security boundary or authorization-engine change; no security subsystem change is included. Actor/owner-context recognition and whether to recognize `orca-ide` still need explicit design choices, but the acceptance criterion and owner-selected scope are sufficiently stated for design.

## Analysis

- [Current code analysis and test guidance](analysis/analyze-sc-coordinator-protocol.md)
- [Accuracy check](accuracy-check.md)

Codegraph/Auggie tools were unavailable; a running graph index caused the CLI status check to be skipped. The pass used static source inspection. No tests or live Orca behavior were exercised.

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261203-223214 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261203-223214/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-787/.dev/reflect/pre-issueSummary-20261203224736/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
