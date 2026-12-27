Removes the old third copy of the agents, commands and skills at the repository root (44 files, with the root plugin file), and the installer's two lookups into root `skills/`.

Refs IronbellyOrg/IronClaude#1787

Loading the repository root as a Claude Code plugin no longer works. The open question was answered "retire" through a recorded decision run on the owner's order. Reverting this pull request restores the files.

## Files outside the allowed list

- `scripts/gen_retired_install_data.py`: its root `skills/` constant only mirrored the removed lookup.
- `tests/cli/test_install_skill_safety.py`: holds the new installer test.
- `tests/docs/test_retired_docs_absent.py`: pins the removed folders as absent.
- `docs/developer-guide/review-severity-rule.md`: named the removed folders as scanned.
- `CHANGELOG.md`: release note.

## Tests

Targeted tests, lint and the sync check were run here; the hosted checks are the full gate. New tests for the high and medium statements fail without the change.

## Findings

Line numbers are at commit 5d9e873733, before the removal.

- C-1407: fixed in COMMIT_ID, removed with `agents/sc-socratic-mentor.md`; shown at `agents/sc-socratic-mentor.md:157`.
- C-0157: fixed in COMMIT_ID, removed with `agents/sc-socratic-mentor.md`; shown at `agents/sc-socratic-mentor.md:157`.
- C-0010: fixed in COMMIT_ID, removed with `skills/confidence-check/confidence.ts`; shown at `skills/confidence-check/confidence.ts:1` (identical to the plugin copy, which stays).
- C-0178: fixed in COMMIT_ID, removed with `skills/confidence-check/confidence.ts`; shown at `skills/confidence-check/confidence.ts:1` (differs from the maintained copy).
- C-1450: fixed in COMMIT_ID, removed with `skills/confidence-check/confidence.ts`; shown at `skills/confidence-check/confidence.ts:1` (differs from the maintained copy).
- C-1408: fixed in COMMIT_ID, removed with `commands/sc-agent.md`; shown at `commands/sc-agent.md:9`.
- C-0161: fixed in COMMIT_ID, removed with `commands/sc-agent.md`; shown at `commands/sc-agent.md:9`.
- C-1106: fixed in COMMIT_ID, removed with `agents/sc-README.md`; shown at `agents/sc-README.md:16`.
- C-1409: fixed in COMMIT_ID, removed with `agents/sc-README.md`; shown at `agents/sc-README.md:16`.
- C-0140: fixed in COMMIT_ID, removed with `agents/sc-README.md`; shown at `agents/sc-README.md:16`.
- C-1410: fixed in COMMIT_ID, removed with `agents/sc-backend-architect.md`; shown at `agents/sc-backend-architect.md:2` (differs from the maintained copy).
- C-0141: fixed in COMMIT_ID, removed with `agents/sc-backend-architect.md`; shown at `agents/sc-backend-architect.md:2` (differs from the maintained copy).
- C-1107: fixed in COMMIT_ID, removed with `agents/sc-business-panel-experts.md`; shown at `agents/sc-business-panel-experts.md:2` (no file of this name under `src/superclaude/agents/`).
- C-1411: fixed in COMMIT_ID, removed with `agents/sc-business-panel-experts.md`; shown at `agents/sc-business-panel-experts.md:2` (no file of this name under `src/superclaude/agents/`).
- C-0142: fixed in COMMIT_ID, removed with `agents/sc-business-panel-experts.md`; shown at `agents/sc-business-panel-experts.md:2` (no file of this name under `src/superclaude/agents/`).
- C-1245: fixed in COMMIT_ID, removed with `agents/sc-business-panel-experts.md`; shown at `agents/sc-business-panel-experts.md:2` (no file of this name under `src/superclaude/agents/`).
- C-1412: fixed in COMMIT_ID, removed with `agents/sc-deep-research-agent.md`; shown at `agents/sc-deep-research-agent.md:2` (differs from the maintained copy).
- C-0143: fixed in COMMIT_ID, removed with `agents/sc-deep-research-agent.md`; shown at `agents/sc-deep-research-agent.md:2` (differs from the maintained copy).
- C-1413: fixed in COMMIT_ID, removed with `agents/sc-deep-research.md`; shown at `agents/sc-deep-research.md:2` (differs from the maintained copy).
- C-0144: fixed in COMMIT_ID, removed with `agents/sc-deep-research.md`; shown at `agents/sc-deep-research.md:2` (differs from the maintained copy).
- C-1414: fixed in COMMIT_ID, removed with `agents/sc-devops-architect.md`; shown at `agents/sc-devops-architect.md:2` (differs from the maintained copy).
- C-0145: fixed in COMMIT_ID, removed with `agents/sc-devops-architect.md`; shown at `agents/sc-devops-architect.md:2` (differs from the maintained copy).
- C-1415: fixed in COMMIT_ID, removed with `agents/sc-frontend-architect.md`; shown at `agents/sc-frontend-architect.md:2` (no file of this name under `src/superclaude/agents/`).
- C-0146: fixed in COMMIT_ID, removed with `agents/sc-frontend-architect.md`; shown at `agents/sc-frontend-architect.md:2` (no file of this name under `src/superclaude/agents/`).
- C-1416: fixed in COMMIT_ID, removed with `agents/sc-learning-guide.md`; shown at `agents/sc-learning-guide.md:2` (no file of this name under `src/superclaude/agents/`).
- C-0147: fixed in COMMIT_ID, removed with `agents/sc-learning-guide.md`; shown at `agents/sc-learning-guide.md:2` (no file of this name under `src/superclaude/agents/`).
- C-1417: fixed in COMMIT_ID, removed with `agents/sc-performance-engineer.md`; shown at `agents/sc-performance-engineer.md:2` (differs from the maintained copy).
- C-0148: fixed in COMMIT_ID, removed with `agents/sc-performance-engineer.md`; shown at `agents/sc-performance-engineer.md:2` (differs from the maintained copy).
- C-1418: fixed in COMMIT_ID, removed with `agents/sc-pm-agent.md`; shown at `agents/sc-pm-agent.md:2` (differs from the maintained copy).
- C-1419: fixed in COMMIT_ID, removed with `agents/sc-python-expert.md`; shown at `agents/sc-python-expert.md:2` (differs from the maintained copy).
- C-0149: fixed in COMMIT_ID, removed with `agents/sc-python-expert.md`; shown at `agents/sc-python-expert.md:2` (differs from the maintained copy).
- C-1420: fixed in COMMIT_ID, removed with `agents/sc-quality-engineer.md`; shown at `agents/sc-quality-engineer.md:2` (differs from the maintained copy).
- C-0150: fixed in COMMIT_ID, removed with `agents/sc-quality-engineer.md`; shown at `agents/sc-quality-engineer.md:2` (differs from the maintained copy).
- C-1421: fixed in COMMIT_ID, removed with `agents/sc-refactoring-expert.md`; shown at `agents/sc-refactoring-expert.md:2` (differs from the maintained copy).
- C-0151: fixed in COMMIT_ID, removed with `agents/sc-refactoring-expert.md`; shown at `agents/sc-refactoring-expert.md:2` (differs from the maintained copy).
- C-1422: fixed in COMMIT_ID, removed with `agents/sc-repo-index.md`; shown at `agents/sc-repo-index.md:2` (differs from the maintained copy).
- C-0152: fixed in COMMIT_ID, removed with `agents/sc-repo-index.md`; shown at `agents/sc-repo-index.md:2` (differs from the maintained copy).
- C-1423: fixed in COMMIT_ID, removed with `agents/sc-requirements-analyst.md`; shown at `agents/sc-requirements-analyst.md:2` (differs from the maintained copy).
- C-0153: fixed in COMMIT_ID, removed with `agents/sc-requirements-analyst.md`; shown at `agents/sc-requirements-analyst.md:2` (differs from the maintained copy).
- C-1424: fixed in COMMIT_ID, removed with `agents/sc-root-cause-analyst.md`; shown at `agents/sc-root-cause-analyst.md:2` (differs from the maintained copy).
- C-0154: fixed in COMMIT_ID, removed with `agents/sc-root-cause-analyst.md`; shown at `agents/sc-root-cause-analyst.md:2` (differs from the maintained copy).
- C-1425: fixed in COMMIT_ID, removed with `agents/sc-security-engineer.md`; shown at `agents/sc-security-engineer.md:2` (differs from the maintained copy).
- C-0155: fixed in COMMIT_ID, removed with `agents/sc-security-engineer.md`; shown at `agents/sc-security-engineer.md:2` (differs from the maintained copy).
- C-1426: fixed in COMMIT_ID, removed with `agents/sc-self-review.md`; shown at `agents/sc-self-review.md:2` (differs from the maintained copy).
- C-0156: fixed in COMMIT_ID, removed with `agents/sc-self-review.md`; shown at `agents/sc-self-review.md:2` (differs from the maintained copy).
- C-1427: fixed in COMMIT_ID, removed with `agents/sc-system-architect.md`; shown at `agents/sc-system-architect.md:2` (differs from the maintained copy).
- C-0158: fixed in COMMIT_ID, removed with `agents/sc-system-architect.md`; shown at `agents/sc-system-architect.md:2` (differs from the maintained copy).
- C-1428: fixed in COMMIT_ID, removed with `agents/sc-technical-writer.md`; shown at `agents/sc-technical-writer.md:2` (differs from the maintained copy).
- C-0159: fixed in COMMIT_ID, removed with `agents/sc-technical-writer.md`; shown at `agents/sc-technical-writer.md:2` (differs from the maintained copy).
- C-1429: fixed in COMMIT_ID, removed with `commands/sc-README.md`; shown at `commands/sc-README.md:16`.
- C-0160: fixed in COMMIT_ID, removed with `commands/sc-README.md`; shown at `commands/sc-README.md:16`.
- C-1430: fixed in COMMIT_ID, removed with `commands/sc-analyze.md`; shown at `commands/sc-analyze.md:10`.
- C-0162: fixed in COMMIT_ID, removed with `commands/sc-analyze.md`; shown at `commands/sc-analyze.md:10`.
- C-1431: fixed in COMMIT_ID, removed with `commands/sc-brainstorm.md`; shown at `commands/sc-brainstorm.md:10`.
- C-0163: fixed in COMMIT_ID, removed with `commands/sc-brainstorm.md`; shown at `commands/sc-brainstorm.md:10`.
- C-1432: fixed in COMMIT_ID, removed with `commands/sc-business-panel.md`; shown at `commands/sc-business-panel.md:1`.
- C-1433: fixed in COMMIT_ID, removed with `commands/sc-cleanup.md`; shown at `commands/sc-cleanup.md:10`.
- C-1434: fixed in COMMIT_ID, removed with `commands/sc-design.md`; shown at `commands/sc-design.md:10`.
- C-0164: fixed in COMMIT_ID, removed with `commands/sc-design.md`; shown at `commands/sc-design.md:10`.
- C-1435: fixed in COMMIT_ID, removed with `commands/sc-document.md`; shown at `commands/sc-document.md:10`.
- C-0165: fixed in COMMIT_ID, removed with `commands/sc-document.md`; shown at `commands/sc-document.md:10`.
- C-1436: fixed in COMMIT_ID, removed with `commands/sc-explain.md`; shown at `commands/sc-explain.md:10`. No script that rewrites the copies can run here; the files are gone.
- C-0166: fixed in COMMIT_ID, removed with `commands/sc-explain.md`; shown at `commands/sc-explain.md:10`.
- C-1437: fixed in COMMIT_ID, removed with `commands/sc-help.md`; shown at `commands/sc-help.md:3`.
- C-0167: fixed in COMMIT_ID, removed with `commands/sc-help.md`; shown at `commands/sc-help.md:3`.
- C-1438: fixed in COMMIT_ID, removed with `commands/sc-implement.md`; shown at `commands/sc-implement.md:10`.
- C-0168: fixed in COMMIT_ID, removed with `commands/sc-implement.md`; shown at `commands/sc-implement.md:10`.
- C-1439: fixed in COMMIT_ID, removed with `commands/sc-pm.md`; shown at `commands/sc-pm.md:10`.
- C-1108: fixed in COMMIT_ID, removed with `commands/sc-recommend.md`; shown at `commands/sc-recommend.md:14`.
- C-1440: fixed in COMMIT_ID, removed with `commands/sc-recommend.md`; shown at `commands/sc-recommend.md:14`.
- C-0169: fixed in COMMIT_ID, removed with `commands/sc-recommend.md`; shown at `commands/sc-recommend.md:14`.
- C-1441: fixed in COMMIT_ID, removed with `commands/sc-reflect.md`; shown at `commands/sc-reflect.md:10`.
- C-0170: fixed in COMMIT_ID, removed with `commands/sc-reflect.md`; shown at `commands/sc-reflect.md:10`.
- C-1442: fixed in COMMIT_ID, removed with `commands/sc-research.md`; shown at `commands/sc-research.md:10`.
- C-0171: fixed in COMMIT_ID, removed with `commands/sc-research.md`; shown at `commands/sc-research.md:10`.
- C-1443: fixed in COMMIT_ID, removed with `commands/sc-spec-panel.md`; shown at `commands/sc-spec-panel.md:10`.
- C-0172: fixed in COMMIT_ID, removed with `commands/sc-spec-panel.md`; shown at `commands/sc-spec-panel.md:10`.
- C-1444: fixed in COMMIT_ID, removed with `commands/sc-task.md`; shown at `commands/sc-task.md:10`.
- C-0173: fixed in COMMIT_ID, removed with `commands/sc-task.md`; shown at `commands/sc-task.md:10`.
- C-1445: fixed in COMMIT_ID, removed with `commands/sc-test.md`; shown at `commands/sc-test.md:10`.
- C-0174: fixed in COMMIT_ID, removed with `commands/sc-test.md`; shown at `commands/sc-test.md:10`.
- C-1446: fixed in COMMIT_ID, removed with `commands/sc-troubleshoot.md`; shown at `commands/sc-troubleshoot.md:10`.
- C-0175: fixed in COMMIT_ID, removed with `commands/sc-troubleshoot.md`; shown at `commands/sc-troubleshoot.md:10`.
- C-1447: fixed in COMMIT_ID, removed with `commands/sc-workflow.md`; shown at `commands/sc-workflow.md:10`.
- C-0176: fixed in COMMIT_ID, removed with `commands/sc-workflow.md`; shown at `commands/sc-workflow.md:10`.
- C-1448: fixed in COMMIT_ID, removed with `skills/confidence-check/SKILL.md`; shown at `skills/confidence-check/SKILL.md:20` (differs from the maintained copy).
- C-0177: fixed in COMMIT_ID, removed with `skills/confidence-check/SKILL.md`; shown at `skills/confidence-check/SKILL.md:20` (differs from the maintained copy).
- C-1449: fixed in COMMIT_ID, removed with `agents/`; shown at `agents/sc-README.md:16`.
- C-1241: fixed in COMMIT_ID, removed the root-folder lookups; shown at `src/superclaude/cli/install_skill.py:148`.

## Known notes

- `src/superclaude/agents/socratic-mentor.md` still names socratic commands that do not exist.
- `src/superclaude/agents/repo-index.md` states a job it has no tool for.
- The second re-check command in the issue text now prints other lines; the fact it checked held at `src/superclaude/cli/install_skill.py:144-148` before this change.
- Whether anyone loads the repository root as a plugin on their own machine was not checked.
- The released 5.0.0 changelog section still calls the root plugin folder installable; it is release history.

## Reference search before removal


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

