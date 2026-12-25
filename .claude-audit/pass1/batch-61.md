# Batch 61 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `src/superclaude/cli/eval/pty/CHECKLIST.md` — quarterly drift-review procedure for the vendored ptytest fork; stale schedule: target dates 2026-08-20 and 2026-11-18 have passed, and the PROVENANCE.md review log holds only the 2026-05-20 row. Only referrer is PROVENANCE.md:49.

## Keep (verified legitimate)

- `src/superclaude/agents/finding-grader.md` — blind grader agent for the spec-panel stop-rule loop (referenced by: src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md:24; agents folder install glob)
- `src/superclaude/agents/implement-retry-adviser.md` — read-only retry adviser for /sc:implement (referenced by: src/superclaude/skills/sc-implement-protocol/refs/retry.md:91)
- `src/superclaude/agents/issue-allowed-files.md` — allowed-files finder for /sc:issue claim (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:84)
- `src/superclaude/agents/issue-estimator.md` — estimate agent for /sc:issue claim (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:116)
- `src/superclaude/agents/issue-judge-t2.md` — related-issue screen and judge for /sc:issue --create (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:83)
- `src/superclaude/agents/issue-worker-t1.md` — tier-1 worker for /sc:issue (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:82)
- `src/superclaude/agents/issue-worker-t2.md` — tier-2 worker for /sc:issue (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:81)
- `src/superclaude/agents/issue-worker-t3.md` — lookup worker for /sc:issue (referenced by: src/superclaude/skills/sc-issue-protocol/SKILL.md:80)
- `src/superclaude/agents/iterplan-worker.md` — stub-filling worker of the iteration planning skill (referenced by: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:15)
- `src/superclaude/agents/merge-executor.md` — merge agent of the adversarial pipeline (referenced by: src/superclaude/skills/sc-adversarial-protocol/SKILL.md:313)
- `src/superclaude/agents/performance-engineer.md` — performance persona agent (referenced by: src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:386)
- `src/superclaude/agents/pm-agent.md` — PM agent persona behind /sc:pm (referenced by: src/superclaude/commands/pm.md:7)
- `src/superclaude/agents/python-expert.md` — Python persona agent (referenced by: src/superclaude/commands/task.md:8)
- `src/superclaude/agents/quality-engineer.md` — testing persona agent (referenced by: src/superclaude/skills/sc-task-protocol/SKILL.md:100)
- `src/superclaude/agents/refactoring-expert.md` — refactoring persona agent (referenced by: src/superclaude/skills/sc-pm-protocol/SKILL.md:72)
- `src/superclaude/agents/reflect-reviewer.md` — read-only deviation-audit reviewer for sc:reflect (referenced by: src/superclaude/skills/sc-reflect-protocol/SKILL.md:183)
- `src/superclaude/agents/repo-index.md` — repository indexing agent (referenced by: src/superclaude/commands/agent.md:37)
- `src/superclaude/agents/requirements-analyst.md` — requirements persona agent (referenced by: src/superclaude/skills/sc-pm-protocol/SKILL.md:61)
- `src/superclaude/agents/reuse-auditor.md` — reuse and duplication detection agent (referenced by: src/superclaude/skills/sc-reflect-protocol/SKILL.md:527)
- `src/superclaude/agents/rf-qa-qualitative.md` — content-level QA agent (referenced by: src/superclaude/skills/sc-reflect-protocol/SKILL.md:642)
- `src/superclaude/agents/rf-qa.md` — structural QA agent (referenced by: src/superclaude/commands/spec-panel.md:262)
- `src/superclaude/agents/root-cause-analyst.md` — root-cause persona agent (referenced by: src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:45)
- `src/superclaude/agents/security-engineer.md` — security persona agent (referenced by: src/superclaude/skills/sc-pm-protocol/SKILL.md:63)
- `src/superclaude/agents/self-review.md` — post-implementation review agent (referenced by: src/superclaude/commands/agent.md:38)
- `src/superclaude/agents/socratic-mentor.md` — Socratic teaching persona agent (referenced by: src/superclaude/commands/reflect.md:171)
- `src/superclaude/agents/system-architect.md` — architecture persona agent (referenced by: src/superclaude/skills/sc-pm-protocol/SKILL.md:62)
- `src/superclaude/agents/technical-writer.md` — documentation persona agent (referenced by: src/superclaude/commands/cli-eval.md:86)
- `src/superclaude/agents/troubleshoot-analyst.md` — read-only diagnostic worker for sc:troubleshoot (referenced by: src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:30)
- `src/superclaude/agents/workflow-reviser.md` — restricted plan-repair agent for sc:workflow (referenced by: src/superclaude/skills/sc-workflow-protocol/SKILL.md:103)
- `src/superclaude/cli/eval/pty/PROVENANCE.md` — licence provenance of the vendored ptytest fork (referenced by: NOTICE:22). Note for Pass 2: vendoring date and commit still read "TBD", and "Next review due" is 2026-08-20.
- `src/superclaude/cli/eval/suites/README.md` — naming rules for eval suite manifests (referenced by: docs/guides/suites-guide.md:17). Note: its link to `.dev/releases/current/cliEval/decisions.md` was not found by Glob.
- `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` — worker brief template (referenced by: src/superclaude/cli/issue_pipeline/brief.py:41)
- `src/superclaude/cli/review/decide/eval/data/chair-prompt.md` — chair prompt of the decide eval (referenced by: src/superclaude/cli/review/decide/eval/freeze.py:68)
- `src/superclaude/cli/review/decide/eval/data/judge-prompt.md` — judge prompt of the decide eval (referenced by: src/superclaude/cli/review/decide/eval/judge.py:127)
- `src/superclaude/cli/review/decide/eval/data/leak-audit-prompt.md` — two reader prompts for the case audit (referenced by: src/superclaude/cli/review/decide/eval/judge.py:47)
- `src/superclaude/cli/review/decide/eval/data/limits-text-n15.md` — limits text for a 15-case study, loaded by the f-string name `limits-text-n{n}.md` (referenced by: src/superclaude/cli/review/decide/eval/report.py:63; tests/review/decide/eval/test_report.py:340)
- `src/superclaude/cli/review/decide/eval/data/limits-text-n16.md` — limits text for a 16-case study, same f-string loader (referenced by: src/superclaude/cli/review/decide/eval/report.py:63; tests/review/decide/eval/test_report.py:262)
- `src/superclaude/cli/review/decide/eval/data/limits-text.md` — limits text for the 30-case study (referenced by: src/superclaude/cli/review/decide/eval/report.py:39)
- `src/superclaude/cli/swarm/lenses/templates/bare-review-output.md` — output template of the bare-review lens (referenced by: src/superclaude/cli/swarm/lenses/bare_review.py:35)
- `src/superclaude/cli/swarm/lenses/templates/doc-completeness-output.md` — output template of the doc-completeness lens (referenced by: src/superclaude/cli/swarm/lenses/doc_completeness.py:24)
- `src/superclaude/cli/swarm/lenses/templates/edge-case-hunt-output.md` — output template of the edge-case-hunt lens (referenced by: src/superclaude/cli/swarm/lenses/edge_case_hunt.py:25)
- `src/superclaude/cli/swarm/lenses/templates/feasibility-probe-output.md` — output template of the feasibility-probe lens (referenced by: src/superclaude/cli/swarm/lenses/feasibility_probe.py:24)
- `src/superclaude/cli/swarm/lenses/templates/refactor-find-output.md` — output template of the refactor-find lens (referenced by: src/superclaude/cli/swarm/lenses/refactor_find.py:25)
- `src/superclaude/cli/swarm/lenses/templates/reflect-review-output.md` — output template of the reflect-review lens (referenced by: src/superclaude/cli/swarm/lenses/reflect_review.py:29)
- `src/superclaude/cli/swarm/lenses/templates/troubleshoot-hypothesis-output.md` — output template of the troubleshoot-hypothesis lens (referenced by: src/superclaude/cli/swarm/lenses/troubleshoot_hypothesis.py:27)
- `src/superclaude/commands/README.md` — maintainer steps for changing a command; excluded from install (referenced by: docs/developer-guide/plugin-mirror.md:38; src/superclaude/cli/install_commands.py:13)
- `src/superclaude/commands/adversarial.md` — /sc:adversarial command (referenced by: src/superclaude/core/HOW-WE-WORK.md:148; commands folder install glob)
- `src/superclaude/commands/agent.md` — /sc:agent command (referenced by: src/superclaude/core/HOW-WE-WORK.md:299; tests/core/test_how_we_work_routing_table.py:41). Note: line 12 claims automatic launch at session start, which HOW-WE-WORK.md:299 says is not proven.
- `src/superclaude/commands/analyze.md` — /sc:analyze command (referenced by: src/superclaude/core/HOW-WE-WORK.md:140; commands folder install glob)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 20 to 30 lines of all 50 files were read. Reference searches covered `src/`, `tests/`, `docs/`, `scripts/`, `plugins/` and `NOTICE`; `.dev/` was not searched. No Python files in this batch, so no wiring check applied.

## Summary

- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
