**Priority:** High

## In plain words

Background: `src/superclaude/rules/core/anti_sycophancy.md` is a byte-for-byte copy of the anti-hallucination rule. The core rule file names scripts and a session hook that do not exist. The folders `src/superclaude/modes/` (8 files) and `src/superclaude/mcp/` (15 files) are in the package, but no installer copies them and no code reads them. Three audits of the code base found this; they changed no source file.

What each answer does:
- `D1-a`: remove both with their plugin copies and test list entries, after a reference search.
- `D1-b`: add an installer step so they reach `~/.claude/`.
- `D1-c`: leave them as they are.

Risks: if nothing is done, this stays true: the anti-sycophancy rule file ships the text of another rule, so every install lacks a rule the core file promises; and the core rule tells agents to run scripts that are not shipped. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** `src/superclaude/rules/core/anti_sycophancy.md` is a byte-for-byte copy of the anti-hallucination rule. The core rule file names scripts and a session hook that do not exist. The folders `src/superclaude/modes/` (8 files) and `src/superclaude/mcp/` (15 files) are in the package, but no installer copies them and no code reads them. **The owner is asked to answer the 1 decision in the table below**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** High: the anti-sycophancy rule file ships the text of another rule, so every install lacks a rule the core file promises; and the core rule tells agents to run scripts that are not shipped.

