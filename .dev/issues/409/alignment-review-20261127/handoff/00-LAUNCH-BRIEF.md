# Launch brief: design a repeatable "Decide" pipeline, then file the issue

You are a fresh Claude Code session started by the Coordinator at the owner's request. The owner is interactive in this session: when the brainstorm needs the owner's answer, ask in chat, one question at a time, with answer lines.

## Step 0. Read, in this order (all under /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/)
1. 01-CONTEXT-PREAMBLE.md
2. 02-PROCESS-EVALUATION.md
3. 03-EXEMPLAR-decision-pack.md (the target quality)
4. 04-COUNTEREXAMPLE-original-summary.md (what must never be produced)
Then skim `../BRIEF.md` and one debate file in `../debates/` to see the old process's raw output.

## Step 1. Run the brainstorm
Your FIRST output after reading must be a call to the Skill tool for `sc:brainstorm` (the project rule: a `/sc:` command is invoked through its skill before any other output). Equivalent of:

```
/sc:brainstorm "<topic below>" --depth deep
```

**Topic:** Design a repeatable pipeline (to become a skill or an agent, named "Decide") that takes a set of open decisions (for example the "alignment decisions" list of a GitHub issue plus its related issues, PRs and the owner's decision record) and reliably produces a decision pack that a person who has not seen the work can decide from alone, in the format of `03-EXEMPLAR-decision-pack.md` and never in the form of `04-COUNTEREXAMPLE-original-summary.md`.

The proposal must at least answer:
1. **Definition of done** as a checkable test ("a blind reader can decide from this alone") and who or what runs it.
2. **Output schema**: per decision card fields, the durable file on disk versus the chat view, one decision at a time with answer lines, length rules that do not compress a decision deliverable.
3. **Authority labelling**: how every premise is labelled (owner answer, owner ruling, owner direction, agent-accepted default, agent triage, inference, unverified) and the rule that only owner labels may be reported as decided. How the pipeline reads the decision record's own legend.
4. **Evidence stage**: which sources to read (the issue, comments, related issues, PRs, decision records, code), how to build an evidence pack, how to keep the pack free of the orchestrator's own conclusions.
5. **Classification stage**: decided, locked in by another decision, moved to another issue, or open, each with its evidence and authority.
6. **Debate stage**: how to make it genuinely adversarial (isolated advocates, blind briefs, separate judge) at a small-agent cost; model choices that never default to Opus; which positions must always be included (including the "do nothing" and the "ask the owner" options).
7. **Verification stage**: an independent agent that re-checks every file, line, issue and PR claim and downgrades unverifiable ones; the checks that would have caught the mislabelled Q9 and Q17.
8. **Sensitivity stage**: the "if X changes, which option wins" step, with the conditions listed on each card.
9. **Recording stage**: when and how to edit GitHub (never before the owner has seen the reasoning; backup; re-read the live body immediately before writing; merge around concurrent edits; mark inferences as inferences).
10. **Failure modes** from `02-PROCESS-EVALUATION.md` section 6, each mapped to a control in the pipeline.
11. **Skill or agent?** which parts are a skill, which are agents, which are scripts; how it is tested against the exemplar and the counterexample; what it costs in agents and time.

Write the brainstorm's final proposal and spec to disk (the brainstorm's own output directory is fine) and tell the owner where it is. If the brainstorm pauses for the owner's input, ask.

## Step 2. File the issue (only after the spec is complete)
When the spec exists on disk and the owner has seen it, invoke:

```
/sc:issue --create "Decide Skill" --mode feature
```

with all the context and the final proposal spec included. The command takes a description string or `@<path>`: write one file that starts with the line `Decide Skill`, followed by (a) the problem and the owner's quote that the first summary was useless, (b) the context from the preamble in condensed form, (c) the process evaluation's root causes, (d) the full final spec, (e) links by absolute path to the exemplar and counterexample files, and pass it as `@<path>`. Do not add flags the owner did not give (no `--depth`, `--type` or other options). The command posts to GitHub directly; the owner authorized this one issue, on `IronbellyOrg/IronClaude` only.

## Limits
- Create exactly one GitHub issue. Do not edit, comment on or close any other issue or PR. Do not touch issue 409.
- No code changes, no commits, no PRs. Stage nothing except `.dev/tasks/` if your tools create it.
- Never touch the upstream repo. Use `uv run` for Python.
- When done, report to the owner: the issue URL, the path of the spec, and anything unverified. Plain English, no em dashes, full file paths.
