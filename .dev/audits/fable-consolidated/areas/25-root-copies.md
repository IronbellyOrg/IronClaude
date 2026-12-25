# Area 25: The old top-level `agents/`, `commands/` and `skills/` folders

Part of the consolidated report `.dev/audits/fable-consolidated/CONSOLIDATED.md` (written 2026-12-25). This file holds 89 statements of the three audits about 45 files or subjects: audit 1 (cleanup audit of 2026-12-23) 40, audit 2 (code review of 2026-12-25) 3, audit 3 (three-pass cleanup audit of 2026-12-25) 46. Each statement appears here and nowhere else in the report.

Sub-issue: see CONSOLIDATED.md (Medium, feature). Issue text: `.dev/audits/fable-consolidated/issues/25-root-copies.md`.

Tags: VERIFIED = this report read the file and line again on 2026-12-25 and the claim holds. UNVERIFIED = the claim is a high finding or a delete, move or merge recommendation that this report could not confirm. NOT RE-READ = taken from the audit as written. Statements are sorted by grade inside each file.

### `agents/sc-socratic-mentor.md`
Audits: 1, 3 · statements: 2 · strongest grade: high · Agreement: audits 1 and 3 agree (both ask for a look).
Re-read for this report (VERIFIED): Lines 157 and 266-268 name `/sc:socratic-clean-code`, `/sc:socratic-patterns` and `/sc:socratic`; `src/superclaude/commands/` has no socratic command.
- **C-1407** · audit 3 (Pass 1 and Pass 2) · high · `agents/sc-socratic-mentor.md` · FLAG: STALE (duplicate) + BROKEN REFS: an out-of-date copy that names three commands that do not exist. Action: delete with the other root agent copies after the S4 confirmation. Separate follow-up, outside this file: the same three dead command names in the source agent. (full profile: `.claude-audit/pass2/batch-01.md`) *[VERIFIED for this report (see the re-read line above)]*
- **C-0157** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `agents/sc-socratic-mentor.md` · old copy of `src/superclaude/agents/socratic-mentor.md`; no live references; plugin may auto-load it. *[NOT RE-READ by this report]*

### `skills/confidence-check/confidence.ts`
Audits: 1, 3 · statements: 3 · strongest grade: merge candidate · Agreement: audit 1 found an identical copy of this file; audit 3 raises another point about it; no conflict.
Re-read for this report (VERIFIED): Byte-identical to `plugins/superclaude/skills/confidence-check/confidence.ts`.
- **C-0010** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/confidence-check/confidence.ts` · byte-identical: plugins/superclaude/skills/confidence-check/confidence.ts = skills/confidence-check/confidence.ts Files: `plugins/superclaude/skills/confidence-check/confidence.ts`, `skills/confidence-check/confidence.ts`. *[VERIFIED for this report: the files are still byte-identical]*
- **C-0178** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 67)) · look at · `skills/confidence-check/confidence.ts` · old top-level copy; installer searches the packaged copy first (`src/superclaude/cli/install_skill.py:89-95`), so this is only a fallback. *[NOT RE-READ by this report]*
- **C-1450** · audit 3 (Pass 3, Group 04: Root `agents/`, `commands/`, `skills/` against `src/superclaude/` and `plugins/superclaude/`) · note · `skills/confidence-check/confidence.ts` · **FLAG (new): `skills/confidence-check/confidence.ts`.** Byte-identical to the plugin copy, 93% of the source copy, read by nothing. Retire with the folder. *[NOT RE-READ by this report]*

### `commands/sc-agent.md`
Audits: 1, 3 · statements: 2 · strongest grade: medium · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1408** · audit 3 (Pass 1 and Pass 2) · medium · `commands/sc-agent.md` · FLAG: STRUCTURAL ISSUE. Invalid frontmatter and a wrong command name; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*
- **C-0161** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `commands/sc-agent.md` · old copy of `src/superclaude/commands/agent.md`; no live references; root plugin may auto-load it. *[NOT RE-READ by this report]*

### `agents/sc-README.md`
Audits: 1, 2, 3 · statements: 3 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict.
- **C-1106** · audit 2 (code review, plugins-docs L8) · low · `agents/sc-README.md:16` · Root agents and commands READMEs tell editors to edit the plugin copy first. Evidence: `1. Edit files in 'plugins/superclaude/agents/'`. Why: Both root READMEs say the plugin folder is where edits are made and that src/superclaude is the copy ('Copy changes to src/superclaude/agents/'). The repository CLAUDE.md and src/superclaude/agents/README.md say the opposite: src/superclaude is the source of truth. A contributor who follows the root README edits a file that no installer reads and that a later copy from the source overwrites. The same file lists three agents and promises a change 'in v5.0' while the package is at 6.5.0. Fix: Delete the two root READMEs or replace their text with a pointer to src/superclaude/agents/README.md and src/superclaude/commands/README.md. *[NOT RE-READ by this report; checked in the code review by: claude reviewer + independent verifier agent re-read (both)]*
- **C-1409** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-README.md` · FLAG: STALE: every instruction in it is false. False claims: lines 7-9 list files named `deep-research.md`, `repo-index.md`, `self-review.md`, but the folder holds `sc-`-prefixed names and 20 agents, not 3; lines 13-18 say edit `plugins/superclaude/agents/` first and copy to `src/`, while `src/superclaude/agents/README.md:7-13` says `src/` is the source and `plugins/` the copy; line 20 "In v5.0, the plugin system will use `plugins/` directly" is contradicted at version 6.5.0 by `docs/developer-guide/technical-architecture.md:547`. Action: delete it with the rest of root `agents/` once the root-plugin question in S4 is answered. (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*
- **C-0140** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 51)) · look at · `agents/sc-README.md` · Lists only three agents and describes outdated copy steps; no references found outside `.dev/`. *[NOT RE-READ by this report]*

