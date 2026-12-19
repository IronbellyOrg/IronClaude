# Issue 917 (Decide skill), Track B: pipeline core

Brainstorm scoped to Track B only. The result is the content of Track B's section of the Decide spec (section 18, "Depth option and review panels"), which the main 917 worker merges later with Tracks A and C. Do not design Track A (v0 baseline, 30-case eval pipeline) or Track C (who invokes Decide, detection, decision sessions) beyond naming where Track B touches them.

## Inputs (read them; they live in the main 917 worktree, read-only for you)

- Updated starting spec: /home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/issues/917/spec/decide-spec.md (section 18 is your seam; sections 6, 7, 11, 13 and 17 describe the review panel use, agents, cost and plan review)
- Shared request, card and result format every track builds against: /home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/issues/917/spec/contract.md (do not change it; list any addition you need as a proposed addition)
- Step 0 summary: /home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/issues/917/spec/step0-done.md
- Owner direction with the owner's words verbatim (section "Track B" and the appendix): /home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/issues/917/owner-direction-20261217.md
- The review panel (review engine) source in this checkout, for its existing panel and model-slot mechanism

## What Track B must cover (from the owner direction, Track B section)

1. The depth option (owner, 13:37 and 13:48). Quick, standard (the default) and deep. Standard and deep run the same pipeline; the only difference is which review panel is used: two panels, each a combination of different models, deep with bigger, more expensive models, standard with smaller, faster ones. Define the two panels through the review panel's existing panel and model-slot mechanism, and invent no other difference.
2. How quick is carried out (owner, 13:56). Compare at least: the worker agent deciding itself (Tier 1b or Tier 2 model); a one-reviewer review panel on a small model (Tier 3 or Tier 4); a plain Claude Code agent on haiku given a one-line prompt. For each: pros and cons, cost and time, and the measured overhead of the review panel even with a single small reviewer. The owner's preferred outcome is that every depth goes through the review panel and only the panels differ; adopt it unless the measured overhead argues against it, and say so with numbers. Where a number cannot be measured in this brainstorm, say so and state how it will be measured; never invent one.
3. A decider agent, its panel-facing role (owner, 13:45). The spec defines five agents (decide-collector, decide-advocate, decide-judge, decide-grader, decide-reader) and no decider. Consider adding one, and what value it adds interfacing with the review panel.
4. The panel definitions for the eval: name the panel configurations Track A's eval runs.

## Rules

- Quote the owner only from the appendix of the direction file, word for word.
- Every claim about the review engine cites a real file and line in this checkout.
- Cost is not a reason to drop an option (owner rule); report cost and time as facts.
