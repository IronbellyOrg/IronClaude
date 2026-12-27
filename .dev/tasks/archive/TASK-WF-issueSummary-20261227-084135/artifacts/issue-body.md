**Priority:** Medium

## In plain words

Background: The repository root still holds `agents/`, `commands/` and `skills/` from before the code moved to `src/superclaude/`. Three of the agents there are ones the installer removes from users' machines. The only reader is a fallback at `src/superclaude/cli/install_skill.py:91-95`. Three audits of the code base found this; they changed no source file.

What each answer does:
- `D1-a`: no: retire the three folders in one change, with the fallback and the test lines that name them.
- `D1-b`: yes: regenerate them from `src/superclaude/` and add a test that compares them.
- `D1-c`: leave them as they are.

Risks: if nothing is done, this stays true: 43 files in the old top-level `agents/`, `commands/` and `skills/` folders are a stale third copy that only one installer fallback reads; nothing is broken. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The repository root still holds `agents/`, `commands/` and `skills/` from before the code moved to `src/superclaude/`. Three of the agents there are ones the installer removes from users' machines. The only reader is a fallback at `src/superclaude/cli/install_skill.py:91-95`. **The owner is asked to answer the 1 decision in the table below**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Medium: 43 files in the old top-level `agents/`, `commands/` and `skills/` folders are a stale third copy that only one installer fallback reads; nothing is broken.

**Decisions: 1 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Is the repository root still meant to load as a Claude Code plugin (`.claude-plugin/plugin.json`, version 4.3.0)? | `D1-a`: no: retire the three folders in one change, with the fallback and the test lines that name them. `D1-b`: yes: regenerate them from `src/superclaude/` and add a test that compares them. `D1-c`: leave them as they are. | `D1-a`, because the copies hold nothing the source lacks, apart from three agents the project removed on purpose (Agent triage) | OPEN. N/A: no dependency |

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: One copy of every agent, command and skill in the repository (plus the plugin copy, if that one stays).
- N1: Do not touch `plugins/superclaude/` here.
- N2: Do not change `src/superclaude/` content.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `src/superclaude/cli/install_skill.py:91-95` adds the root `skills/` folder in a source checkout. | VERIFIED | `sed -n '89,96p' src/superclaude/cli/install_skill.py` |
| F2 | `skills/confidence-check/confidence.ts` is byte-identical to the plugin copy. | VERIFIED | `sha256sum skills/confidence-check/confidence.ts plugins/superclaude/skills/confidence-check/confidence.ts` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: medium: remove three folders with the test lines that name them and one installer fallback; about half a day after the decision. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: The owner answers D1.
  - Step 2: Search for references to the three root folders (`git grep -n -E '(^|[^/a-z_])(agents|commands|skills)/sc-' -- . ':!.dev'` and the test lines `tests/skills/test_issue_worker_agents.py:798-800`).
  - Step 3: Remove the folders, the fallback at `install_skill.py:91-95, 132-134`, the test lines and `.claude-plugin/` if D1 says so.
  - Step 4: Run the full suite.

## Test plan

- Run before and after the change: `uv run pytest -q`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `agents/**`, `commands/**`, `skills/**` (the three root folders), `.claude-plugin/**`, `src/superclaude/cli/install_skill.py` (the fallback only), the test lines that name the root folders; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/25-root-copies.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/25-root-copies.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). The plugin sub-issue (same question for the second copy); the installer sub-issue shares `install_skill.py`.

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] `ls agents commands skills` fails, or a test compares each root file with its source.
- [ ] Tests, lint and sync pass: `uv run pytest -q`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. Your first output is a recommendation to the owner (`ironbelly`) on the open decisions, in plain English, with evidence from the facts and findings here. Change no file until the owner answers in chat. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `sed -n '89,96p' src/superclaude/cli/install_skill.py`: must still show fact F1.
3. `sha256sum skills/confidence-check/confidence.ts plugins/superclaude/skills/confidence-check/confidence.ts`: must still show fact F2.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not touch `plugins/superclaude/` here. Do not change `src/superclaude/` content.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** Whether Claude Code loads the root folders through `.claude-plugin/plugin.json` on someone's machine.

## Findings