### `agents/sc-backend-architect.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1410** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-backend-architect.md` · FLAG: STALE (duplicate): an out-of-date copy that no installer ships. Action: delete with the other root agent copies after the owner confirms the root `.claude-plugin/plugin.json` plugin surface is retired. Not a DELETE here because S4 is a loading convention that cannot be ruled out by grep. (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*
- **C-0141** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 51)) · look at · `agents/sc-backend-architect.md` · Old root copy; newer version in `src/superclaude/agents/`. The repo-root plugin manifest may auto-load it. *[NOT RE-READ by this report]*

### `agents/sc-business-panel-experts.md`
Audits: 1, 2, 3 · statements: 4 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict.
- **C-1107** · audit 2 (code review, plugins-docs L9) · low · `agents/sc-business-panel-experts.md:2` · Three root agent files have no source file any more. Evidence: `name: sc-business-panel-experts`. Why: docs/developer-guide/agent-dispositions.md records that business-panel-experts, frontend-architect and learning-guide were removed by issue 1188 together with their plugin copies. The root copies agents/sc-business-panel-experts.md, agents/sc-frontend-architect.md and agents/sc-learning-guide.md were left behind and have no file in src/superclaude/agents/ or plugins/superclaude/agents/. Fix: Remove the three root files after checking the two tests that name root agent paths. *[NOT RE-READ by this report; checked in the code review by: claude reviewer + independent verifier agent re-read (both)]*
- **C-1411** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-business-panel-experts.md` · FLAG: STALE: a leftover copy of an agent the project removed. This is the strongest delete candidate among the agent files. Action: delete; the only thing to confirm first is that nobody loads the repository root as a plugin (S4). (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*
- **C-0142** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 51)) · look at · `agents/sc-business-panel-experts.md` · Agent removed from product (CHANGELOG.md:355); leftover root copy, possibly auto-loaded by the root plugin manifest. *[NOT RE-READ by this report]*
- **C-1245** · audit 3 (Pass 3, Group 09: Installer modules, small CLI modules, configs and static data) · note · `agents/sc-business-panel-experts.md` · **F8. FLAG root `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md`: three agents the installer actively removes from users' machines** (`install_retired_data.py:32,33,36`) still sit in the root `agents/` folder. Passed to Group 04 as evidence that the root copy is stale. No action in this group. *[NOT RE-READ by this report]*

### `agents/sc-deep-research-agent.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1412** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-deep-research-agent.md` · FLAG: STALE (duplicate): 87 lines behind the source and without its tool limits. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*
- **C-0143** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 51)) · look at · `agents/sc-deep-research-agent.md` · Old root copy; same-named source agent exists. Possibly auto-loaded through `.claude-plugin/plugin.json`. *[NOT RE-READ by this report]*

### `agents/sc-deep-research.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1413** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-deep-research.md` · FLAG: STALE (duplicate): a third of the source's length and without its tool limits. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*
- **C-0144** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 51)) · look at · `agents/sc-deep-research.md` · Old root copy; same-named source agent exists. Possibly auto-loaded through `.claude-plugin/plugin.json`. *[NOT RE-READ by this report]*

### `agents/sc-devops-architect.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1414** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-devops-architect.md` · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*
- **C-0145** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 51)) · look at · `agents/sc-devops-architect.md` · Old root copy; same-named source agent exists. Possibly auto-loaded through `.claude-plugin/plugin.json`. *[NOT RE-READ by this report]*

### `agents/sc-frontend-architect.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1415** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-frontend-architect.md` · FLAG: STALE: a leftover copy of a removed agent. Action: delete, after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*
- **C-0146** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 51)) · look at · `agents/sc-frontend-architect.md` · Agent removed from product (CHANGELOG.md:356); leftover root copy, possibly auto-loaded by the root plugin manifest. *[NOT RE-READ by this report]*

### `agents/sc-learning-guide.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1416** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-learning-guide.md` · FLAG: STALE: a leftover copy of a removed agent. Action: delete, after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*
- **C-0147** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 51)) · look at · `agents/sc-learning-guide.md` · Agent removed from product (CHANGELOG.md:357); leftover root copy, possibly auto-loaded by the root plugin manifest. *[NOT RE-READ by this report]*

### `agents/sc-performance-engineer.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1417** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-performance-engineer.md` · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*
- **C-0148** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 51)) · look at · `agents/sc-performance-engineer.md` · Old root copy; same-named source agent exists. Possibly auto-loaded through `.claude-plugin/plugin.json`. *[NOT RE-READ by this report]*

### `agents/sc-pm-agent.md`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1418** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-pm-agent.md` · FLAG: STALE (duplicate): an unshipped copy that tests force maintainers to keep editing. Action: when root `agents/` is removed, in the same change drop `"agents/sc-pm-agent.md"` from `tests/commands/test_help_text_fixes.py:93`, from the expected list at `tests/skills/test_issue_worker_agents.py:967` (and decide on `commands/sc-pm.md` at `:968`), delete the allowlist entry at `tests/skills/test_review_severity_rule.py:403-406`, and fix the comment at `tests/skills/fixtures/review_severity_sweep_edits.yaml:22`. Until then it must stay. (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*

### `agents/sc-python-expert.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1419** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-python-expert.md` · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*
- **C-0149** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 51)) · look at · `agents/sc-python-expert.md` · Old root copy; same-named source agent exists. Possibly auto-loaded through `.claude-plugin/plugin.json`. *[NOT RE-READ by this report]*

