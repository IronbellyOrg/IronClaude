# Brief: restructure the DECISIONS AND QUESTIONS section of the issue body so it can carry everything the Decide skill produces

Written 2026-11-27 by COORD-IronClaude. You are one of three independent agents given the same brief. Write only your own output file (path at the end).

## SCOPE (read this twice)
Narrow scope to the **decisions and questions section ONLY**. It must be **human focused**: a person who has never seen this work decides from it alone. Do not refactor anything outside that section, unless your findings about decisions and questions prove it is needed (then name the outside change in one line under "Outside-section changes", and justify it). Do not invent information: any component that has no content is filled with `N/A`. Plain English, no em dashes, every code or label glossed where it first appears. Read-only everywhere except your output file. No GitHub writes. Use `uv run` for Python. Do not default to an Opus model if you spawn anything (you should not need to).

## What "the section" is today (the thing to restructure)
The issue body is `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/issue-draft-contract-20261127/FINAL-body.md`. Decisions and questions appear in four places; the HUMAN one is the primary target:
1. **Human block, the table headed "🗳️ 4 decisions (answer in chat; no file needed)"**, inside the `[HUMAN]` block near the top. PRIMARY target.
2. **Pick-up note, "Decisions: made, open, forbidden"**: the "Already made", "Open" (D1 to D4, each with facts, options, recommendation) and "Forbidden" lists. The "Open" part is a decisions section too; the AI-agent side of the same decisions.
3. "Done when", Part C "owner-only decisions" (one line, C1 to C5).
4. "Relevant files", F "Past, present and future decisions that bind this work".
Treat 1 as the deliverable; propose how 2, 3 and 4 relate (merge, point to 1, or keep as agent-side record) with the least change.

## What the Decide skill produces (the schema your section must be able to hold)
The other session in this worktree is designing a repeatable "Decide" pipeline (skill or agent) that turns open decisions into a pack a stranger can decide from. READ, in this order:
1. `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/00-LAUNCH-BRIEF.md` (the 11 questions the pipeline must answer)
2. `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/03-EXEMPLAR-decision-pack.md` (the target quality: per decision card: decision and why now; options table with for and against; recommendation with confidence; validation and what the author checked personally; implications for named issues; "would flip" conditions; a "sentence for the owner"; a re-evaluation table when the owner's what-if changes the answer)
3. `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/04-COUNTEREXAMPLE-original-summary.md` (what must never be produced)
4. `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/02-PROCESS-EVALUATION.md` (sections 4 to 6: failure modes and root causes)
5. The spec the brainstorm produced so far: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/merged-requirements.md` (65 KB; it is the newest and most authoritative source for the schema). Read especially section 2 (output schema, durable pack and chat view), section 3 (authority labels and record legends), section 5 (classification), section 8 (sensitivity), section 9 (recording) and section 1 (blind-reader test). Also `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/seed-brief.md` and `return-contract.yaml` in the same folder. If the spec and the exemplar disagree on a field, prefer the spec and say so.

From these, extract the exact per-decision fields, labels and rules the Decide skill will emit (for example: authority label per premise and the rule that only owner labels may be reported as decided; classification: decided, locked in by another decision, moved to another issue, or open; options with for and against; a recommendation with a confidence figure; "validated by" with what was checked personally; implications; "would flip" conditions; one decision at a time with answer lines; a sentence the owner can answer with; durable file versus chat view; no length compression of a decision deliverable). Do not copy the spec: cite its section numbers.

## Content to use as the worked example (do not invent; mark absent parts N/A)
The four real decisions of this issue are in the human block and the Pick-up note of FINAL-body.md (D1 what happens to issue 534; D2 rulebook fix only or also a status change; D3 where the status change lives; D4 which base branch). Every fact for them is already in FINAL-body.md; verify against it, and mark an authority label honestly: none of D1 to D4 has been answered by the owner yet, so none may be shown as decided. The "Already made" decisions (for example the watcher never relaunches an unknown launch, owner rule R38 adopting PR 707, the typed-go rule) have owner or contract authority: label what you can verify from `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/` and the contract, and mark the rest UNVERIFIED rather than guessing.

## What to deliver
Write ONE markdown file containing:
1. **Section layout (the restructured decisions and questions section), human first.** A complete, ready-to-paste replacement for the human "4 decisions" table. It must hold all Decide fields for each decision, in a layout that stays readable on GitHub (tables, collapsed `<details>` per decision if useful, emoji as section markers, at most two GitHub alerts, never nested or adjacent; check against GitHub docs: five alert types NOTE, TIP, IMPORTANT, WARNING, CAUTION). It should work for 1 decision or for 20: show a short at-a-glance index plus one card per decision. Compactness matters: the human reads the index first and opens a card only for the decision in hand.
2. **The card template** with every Decide field, each labelled REQUIRED or OPTIONAL, and what to write when absent (`N/A`). Include the authority label legend and the classification states, plus a one-line meaning for each, written for a human.
3. **The four real decisions D1 to D4 rendered in that layout** (facts from FINAL-body.md only; unknown fields are `N/A`; confidence figures only where a source gives one, otherwise `N/A`; show the recommendation as the agent's, not the owner's).
4. **Agent-side mirror:** how the Pick-up note's "Decisions: made, open, forbidden" and Part C should change, with the least edit (at most a short list of the exact replacements), so the two sides cannot disagree. State which side wins on conflict.
5. **Outside-section changes** (expect none or one line each) and **Open questions for the Decide-skill session** (anything in its spec that your layout needed and does not define, or defines ambiguously; cite the section).
6. **Self-check:** a table of every Decide field against where your layout puts it (field | where | REQUIRED/OPTIONAL | N/A rule), proving nothing is missing, and a 5-line list of the weaknesses of your own layout.

Write the file as a header stub first, then fill section by section. Return only the file path and a 4-line summary of what is distinctive about your layout.
