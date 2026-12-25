**Priority:** Medium

## In plain words

Background: The skills brainstorm, validate-tests, implement, workflow, task, pm, recommend, confidence-check and cli-eval have five medium and ten low defects; the validate-tests skill describes a test suite that is not in the repository. Three audits of the code base found this; they changed no source file.

What each answer does:
- `D1-a`: retire the command and the skill together, after a reference search.
- `D1-b`: restore a small YAML suite and correct the invented counts.
- `D1-c`: leave it as it is.

Risks: if nothing is done, this stays true: `/sc:validate-tests` defaults to a folder that does not exist, and the brainstorm skill builds instructions its own parser rejects; there are workarounds. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The skills brainstorm, validate-tests, implement, workflow, task, pm, recommend, confidence-check and cli-eval have five medium and ten low defects; the validate-tests skill describes a test suite that is not in the repository. **The owner is asked to answer the 1 decision in the table below**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Medium: `/sc:validate-tests` defaults to a folder that does not exist, and the brainstorm skill builds instructions its own parser rejects; there are workarounds.

**Decisions: 1 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | The validate-tests command and skill describe a YAML test suite under `tests/sc-task/` that does not exist. What should happen? | `D1-a`: retire the command and the skill together, after a reference search. `D1-b`: restore a small YAML suite and correct the invented counts. `D1-c`: leave it as it is. | `D1-a`, because the routing guide already says the default folder is absent, and nothing was found that uses the command (Agent triage) | OPEN. N/A: no dependency |

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: No shipped command points at a folder that does not exist.
- G2: Each medium finding is fixed.
- N1: Do not redesign brainstorm (issue 1638 owns that).
- N2: Do not refactor confidence-check (issue 602).

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `tests/sc-task/` does not exist, and `src/superclaude/commands/validate-tests.md:22` names it as the default. | VERIFIED | `ls tests/sc-task; sed -n '22p' src/superclaude/commands/validate-tests.md` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: small to medium: 15 code review findings (5 medium) and 5 cleanup items; about 1 day. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Answer D1 and apply it to `src/superclaude/skills/sc-validate-tests-protocol/` and `src/superclaude/commands/validate-tests.md` (the command file is listed in the agents-and-commands sub-issue; change it here only for D1).
  - Step 2: Fix the three brainstorm findings (`sc-brainstorm-protocol/SKILL.md:232, 240`, `refs/agent-spec-builder.md:126`).
  - Step 3: Fix `sc-implement-protocol/scripts/unattended_repo*.py:199`.
  - Step 4: Fix the low findings; run `make sync-dev`.

## Test plan