### `agents/sc-quality-engineer.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1420** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-quality-engineer.md` · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*
- **C-0150** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 51)) · look at · `agents/sc-quality-engineer.md` · Old root copy; same-named source agent exists. Possibly auto-loaded through `.claude-plugin/plugin.json`. *[NOT RE-READ by this report]*

### `agents/sc-refactoring-expert.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1421** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-refactoring-expert.md` · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*
- **C-0151** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `agents/sc-refactoring-expert.md` · old copy of `src/superclaude/agents/refactoring-expert.md`; no live references, but root `.claude-plugin/plugin.json` may auto-load it. *[NOT RE-READ by this report]*

### `agents/sc-repo-index.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1422** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-repo-index.md` · FLAG: STALE (duplicate): an unshipped copy of an agent whose stated job has no tool behind it. Action: delete with the other root agent copies after the S4 confirmation. Separate follow-up, outside this file: the source agent `src/superclaude/agents/repo-index.md:17,34` still promises an index refresh that no command performs. (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*
- **C-0152** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `agents/sc-repo-index.md` · old copy of `src/superclaude/agents/repo-index.md`; only `.dev` mentions; plugin may auto-load it. *[NOT RE-READ by this report]*

### `agents/sc-requirements-analyst.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1423** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-requirements-analyst.md` · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*
- **C-0153** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `agents/sc-requirements-analyst.md` · old copy of `src/superclaude/agents/requirements-analyst.md`; no live references; plugin may auto-load it. *[NOT RE-READ by this report]*

