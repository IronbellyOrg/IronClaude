# Summary: #801 Coordinator C20: kept escalation rules

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/801
- Type: feature
- Complexity: simple (rubric: `refs/claim.md`; one protocol area, up to 4 hours)
- Effort estimate: 3 hours
- spec-route: design — The reduced acceptance criteria specify two contract rules and integration with WC-18; no new runtime mechanism is required.
- Plan sources: No dedicated implementation plan found by the scout. Use the latest issue block and `.dev/issuecleanup/c-items-review-20261203/801.md`. Contrary to older issue text, `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md`, the brainstorm's `DECISIONS.md`/debate verdicts and `.dev/implement/reference-our-research-a-3463b8ef/sections/section-09.md` and `section-10.md` are tracked historical sources; the owner shrink ruling takes precedence.

## What the issue asks for

Add two text rules to section 4 of the worker contract. The coordinator must escalate before accepting a worker change that deletes a skill or agent file the issue does not name, and escalate a worker's question only after checking the issue text, code, docs and a web search in that order. Write the question rule together with WC-18 without weakening its read-only peer or human-approval limits. No delete boundary, refuse list, transcript cap, row-number table or live fixture build belongs here: those were moved or dropped by the latest ruling.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md` | Section 4 and WC-18 are the actual shared rule source, not a separate WC-18 file. |
| `tests/skills/test_worker_contract.py` | Existing WC-18 phrase/mutation and section-boundary checks must keep passing after wording changes; regression assertions are useful but not new live-fixture requirements. |
| `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` | Startup exists after PR #1123; it does not implement the kept additions. |
| `src/superclaude/commands/coordinator.md` | Existing startup command contradicts the issue's contract-plus-prompt-only background. |
| #322 and #782 / open PR #1124 | Own moved delete-boundary and possible verb-list work. Neither blocks these two contract lines; #1124 is not merged. |

## Analysis

[Standard codebase pass](analysis/analyze-WORKER-CONTRACT.md): the kept additions remain absent, but background about unpushed plans and a nonexistent coordinator skill is out of date. Preserve project isolation, read-only peer consultation and human-only write approval. Static inspection only; no tests or live runs were performed.

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261203-121700 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261203-121700/)
- Review report: .dev/reflect/pre-issueSummary-20261203121721/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
