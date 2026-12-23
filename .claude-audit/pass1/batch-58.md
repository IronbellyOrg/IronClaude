# Batch 58 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `skills/confidence-check/SKILL.md`: old top-level copy, differs from `src/superclaude/skills/` version; not in `pyproject.toml:75-91` builds; `tests/cli/test_install_retired_files.py:89` optionally scans `skills/`.
- [ ] `src/superclaude/cli/eval/pty/CHECKLIST.md`: review checklist for vendored code absent from its folder; required by `tests/unit/test_cli_install.py:73`; first review (2026-08-20) unrecorded.
- [ ] `src/superclaude/cli/eval/pty/PROVENANCE.md`: describes never-landed vendored `ptytest` code and licence (folder holds only two documents); cited by `NOTICE:22`.

## Keep (verified legitimate)
- `src/superclaude/agents/README.md`: tests/unit/test_cli_install.py:57; content stale (lists four agents, says edit the plugin copy first).
- `src/superclaude/agents/audit-analyzer.md`: tests/agents/test_agent_frontmatter_policy.py:246
- `src/superclaude/agents/audit-comparator.md`: tests/agents/test_agent_frontmatter_policy.py:247
- `src/superclaude/agents/audit-consolidator.md`: tests/agents/test_agent_frontmatter_policy.py:248
- `src/superclaude/agents/audit-scanner.md`: tests/agents/test_agent_frontmatter_policy.py:249
- `src/superclaude/agents/audit-validator.md`: tests/agents/test_agent_frontmatter_policy.py:250
- `src/superclaude/agents/auggie-reviewer.md`: tests/agents/test_agent_frontmatter_policy.py:251
- `src/superclaude/agents/backend-architect.md`: tests/agents/test_agent_frontmatter_policy.py:252
- `src/superclaude/agents/confidence-calibrator.md`: tests/agents/test_agent_frontmatter_policy.py:253
- `src/superclaude/agents/debate-orchestrator.md`: tests/agents/test_agent_frontmatter_policy.py:254
- `src/superclaude/agents/deep-research-agent.md`: tests/agents/test_agent_frontmatter_policy.py:255
- `src/superclaude/agents/deep-research.md`: tests/agents/test_agent_frontmatter_policy.py:256
- `src/superclaude/agents/devops-architect.md`: tests/agents/test_agent_frontmatter_policy.py:257
- `src/superclaude/agents/eval-docs-loader.md`: tests/agents/test_agent_frontmatter_policy.py:258
- `src/superclaude/agents/eval-run-reporter.md`: tests/agents/test_agent_frontmatter_policy.py:259
- `src/superclaude/agents/eval-suite-author.md`: tests/agents/test_agent_frontmatter_policy.py:260
- `src/superclaude/agents/evidence-validator.md`: tests/agents/test_agent_frontmatter_policy.py:261
- `src/superclaude/agents/finding-grader.md`: tests/agents/test_agent_frontmatter_policy.py:262
- `src/superclaude/agents/implement-retry-adviser.md`: tests/agents/test_agent_frontmatter_policy.py:263
- `src/superclaude/agents/issue-allowed-files.md`: tests/agents/test_agent_frontmatter_policy.py:264
- `src/superclaude/agents/issue-estimator.md`: tests/agents/test_agent_frontmatter_policy.py:265
- `src/superclaude/agents/issue-judge-t2.md`: tests/agents/test_agent_frontmatter_policy.py:266
- `src/superclaude/agents/issue-worker-t1.md`: tests/agents/test_agent_frontmatter_policy.py:268
- `src/superclaude/agents/issue-worker-t2.md`: tests/agents/test_agent_frontmatter_policy.py:269
- `src/superclaude/agents/issue-worker-t3.md`: tests/agents/test_agent_frontmatter_policy.py:270
- `src/superclaude/agents/iterplan-worker.md`: tests/agents/test_agent_frontmatter_policy.py:267
- `src/superclaude/agents/merge-executor.md`: tests/agents/test_agent_frontmatter_policy.py:271
- `src/superclaude/agents/performance-engineer.md`: tests/agents/test_agent_frontmatter_policy.py:272
- `src/superclaude/agents/pm-agent.md`: tests/agents/test_agent_frontmatter_policy.py:277
- `src/superclaude/agents/python-expert.md`: tests/agents/test_agent_frontmatter_policy.py:278
- `src/superclaude/agents/quality-engineer.md`: tests/agents/test_agent_frontmatter_policy.py:279
- `src/superclaude/agents/refactoring-expert.md`: tests/agents/test_agent_frontmatter_policy.py:280
- `src/superclaude/agents/reflect-reviewer.md`: tests/agents/test_agent_frontmatter_policy.py:286
- `src/superclaude/agents/repo-index.md`: tests/agents/test_agent_frontmatter_policy.py:287
- `src/superclaude/agents/requirements-analyst.md`: tests/agents/test_agent_frontmatter_policy.py:288
- `src/superclaude/agents/reuse-auditor.md`: tests/agents/test_agent_frontmatter_policy.py:289
- `src/superclaude/agents/rf-qa-qualitative.md`: tests/agents/test_agent_frontmatter_policy.py:290
- `src/superclaude/agents/rf-qa.md`: tests/agents/test_agent_frontmatter_policy.py:291
- `src/superclaude/agents/root-cause-analyst.md`: tests/agents/test_agent_frontmatter_policy.py:292
- `src/superclaude/agents/security-engineer.md`: tests/agents/test_agent_frontmatter_policy.py:293
- `src/superclaude/agents/self-review.md`: tests/agents/test_agent_frontmatter_policy.py:294
- `src/superclaude/agents/socratic-mentor.md`: tests/agents/test_agent_frontmatter_policy.py:295
- `src/superclaude/agents/system-architect.md`: tests/agents/test_agent_frontmatter_policy.py:296
- `src/superclaude/agents/technical-writer.md`: tests/agents/test_agent_frontmatter_policy.py:297
- `src/superclaude/agents/troubleshoot-analyst.md`: tests/agents/test_agent_frontmatter_policy.py:298
- `src/superclaude/agents/workflow-reviser.md`: tests/agents/test_agent_frontmatter_policy.py:299
- `src/superclaude/cli/eval/suites/README.md`: tests/unit/test_cli_install.py:74

## Add to .gitignore
- none

## Remaining / Not Audited
- none (for agent definition files, checked name and description lines plus test references, not a full 20-30 line read)

## Summary
- DELETE: 0 | REVIEW: 3 | KEEP: 47 | .gitignore: 0
