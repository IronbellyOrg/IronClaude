# Three competing proposals (written inline by ONE agent as three personas; no sub-agents ran, no model rotation happened; `--models sonnet,haiku` could not be honoured without agents)

## P1 - Architect: "Load on demand"
Split the big gate agents. rf-qa-qualitative keeps a core (about 35 KB: principles, severity rule, output format, critical rules); each of its 8 phase sections (PRD, report, TDD, tech-ref, ops-guide, README, task, doc) moves to a ref file the agent Reads when the orchestrator names the phase. rf-qa does the same for its 4 gates. Move the orchestrator section out too.
- Saving: rf-qa-qualitative about 55 KB (about 20K tokens) per session; rf-qa about 20 KB.
- Cost: a new silent failure mode: the agent can skip the Read. Needs a report line proving the ref was loaded and an orchestrator check. Pinned tests rewritten.

## P2 - QA/risk reviewer: "Frontmatter only, bodies byte-identical"
Remove `memory: project` from the six rf agents with zero memory use. No body text changes. Add a test that only an allow-list of agents declares `memory:`.
- Saving: about 13.1 KB (about 4.8K tokens) per session on those six types.
- Cost: none on gate text. Risk: an agent loses a memory feature it never used.

## P3 - Refactorer: "One copy of the orchestrator duty"
Replace the 15 KB orchestrator section in rf-qa, rf-qa-qualitative and rf-analyst by a 2 KB stub (keep the sentence the agent itself uses: how to list a synthetic-dnsp row), and keep the full DNSP contract once, in the orchestrating skill/ref and in the agent template. Rewrite the five test_dnsp tests to pin the single new location and the stubs.
- Saving: about 13 KB (about 4.8K tokens) per session on three types.
- Cost: removes a deliberate four-site redundancy (R-122); tests must be rewritten.
