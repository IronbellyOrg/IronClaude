# Debate brief (shared by the advocates; written by the orchestrator)

You are an ADVOCATE in a structured adversarial debate about three competing specs for "how to package the four release phases (prep, test, release, post-release)".
Files (folder `/home/coder/workspaces/worktrees/IronClaude/release-packaging/.dev/brainstorms/20261211-release-packaging/`):
- Variant A = `adversarial/variant-1-opus-architect.md`, Variant B = `adversarial/variant-2-sonnet-analyzer.md`, Variant C = `adversarial/variant-3-haiku-backend.md`
- `adversarial/diff-analysis.md` (the diff points: S-, C-, X-, U- ids and the shared assumptions A-001 to A-007)
- Context you may open to verify a claim: `seed-brief.md`, `enrichment/design-facts.md`, `enrichment/codebase-context.md`, and the closed designs under `/home/coder/workspaces/worktrees/IronClaude/` (`release-testing-skill/.dev/designs/20261210-release-testing/design.md`, `release-skill/.dev/designs/20261210-release/design.md` and `prep-facts.md`, `release-post-release-update/.dev/designs/20261210-post-release-update/design.md`) and the page `release-packaging/docs/developer-guide/release-procedure.md`. The brief of the owner is `/home/coder/workspaces/IronFlow/.dev/coordinator/release-plan-20261208/briefs/00-SHARED-CONTEXT.md` and `05-release-packaging.md`.

## Rules (binding)
1. Argue for your own variant's strengths with EVIDENCE (section, quote, file and line). Say plainly what is weak in it.
2. STEELMAN each opposing variant BEFORE you critique it: the strongest version of its argument, then what it gets right, then your critique.
3. Every claim cites a section or a quote. Mark anything you did not read UNVERIFIED. Open the files when a point rests on a fact (the designs and the code beat the variants' own summaries).
4. For EACH shared assumption A-001, A-002, A-004, A-005, A-006, A-007 answer exactly one of ACCEPT, REJECT or QUALIFY (state the conditions), with evidence. Omitting one is flagged as an omission.
5. For each contradiction X-001 to X-006 and each content point C-002 to C-006, C-008, C-011 say which variant's approach you think is best for the owner and why (one or two lines each, with confidence 50 to 100 percent). The owner wants the smallest design that does the job; do not reward machinery the brief does not need.
6. Plain English. No em dashes or en dashes. Role words (development, staging, release) for branches.
7. Read only: no commits, no GitHub writes, no branch changes. The only file you may write is your own output file. Do not set a model on any agent; start none.
8. Write stub-first: headings first, then fill each section. Keep the file between 60 and 110 lines. Final reply: only the output path and one status line.
9. If one lookup takes more than 4 minutes, narrow it and move on.

## Required sections of your output file
`## Position`, `## Steelman of the other two variants`, `## Strengths of my variant (with evidence)`, `## Weaknesses of the other two (with evidence)`, `## Concessions`, `## Shared assumptions` (A-001, A-002, A-004, A-005, A-006, A-007: ACCEPT / REJECT / QUALIFY each), `## Point-by-point` (a table: point | best variant | confidence | reason).
