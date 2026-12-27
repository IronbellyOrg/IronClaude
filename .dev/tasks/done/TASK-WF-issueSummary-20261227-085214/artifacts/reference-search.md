# Reference search before removal (commit 5d9e873733 plus tasks 1 and 2)

Command per row: `git grep -n -F '<search text>' -- . ':!.dev' ':!.claude-audit'`.
Unique file names are searched by name; names shared with maintained copies by root path.
Hits inside the files being removed are not counted.

| Removed file | Search text | Hits | Hits meaning the root copy |
|---|---|---|---|
| `.claude-plugin/plugin.json` | `.claude-plugin/plugin.json` | 13 | docs/testing/v6.4.0/audit.log:20, docs/testing/v6.4.0/post-release-manifest.json:2865, docs/testing/v6.4.0/post-release-manifest.json:2912, docs/testing/v6.4.0/post-release-report.md:9, docs/testing/v6.4.0/post-release-report.md:34, docs/testing/v6.4.0/post-release-report.md:124, docs/testing/v6.4.1/post-release-manifest.json:2662, docs/testing/v6.4.1/post-release-report.md:35, docs/testing/v6.4.1/post-release-report.md:102 |
| `agents/sc-README.md` | `sc-README.md` | 0 | none |
| `agents/sc-backend-architect.md` | `sc-backend-architect.md` | 0 | none |
| `agents/sc-business-panel-experts.md` | `sc-business-panel-experts.md` | 0 | none |
| `agents/sc-deep-research-agent.md` | `sc-deep-research-agent.md` | 0 | none |
| `agents/sc-deep-research.md` | `sc-deep-research.md` | 0 | none |
| `agents/sc-devops-architect.md` | `sc-devops-architect.md` | 0 | none |
| `agents/sc-frontend-architect.md` | `sc-frontend-architect.md` | 0 | none |
| `agents/sc-learning-guide.md` | `sc-learning-guide.md` | 0 | none |
| `agents/sc-performance-engineer.md` | `sc-performance-engineer.md` | 0 | none |
| `agents/sc-pm-agent.md` | `sc-pm-agent.md` | 1 | tests/skills/fixtures/review_severity_sweep_edits.yaml:22 |
| `agents/sc-python-expert.md` | `sc-python-expert.md` | 0 | none |
| `agents/sc-quality-engineer.md` | `sc-quality-engineer.md` | 0 | none |
| `agents/sc-refactoring-expert.md` | `sc-refactoring-expert.md` | 0 | none |
| `agents/sc-repo-index.md` | `sc-repo-index.md` | 0 | none |
| `agents/sc-requirements-analyst.md` | `sc-requirements-analyst.md` | 0 | none |
| `agents/sc-root-cause-analyst.md` | `sc-root-cause-analyst.md` | 0 | none |
| `agents/sc-security-engineer.md` | `sc-security-engineer.md` | 0 | none |
| `agents/sc-self-review.md` | `sc-self-review.md` | 0 | none |
| `agents/sc-socratic-mentor.md` | `sc-socratic-mentor.md` | 0 | none |
| `agents/sc-system-architect.md` | `sc-system-architect.md` | 0 | none |
| `agents/sc-technical-writer.md` | `sc-technical-writer.md` | 0 | none |
| `commands/sc-README.md` | `sc-README.md` | 0 | none |
| `commands/sc-agent.md` | `sc-agent.md` | 0 | none |
| `commands/sc-analyze.md` | `sc-analyze.md` | 0 | none |
| `commands/sc-brainstorm.md` | `sc-brainstorm.md` | 0 | none |
| `commands/sc-business-panel.md` | `sc-business-panel.md` | 0 | none |
| `commands/sc-cleanup.md` | `sc-cleanup.md` | 0 | none |
| `commands/sc-design.md` | `sc-design.md` | 0 | none |
| `commands/sc-document.md` | `sc-document.md` | 0 | none |
| `commands/sc-explain.md` | `sc-explain.md` | 0 | none |
| `commands/sc-help.md` | `sc-help.md` | 2 | docs/designs/spec-panel-review-loop.md:38, docs/designs/spec-panel-review-loop.md:157 |
| `commands/sc-implement.md` | `sc-implement.md` | 0 | none |
| `commands/sc-pm.md` | `sc-pm.md` | 0 | none |
| `commands/sc-recommend.md` | `sc-recommend.md` | 0 | none |
| `commands/sc-reflect.md` | `sc-reflect.md` | 0 | none |
| `commands/sc-research.md` | `sc-research.md` | 0 | none |
| `commands/sc-spec-panel.md` | `sc-spec-panel.md` | 1 | docs/designs/spec-panel-review-loop.md:156 |
| `commands/sc-task.md` | `sc-task.md` | 0 | none |
| `commands/sc-test.md` | `sc-test.md` | 0 | none |
| `commands/sc-troubleshoot.md` | `sc-troubleshoot.md` | 0 | none |
| `commands/sc-workflow.md` | `sc-workflow.md` | 0 | none |
| `skills/confidence-check/SKILL.md` | `skills/confidence-check/SKILL.md` | 5 | none (the one root-looking hit is relative to src/superclaude) |
| `skills/confidence-check/confidence.ts` | `skills/confidence-check/confidence.ts` | 1 | none |

