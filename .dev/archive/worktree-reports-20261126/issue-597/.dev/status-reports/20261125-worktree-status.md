# Worktree status: issue-597 (2026-11-25)

Written by a read-only scout. Only this file was created.

## Sessions read (newest by modified time, in /home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-597/)
- `8da04a0c-f4c6-4889-a1eb-4fab2b68105d.jsonl` (13:44 on 2026-11-25): this scout run itself. Holds only the scout prompt. No project work.
- `218f992b-efff-433c-a83d-db65f6817b2f.jsonl` (2026-11-23 to 2026-11-25, 10 MB): the real work session. 34 text turns read, in pieces.
- `5d19f0ff-90e8-41de-a64e-40f393b0e28b.jsonl` (2026-11-24 14:57): a 2-turn replay probe ("latest Node.js LTS changes"). It answered with Node 26.13.1 security fixes. No decisions.
(The next two files, 1ef0af3b and f58e8453, are also 2026-11-24 14:56-14:57 and look like the same kind of replay probes; not read.)

## What this worktree is for
- Branch `ironbelly/issue-597`. Issue 597, "[BUG] Research routing bypasses available Context7 and Tavily MCP tools" (https://github.com/IronbellyOrg/IronClaude/issues/597). Type bug, complexity simple.
- The orchestrator delegated research to an agent (`claude-code-guide`) that lacks the Context7 and Tavily tools, instead of using them itself.
- Pipeline level is "none": diagnosis, then a narrow fix. Source: `.dev/issues/597/issue-summary.md`, `next-steps.md`.

## What was done (session 218f992b)
- 2026-11-23: ran `/sc:troubleshoot` as an Orca worker. First reported blocked (no original trace). The owner said to look locally; both original traces were then recovered, and the diagnosis was completed.
- 2026-11-24: owner said "Yes, keep fix". Added rule 11 to `src/superclaude/core/CLAUDE.md` plus 3 static tests in `tests/core/test_research_routing_rule.py`; all 3 pass.
- 2026-11-24: live replay (first on Opus by default; owner objected, "Why did you use opus?"). Redone as a same-model before/after on Sonnet 5.5 (about $0.17). It did not reproduce the bug.
- 2026-11-25: owner said "Proceed". Ran 8 Sonnet 5.5 sessions ($1.81 total, criteria written first). Result: with the rule, 2 of 2 docs-question sessions used Context7 first (0 of 2 without it); the current-information case went to Tavily instead of WebFetch; the disconnected-server fallback worked both ways.
- An independent reviewer first returned FAIL on 3 wording errors (stderr claim, second-model attribution, call counts). They were fixed; no second review was run.
- Report: `.dev/issues/597/delegation-replay/REPORT.md`, with `review.md`.

## In progress
Nothing running. The last turn (2026-11-25 12:24) ended waiting for the owner's commit decision.

## Open decisions
1. Commit the rule and tests? Yes: one local commit of `src/superclaude/core/CLAUDE.md`, `tests/core/test_research_routing_rule.py` and `.dev/issues/597`, no push, no PR. No: all stays uncommitted.
2. Whether to approve a further paid run that pushes the model to delegate to the native-only guide agent (the one untested path).
3. Whether to stop Opus ever being the default model. Memory note "never default to Opus" (2026-11-24) records the owner's order; the config change itself was left unchanged and awaits the owner.

## Open questions
- Does the model delegate to a native-only guide agent and bypass the research tools? No session triggered delegation, so it is untested.
- Sample sizes are tiny (2 per arm); no statistical claim.
- That `claude-gw-tier2[1m]` is WebFetch's summarizing step on the gateway's small-model slot is an inference, not stated in the traces.

## Last recommendation per session
- 218f992b: "Commit now" the rule and tests (one local commit, nothing pushed). Run a delegation-forcing replay only on the owner's approval.
- 5d19f0ff: upgrade any Node 26.x server to 26.13.1 (answer to the probe; unrelated to the worktree's own work).
- 8da04a0c: none (this scout).

## Blockers
None found. Gated only on owner approval (commit; paid delegation run).

## Git state (checked live)
- Branch `ironbelly/issue-597`, HEAD `5bae2f9c3`, no upstream configured. Unpushed commits: none of its own; no commits on top of master were made by this work (the work is uncommitted).
- Modified: `.dev/troubleshoot/diagnosability-rounds.json` (+3), `src/superclaude/core/CLAUDE.md` (+1).
- Untracked: `.dev/issues/597/`, `.dev/troubleshoot/diagnosability-rounds.lock`, `tests/core/test_research_routing_rule.py`.
- Note: `.dev/tasks/` rule is not involved. `.dev/issues/597/` is untracked and not yet staged.