**Decisions: 1 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | The folders `src/superclaude/modes/` and `src/superclaude/mcp/` are shipped but never installed. What should happen? | `D1-a`: remove both with their plugin copies and test list entries, after a reference search. `D1-b`: add an installer step so they reach `~/.claude/`. `D1-c`: leave them as they are. | `D1-a`, because nothing reads them and the routing guide does not mention modes (Agent triage) | OPEN. N/A: no dependency |

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: `anti_sycophancy.md` holds the anti-sycophancy text.
- G2: The core rule file names only scripts and hooks that exist.
- N1: Do not rewrite the routing guide `HOW-WE-WORK.md` beyond the listed findings; when it changes, copy it to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` as the project file says.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | The two rule files have the same sha256. | VERIFIED | `sha256sum src/superclaude/rules/core/anti_sycophancy.md src/superclaude/rules/core/anti_hallucination_task_completion_rules.md` |
| F2 | `src/superclaude/rules/core/ib_agent_core.md:291` promises anti-sycophancy rules from that file. | VERIFIED | `sed -n '291p' src/superclaude/rules/core/ib_agent_core.md` |
| F3 | `tests/unit/test_cli_install.py:126-143` lists the `mcp` and `modes` files as package content. | VERIFIED | `sed -n '126,143p' tests/unit/test_cli_install.py` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: medium: 18 code review findings (4 medium) and 17 cleanup items, most of them about two folders nothing installs; about 1 day plus one decision. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Find the real anti-sycophancy text with `git log --follow -p -- src/superclaude/rules/core/anti_sycophancy.md` and restore it; if history never held it, write it from `ib_agent_core.md:291` and ask the owner to read it.
  - Step 2: Fix `ib_agent_core.md:222, 283` and `HOW-WE-WORK.md:16`.
  - Step 3: Answer D1 and apply it, with the test list at `tests/unit/test_cli_install.py:126-143`.
  - Step 4: Fix the low findings; run `make sync-dev`.

## Test plan

- Run before and after the change: `uv run pytest tests/core tests/docs tests/unit/test_cli_install.py -q`.
- Run before and after the change: `make sync-dev && make verify-sync`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/core/**`, `src/superclaude/rules/**`, `src/superclaude/modes/**`, `src/superclaude/mcp/**`, `src/superclaude/output-styles/**`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `src/superclaude/core/CLAUDE.md`, `tests/unit/test_cli_install.py` (the two lists only), the tests under `tests/core/` and `tests/docs/`; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/22-core-rules-modes-mcp.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/22-core-rules-modes-mcp.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #1228 open (project-local fallback for core documents); #869 open (routing guide); #1413 open.

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/core tests/docs tests/unit/test_cli_install.py -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] `sha256sum` of the two rule files differs, and a test asserts it.
- [ ] A test asserts that `anti_sycophancy.md` contains the word sycophancy in its body.
- [ ] Tests, lint and sync pass: `uv run pytest tests/core tests/docs tests/unit/test_cli_install.py -q`, `make sync-dev && make verify-sync`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. Your first output is a recommendation to the owner (`ironbelly`) on the open decisions, in plain English, with evidence from the facts and findings here. Change no file until the owner answers in chat. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `sha256sum src/superclaude/rules/core/anti_sycophancy.md src/superclaude/rules/core/anti_hallucination_task_completion_rules.md`: must still show fact F1.
3. `sed -n '291p' src/superclaude/rules/core/ib_agent_core.md`: must still show fact F2.
4. `sed -n '126,143p' tests/unit/test_cli_install.py`: must still show fact F3.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not rewrite the routing guide `HOW-WE-WORK.md` beyond the listed findings; when it changes, copy it to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` as the project file says.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** Whether git history holds the real anti-sycophancy text (two commits touch the file; neither was read); the low findings.

## Findings

52 statements about 27 files or subjects (audit 1, the cleanup audit of 2026-12-23: 14; audit 2, the code review of 2026-12-25: 22; audit 3, the three-pass cleanup audit of 2026-12-25: 16). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/22-core-rules-modes-mcp.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/22-core-rules-modes-mcp.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/rules/core/anti_sycophancy.md` (strongest grade: merge candidate; same fault seen two ways: audit 1 saw two identical files and proposed a merge; audit 3 and the code review found that this file ships the wrong text. Restore the right text; do not merge)
  - Re-read (VERIFIED): Byte-identical (same sha256, 205 lines) to `anti_hallucination_task_completion_rules.md`. `src/superclaude/rules/core/ib_agent_core.md:291` promises anti-sycophancy rules from this file. `git log --follow` shows two commits for the file; which one holds the ...
  - C-0012 · audit 1 · merge candidate · `src/superclaude/rules/core/anti_hallucination_task_completion_rules.md` · byte-identical: src/superclaude/rules/core/anti_hallucination_task_completion_rules.md = src/superclaude/rules/core/anti_sycophancy.md [VERIFIED]
  - C-0884 · audit 2 · medium · `src/superclaude/rules/core/anti_sycophancy.md:2` · The anti-sycophancy rule file is a byte-for-byte copy of the anti-hallucination rule file Evidence: `title: "Anti-Hallucination Controls and Task Completion Standards"` [NOT RE-READ]
  - C-0257 · audit 1 · look at · Likely wrong content: byte-identical to the anti-hallucination rules file. Still referenced (test_review_severity_rule.py:477). [NOT RE-READ]
  - C-1238 · audit 3 · note · **F1. FLAG `src/superclaude/rules/core/anti_sycophancy.md`: wrong content.** It is a byte-for-byte copy of `anti_hallucination_task_completion_rules.md` (computed table `exact-duplicates.md:178-180`) and contains no anti-flattery text (grep 0). ... [NOT RE-READ]
  - C-1347 · audit 3 · note · FLAG: `src/superclaude/rules/core/anti_sycophancy.md`. Byte copy of the anti-hallucination rule; the anti-sycophancy text is missing from the tree. [NOT RE-READ]
- `src/superclaude/core/HOW-WE-WORK.md` (strongest grade: medium; only audit 2 names this file)
  - C-0883 · audit 2 · medium · `src/superclaude/core/HOW-WE-WORK.md:16` · Level 2 guidance attributes the STANDARD, LIGHT and EXEMPT tiers to /sc:implement Evidence: `| **2. Make a small, direct change** | The change is in one source file (plus its ...` [NOT RE-READ]
  - C-0984 · audit 2 · medium · Known contract gaps are recorded in the routing guide instead of fixed in the command files [NOT RE-READ]
  - C-0914 · audit 2 · low · `src/superclaude/core/HOW-WE-WORK.md:431` · Routing guide says eight owner standing orders; the worker contract lists nine Evidence: `- **Outward actions stay with the coordinator.** Every push, PR, merge, comment, ...` [NOT RE-READ]
