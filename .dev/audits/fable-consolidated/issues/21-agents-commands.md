**Priority:** High

## In plain words

Background: Agent and command files contradict what they need: review agents with all prompts bypassed, audit agents without a write tool, two agents that point at a skill that is not in the source, and one command that is a 93% copy of another. Three audits of the code base found this; they changed no source file.

What each answer does:
- `D1-a`: remove it and cut their tools to what a reviewer needs.
- `D1-b`: keep it and remove the web tools, so fetched text cannot steer an agent that can run commands.
- `D1-c`: leave it as it is.
- `D2-a`: yes: fold the difference into `spec-panel.md` and remove the copy after a reference search.
- `D2-b`: no: keep it, but cut it down to its differences.
- `D2-c`: leave it as it is.

Risks: if nothing is done, this stays true: two review agents run with every permission prompt switched off while they hold shell, write and web tools, and two audit agents cannot write the reports they must write. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** Agent and command files contradict what they need: review agents with all prompts bypassed, audit agents without a write tool, two agents that point at a skill that is not in the source, and one command that is a 93% copy of another. **The owner is asked to answer the 2 decisions in the table below**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** High: two review agents run with every permission prompt switched off while they hold shell, write and web tools, and two audit agents cannot write the reports they must write.

**Decisions: 2 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Should the review agents `rf-qa` and `rf-qa-qualitative` keep `permissionMode: bypassPermissions`? | `D1-a`: remove it and cut their tools to what a reviewer needs. `D1-b`: keep it and remove the web tools, so fetched text cannot steer an agent that can run commands. `D1-c`: leave it as it is. | `D1-a`, because a reviewer of documents needs no unprompted shell (Agent triage) | OPEN. N/A: no dependency |
| D2 | `spec-panel-stoprule.md` is a 93% copy of `spec-panel.md`. Has the stop-rule experiment ended? | `D2-a`: yes: fold the difference into `spec-panel.md` and remove the copy after a reference search. `D2-b`: no: keep it, but cut it down to its differences. `D2-c`: leave it as it is. | `D2-c`, because only the owner knows the state of the experiment (Unverified) | OPEN. N/A: no dependency |

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: No agent holds more permission than its task needs.
- G2: No agent or command points at a skill, command or flag that does not exist.
- N1: Do not fix the checkout-only template path here: open issue 1037 owns it.
- N2: Do not remove command files wholesale (issue 1697 is that proposal).

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `src/superclaude/agents/rf-qa-qualitative.md:4` sets `permissionMode: bypassPermissions`. | VERIFIED | `sed -n '1,12p' src/superclaude/agents/rf-qa-qualitative.md` |
| F2 | `src/superclaude/agents/rf-qa.md:83` and `rf-qa-qualitative.md:84` name `skills/task-builder/SKILL.md`; the source has no such skill. | VERIFIED | `grep -n -o 'skills/task-builder[^ `)]*' src/superclaude/agents/rf-qa.md src/superclaude/agents/rf-qa-qualitative.md; ls src/superclaude/skills/task-builder` |
| F3 | Measured line similarity of the two spec-panel commands: 93%. | VERIFIED | `diff <(cat src/superclaude/commands/spec-panel.md) src/superclaude/commands/spec-panel-stoprule.md \| grep -c '^[<>]'` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: medium: 22 code review findings (1 high, 7 medium) and 13 cleanup items; about 1 to 2 days. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Answer D1 and edit the two agent files.
  - Step 2: Give `audit-scanner`, `audit-analyzer` and the other audit agents a way to write their report, or change the skill so the caller writes it (`agents/audit-scanner.md:4`, `audit-consolidator.md:7`).
  - Step 3: Remove or replace the `task-builder` reference in the two rf-qa agents; fix `commands/closeout.md:98`, `commands/task.md:56`, `commands/agent.md:12` and `/sc:code-to-spec` in the spec-panel examples.
  - Step 4: Add an approval step to `agents/pm-agent.md:380`.
  - Step 5: Merge `agents/deep-research.md` into `deep-research-agent.md` only after reading both in full (measured similarity 27%).
  - Step 6: Fix the low findings; run `make sync-dev`.

## Test plan

