# Shared brief for the seven lens agents (issue 1263 process root-cause study)

You are one of seven parallel lens agents. You judge ONE stage of our framework pipeline and write ONE report section.

Repo checkout: /home/coder/workspaces/worktrees/IronClaude/Coordinator (IronbellyOrg/IronClaude; `git show origin/integration:<path>` for the integration branch).
Read first, in this order:
1. /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261210-1263-process-rca/seed-brief.md
2. /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261210-1263-process-rca/enrichment/codebase-context.md (289 lines of cited evidence; trust it as a starting point, re-open any line you rely on)
3. /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261210-1263-process-rca/enrichment/research-light.md

Rules:
- READ-ONLY. No code change, no git commit, no GitHub write, no issue or PR comment, no `orca` or `superclaude` command that writes. `gh ... --repo IronbellyOrg/IronClaude` reads are allowed. Your only write is your output file.
- Every claim carries a citation (path:line, commit, PR number, comment id, ledger row, command result) and a tag: VERIFIED (you opened it), INFERRED (reasoned from verified facts) or UNVERIFIED. Name no cause without evidence. If the evidence for this stage is missing, say MISSING and what you searched.
- Separate "the process never asked" from "the process asked and got it wrong".
- The defect to explain: `superclaude asks relay --send` fails with "no single Run to send to" when the session has no bound Orca Run; the automation `ironclaude-ask-net` starts a fresh, unbound session every 5 minutes; the coordinator's Run rule never says how to find the project's Run. Shipped under issues 980, 755 and 1094. Do not propose a fix for 1263 itself; judge the PROCESS stage you own.
- Create your output file as a header stub first, then fill it section by section (never one big write). Keep it under 1,800 words.

Required sections in your file:
1. Stage and scope (what this stage is, which skills, commands, templates and files define it, with paths).
2. Evidence reviewed (list, with citations).
3. What this stage should have caught, and why that expectation is fair (what the stage's own text promised or implied).
4. What it actually checked (cited), and where the unbound, fresh-session, restart, several-Runs and several-projects cases would have had to appear.
5. Why it missed (causal chain, each link tagged).
6. Deficient characteristics of the process or skill (never asked / asked and got wrong).
7. Refactor proposals: at most 4, ranked. For each: the change (to a skill, template, gate or checklist, named by path), the cost, a REPLAY TEST (the concrete check that would have failed on the 980 or 755 artifacts, stated so someone can run it), and the risk or drawback.
8. Open questions and what you could not verify.

Return only your output file path and counts of VERIFIED, INFERRED, UNVERIFIED and MISSING items.