- `src/superclaude/rules/core/ib_agent_core.md` (strongest grade: medium; only audit 2 names this file)
  - C-0885 · audit 2 · medium · `src/superclaude/rules/core/ib_agent_core.md:222` · Core rule tells agents to run a workflow script and helper scripts that are not shipped anywhere Evidence: `bash .claude/scripts/automated_qa_workflow.sh <task_file> <batch_size> ...` [NOT RE-READ]
  - C-0886 · audit 2 · medium · `src/superclaude/rules/core/ib_agent_core.md:283` · Core rule says the rule files are already loaded by a session hook that does not exist; the installer does the opposite Evidence: `**IMPORTANT:** The following rules files are loaded into every session via ...` [NOT RE-READ]
  - C-0988 · audit 2 · medium · The rules folder is an older framework (Rigorflow) that was renamed in place and no longer matches what is shipped [NOT RE-READ]
  - C-0927 · audit 2 · low · `src/superclaude/rules/core/ib_agent_core.md:195` · Core rule forbids background runs and time limits that the worker contract requires Evidence: `2. **NEVER use 'run_in_background: true'** unless EXPLICITLY requested` [NOT RE-READ]
  - C-0928 · audit 2 · low · `src/superclaude/rules/core/ib_agent_core.md:424` · Core rule cites an Incremental Writing rule in CLAUDE.md that is not in that file Evidence: `CLAUDE.md's Incremental Writing rule has since been updated to name this same ...` [NOT RE-READ]
- `src/superclaude/core/BUSINESS_PANEL_EXAMPLES.md` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-0913 · audit 2 · low · `src/superclaude/core/BUSINESS_PANEL_EXAMPLES.md:169` · Business panel examples use flags and bare commands the command does not define Evidence: `/sc:business-panel @doc.pdf --christensen-focus "disruption-potential"` [NOT RE-READ]
  - C-1277 · audit 3 · low · FLAG: STALE: it is installed to every user's `~/.claude/` but no instruction ever sends an agent to read it, and it documents options the command does not have. Claims checked against `src/superclaude/commands/business-panel.md:46-82`: `--experts`, `--mode` ... [NOT RE-READ]