- Run before and after the change: `uv run pytest tests/agents tests/commands tests/skills -q`.
- Run before and after the change: `make sync-dev && make verify-sync`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/agents/**`, `src/superclaude/commands/**`, the tests under `tests/agents/`, `tests/commands/` and `tests/skills/` that pin these files; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/21-agents-commands.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/21-agents-commands.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #1037 open (the checkout-only template path of both spec-panel commands); #1697 open (remove the command files); #1716 open (model names in agent files); #1115 open (spec-panel and reflect).

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/agents tests/commands tests/skills -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] `grep -rn 'bypassPermissions' src/superclaude/agents` lists only agents the pull request names with a reason.
- [ ] Tests, lint and sync pass: `uv run pytest tests/agents tests/commands tests/skills -q`, `make sync-dev && make verify-sync`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. Your first output is a recommendation to the owner (`ironbelly`) on the open decisions, in plain English, with evidence from the facts and findings here. Change no file until the owner answers in chat. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `sed -n '1,12p' src/superclaude/agents/rf-qa-qualitative.md`: must still show fact F1.
3. `grep -n -o 'skills/task-builder[^ `)]*' src/superclaude/agents/rf-qa.md src/superclaude/agents/rf-qa-qualitative.md; ls src/superclaude/skills/task-builder`: must still show fact F2.
4. `diff <(cat src/superclaude/commands/spec-panel.md) src/superclaude/commands/spec-panel-stoprule.md | grep -c '^[<>]'`: must still show fact F3.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not fix the checkout-only template path here: open issue 1037 owns it. Do not remove command files wholesale (issue 1697 is that proposal).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** The medium and low findings; whether a `task-builder` skill from another source is meant to exist on users' machines.

## Findings

38 statements about 22 files or subjects (audit 1, the cleanup audit of 2026-12-23: 0; audit 2, the code review of 2026-12-25: 25; audit 3, the three-pass cleanup audit of 2026-12-25: 13). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/21-agents-commands.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/21-agents-commands.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/agents/rf-qa-qualitative.md` (strongest grade: high; the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): Line 84 names `skills/task-builder/SKILL.md`; `src/superclaude/skills/task-builder` does not exist.
  - C-0874 · audit 2 · high · `src/superclaude/agents/rf-qa-qualitative.md:4` · Qualitative QA agent runs with every permission prompt bypassed while it holds Bash, Write and web fetch tools Evidence: `permissionMode: bypassPermissions` [VERIFIED]
  - C-1357 · audit 3 · broken reference · `src/superclaude/agents/rf-qa-qualitative.md:84` · `src/superclaude/agents/rf-qa-qualitative.md:84` -> `~/.claude/skills/task-builder/SKILL.md` (same) [NOT RE-READ]
  - C-0902 · audit 2 · low · `src/superclaude/agents/rf-qa-qualitative.md:1041` · Qualitative QA agent cites its own lines 766-775 for a block that sits at line 966 Evidence: `(rf-qa-qualitative.md:766-775 Prohibited Behaviors block) exists to` [NOT RE-READ]
  - C-1349 · audit 3 · note · FLAG: `src/superclaude/agents/rf-qa-qualitative.md`. Line 84, same problem. [NOT RE-READ]
- `src/superclaude/commands/validate-tests.md` (strongest grade: high; the audits name the same fault: the default folder `tests/sc-task/` does not exist)
  - Re-read (VERIFIED): Line 22 names the default folder `tests/sc-task/`, which does not exist.
  - C-1260 · audit 3 · high · FLAG: BROKEN REFS: the command describes things that do not exist. Claims checked: (1) default target `tests/sc-task/` (line 22): FALSE, glob `tests/sc-task/**` returns 0 files, and `HOW-WE-WORK.md:241` says so too; (2) example file ... [VERIFIED]
  - C-0882 · audit 2 · medium · `src/superclaude/commands/validate-tests.md:22` · validate-tests defaults to a tests/sc-task folder that does not exist Evidence: `- 'target': Test file or directory (default: 'tests/sc-task/')` [NOT RE-READ]
  - C-0985 · audit 2 · low · Relative or checkout-only paths in installed primitives [NOT RE-READ]
- `src/superclaude/agents/audit-consolidator.md` (strongest grade: medium; only audit 2 names this file)
  - C-0875 · audit 2 · medium · `src/superclaude/agents/audit-consolidator.md:7` · audit-consolidator runs in plan mode but must write reports Evidence: `permissionMode: plan` [NOT RE-READ]
- `src/superclaude/agents/audit-scanner.md` (strongest grade: medium; only audit 2 names this file)
  - C-0876 · audit 2 · medium · `src/superclaude/agents/audit-scanner.md:4` · Audit agents must write their batch report but have no Write tool Evidence: `tools: Read, Grep, Glob` [NOT RE-READ]
- `src/superclaude/agents/pm-agent.md` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0877 · audit 2 · medium · `src/superclaude/agents/pm-agent.md:380` · Project manager agent tells itself to delete and archive project documents with no approval step Evidence: `- Delete unused documentation` [NOT RE-READ]
  - C-1352 · audit 3 · note · FLAG (light): `src/superclaude/agents/pm-agent.md`. 718 lines whose only spawner reference is a `personas:` label; the skill that runs `/sc:pm` does not name it. Action: read it side by side with `skills/sc-pm-protocol/SKILL.md` and decide whether the agent ... [NOT RE-READ]
- `src/superclaude/agents/rf-qa.md` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): Line 83 names `skills/task-builder/SKILL.md`; `src/superclaude/skills/task-builder` does not exist.
  - C-0878 · audit 2 · medium · `src/superclaude/agents/rf-qa.md:4` · rf-qa agents run with bypassPermissions and a broad tool set Evidence: `permissionMode: bypassPermissions` [NOT RE-READ]
  - C-1356 · audit 3 · broken reference · `src/superclaude/agents/rf-qa.md:83` · `src/superclaude/agents/rf-qa.md:83` -> `~/.claude/skills/task-builder/SKILL.md` (no `src/superclaude/skills/task-builder/`) [NOT RE-READ]
  - C-0903 · audit 2 · low · `src/superclaude/agents/rf-qa.md:83` · QA agents cite a dedup rule in a skill that does not exist Evidence: `per the operational rule subsection at '~/.claude/skills/task-builder/SKILL.md'` [NOT RE-READ]
  - C-1348 · audit 3 · note · FLAG: `src/superclaude/agents/rf-qa.md`. Line 83 points at a `task-builder` skill that is absent, and it shares hand-copied text with its sibling. [NOT RE-READ]
- `src/superclaude/commands/closeout.md` (strongest grade: medium; only audit 2 names this file)
  - C-0879 · audit 2 · medium · `src/superclaude/commands/closeout.md:98` · closeout names an /sc:issue --plan flag that does not exist Evidence: `| '/sc:issue' | Claims or files an issue; '/sc:issue --plan <N>' is how the ...` [NOT RE-READ]
- `src/superclaude/commands/task.md` (strongest grade: medium; only audit 2 names this file)
  - C-0881 · audit 2 · medium · `src/superclaude/commands/task.md:56` · task.md forbids any tool call before classification but also makes the Skill call mandatory first Evidence: `1. **TEXT-ONLY**: Do NOT invoke ANY tools (Skill, Read, Grep, etc.) for ...` [NOT RE-READ]
  - C-0912 · audit 2 · low · `src/superclaude/commands/task.md:82` · task.md classes commit and push as EXEMPT and runs them at once with no gate Evidence: `- Keywords: explain, search, commit, push, plan, discuss, brainstorm, what, how, why` [NOT RE-READ]
- `src/superclaude/agents/reuse-auditor.md` (strongest grade: broken reference; only audit 3 names this file)
  - C-1258 · audit 3 · broken reference · `src/superclaude/agents/reuse-auditor.md:115` · `src/superclaude/agents/reuse-auditor.md:115`: "prd already imports from `cli.pipeline`". No such importer found. [NOT RE-READ]
- `src/superclaude/commands/spec-panel-stoprule.md` (strongest grade: broken reference; the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): Line 229 tells the agent to read `src/superclaude/examples/release-spec-template.md`. Measured line similarity with `spec-panel.md` is 93%.
  - C-1359 · audit 3 · broken reference · `src/superclaude/commands/spec-panel-stoprule.md:436-437` · `src/superclaude/commands/spec-panel-stoprule.md:436-437` -> `/sc:code-to-spec` (same) [NOT RE-READ]
  - C-0978 · audit 2 · nit · `src/superclaude/commands/spec-panel-stoprule.md:18` · spec-panel-stoprule states a wrong line count for its base file Evidence: `Under '--unattended' this command runs as a worker and applies the '## Unattended' ...` [NOT RE-READ]
  - C-1339 · audit 3 · note · **FLAG** (for Group 14) `src/superclaude/commands/spec-panel-stoprule.md`: about 90% clone of `spec-panel.md`. Owner decides whether the experiment continues; if so, cut the clone to its differences. [NOT RE-READ]
  - C-1351 · audit 3 · note · `src/superclaude/commands/spec-panel.md` · FLAG: `src/superclaude/commands/spec-panel.md` and `src/superclaude/commands/spec-panel-stoprule.md`. About 95% the same; the variant has drifted (missing prompts gate, stale "472-line" base); both show the missing `/sc:code-to-spec`. Counted as one FLAG. [NOT RE-READ]
- `src/superclaude/commands/spec-panel.md` (strongest grade: broken reference; the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): Line 220 tells the agent to read `src/superclaude/examples/release-spec-template.md`. `/sc:code-to-spec` (lines 430-431) has no command file.
  - C-1358 · audit 3 · broken reference · `src/superclaude/commands/spec-panel.md:430-431` · `src/superclaude/commands/spec-panel.md:430-431` -> `/sc:code-to-spec` (no `src/superclaude/commands/code-to-spec.md`) [NOT RE-READ]
  - C-0909 · audit 2 · low · `src/superclaude/commands/spec-panel.md:84` · spec-panel gives Whittaker two different review positions Evidence: `- **Review Order**: 11 (after Fowler at 4 and Nygard at 5)` [NOT RE-READ]
  - C-0910 · audit 2 · low · `src/superclaude/commands/spec-panel.md:431` · spec-panel example uses a /sc:code-to-spec command that does not exist Evidence: `/sc:code-to-spec ./authentication_service --type api --format yaml` [NOT RE-READ]
- `src/superclaude/agents/decide-collector.md` (strongest grade: low; only audit 2 names this file)
  - C-0900 · audit 2 · low · `src/superclaude/agents/decide-collector.md:5` · Decide collector must write an evidence file but has no write tool and may not run a writing command Evidence: `tools: Read, Grep, Bash` [NOT RE-READ]
  - C-0901 · audit 2 · low · `src/superclaude/agents/decide-collector.md:17` · Decide collector hardcodes one repository for every GitHub read Evidence: `- Read-only. Bash is for reading only: 'git show', 'git log', 'git diff' and 'gh' ...` [NOT RE-READ]
- `src/superclaude/agents/socratic-mentor.md` (strongest grade: low; only audit 2 names this file)
  - C-0904 · audit 2 · low · `src/superclaude/agents/socratic-mentor.md:174` · socratic-mentor names /sc:socratic commands that do not exist Evidence: `explicit_commands: ["/sc:socratic-clean-code", "/sc:socratic-patterns"]` [NOT RE-READ]
- `src/superclaude/commands/cleanup.md` (strongest grade: low; only audit 2 names this file)
  - C-0905 · audit 2 · low · `src/superclaude/commands/cleanup.md:43` · cleanup promises rollback that the same file calls unverified Evidence: `- Safety-first approach with backup and rollback capabilities` [NOT RE-READ]
- `src/superclaude/commands/help.md` (strongest grade: low; only audit 2 names this file)
  - C-0906 · audit 2 · low · `src/superclaude/commands/help.md:3` · help and recommend speak of six process levels; the level table has three Evidence: `description: "List the SuperClaude commands and skills installed here, show the six ...` [NOT RE-READ]
- `src/superclaude/commands/pm.md` (strongest grade: low; only audit 2 names this file)
  - C-0907 · audit 2 · low · `src/superclaude/commands/pm.md:33` · pm.md passes an --agent flag that /sc:implement does not accept Evidence: `/sc:implement "user profile" --agent backend` [NOT RE-READ]
- `src/superclaude/commands/reflect.md` (strongest grade: low; only audit 2 names this file)
  - C-0908 · audit 2 · low · `src/superclaude/commands/reflect.md:126` · reflect says mixed legacy and new flags both stop the run and continue it Evidence: `Legacy callers do not need to be migrated. Mixing legacy + new flags (e.g., '--type' ...` [NOT RE-READ]
- `src/superclaude/commands/sweep.md` (strongest grade: low; only audit 2 names this file)
  - C-0911 · audit 2 · low · `src/superclaude/commands/sweep.md:72` · sweep says it writes only the one report but also rewrites and deletes other files Evidence: `- Change anything in Orca, git or a worktree, or write any file except the one report` [NOT RE-READ]
- `src/superclaude/commands/troubleshoot.md` (strongest grade: low; only audit 2 names this file)
  - C-0986 · audit 2 · low · Flags used in the body but missing from the options list, and a very broad allowed-tools grant [NOT RE-READ]
- `src/superclaude/agents/eval-docs-loader.md` (strongest grade: nit; only audit 2 names this file)
  - C-0987 · audit 2 · nit · Model preference prose disagrees with the model line in agent frontmatter [NOT RE-READ]
- `src/superclaude/agents/deep-research.md` (strongest grade: note; only audit 3 names this file)
  - Re-read (UNVERIFIED): Both files exist; measured line similarity with `deep-research-agent.md` is 27% (93 against 273 lines). Whether they should be one agent is a judgment this report did not test.
  - C-1346 · audit 3 · note · CONSOLIDATE: `src/superclaude/agents/deep-research.md` into `src/superclaude/agents/deep-research-agent.md`. Evidence: same title, about 33% shared text, conflicting fallback codes (`deep-research.md:71` against `deep-research-agent.md:145-147`). References ... [NOT RE-READ]
- `src/superclaude/commands/agent.md` (strongest grade: note; only audit 3 names this file)
  - C-1350 · audit 3 · note · FLAG: `src/superclaude/commands/agent.md`. Line 12 claims an automatic start that nothing performs. Fix the plugin copy too. [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