### `agents/sc-root-cause-analyst.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1424** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-root-cause-analyst.md` · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*
- **C-0154** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `agents/sc-root-cause-analyst.md` · old copy of `src/superclaude/agents/root-cause-analyst.md`; no live references; plugin may auto-load it. *[NOT RE-READ by this report]*

### `agents/sc-security-engineer.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1425** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-security-engineer.md` · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*
- **C-0155** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `agents/sc-security-engineer.md` · old copy of `src/superclaude/agents/security-engineer.md`; no live references; plugin may auto-load it. *[NOT RE-READ by this report]*

### `agents/sc-self-review.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1426** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-self-review.md` · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*
- **C-0156** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `agents/sc-self-review.md` · old copy of `src/superclaude/agents/self-review.md`; only `.dev` mentions; plugin may auto-load it. *[NOT RE-READ by this report]*

### `agents/sc-system-architect.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1427** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-system-architect.md` · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*
- **C-0158** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `agents/sc-system-architect.md` · old copy of `src/superclaude/agents/system-architect.md`; no live references; plugin may auto-load it. *[NOT RE-READ by this report]*

### `agents/sc-technical-writer.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1428** · audit 3 (Pass 1 and Pass 2) · low · `agents/sc-technical-writer.md` · FLAG: STALE. Retire with the root plugin set after the S4 check; no test edit is needed for this file. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*
- **C-0159** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `agents/sc-technical-writer.md` · old copy of `src/superclaude/agents/technical-writer.md`; no live references; plugin may auto-load it. *[NOT RE-READ by this report]*

### `commands/sc-README.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1429** · audit 3 (Pass 1 and Pass 2) · low · `commands/sc-README.md` · FLAG: STALE. The doc describes things that are not true; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*
- **C-0160** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `commands/sc-README.md` · outdated folder readme (says to edit `plugins/` first); only `.dev` mentions. *[NOT RE-READ by this report]*

### `commands/sc-analyze.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1430** · audit 3 (Pass 1 and Pass 2) · low · `commands/sc-analyze.md` · FLAG: STALE. Corrupted command names and older text than the source; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*
- **C-0162** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `commands/sc-analyze.md` · old copy of `src/superclaude/commands/analyze.md`; heading has broken `/sc:sc:sc:` prefix; plugin may auto-load. *[NOT RE-READ by this report]*

### `commands/sc-brainstorm.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1431** · audit 3 (Pass 1 and Pass 2) · low · `commands/sc-brainstorm.md` · FLAG: STALE. Describes the pre-rewrite brainstorm; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*
- **C-0163** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `commands/sc-brainstorm.md` · old copy of `src/superclaude/commands/brainstorm.md`; only `.dev` mentions; plugin may auto-load it. *[NOT RE-READ by this report]*

### `commands/sc-business-panel.md`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1432** · audit 3 (Pass 1 and Pass 2) · low · `commands/sc-business-panel.md` · FLAG: STALE. A test keeps a corrupted legacy copy alive; drop line 17 of the test, then retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*

### `commands/sc-cleanup.md`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1433** · audit 3 (Pass 1 and Pass 2) · low · `commands/sc-cleanup.md` · FLAG: STALE. A test keeps a corrupted legacy copy alive; drop line 41 of the test, then retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*

### `commands/sc-design.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1434** · audit 3 (Pass 1 and Pass 2) · low · `commands/sc-design.md` · FLAG: STALE. Corrupted names and older text; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*
- **C-0164** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `commands/sc-design.md` · old copy of `src/superclaude/commands/design.md`; only `.dev` mentions; plugin may auto-load it. *[NOT RE-READ by this report]*

### `commands/sc-document.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1435** · audit 3 (Pass 1 and Pass 2) · low · `commands/sc-document.md` · FLAG: STALE. Corrupted names and older text; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*
- **C-0165** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `commands/sc-document.md` · old copy of `src/superclaude/commands/document.md`; only `.dev` mentions; plugin may auto-load it. *[NOT RE-READ by this report]*

### `commands/sc-explain.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1436** · audit 3 (Pass 1 and Pass 2) · low · `commands/sc-explain.md` · FLAG: STALE. Corrupted names; find and stop whatever rewrites the root copies, then retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*
- **C-0166** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `commands/sc-explain.md` · old copy of `src/superclaude/commands/explain.md`; only `.dev` mentions; plugin may auto-load it. *[NOT RE-READ by this report]*