- `src/superclaude/core/BUSINESS_SYMBOLS.md` (strongest grade: low; only audit 3 names this file)
  - C-1278 · audit 3 · low · FLAG: STALE: installed but never loaded. Claims checked: the nine experts in its tables (lines 26-34) match `business-panel.md:22-30`: TRUE. The `business_panel_config` settings block (lines 181-201, for example `max_experts: 5`, `expert_voice_preservation:` ... [NOT RE-READ]
- `src/superclaude/core/RULES.md` (strongest grade: low; only audit 2 names this file)
  - C-0915 · audit 2 · low · `src/superclaude/core/RULES.md:196` · RULES.md recommends the retired MultiEdit tool and an MCP server the core table does not list Evidence: `- **Batch Operations**: Use MultiEdit over multiple Edits, batch Read calls, group ...` [NOT RE-READ]
  - C-0916 · audit 2 · low · `src/superclaude/core/RULES.md:209` · RULES.md sends reports to claudedocs/, against the output-path rule in CLAUDE.md Evidence: `- **Claude-Specific Documentation**: Put reports, analyses, summaries in ...` [NOT RE-READ]
- `src/superclaude/core/WORKER-CONTRACT.md` (strongest grade: low; only audit 2 names this file)
  - C-0917 · audit 2 · low · `src/superclaude/core/WORKER-CONTRACT.md:24` · Never-as-worker list omits /sc:release-pipeline Evidence: `- **Never-as-worker list**: '/sc:agent', '/sc:closeout', '/sc:coordinator', ...` [NOT RE-READ]
  - C-0918 · audit 2 · low · `src/superclaude/core/WORKER-CONTRACT.md:471` · Worker contract tells the coordinator to build the worker brief with a Python module that no command exposes Evidence: `Build the brief with 'superclaude.cli.issue_pipeline.brief' ('build' with 'level' and ...` [NOT RE-READ]
  - C-0919 · audit 2 · low · `src/superclaude/core/WORKER-CONTRACT.md:491` · Worker contract's fixed stop line names workflow flags and a stop word that appear nowhere else Evidence: `why=replan_failed: /sc:workflow --plan --remaining failed; no worker started` [NOT RE-READ]
- `src/superclaude/mcp/MCP_Airis-Agent.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1281 · audit 3 · low · FLAG: STALE: an unloaded description of a server the project no longer lists. Claims checked: the gateway install exists in code (`install_mcp.py:27-33`, `:243`): TRUE. A standalone `airis-agent` server in the registry: FALSE, `MCP_SERVERS` has no such entry ... [NOT RE-READ]
  - C-0245 · audit 1 · look at · Server guide; no installer or runtime reader found. Named by package test and technical-architecture.md:493. [NOT RE-READ]
- `src/superclaude/mcp/MCP_Auggie.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1282 · audit 3 · low · FLAG: MISPLACED: the content is current but sits where nothing reads it. Claims checked: `superclaude mcp --servers auggie` (line 47): TRUE, `auggie` is a registry key (`install_mcp.py:76`). `npm install -g @augmentcode/auggie@0.36.0` (line 55): TRUE, same ... [NOT RE-READ]
  - C-0246 · audit 1 · look at · Server guide; no installer or runtime reader found. Only the package file-list test names it. [NOT RE-READ]
- `src/superclaude/mcp/MCP_Mindbase.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1283 · audit 3 · low · FLAG: STALE: an unloaded description of a server with no registry entry. Claims checked: a `mindbase` server in `MCP_SERVERS`: FALSE (`install_mcp.py:43-107`); the installer lists `mindbase` among servers to disable (`install_mcp.py:346`). The gateway install ... [NOT RE-READ]
  - C-0248 · audit 1 · look at · Server guide; no installer or runtime reader found. Named by package test and technical-architecture.md:493. [NOT RE-READ]
- `src/superclaude/mcp/MCP_Morphllm.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1284 · audit 3 · low · FLAG: MISPLACED: the server is real and installable but this description is never loaded. Claims checked: a Morphllm server exists in the registry as `morphllm-fast-apply` with command `npx -y @morphllm/morphmcp`: TRUE (`install_mcp.py:57-61`, pinned by ... [NOT RE-READ]
  - C-0249 · audit 1 · look at · Server guide; no installer or runtime reader found. Only the package file-list test names it. [NOT RE-READ]
- `src/superclaude/mcp/configs/airis-agent.json` (strongest grade: low; only audit 3 names this file)
  - C-1285 · audit 3 · low · FLAG: STALE: a self-declared deprecated template that nothing loads. Action: delete it and its entry at `tests/unit/test_cli_install.py:132`. I did not mark DELETE only because the package-content test pins it and I could not run the suite to confirm that is ... [NOT RE-READ]
- `src/superclaude/mcp/configs/auggie.json` (strongest grade: low; only audit 3 names this file)
  - C-1286 · audit 3 · low · FLAG: STALE: an unloaded second copy of settings that live in `install_mcp.py`. Action: delete it with its list entry, or add it to the registry comparison test if the templates are meant to be user-facing. What settles it: whether any doc tells users to copy ... [NOT RE-READ]
- `src/superclaude/mcp/configs/context7.json` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-0755 · audit 2 · low · `src/superclaude/mcp/configs/context7.json:6` · MCP config JSON files are read by nothing and name unpinned packages Evidence: `"@upstash/context7-mcp@latest"` [NOT RE-READ]
  - C-1287 · audit 3 · low · FLAG - STALE - no loader, and its command (`@latest`) disagrees with the installer's table, which no test pins for this file. Action: either delete both copies and the two list entries, or add it to `expected` in `tests/cli/test_install_mcp_registry.py:45` ... [NOT RE-READ]
- `src/superclaude/mcp/configs/mindbase.json` (strongest grade: low; only audit 3 names this file)
  - C-1288 · audit 3 · low · FLAG - STALE - self-declared deprecated, no loader, absent from the mirror. Action: delete it and remove `configs/mindbase.json` from `tests/unit/test_cli_install.py:133`. Not marked DELETE only because the reference count is 1 (the file list), not 0. (full ... [NOT RE-READ]
- `src/superclaude/modes/MODE_Brainstorming.md` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-0989 · audit 2 · low · The modes folder is shipped in the package but no installer copies it [NOT RE-READ]
  - C-0250 · audit 1 · look at · Mode file, never installed (contributing-code.md:75); package test names it (test_cli_install.py:138). [NOT RE-READ]
- `src/superclaude/modes/MODE_Task_Management.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1289 · audit 3 · low · FLAG - STALE - line 60 names "Magic MCP" as the tool for UI work, but that server was removed (`tests/cli/test_install_mcp_registry.py:32-40` asserts `magic` is not in the registry), and line 59 names "MultiEdit". Action: fix lines 59-60 and re-sync the ... [NOT RE-READ]
  - C-0253 · audit 1 · look at · Mode file, never installed (contributing-code.md:75); package test names it (test_cli_install.py:139). [NOT RE-READ]
- `src/superclaude/output-styles/pragmatic.md` (strongest grade: low; only audit 2 names this file)
  - C-0925 · audit 2 · low · `src/superclaude/output-styles/pragmatic.md:356` · Review-loop rule says the cap is 2 fix cycles in one sentence and 3 in the next Evidence: `and then runs one final review outside the cap of 2 fix cycles` [NOT RE-READ]
  - C-0990 · audit 2 · low · One review-severity paragraph is hand-copied into eleven files and has already drifted from its source [NOT RE-READ]
- `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-0926 · audit 2 · low · `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md:57` · Directory map rule describes a layout, commands, hooks and scripts that the product does not have Evidence: `and is auto-loaded into LLM context via session hooks` [NOT RE-READ]
  - C-1290 · audit 3 · low · FLAG - STALE - it describes things that do not exist here. False claims: (1) lines 3 and 57 say "auto-loaded into LLM context via session hooks", but the installer adds the rules folders to `claudeMdExcludes` and reports "never auto-loaded" ... [NOT RE-READ]
  - C-0255 · audit 1 · look at · Referenced (ib_agent_core.md:977), but describes another project's ("Rigorflow") layout and wrongly claims automatic loading. [NOT RE-READ]
- `src/superclaude/rules/core/agent_discipline_hook.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1291 · audit 3 · low · FLAG - STALE - the name says "hook" but no hook reads it, and its content is now carried by the output style. Action: delete it and its list entry, or name the hook that should inject it. Evidence that would settle KEEP: a hook script that reads this path ... [NOT RE-READ]
  - C-0256 · audit 1 · look at · Installed with the rules, but no hook or file reads it; only test_cli_install.py:151 names it. [NOT RE-READ]
- `src/superclaude/rules/core/quality_gates.md` (strongest grade: low; only audit 2 names this file)
  - C-0929 · audit 2 · low · `src/superclaude/rules/core/quality_gates.md:119` · Quality gates rule defines a gate for a command that does not exist Evidence: `### Anti-Sycophancy Opinion Analysis Outputs (/rf:opinion command)` [NOT RE-READ]
- `src/superclaude/rules/prompts/agent_library.md` (strongest grade: low; only audit 2 names this file)
  - C-0930 · audit 2 · low · `src/superclaude/rules/prompts/agent_library.md:288` · Agent library points to a task builder command that another rule says was removed Evidence: `- **Task Creation**: See '.claude/commands/rf/taskbuilder.md' for interactive task ...` [NOT RE-READ]
- `src/superclaude/mcp/MCP_Context7.md` (strongest grade: look at; only audit 1 names this file)
  - C-0247 · audit 1 · look at · Server guide; no installer or runtime reader found. Named by package test and a release-testing file pattern. [NOT RE-READ]
- `src/superclaude/modes/MODE_Business_Panel.md` (strongest grade: look at; only audit 1 names this file)
  - C-0251 · audit 1 · look at · Mode file, never installed (contributing-code.md:75); package test names it (test_cli_install.py:138). [NOT RE-READ]
- `src/superclaude/modes/MODE_DeepResearch.md` (strongest grade: look at; only audit 1 names this file)
  - C-0252 · audit 1 · look at · Mode file, never installed (contributing-code.md:75); package test names it (test_cli_install.py:138). [NOT RE-READ]
- `src/superclaude/modes/MODE_Token_Efficiency.md` (strongest grade: look at; only audit 1 names this file)
  - C-0254 · audit 1 · look at · Mode file, never installed (contributing-code.md:75); package test names it (test_cli_install.py:140). [NOT RE-READ]
- `src/superclaude/modes/` (strongest grade: note; only audit 3 names this file)
  - Re-read (VERIFIED): `tests/unit/test_cli_install.py:126-143` lists the `mcp` and `modes` files as package content; a search of the installer modules and the Makefile for either folder found no copy step.
  - C-1244 · audit 3 · note · **F7. FLAG folders `src/superclaude/modes/` (8 files) and `src/superclaude/mcp/` (15 files): shipped in the package, installed by nothing, read by no code.** Evidence in answer 2. Action: decide per folder between (a) delete it, with its plugin copy and the ... [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