44 files.

Folder search `agents/sc-`: 1 hits in: tests/skills/fixtures/review_severity_sweep_edits.yaml

Folder search `commands/sc-`: 4 hits in: docs/designs/spec-panel-review-loop.md, tests/docs/test_retired_docs_absent.py

Folder search `skills/confidence-check`: 10 hits in: docs/designs/decide-call-sites.md, docs/developer-guide/agent-dispositions.md, docs/testing/release/G14-specialist-agents.md, docs/testing/release/G18-installer-doctor.md, docs/testing/release/plugin-drift.md, src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md

Folder search `.claude-plugin`: 52 hits in: CHANGELOG.md, Makefile, docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md, docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md, docs/developer-guide/technical-architecture.md, docs/getting-started/installation.md, docs/testing/master-51f0c9a1/c-e2e-transcript.txt, docs/testing/v5.0.0/c-e2e-transcript.txt, docs/testing/v6.0.0/c-e2e-transcript.txt, docs/testing/v6.4.0/audit.log, docs/testing/v6.4.0/c-e2e-transcript.txt, docs/testing/v6.4.0/post-release-manifest.json, docs/testing/v6.4.0/post-release-report.md, docs/testing/v6.4.1/c-e2e-run.sh, docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt, docs/testing/v6.4.1/c-e2e-transcript.txt, docs/testing/v6.4.1/post-release-manifest.json, docs/testing/v6.4.1/post-release-report.md, plugins/superclaude/commands/help.md, scripts/build_superclaude_plugin.py, src/superclaude/cli/install_user_setup.py, src/superclaude/commands/help.md, tests/cli/test_install_user_setup.py

## What was done about the hits

- `docs/testing/`, `docs/releases/`, `docs/designs/spec-panel-review-loop.md`, released `CHANGELOG.md` sections and the sweep fixture: dated records, left as written. `CHANGELOG.md` 5.0.0 calls the root plugin folder installable; that was true at that release.
- `tests/docs/test_retired_docs_absent.py`: the retirement list itself.
- `docs/developer-guide/agent-dispositions.md:27` (`skills/confidence-check/SKILL.md`): a path relative to `src/superclaude/`, not the root copy.
- Other folder-search hits (build scripts, Makefile, installer, help command, guides): the built or installed plugin folder, or a later plugin system; none points at the removed root files.
- `docs/developer-guide/review-severity-rule.md:98` named the removed `commands/` and `agents/` folders as scanned folders (found by the task review, not by the file-name search): now lists `src/` and `plugins/`.