### `commands/sc-help.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1437** · audit 3 (Pass 1 and Pass 2) · low · `commands/sc-help.md` · FLAG: STALE. Describes commands that do not exist; retire with the root plugin set and leave the dated design note as it is. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*
- **C-0167** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `commands/sc-help.md` · old copy of `src/superclaude/commands/help.md`; one design note mentions it (`docs/designs/spec-panel-review-loop.md:38`) as not edited. *[NOT RE-READ by this report]*

### `commands/sc-implement.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1438** · audit 3 (Pass 1 and Pass 2) · low · `commands/sc-implement.md` · FLAG: STALE. Describes the pre-protocol implement command; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*
- **C-0168** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `commands/sc-implement.md` · old copy of `src/superclaude/commands/implement.md`; only `.dev` mentions; plugin may auto-load it. *[NOT RE-READ by this report]*

### `commands/sc-pm.md`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1439** · audit 3 (Pass 1 and Pass 2) · low · `commands/sc-pm.md` · FLAG: STALE. Two tests keep a corrupted legacy copy alive; drop `test_help_text_fixes.py:92` and `test_issue_worker_agents.py:968`, then retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*

### `commands/sc-recommend.md`
Audits: 1, 2, 3 · statements: 3 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict.
- **C-1108** · audit 2 (code review, plugins-docs L10) · low · `commands/sc-recommend.md:2` · Root commands, agents and skills folders are a stale third copy that a root plugin manifest still exposes. Evidence: `name: sc:recommend`. Why: All 20 root command files, all 18 root agent files that still have a source file, and skills/confidence-check/SKILL.md differ from src/superclaude. The gaps are large: commands/sc-recommend.md has 999 lines against 154 in the source, commands/sc-pm.md 591 against 112, commands/sc-reflect.md 87 against 315. .claude-plugin/plugin.json at the repository root (name 'sc', version 4.3.0) makes the repository root loadable as a plugin, so anyone who adds it gets these old commands. No Makefile target, sync step or drift list covers the root folders; only three tests pin single lines in four of the files. Fix: Delete the root agents, commands and skills folders and the root manifest, or add them to the same drift baseline as plugins/superclaude so the state is at least recorded. *[NOT RE-READ by this report; checked in the code review by: claude reviewer + independent verifier agent re-read (both)]*
- **C-1440** · audit 3 (Pass 1 and Pass 2) · low · `commands/sc-recommend.md` · FLAG: STALE. Describes commands and features that do not exist; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*
- **C-0169** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `commands/sc-recommend.md` · old copy of `src/superclaude/commands/recommend.md`; only `.dev` mentions; plugin may auto-load it. *[NOT RE-READ by this report]*

### `commands/sc-reflect.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1441** · audit 3 (Pass 1 and Pass 2) · low · `commands/sc-reflect.md` · FLAG: STALE. Describes the pre-protocol reflect command; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*
- **C-0170** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `commands/sc-reflect.md` · old copy of `src/superclaude/commands/reflect.md`; only `.dev` mentions; plugin may auto-load it. *[NOT RE-READ by this report]*

### `commands/sc-research.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1442** · audit 3 (Pass 1 and Pass 2) · low · `commands/sc-research.md` · FLAG: STALE. Corrupted names in a copy nothing installs; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*
- **C-0171** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `commands/sc-research.md` · old copy of `src/superclaude/commands/research.md`; only `.dev` mentions; plugin may auto-load it. *[NOT RE-READ by this report]*

### `commands/sc-spec-panel.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1443** · audit 3 (Pass 1 and Pass 2) · low · `commands/sc-spec-panel.md` · FLAG: STALE. A design note already calls it legacy; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*
- **C-0172** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 05)) · look at · `commands/sc-spec-panel.md` · Legacy, uninstalled root copy; only a design doc names it. `tests/skills/test_review_severity_rule.py:174` still scans the folder. *[NOT RE-READ by this report]*

