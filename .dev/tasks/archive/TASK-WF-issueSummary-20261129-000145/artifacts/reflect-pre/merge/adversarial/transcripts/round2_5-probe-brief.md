# Round 2.5 Invariant Probe Brief (fault-finder)

ROUND 2.5: INVARIANT PROBE — FAULT-FINDER AGENT

You are an independent fault-finder. Your job is NOT to advocate for any variant. Your job is to find invariant violations, boundary-condition errors and hidden assumptions in the EMERGING CONSENSUS of the debate, which is the consensus about how three reviewer cards should be merged into one verdict on a plan.

A = /home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial

## Inputs

- EMERGING CONSENSUS: A/scoring/convergence-round2.md (mechanical per-point tally after Round 2: agreed winner and agreed grade per point). Use it with the transcripts to state the consensus you are probing: which findings are upheld, their grades, which are dropped, and the corrections the advocates proposed.
- DEBATE TRANSCRIPTS: A/transcripts/round1-advocate-{1,2,3}.md and A/transcripts/round2-advocate-{1,2,3}.md
- DIFF ANALYSIS: A/diff-analysis.md
- A/debate-rules.md (binding lead rules 1-10 and grading rules), the variants, the plan, source.md, story 915.md, and any repository line you need. Read every line you cite.
- No branch-trace.md artifact exists for this debate; for sufficiency_challenge give an inline source-file enumeration in EVIDENCE.

## Scope limit (lead rule 10)

You may not add new findings about the plan that no input card contains. Your findings are about the MERGE: whether the consensus treatment of the existing findings (dedup, grades, corrections, dropped items, verdict) holds up. Examples of in-scope probes: a proposed correction that would itself break a lead rule or another planned check; two agreed corrections that interact; a dedup that silently drops content from one card; a grade that rests on a precondition nobody verified; a "this correction resolves the finding" claim that a downstream gate in the plan would still defeat.

## INSTRUCTIONS

Systematically probe each of the 6 categories below. For each category, identify specific assumptions in the consensus that could be violated. Category 6 (sufficiency_challenge) is always-on.

CATEGORY 1: STATE VARIABLES
- What state is implicitly assumed to persist between operations (for example the project `.claude/agents/` folder, session-start discovery, staged versus gitignored paths)?
- Are there initialization assumptions that could be violated?
- Do agreed approaches assume state managed differently by variants?

CATEGORY 2: GUARD CONDITIONS
- What preconditions does the consensus implicitly rely on?
- Are there missing null/empty/boundary checks in the agreed corrections?
- Do guard conditions contradict assumptions elsewhere (lead rules, the headless hold, alias-only skills/commands, #916 boundary)?

CATEGORY 3: COUNT DIVERGENCE
- Do counts agree across consensus points (number of upheld findings, blocking count, label HIGH count, finding_counts that the merged verdict will report)?
- Are there off-by-one risks (for example a finding counted twice after dedup, or a dropped finding still counted)?

CATEGORY 4: COLLECTION BOUNDARIES
- What happens at the empty or single-element edge (for example a correction whose evidence result may be empty, a pilot with zero served-model evidence)?
- Are there implicit ordering/uniqueness assumptions (for example ID source order, alias suffixing)?

CATEGORY 5: INTERACTION EFFECTS
- Do any two agreed corrections interact in untested ways (for example the scratch-agent removal correction and a probe that needs a scratch agent; the named-exception test line and later #916/#572 edits; the slot-reserve correction and the Decided block's "eval slot-map data" folder)?
- Are there ordering dependencies between corrections?

CATEGORY 6: SUFFICIENCY CHALLENGE
- For each upheld Blocking finding, the consensus claims "correction X resolves finding Y". Name at least one downstream condition that, if true, would falsify the claim that the correction ALONE resolves it.
- If no such condition exists, prove it by an inline source-file enumeration of every gate between the correction and the plan's acceptance check. Do not assert "no such condition" without evidence.

## OUTPUT

Write exactly one file: A/invariant-probe.md. STUB FIRST with the headings below and `<!-- TODO -->`, then fill.

```markdown
# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Consensus probed: <short statement of the emerging consensus, with the convergence-round2.md reference>

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | <state_variables|guard_conditions|count_divergence|collection_boundaries|interaction_effects|sufficiency_challenge> | <assumption> | <ADDRESSED|UNADDRESSED> | <HIGH|MEDIUM|LOW> | <full path:line references to transcripts, diff analysis or repository> |

## Summary

- **Total findings**: <n>
- **ADDRESSED**: <n>
- **UNADDRESSED**: <n>
  - HIGH: <n>
  - MEDIUM: <n>
  - LOW: <n>
- Per category: <counts>
```

Status: ADDRESSED = the consensus (transcripts) already handles it; UNADDRESSED = it does not. Severity: HIGH = correctness risk to the merged verdict or a correction, MEDIUM = robustness risk, LOW = style/preference risk. Use exactly those tokens. Cover all six categories with at least one row each (a category with nothing wrong gets an ADDRESSED row explaining what you checked). Zero UNADDRESSED HIGH items is a valid outcome; never invent one.

Write only A/invariant-probe.md. No product edits, no git, no mutating Bash, no network, no headless claude. Return only the path and a one-line status.
