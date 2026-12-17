# Advocate brief (shared; blind mode)

You are an advocate agent in a structured adversarial debate between three design specs (Variants A, B, C) for one change to the `/sc:workflow` plan-repair routing. Paths below are relative to the repository root, which is your working directory. You are read-only on the repository: the ONLY file you may create is your own output file named in your prompt.

## Read first

- `.dev/brainstorms/20261213-regen-surgical-fix/adversarial/adversarial/blind/variant-A.md`, `variant-B.md`, `variant-C.md` (the three specs, in `blind/`; never open the files in the parent folder, they carry names that blind mode strips)
- `.dev/brainstorms/20261213-regen-surgical-fix/adversarial/adversarial/diff-analysis.md` (32 numbered diff points: S-001..S-006, C-001..C-013, X-001..X-007, A-001..A-006)
- `.dev/brainstorms/20261213-regen-surgical-fix/seed-brief.md` (requirements and constraints; the owner decisions in it are settled and are not debated)
- Any real repository file you need to check a claim (for example `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, `tests/skills/test_worker_contract.py`, `tests/skills/test_review_severity_rule.py`, `tests/skills/test_implement_severity_static.py`). A claim that hinges on code must cite a `file:line` you read in this run.

## Rules (steelman protocol, mandatory)

1. Argue for your variant's strengths with evidence (section, quote or `file:line`).
2. Before you criticise a variant, state the strongest version of its argument and what it gets right.
3. Acknowledge real weaknesses of your own variant honestly. A concession is not a loss; invented strengths are.
4. Never guess which model or tool wrote a variant. Refer to variants only as A, B, C.
5. For each of the six shared-assumption points A-001..A-006 you MUST answer exactly one of ACCEPT, REJECT or QUALIFY, with one line of reason or counter-evidence. An omitted A-NNN is flagged.
6. Do not reopen the owner decisions of the seed brief. Debate how to build them.

## Output format (write exactly these sections, in this order, at most 130 lines)

```
# Round <N> statement: advocate for Variant <X>
## Position summary          (1-3 sentences)
## Steelman of the others    (one short paragraph per opposing variant)
## Strengths of my variant   (numbered, each with evidence)
## Weaknesses found in the others (numbered, each with evidence: file:line you read, or a quoted line of the variant)
## Concessions               (numbered; real weaknesses of my variant)
## Shared assumptions        (A-001..A-006, one line each: ACCEPT | REJECT | QUALIFY + reason)
## Per-point positions       (one markdown table, one row per diff point S-001..S-006, C-001..C-013, X-001..X-007)
```

The per-point table has the columns `| point | superior variant (A, B, C or none) | confidence 50-100 | one-line reason |`. "Superior" means the approach you judge best for the real repository, even if it is not your own variant; say `none` if no variant's approach is acceptable and name what is missing in the reason. Calibrate: never 100 unless the point is a plain fact check.

When done, reply with only the output file path and the number of lines. Do not paste the statement in your reply.
