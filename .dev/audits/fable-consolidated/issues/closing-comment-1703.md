## Consolidated report of the three audits, and its sub-issues

The three audits of the code base (the cleanup audit of 2026-12-23, the manual code review and the three-pass cleanup audit of 2026-12-25) are merged in one report: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md). It lists each of the 1601 statements once, says what was re-read in the real files, and splits the work into 30 areas. Each area is a sub-issue of this issue:

| Sub-issue | Work area | Priority | Type |
|---|---|---|---|
| #1763 | Evaluation harness (`superclaude eval`) | High | bug |
| #1764 | Reflect command line (`superclaude reflect`) and its replay scripts | High | bug |
| #1765 | Swarm command line, the bare-review lens and the swarm scripts | High | bug |
| #1766 | Installer, doctor, gateway install and default user settings | High | bug |
| #1767 | Code package `src/superclaude/cli/audit` and its tests: keep or retire, then fix | Medium | feature |
| #1768 | Code package `src/superclaude/cli/pipeline` and its tests: keep or retire, then fix | Medium | feature |
| #1769 | Review engine (`src/superclaude/cli/review`, without Decide) | Medium | bug |
| #1770 | Decide module (`src/superclaude/cli/review/decide`) and the decide skill | Medium | bug |
| #1771 | Issue pipeline, issue watcher, estimate and coordinator packages | Medium | bug |
| #1772 | Small command line packages: asks, observe, engine, evidence, recommend, sweep | Medium | bug |
| #1773 | The same small helper written many times (safe file writer, timestamps, hashes, git runners) | Medium | feature |
| #1774 | Pull request submit package and its skill scripts | Medium | bug |
| #1775 | Hook scripts and the hook settings file | High | bug |
| #1776 | Small Python packages: pm_agent, execution, contracts, tools and the package root | Medium | bug |
| #1777 | Skill `sc-issue-protocol` (scripts and text) | Medium | bug |
| #1778 | Skills for iteration planning and ClickUp | Medium | bug |
| #1779 | Skills `ccsession-tag` and `sc-crash-recovery` | High | bug |
| #1780 | Skills reflect, adversarial, auggie-review and troubleshoot | Medium | bug |
| #1781 | Skills brainstorm, validate-tests, workflow, implement, task, pm, recommend, confidence-check, cli-eval | Medium | bug |
| #1782 | Skills cleanup-audit, release, release-testing, release-split, post-release, git, closeout | Medium | bug |
| #1783 | Agent files and command files | High | bug |
| #1784 | Core files, rules, modes, MCP documents and output styles | High | bug |
| #1785 | Templates and examples | Medium | feature |
| #1786 | The plugin copy `plugins/superclaude` and its build: retire or regenerate | High | feature |
| #1787 | The old top-level `agents/`, `commands/` and `skills/` folders | Medium | feature |
| #1788 | Files at the top of the repository, build setup and CI workflows | High | bug |
| #1789 | The `scripts/` folder | Medium | feature |
| #1790 | Release test records under `docs/testing` | Medium | feature |
| #1791 | Documents outside `docs/testing` | Low | feature |
| #1792 | Tests: unused test data, shared helpers, misplaced and weak tests | Low | feature |

Findings that an existing open issue already covers were added there as one comment each, not filed again: #1037, #562, #313.

Not verified: only the 15 high findings of the code review and the delete, move and merge recommendations and high findings of the cleanup audits were re-read; every other statement is taken from its audit as written. Nothing was run and no source file was changed.