89 statements about 45 files or subjects (audit 1, the cleanup audit of 2026-12-23: 40; audit 2, the code review of 2026-12-25: 3; audit 3, the three-pass cleanup audit of 2026-12-25: 46). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/25-root-copies.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/25-root-copies.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `agents/sc-socratic-mentor.md` (strongest grade: high; audits 1 and 3 agree (both ask for a look))
  - Re-read (VERIFIED): Lines 157 and 266-268 name `/sc:socratic-clean-code`, `/sc:socratic-patterns` and `/sc:socratic`; `src/superclaude/commands/` has no socratic command.
  - C-1407 · audit 3 · high · FLAG: STALE (duplicate) + BROKEN REFS: an out-of-date copy that names three commands that do not exist. Action: delete with the other root agent copies after the S4 confirmation. Separate follow-up, outside this file: the same three dead command names in the ... [VERIFIED]
  - C-0157 · audit 1 · look at · old copy of `src/superclaude/agents/socratic-mentor.md`; no live references; plugin may auto-load it. [NOT RE-READ]
- `skills/confidence-check/confidence.ts` (strongest grade: merge candidate; audit 1 found an identical copy of this file; audit 3 raises another point about it; no conflict)
  - Re-read (VERIFIED): Byte-identical to `plugins/superclaude/skills/confidence-check/confidence.ts`.
  - C-0010 · audit 1 · merge candidate · `plugins/superclaude/skills/confidence-check/confidence.ts` · byte-identical: plugins/superclaude/skills/confidence-check/confidence.ts = skills/confidence-check/confidence.ts [VERIFIED]
  - C-0178 · audit 1 · look at · old top-level copy; installer searches the packaged copy first (`src/superclaude/cli/install_skill.py:89-95`), so this is only a fallback. [NOT RE-READ]
  - C-1450 · audit 3 · note · **FLAG (new): `skills/confidence-check/confidence.ts`.** Byte-identical to the plugin copy, 93% of the source copy, read by nothing. Retire with the folder. [NOT RE-READ]
- `commands/sc-agent.md` (strongest grade: medium; audits 1 and 3 agree (both ask for a look))
  - C-1408 · audit 3 · medium · FLAG: STRUCTURAL ISSUE. Invalid frontmatter and a wrong command name; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
  - C-0161 · audit 1 · look at · old copy of `src/superclaude/commands/agent.md`; no live references; root plugin may auto-load it. [NOT RE-READ]
- `agents/sc-README.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-1106 · audit 2 · low · `agents/sc-README.md:16` · Root agents and commands READMEs tell editors to edit the plugin copy first Evidence: `1. Edit files in 'plugins/superclaude/agents/'` [NOT RE-READ]
  - C-1409 · audit 3 · low · FLAG: STALE: every instruction in it is false. False claims: lines 7-9 list files named `deep-research.md`, `repo-index.md`, `self-review.md`, but the folder holds `sc-`-prefixed names and 20 agents, not 3; lines 13-18 say edit `plugins/superclaude/agents/` ... [NOT RE-READ]
  - C-0140 · audit 1 · look at · Lists only three agents and describes outdated copy steps; no references found outside `.dev/`. [NOT RE-READ]
- `agents/sc-backend-architect.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1410 · audit 3 · low · FLAG: STALE (duplicate): an out-of-date copy that no installer ships. Action: delete with the other root agent copies after the owner confirms the root `.claude-plugin/plugin.json` plugin surface is retired. Not a DELETE here because S4 is a loading ... [NOT RE-READ]
  - C-0141 · audit 1 · look at · Old root copy; newer version in `src/superclaude/agents/`. The repo-root plugin manifest may auto-load it. [NOT RE-READ]
- `agents/sc-business-panel-experts.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-1107 · audit 2 · low · `agents/sc-business-panel-experts.md:2` · Three root agent files have no source file any more Evidence: `name: sc-business-panel-experts` [NOT RE-READ]
  - C-1411 · audit 3 · low · FLAG: STALE: a leftover copy of an agent the project removed. This is the strongest delete candidate among the agent files. Action: delete; the only thing to confirm first is that nobody loads the repository root as a plugin (S4). (full profile: ... [NOT RE-READ]
  - C-0142 · audit 1 · look at · Agent removed from product (CHANGELOG.md:355); leftover root copy, possibly auto-loaded by the root plugin manifest. [NOT RE-READ]
  - C-1245 · audit 3 · note · **F8. FLAG root `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md`: three agents the installer actively removes from users' machines** (`install_retired_data.py:32,33,36`) still sit in the root `agents/` ... [NOT RE-READ]
- `agents/sc-deep-research-agent.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1412 · audit 3 · low · FLAG: STALE (duplicate): 87 lines behind the source and without its tool limits. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) [NOT RE-READ]
  - C-0143 · audit 1 · look at · Old root copy; same-named source agent exists. Possibly auto-loaded through `.claude-plugin/plugin.json`. [NOT RE-READ]
