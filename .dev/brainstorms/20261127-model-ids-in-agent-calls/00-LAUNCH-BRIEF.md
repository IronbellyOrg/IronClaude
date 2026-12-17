# Launch brief: file two issues, then brainstorm how to solve the first

You are a fresh Claude Code session started from the Coordinator worktree at the owner's request on 2026-11-27. You have seen none of the earlier conversation. The owner is not watching this session, so do not wait for them; use the best available context and do not use `--interactive`.

## Rules (all of them apply)
- Repository: `IronbellyOrg/IronClaude` (a fork). Never interact with the upstream `SuperClaude-Org/SuperClaude_Framework` (no push, pull, PR, issue or comment). Every `gh` call passes `--repo IronbellyOrg/IronClaude`. Read-only `gh` calls on `IronbellyOrg/Coder` are allowed for research; no writes there.
- Working directory: `/home/coder/workspaces/worktrees/IronClaude/Coordinator`. Do not create worktrees. Use `uv run` for any Python. The Orca command is `orca-ide`; never run bare `orca`.
- A `/sc:` command must be run by invoking its skill with the Skill tool before any other output.
- Plain English, no em dashes, every code or issue number explained in a few words, full absolute file paths when you list files.
- Never default to Opus. Use the `sonnet` and `haiku` aliases for any model choice you control.
- Do not commit, do not open a PR, do not edit source code. Stage nothing except `.dev/tasks/` if your tools create it.
- GitHub writes allowed, exactly: create the two issues in Steps 1 and 2 and link them. Do not edit, comment on or close any other issue or PR. Do not touch issue 409. Do not file the "Decide" issue; that is separate.

## Step 0. Read first
1. `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/model-alias-risk-evaluation.md` (the verified facts and risks; read all of it)
2. `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/reference/model-aliases.md`
3. `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_model_alias_policy.py`
4. `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/ccsession-tag/MODEL-TIERS.md`
5. `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` (module docstring; `named_fallback`; the failover section from line 390)
6. `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/data/review-tiers.default.json` and `review-panel.wonsol.json` in the same folder

## Step 1. File the parent issue
Invoke the skill for `/sc:issue`, then run exactly:
```
/sc:issue --create @/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/issue-1-description.md
```
The first line of that file is the owner's own title, "Allow agent calls to accept ccsession model IDs as well as standard CC model aliases"; the rest is context. Add no flags (the owner gave none). Record the issue number and URL.

## Step 2. File the sub-issue
`/sc:issue` has no sub-issue flag. Run:
```
/sc:issue --create @/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/issue-2-description.md
```
(no flags). Then link it as a GitHub sub-issue of the parent: get the child's numeric id with `gh api repos/IronbellyOrg/IronClaude/issues/<child> --jq .id`, then `gh api -X POST repos/IronbellyOrg/IronClaude/issues/<parent>/sub_issues -F sub_issue_id=<id>`, then verify with `gh api repos/IronbellyOrg/IronClaude/issues/<parent>/sub_issues`. If the API refuses, stop and report the exact error; do not invent another way.

## Step 3. Brainstorm (only after both issues exist)
Invoke the Skill tool for `sc:brainstorm` first. The owner typed "--deep"; the command's real flag is `--depth deep`. Run:
```
/sc:brainstorm "<topic below>" --depth deep --models sonnet,haiku --output /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm
```
**Topic:** Find the best approach to let agent calls (the Agent tool's `model` parameter) and agent files accept ccsession model ids (tier ids like `claude-gw-tier2` and named ids like `claude-gw-<model>`) as well as the Claude Code aliases, and then to refactor all agents to use ccsession ids. The owner wants broad evals across all models in Tiers 1 to 4 before choosing the final model configuration, and the result must be usable by humans and by other skills and agents. The proposal must answer:
1. **Failover.** The owner says model failover protocols are in the works or already completed. Research what exists: the proxy's tier and named failover (`named_fallback`, parks, the third-consecutive-failure rule), related issues and pull requests in `IronbellyOrg/IronClaude` (start with 384, 488, 489, 516, 523, 546, 551) and, read-only, `IronbellyOrg/Coder` (start with 445, 477, 494). State what is finished, what is in progress, and how it changes which model serves a named id and how "requested versus served" is recorded. Mark anything you could not verify as UNVERIFIED.
2. **Alias-policy test.** Assuming agent calls could accept ccsession ids, say exactly how `tests/skills/test_model_alias_policy.py` is affected: which of its four checks and the allow-list change, what new invariants replace them (for example: a model id must be on a maintained list; a named id must have a recorded fallback rule; no full Anthropic ids with dates), and what a safe migration order is.
3. **Access.** The owner can use all tier models; treat access as granted, but say how a run discovers a model that is not served and what it does (the current rule is a stop with `E-TIER-UNAVAILABLE` and no alias fallback).
4. **Size.** Start with 3 or 4 of the most likely models and a very small number of configurations; do not plan the full matrix. Propose which 3 or 4 models (evidence: the engine's current default review panel is muse-wonder-1.0, gpt-6.1-sol and muse-ember-1.0; Claude Sonnet 5.5 is the Claude option) and which few configurations, with the arithmetic for the number of runs.
5. **Mechanism.** Choose among: carrying the id on the Agent call itself (UNVERIFIED that it works; design a minimal test for it), remapping the three aliases per run with environment variables, generated agent files with a full id in frontmatter, or one `claude -p --model <id>` process per role. Say which is the smallest supported route and which are fallbacks.
6. **The sub-issue.** The scope of the agent refactor (50 agent files; 12 say `sonnet`, 2 say `opus`, 3 pin tiers, 33 have no model line), its order and what the owner must decide first, including the two agents that say `opus` (`auggie-reviewer` and `eval-suite-author`).
Write the final proposal to disk (the brainstorm's own output folder above is fine).

## Step 4. Finish
1. Write `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/DONE.txt` containing: the parent issue URL, the sub-issue URL and whether the sub-issue link verified, the absolute path of the brainstorm's `merged-requirements.md` and `return-contract.yaml`, its convergence score and status, and a list of anything unverified or any step that failed.
2. Your last chat message says the same in plain English. If any step failed, write DONE.txt anyway and say which step.