- Run before and after the change: `uv run pytest tests/skills tests/commands -q`.
- Run before and after the change: `make sync-dev && make verify-sync`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/skills/sc-brainstorm-protocol/**`, `sc-validate-tests-protocol/**`, `sc-implement-protocol/**`, `sc-workflow-protocol/**`, `sc-task-protocol/**`, `sc-pm-protocol/**`, `sc-recommend/**`, `confidence-check/**`, `sc-cli-eval-protocol/**` (all under `src/superclaude/skills/`), `src/superclaude/commands/validate-tests.md`, the tests that pin these texts; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/19-skills-planning-family.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/19-skills-planning-family.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #1638 open (brainstorm refactor); #602 open (confidence-check); #1665 open (one sentence in the workflow skill); #1697 open (remove the command files).

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/skills tests/commands -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] Tests, lint and sync pass: `uv run pytest tests/skills tests/commands -q`, `make sync-dev && make verify-sync`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. Your first output is a recommendation to the owner (`ironbelly`) on the open decisions, in plain English, with evidence from the facts and findings here. Change no file until the owner answers in chat. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `ls tests/sc-task; sed -n '22p' src/superclaude/commands/validate-tests.md`: must still show fact F1.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not redesign brainstorm (issue 1638 owns that). Do not refactor confidence-check (issue 602).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** All code review findings here.

## Findings

23 statements about 15 files or subjects (audit 1, the cleanup audit of 2026-12-23: 0; audit 2, the code review of 2026-12-25: 18; audit 3, the three-pass cleanup audit of 2026-12-25: 5). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/19-skills-planning-family.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/19-skills-planning-family.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md` (strongest grade: high; the audits name the same fault: the skill describes a test suite that is not in the repository)
  - Re-read (VERIFIED): `tests/sc-task/` does not exist. The seven YAML files and `config/tier-keywords.yaml` were not searched for one by one.
  - C-1262 · audit 3 · high · FLAG - BROKEN REFS - it describes inputs that do not exist: (1) default folder `tests/sc-task/` (lines 24, 47, 311): glob `tests/sc-task/**` returns 0 files; (2) the seven YAML files of lines 58-64: none exist anywhere under `tests/`; (3) ... [VERIFIED]
  - C-0898 · audit 2 · medium · `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md:47` · The validate-tests skill reads test files from a folder that does not exist in the repository or in any install Evidence: `| '--all' | Run all test files in 'tests/sc-task/' |` [NOT RE-READ]
  - C-0961 · audit 2 · low · `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md:52` · The validate-tests skill offers a flag that saves a report but has no tool that can write a file Evidence: `| '--report [path]' | Save detailed report to file |` [NOT RE-READ]
- `src/superclaude/skills/confidence-check/__init__.py` (strongest grade: medium; only audit 3 names this file)
  - C-1223 · audit 3 · medium · FLAG - STRUCTURAL ISSUE - dead package marker that is also shipped into users' skill folders. Action: remove it (and the plugin copy) together with the other seven markers in this batch in one change, editing the file lists. Evidence that would settle KEEP: ... [NOT RE-READ]
- `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md` (strongest grade: medium; only audit 2 names this file)
  - C-0890 · audit 2 · medium · `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:232` · Brainstorm builds single-quoted instructions that the adversarial parser rejects Evidence: `- Wrap each instruction in single-quoted strings` [NOT RE-READ]
  - C-0891 · audit 2 · medium · `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:240` · Token budget numbers differ tenfold between the skill and its ref, and the skill's numbers always stop a deep run Evidence: `- depth_multiplier: quick=80K, standard=150K, deep=350K per proposal` [NOT RE-READ]
  - C-0937 · audit 2 · low · `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:201` · Enrichment token cap is 30000 in the skill and 3000 in its ref Evidence: `3. **Token budget for enrichment**: ~30000 tokens total cap. Priority order if ...` [NOT RE-READ]
- `src/superclaude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md` (strongest grade: medium; only audit 2 names this file)
  - C-0892 · audit 2 · medium · `src/superclaude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md:126` · Agent-spec validation splits on commas, but the built-in instruction templates contain commas Evidence: `1. **Split on ','**: count of agents == expected proposal count` [NOT RE-READ]
  - C-0938 · audit 2 · low · `src/superclaude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md:27` · Persona availability check looks for agent files that do not exist for any default persona Evidence: `**Persona availability**: Verify each selected persona has a corresponding agent file ...` [NOT RE-READ]
- `src/superclaude/skills/sc-cli-eval-protocol/__init__.py` (strongest grade: medium; only audit 3 names this file)
  - C-1226 · audit 3 · medium · FLAG - STRUCTURAL ISSUE - dead package marker. Action: remove with the batch of markers. (full profile: `.claude-audit/pass2/batch-14.md`) [NOT RE-READ]
- `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` (strongest grade: medium; only audit 2 names this file)
  - C-0719 · audit 2 · medium · `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:199` · Flags written after the source path are read only while that file exists, so a waived managed run cannot write its final contract after the archive move Evidence: `if source and os.path.isfile(source[0][0]):` [NOT RE-READ]
  - C-0796 · audit 2 · low · `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:1185` · The write step creates the report directory without applying the check-dir rules Evidence: `os.makedirs(a.report_dir, exist_ok=True)` [NOT RE-READ]
- `src/superclaude/skills/sc-task-protocol/__init__.py` (strongest grade: medium; only audit 3 names this file)
  - C-1229 · audit 3 · medium · FLAG - STRUCTURAL ISSUE - dead package marker. Action: remove with the batch of markers. (full profile: `.claude-audit/pass2/batch-14.md`) [NOT RE-READ]
- `src/superclaude/skills/sc-validate-tests-protocol/__init__.py` (strongest grade: medium; only audit 3 names this file)
  - C-1230 · audit 3 · medium · FLAG - STRUCTURAL ISSUE - dead package marker. Action: remove with the batch of markers. (full profile: `.claude-audit/pass2/batch-14.md`) [NOT RE-READ]
- `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` (strongest grade: low; only audit 2 names this file)
  - C-0995 · audit 2 · low · Coordinator skill tells the session to run waves whose commands do not exist yet [NOT RE-READ]
- `src/superclaude/skills/sc-coordinator-protocol/refs/chain.md` (strongest grade: low; only audit 2 names this file)
  - C-0993 · audit 2 · low · Coordinator refs name a CLI group that does not exist yet [NOT RE-READ]
- `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py` (strongest grade: low; only audit 2 names this file)
  - C-0795 · audit 2 · low · `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:511` · A marker left without its owner file can never be cleared by --clear-marker Evidence: `(loc.todo / MARKER / "owner").write_text(token + "\n", encoding="utf-8")` [NOT RE-READ]
- `src/superclaude/skills/sc-pm-protocol/SKILL.md` (strongest grade: low; only audit 2 names this file)
  - C-0942 · audit 2 · low · `src/superclaude/skills/sc-pm-protocol/SKILL.md:98` · The project manager skill tells the agent to load an MCP server named magic that the installer does not know Evidence: `- Design: [magic] → Architecture planning` [NOT RE-READ]
  - C-0996 · audit 2 · low · Several skills name tools that are missing from their own allowed-tools line [NOT RE-READ]
- `src/superclaude/skills/sc-recommend/SKILL.md` (strongest grade: low; only audit 2 names this file)
  - C-0944 · audit 2 · low · `src/superclaude/skills/sc-recommend/SKILL.md:52` · The recommend skill says the routing guide has six levels, but the guide has three Evidence: `- **Level table:** the text between '<!-- level-table:v1 -->' and '<!-- /level-table' ...` [NOT RE-READ]
  - C-0945 · audit 2 · low · `src/superclaude/skills/sc-recommend/SKILL.md:76` · The recommend skill reads Python package source through a src/superclaude path instead of the CLI Evidence: `1. **Classify (ONE Haiku subagent).** Spawn exactly **one** 'model: haiku' subagent ...` [NOT RE-READ]
- `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (strongest grade: low; only audit 2 names this file)
  - C-0845 · audit 2 · low · `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:4` · remediate.py header says every subcommand but route takes --root; mark and complexity do not Evidence: `Subcommands (all but ''route'' take ''--root <checkout>''; failures print` [NOT RE-READ]
- `src/superclaude/skills/confidence-check/SKILL.md` (strongest grade: nit; only audit 2 names this file)
  - C-0980 · audit 2 · nit · `src/superclaude/skills/confidence-check/SKILL.md:2` · Skill name in frontmatter is a display title, not the folder name Evidence: `name: Confidence Check` [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