- `agents/sc-deep-research.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1413 · audit 3 · low · FLAG: STALE (duplicate): a third of the source's length and without its tool limits. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) [NOT RE-READ]
  - C-0144 · audit 1 · look at · Old root copy; same-named source agent exists. Possibly auto-loaded through `.claude-plugin/plugin.json`. [NOT RE-READ]
- `agents/sc-devops-architect.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1414 · audit 3 · low · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) [NOT RE-READ]
  - C-0145 · audit 1 · look at · Old root copy; same-named source agent exists. Possibly auto-loaded through `.claude-plugin/plugin.json`. [NOT RE-READ]
- `agents/sc-frontend-architect.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1415 · audit 3 · low · FLAG: STALE: a leftover copy of a removed agent. Action: delete, after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) [NOT RE-READ]
  - C-0146 · audit 1 · look at · Agent removed from product (CHANGELOG.md:356); leftover root copy, possibly auto-loaded by the root plugin manifest. [NOT RE-READ]
- `agents/sc-learning-guide.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1416 · audit 3 · low · FLAG: STALE: a leftover copy of a removed agent. Action: delete, after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) [NOT RE-READ]
  - C-0147 · audit 1 · look at · Agent removed from product (CHANGELOG.md:357); leftover root copy, possibly auto-loaded by the root plugin manifest. [NOT RE-READ]
- `agents/sc-performance-engineer.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1417 · audit 3 · low · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) [NOT RE-READ]
  - C-0148 · audit 1 · look at · Old root copy; same-named source agent exists. Possibly auto-loaded through `.claude-plugin/plugin.json`. [NOT RE-READ]
- `agents/sc-pm-agent.md` (strongest grade: low; only audit 3 names this file)
  - C-1418 · audit 3 · low · FLAG: STALE (duplicate): an unshipped copy that tests force maintainers to keep editing. Action: when root `agents/` is removed, in the same change drop `"agents/sc-pm-agent.md"` from `tests/commands/test_help_text_fixes.py:93`, from the expected list at ... [NOT RE-READ]
- `agents/sc-python-expert.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1419 · audit 3 · low · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) [NOT RE-READ]
  - C-0149 · audit 1 · look at · Old root copy; same-named source agent exists. Possibly auto-loaded through `.claude-plugin/plugin.json`. [NOT RE-READ]
- `agents/sc-quality-engineer.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1420 · audit 3 · low · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) [NOT RE-READ]
  - C-0150 · audit 1 · look at · Old root copy; same-named source agent exists. Possibly auto-loaded through `.claude-plugin/plugin.json`. [NOT RE-READ]
- `agents/sc-refactoring-expert.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1421 · audit 3 · low · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) [NOT RE-READ]
  - C-0151 · audit 1 · look at · old copy of `src/superclaude/agents/refactoring-expert.md`; no live references, but root `.claude-plugin/plugin.json` may auto-load it. [NOT RE-READ]
- `agents/sc-repo-index.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1422 · audit 3 · low · FLAG: STALE (duplicate): an unshipped copy of an agent whose stated job has no tool behind it. Action: delete with the other root agent copies after the S4 confirmation. Separate follow-up, outside this file: the source agent ... [NOT RE-READ]
  - C-0152 · audit 1 · look at · old copy of `src/superclaude/agents/repo-index.md`; only `.dev` mentions; plugin may auto-load it. [NOT RE-READ]
- `agents/sc-requirements-analyst.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1423 · audit 3 · low · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) [NOT RE-READ]
  - C-0153 · audit 1 · look at · old copy of `src/superclaude/agents/requirements-analyst.md`; no live references; plugin may auto-load it. [NOT RE-READ]
- `agents/sc-root-cause-analyst.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1424 · audit 3 · low · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) [NOT RE-READ]
  - C-0154 · audit 1 · look at · old copy of `src/superclaude/agents/root-cause-analyst.md`; no live references; plugin may auto-load it. [NOT RE-READ]
- `agents/sc-security-engineer.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1425 · audit 3 · low · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) [NOT RE-READ]
  - C-0155 · audit 1 · look at · old copy of `src/superclaude/agents/security-engineer.md`; no live references; plugin may auto-load it. [NOT RE-READ]
