---
topic: "Design a repeatable pipeline named Decide that turns a set of open decisions into a decision pack a blind reader can decide from alone"
domain: process
strategy: systematic
depth: deep
proposals_target: 4
handoff_target: none
created: 2026-11-27T15:20:00Z
---

# Seed Brief: decide-pipeline

## Problem Statement
On 2026-11-27 the Coordinator reviewed the 10 "alignment decisions" of issue 409 and gave the owner a first summary the owner called useless: conclusions only, unexplained codes, one option per decision, five decisions bundled in one yes/no, and a wrong premise (agent-accepted defaults Q9 and Q17 called owner decisions). A usable pack (exemplar) appeared only after two corrective owner prompts. We need a repeatable pipeline, "Decide", that produces the exemplar-quality pack the first time.

## Known Context
- Exemplar: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/03-EXEMPLAR-decision-pack.md. Counterexample: same folder, 04-COUNTEREXAMPLE-original-summary.md.
- Seven root causes (02-PROCESS-EVALUATION.md section 6): no definition of done; no output schema; no authority vocabulary; self-debate by one primed agent; no claim verification; edit-before-review of a public record; no sensitivity step.
- The decision record has its own legend (ACCEPTED = agent-accepted default, not an owner answer). The old debates were five single Sonnet agents, about 2 minutes each, primed with the Coordinator's classification, with about 4 of 40 claims checked.
- Existing building blocks in this repo (to confirm in enrichment): sc:adversarial (debate and merge), sc:spec-panel-stoprule with a blind finding-grader agent, sc-review-ledger (script-kept finding ledger), issue-worker-t1/t2/t3 tiered workers, sc:issue.
- Owner rules: plain English, no em dashes, one decision at a time with answer lines, context before asking, full absolute paths, never default to Opus, no Artifacts, approvals in chat only.

## Constraints
- Never default to Opus; pin named non-Opus models (sonnet, haiku) for agents.
- Never touch upstream SuperClaude-Org; `gh` always with `--repo IronbellyOrg/IronClaude`.
- Public-record edits only after the owner has seen the reasoning; backup, re-read live body, merge around concurrent edits, label inferences.
- Only owner-labelled premises may be called "decided".
- Installed primitives must not hardcode `src/superclaude/` paths.
- Must be answerable in the 11 points of the launch brief and testable against exemplar and counterexample.

## Success Criteria
- A blind reader (an agent with no session context) can state, for every card, the decision, why now, the options, the pick, and what would flip it, from the file alone.
- A deterministic script rejects any pack missing a required field, any "decided" without an owner label, and any unexplained code.
- Replaying issue 409's inputs yields a pack that passes the blind test; replaying the counterexample shape fails it; Q9 and Q17 are flagged as agent defaults.
- Cost stated in agents and minutes, using small models only.

## Open Questions
- Skill versus agent split, and what is a script.
- How adversarial the debate must be at small-agent cost.
- Whether the pipeline may ever write to GitHub itself or only produce a recording plan.
- Whether the blind-reader test model should differ from the author model.
- How to read a decision record legend generically across different repos or records.