### `commands/sc-task.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1444** · audit 3 (Pass 1 and Pass 2) · low · `commands/sc-task.md` · FLAG: STALE. Corrupted names and a claim about PM that the project removed elsewhere; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*
- **C-0173** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `commands/sc-task.md` · old copy of `src/superclaude/commands/task.md`; only `.dev` mentions; plugin may auto-load it. *[NOT RE-READ by this report]*

### `commands/sc-test.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1445** · audit 3 (Pass 1 and Pass 2) · low · `commands/sc-test.md` · FLAG: STALE. Corrupted names in a copy nothing installs; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*
- **C-0174** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 05)) · look at · `commands/sc-test.md` · Legacy, uninstalled root copy with no live name reference; same folder scan. Decide the whole `commands/` folder together. *[NOT RE-READ by this report]*

### `commands/sc-troubleshoot.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1446** · audit 3 (Pass 1 and Pass 2) · low · `commands/sc-troubleshoot.md` · FLAG: STALE. Describes the pre-protocol troubleshoot command; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*
- **C-0175** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `commands/sc-troubleshoot.md` · old copy of `src/superclaude/commands/troubleshoot.md`; only `.dev` mentions; plugin may auto-load it. *[NOT RE-READ by this report]*

### `commands/sc-workflow.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1447** · audit 3 (Pass 1 and Pass 2) · low · `commands/sc-workflow.md` · FLAG: STALE. Describes the old PRD-workflow command; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) *[NOT RE-READ by this report]*
- **C-0176** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 52)) · look at · `commands/sc-workflow.md` · old copy of `src/superclaude/commands/workflow.md`; only `.dev` mentions; plugin may auto-load it. *[NOT RE-READ by this report]*

### `skills/confidence-check/SKILL.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1448** · audit 3 (Pass 1 and Pass 2) · low · `skills/confidence-check/SKILL.md` · FLAG: STALE: an out-of-date third copy. Pass 1 called it "shadowed", but it may be the live skill of the root-level plugin. A developer should decide whether that root-level plugin (`.claude-plugin/plugin.json`, version 4.3.0 against package 6.5.0 at `pyproject.toml:7`) is still a supported install path. If not, retire root `skills/`, `agents/` and `commands/` together; if yes, refresh this file from the source twin. (full profile: `.claude-audit/pass2/batch-09.md`) *[NOT RE-READ by this report]*
- **C-0177** · audit 1 (.claude-audit/pass1/look-at/old-root-copies.md (batch 58)) · look at · `skills/confidence-check/SKILL.md` · old top-level copy, differs from `src/superclaude/skills/` version; not in `pyproject.toml:75-91` builds; `tests/cli/test_install_retired_files.py:89` optionally scans `skills/`. *[NOT RE-READ by this report]*

### `agents/`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1449** · audit 3 (Pass 3, Group 04: Root `agents/`, `commands/`, `skills/` against `src/superclaude/` and `plugins/superclaude/`) · note · `agents/` · **FLAG (directory-level, new): `agents/`, `commands/`, `skills/` at the repository root.** Action: retire all three in one change, together with the test lines `tests/skills/test_issue_worker_agents.py:798-800,967-968`, `tests/commands/test_help_text_fixes.py:17,41,92,93`, `tests/skills/test_review_severity_rule.py:403-406`, `tests/cli/test_install_retired_files.py:89-91`, the fallback at `src/superclaude/cli/install_skill.py:91-95`, and the comment at `tests/skills/fixtures/review_severity_sweep_edits.yaml:22`. Evidence that settles it: the owner's answer on whether the repository root is still a supported Claude Code plugin (`.claude-plugin/plugin.json`, version 4.3.0, no marketplace file, no generator). *[NOT RE-READ by this report]*

### `src/superclaude/cli/install_skill.py`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
Re-read for this report (VERIFIED): Lines 91-95 add the repository-root `skills/` folder to the search list in a source checkout.
- **C-1241** · audit 3 (Pass 3, Group 09: Installer modules, small CLI modules, configs and static data) · note · `install_skill.py:91-95` · **F4. FLAG `install_skill.py:91-95` and `:132-134`: the installer also reads the repo-root `skills/` folder in a source checkout.** This is the only loader of root `skills/` I found. Today it changes nothing, because `src/superclaude/skills/confidence-check/` is found first and the name is de-duplicated (`:149-152`). Action: drop the root-folder fallback when Group 04's root `skills/` copy is removed, in the same change. *[NOT RE-READ by this report]*