- `agents/sc-self-review.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1426 · audit 3 · low · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) [NOT RE-READ]
  - C-0156 · audit 1 · look at · old copy of `src/superclaude/agents/self-review.md`; only `.dev` mentions; plugin may auto-load it. [NOT RE-READ]
- `agents/sc-system-architect.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1427 · audit 3 · low · FLAG: STALE (duplicate): an out-of-date copy no installer ships. Action: delete with the other root agent copies after the S4 confirmation. (full profile: `.claude-audit/pass2/batch-01.md`) [NOT RE-READ]
  - C-0158 · audit 1 · look at · old copy of `src/superclaude/agents/system-architect.md`; no live references; plugin may auto-load it. [NOT RE-READ]
- `agents/sc-technical-writer.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1428 · audit 3 · low · FLAG: STALE. Retire with the root plugin set after the S4 check; no test edit is needed for this file. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
  - C-0159 · audit 1 · look at · old copy of `src/superclaude/agents/technical-writer.md`; no live references; plugin may auto-load it. [NOT RE-READ]
- `commands/sc-README.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1429 · audit 3 · low · FLAG: STALE. The doc describes things that are not true; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
  - C-0160 · audit 1 · look at · outdated folder readme (says to edit `plugins/` first); only `.dev` mentions. [NOT RE-READ]
- `commands/sc-analyze.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1430 · audit 3 · low · FLAG: STALE. Corrupted command names and older text than the source; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
  - C-0162 · audit 1 · look at · old copy of `src/superclaude/commands/analyze.md`; heading has broken `/sc:sc:sc:` prefix; plugin may auto-load. [NOT RE-READ]
- `commands/sc-brainstorm.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1431 · audit 3 · low · FLAG: STALE. Describes the pre-rewrite brainstorm; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
  - C-0163 · audit 1 · look at · old copy of `src/superclaude/commands/brainstorm.md`; only `.dev` mentions; plugin may auto-load it. [NOT RE-READ]
- `commands/sc-business-panel.md` (strongest grade: low; only audit 3 names this file)
  - C-1432 · audit 3 · low · FLAG: STALE. A test keeps a corrupted legacy copy alive; drop line 17 of the test, then retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
- `commands/sc-cleanup.md` (strongest grade: low; only audit 3 names this file)
  - C-1433 · audit 3 · low · FLAG: STALE. A test keeps a corrupted legacy copy alive; drop line 41 of the test, then retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
- `commands/sc-design.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1434 · audit 3 · low · FLAG: STALE. Corrupted names and older text; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
  - C-0164 · audit 1 · look at · old copy of `src/superclaude/commands/design.md`; only `.dev` mentions; plugin may auto-load it. [NOT RE-READ]
- `commands/sc-document.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1435 · audit 3 · low · FLAG: STALE. Corrupted names and older text; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
  - C-0165 · audit 1 · look at · old copy of `src/superclaude/commands/document.md`; only `.dev` mentions; plugin may auto-load it. [NOT RE-READ]
- `commands/sc-explain.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1436 · audit 3 · low · FLAG: STALE. Corrupted names; find and stop whatever rewrites the root copies, then retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
  - C-0166 · audit 1 · look at · old copy of `src/superclaude/commands/explain.md`; only `.dev` mentions; plugin may auto-load it. [NOT RE-READ]
- `commands/sc-help.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1437 · audit 3 · low · FLAG: STALE. Describes commands that do not exist; retire with the root plugin set and leave the dated design note as it is. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
  - C-0167 · audit 1 · look at · old copy of `src/superclaude/commands/help.md`; one design note mentions it (`docs/designs/spec-panel-review-loop.md:38`) as not edited. [NOT RE-READ]
