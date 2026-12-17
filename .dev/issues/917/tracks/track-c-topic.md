# Issue 917 (Decide skill), Track C: invocation and sessions

Brainstorm scoped to Track C only. The result is the content of Track C's section of the Decide spec (section 19, "Invocation path and decision sessions"), which the main 917 worker merges later with Tracks A and B. Do not design Track A (v0 baseline, 30-case eval pipeline) or Track B (depths, review panels, quick-depth method) beyond naming where Track C touches them.

## Inputs (read them; they live in the main 917 worktree, read-only for you)

- Updated starting spec: /home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/issues/917/spec/decide-spec.md (section 19 is your seam; sections 3, 9, 11 and 17 describe authority labels, recording, agents and plan review)
- Shared request, card and result format every track builds against: /home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/issues/917/spec/contract.md (do not change it; list any addition you need as a proposed addition)
- Step 0 summary: /home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/issues/917/spec/step0-done.md
- Owner direction with the owner's words verbatim (section "Track C" and the appendix): /home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/issues/917/owner-direction-20261217.md
- The sweep and ask relay source in this checkout: src/superclaude/cli/sweep/asks.py, src/superclaude/cli/asks/relay.py, src/superclaude/cli/asks/module.py; the worker contract ~/.claude/WORKER-CONTRACT.md

## What Track C must cover (from the owner direction, Track C section)

1. Detection starts from the existing sweep and ask relay (owner, 13:49, approved). Do not design detection from scratch: the sweep engine reads every worker session's transcript tail every 5 minutes and finds open asks (a DECISION NEEDED: line, an unanswered AskUserQuestion, an unanswered orca orchestration ask; src/superclaude/cli/sweep/asks.py), and the ask relay sends each once to the coordinator's Run COORD-<Repo> with the question and options word for word (src/superclaude/cli/asks/relay.py, module.py). Debate only what is missing:
   - the trigger rule: what the coordinator does with a relayed ask (answer it, run /sc:decide and at which depth, use a decision session, or forward it to the owner), with Decide's authority rules gating anything that is the owner's decision;
   - a second detector for open questions written into files (for example an owner-questions.md or a plan's decision section), or a file convention the sweep can read;
   - how the answer gets back to the asking worker, and whether a coordinator message typed into the worker's terminal settles the ask as the sweep counts it (not verified; the sweep's injected-text prefix list is itself marked UNVERIFIED in the code).
   Note: on this workspace the sweep engine is not running yet (sweep and coord_watch showed UNHEALTHY with no state file, and asks still on the old Orca automation, 2026-12-17); the host steps of issue 1399 bring it up.
2. Who invokes Decide, and where (owner, 13:37 and 13:45). Weigh: the worker asking the question; the coordinator itself, directly; the coordinator spawning a new session in the worktree. The coordinator sends the instructions in every case; whether it sends them to a session or carries them out itself is for this brainstorm to decide.
3. A standing decision session per worktree (owner, 13:45). The merits of a permanent decision session in each worktree that receives every Decide invocation from the coordinator, the communication protocol between it and the worktree's main worker session, and whether the two talk back and forth while the decision is made.
4. A decider agent, its worker-facing role (owner, 13:45): what value it adds communicating with the worker agent.

## Rules

- Quote the owner only from the appendix of the direction file, word for word.
- Every claim about the sweep, the ask relay or the worker contract cites a real file and line in this checkout.
- Cost is not a reason to drop an option (owner rule); report cost and time as facts.
