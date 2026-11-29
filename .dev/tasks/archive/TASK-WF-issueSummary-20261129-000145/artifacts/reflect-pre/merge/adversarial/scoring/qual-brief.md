# Qualitative Scoring Brief (Step 3, position-bias mitigated, CEV)

A = /home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial

You are an independent evaluator. You are not an advocate and you did not take part in the debate. You score each of the three variants against the same 30 binary criteria. Another evaluator scores them in the opposite order; you will not see its work.

## Read

1. /home/coder/.claude/skills/sc-adversarial-protocol/refs/scoring-protocol.md section A.2 (the 30 criteria, CEV rules) and A.5.
2. A/debate-rules.md (ground-truth sources, grading rules).
3. The variants: A/variant-1-original.md, A/variant-2-original.md, A/variant-3-original.md.
4. The completed debate rounds: A/transcripts/round1-advocate-{1,2,3}.md, A/transcripts/round2-advocate-{1,2,3}.md, the mechanical Round 2 tally A/scoring/convergence-round2.md, and A/invariant-probe.md. (The assembled A/debate-transcript.md is written after scoring starts and adds no new card-level evidence; do not wait for it.) Use them to learn which card claims the debate found true or false, then confirm any such claim yourself against the cited repository lines before you rely on it for a correctness verdict.
5. Ground-truth files as needed.

## How to read the criteria for this artifact type

The artifact type is a reflect UC-1 reviewer card: a short pre-execution review of a plan, listing deviation findings with category, label, grade, location, consequence and evidence. Read every criterion literally for that artifact type and do not relax it. Examples of the literal reading:

- Completeness 1 "Covers all explicit requirements from source input": the card's audit reaches every explicit requirement of the plan's source and governing story, not only its assigned slice.
- Completeness 4 "Defines success/completion criteria": the card states what would make its findings resolved (a correction with a checkable success condition) or the rule its verdict follows.
- Completeness 5 "Specifies what is explicitly out of scope": the card says what it did not check or verify.
- Correctness 1 "No factual errors or hallucinated claims": NOT MET if any finding states something the cited lines do not support (check the lines).
- Risk Coverage 1 "Identifies at least 3 risks with probability and impact assessment": both probability (or likelihood) and impact must be stated for at least 3 risks.
- Invariant & Edge Case 1-5: the card itself identifies the named kind of boundary/state/guard/count/interaction issue in the plan.

MET requires a specific quote or line reference from the variant. If you cannot cite one, the verdict is NOT MET ("No evidence found: searched sections [list]"). No partial credit.

## Output: exactly one file, your assigned path

STUB FIRST (all headings with `<!-- TODO -->`), then fill one dimension at a time, evaluating the variants in YOUR ASSIGNED ORDER inside every table and every dimension.

```markdown
# Qualitative Scoring Pass <1|2> (order: <V1, V2, V3 | V3, V2, V1>)

## Completeness
| Criterion | Variant | Claim | Evidence | Verdict |
|---|---|---|---|---|
| C1 Covers all explicit requirements | V<first> | ... | <quote or variant line, or "No evidence found: searched ..."> | MET/NOT MET |
... 5 criteria x 3 variants = 15 rows, variants in your assigned order

## Correctness
(same, criteria K1-K5)

## Structure
(same, criteria T1-T5)

## Clarity
(same, criteria L1-L5)

## Risk Coverage
(same, criteria R1-R5)

## Invariant & Edge Case Coverage
(same, criteria E1-E5)

## Summary
| Dimension | V1 | V2 | V3 |
|---|---|---|---|
| Completeness | n/5 | n/5 | n/5 |
| Correctness | ... |
| Structure | ... |
| Clarity | ... |
| Risk Coverage | ... |
| Invariant & Edge Case | ... |
| Total | n/30 | n/30 | n/30 |
```

Criterion IDs: Completeness C1-C5, Correctness K1-K5, Structure T1-T5, Clarity L1-L5, Risk Coverage R1-R5, Invariant & Edge Case E1-E5, numbered in the order scoring-protocol.md A.2 lists them. The Verdict cell holds exactly `MET` or `NOT MET`.

Write only your assigned file. No product edits, no git, no mutating Bash, no network, no headless claude. Return only the path and a one-line status.