- `commands/sc-implement.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1438 · audit 3 · low · FLAG: STALE. Describes the pre-protocol implement command; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
  - C-0168 · audit 1 · look at · old copy of `src/superclaude/commands/implement.md`; only `.dev` mentions; plugin may auto-load it. [NOT RE-READ]
- `commands/sc-pm.md` (strongest grade: low; only audit 3 names this file)
  - C-1439 · audit 3 · low · FLAG: STALE. Two tests keep a corrupted legacy copy alive; drop `test_help_text_fixes.py:92` and `test_issue_worker_agents.py:968`, then retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
- `commands/sc-recommend.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-1108 · audit 2 · low · `commands/sc-recommend.md:2` · Root commands, agents and skills folders are a stale third copy that a root plugin manifest still exposes Evidence: `name: sc:recommend` [NOT RE-READ]
  - C-1440 · audit 3 · low · FLAG: STALE. Describes commands and features that do not exist; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
  - C-0169 · audit 1 · look at · old copy of `src/superclaude/commands/recommend.md`; only `.dev` mentions; plugin may auto-load it. [NOT RE-READ]
- `commands/sc-reflect.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1441 · audit 3 · low · FLAG: STALE. Describes the pre-protocol reflect command; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
  - C-0170 · audit 1 · look at · old copy of `src/superclaude/commands/reflect.md`; only `.dev` mentions; plugin may auto-load it. [NOT RE-READ]
- `commands/sc-research.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1442 · audit 3 · low · FLAG: STALE. Corrupted names in a copy nothing installs; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
  - C-0171 · audit 1 · look at · old copy of `src/superclaude/commands/research.md`; only `.dev` mentions; plugin may auto-load it. [NOT RE-READ]
- `commands/sc-spec-panel.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1443 · audit 3 · low · FLAG: STALE. A design note already calls it legacy; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
  - C-0172 · audit 1 · look at · Legacy, uninstalled root copy; only a design doc names it. `tests/skills/test_review_severity_rule.py:174` still scans the folder. [NOT RE-READ]
- `commands/sc-task.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1444 · audit 3 · low · FLAG: STALE. Corrupted names and a claim about PM that the project removed elsewhere; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
  - C-0173 · audit 1 · look at · old copy of `src/superclaude/commands/task.md`; only `.dev` mentions; plugin may auto-load it. [NOT RE-READ]
- `commands/sc-test.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1445 · audit 3 · low · FLAG: STALE. Corrupted names in a copy nothing installs; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
  - C-0174 · audit 1 · look at · Legacy, uninstalled root copy with no live name reference; same folder scan. Decide the whole `commands/` folder together. [NOT RE-READ]
- `commands/sc-troubleshoot.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1446 · audit 3 · low · FLAG: STALE. Describes the pre-protocol troubleshoot command; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
  - C-0175 · audit 1 · look at · old copy of `src/superclaude/commands/troubleshoot.md`; only `.dev` mentions; plugin may auto-load it. [NOT RE-READ]
- `commands/sc-workflow.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1447 · audit 3 · low · FLAG: STALE. Describes the old PRD-workflow command; retire with the root plugin set. (full profile: `.claude-audit/pass2/batch-02.md`) [NOT RE-READ]
  - C-0176 · audit 1 · look at · old copy of `src/superclaude/commands/workflow.md`; only `.dev` mentions; plugin may auto-load it. [NOT RE-READ]
- `skills/confidence-check/SKILL.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1448 · audit 3 · low · FLAG: STALE: an out-of-date third copy. Pass 1 called it "shadowed", but it may be the live skill of the root-level plugin. A developer should decide whether that root-level plugin (`.claude-plugin/plugin.json`, version 4.3.0 against package 6.5.0 at ... [NOT RE-READ]
  - C-0177 · audit 1 · look at · old top-level copy, differs from `src/superclaude/skills/` version; not in `pyproject.toml:75-91` builds; `tests/cli/test_install_retired_files.py:89` optionally scans `skills/`. [NOT RE-READ]
- `agents/` (strongest grade: note; only audit 3 names this file)
  - C-1449 · audit 3 · note · **FLAG (directory-level, new): `agents/`, `commands/`, `skills/` at the repository root.** Action: retire all three in one change, together with the test lines `tests/skills/test_issue_worker_agents.py:798-800,967-968`, ... [NOT RE-READ]
- `src/superclaude/cli/install_skill.py` (strongest grade: note; only audit 3 names this file)
  - Re-read (VERIFIED): Lines 91-95 add the repository-root `skills/` folder to the search list in a source checkout.
  - C-1241 · audit 3 · note · `install_skill.py:91-95` · **F4. FLAG `install_skill.py:91-95` and `:132-134`: the installer also reads the repo-root `skills/` folder in a source checkout.** This is the only loader of root `skills/` I found. Today it changes nothing, because `src/superclaude/skills/confidence-check/` ... [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->

