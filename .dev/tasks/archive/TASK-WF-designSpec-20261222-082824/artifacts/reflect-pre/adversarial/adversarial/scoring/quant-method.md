# Quantitative layer: method (issue 1301 plan review, cards V1 and V2)

Definitions: `~/.claude/skills/sc-adversarial-protocol/refs/scoring-protocol.md`, section A.1 (lines 7-98).
`quant_score = RC*0.30 + IC*0.25 + SR*0.15 + DC*0.15 + SC*0.15`.

## Reproduce

D = `/home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/artifacts/reflect-pre/adversarial/adversarial`

```
cd /home/coder/workspaces/worktrees/IronClaude/issue-1301
uv run python -I "$D/scoring/quant/quant.py"
```

It reads `variant-1-original.md`, `variant-2-original.md`, `diff-analysis.md`, and writes `scoring/quant.json` and `scoring/quant/detail.json` (all counts, matched sentences, sensitivity). No randomness; run twice and compared with `cmp`: byte-identical. Numbers are rounded to 9 places.

## Results

| | RC | IC | SR | DC | SC | quant_score |
|---|---|---|---|---|---|---|
| V1 | 0.933333333 | 1.0 | 1.0 | 1.0 | 1.0 | 0.98 |
| V2 | 1.0 | 0.842105263 | 1.0 | 1.0 | 1.0 | 0.960526316 |

## Text scanned

The `card_text` body of each card, de-indented, minus headings (`## ...`), blank lines, the fenced findings-v2 block, and the `reviewer_model_self_report` line. Statements are sentences: each line loses its list marker (`-`, `1.`, `F1.`) and is split where `.`, `!` or `?` is followed by a space and a capital, backtick, quote or bracket. Dropped: sentences under 4 words and lead-in lines ending in `:` of 8 words or less. Result: V1 44 substantive sentences, V2 19.

## RC (requirement_coverage)

The source requirements are the five review-brief obligations, so the protocol's "no formal IDs, use topic matching" edge case applies. Each obligation scores 0 to 1 and RC is the mean of the five.

- (a) verdict: a `verdict: PASS|FAIL` line. V1 1, V2 1.
- (b) every defect with plan and spec file:line evidence: each numbered or `F<n>.` item under "Deviations and gaps" (with its continuation lines up to the checked-statement) must hold a plan line cite (`plan line N` or `TASK-WF-....md:N`) and a spec or source cite (`source.md:N`, a `src/` path, or `file.py:N`). Score = items passing / items. V1 2 of 3 (item 3, the Task 4 edge-row Note, cites reader code lines but no plan line), V2 1 of 1.
- (c) findings-v2 block: present, every line is JSON with `id`, `severity`, `blocking`. V1 1, V2 1.
- (d) statement of what was checked: "What I checked" or "I checked" in the prose. V1 1, V2 1.
- (e) `reviewer_model_self_report:` line with non-empty text. V1 1, V2 1.

V1 RC = (1 + 2/3 + 1 + 1 + 1) / 5 = 0.933333. V2 RC = 1.0.
Sensitivity: if item 3 of V1 is read as a note and not a defect, (b) is 1 and V1 RC = 1.0 (quant 1.0).

## IC (internal_consistency)

IC = 1 - contradictions / scorable claims.

- Scorable claims = substantive sentences that carry no vague indicator (the protocol excludes only vague statements). Both cards have zero vague sentences, so V1 = 44, V2 = 19.
- Contradictions = X rows of `diff-analysis.md` (X-001 to X-004, verified present by the script) whose "Truth per the live files" paragraph calls that variant's own statement false, overstated, mis-cited or stale.
  - V2: X-001 (PASS verdict called a wrong premise), X-002 (the "no blocking plan defect" claim called wrong), X-004 (the blanket "plan already includes the missing obligations" called incomplete, counted as overstated). 3.
  - X-003 is not counted for V2: its truth line says only that V1 is true and calls no V2 statement false. If counted, V2 IC = 1 - 4/19 = 0.789474.
  - V1: 0. No X row faults V1. The label mismatch (card says "Medium", block says MAJOR) and the Task 7 over-listing sit in S-004 and C-006, which are not X rows, so they are not counted. If both were counted, V1 IC = 1 - 2/44 = 0.954545.
- V1 IC = 1.0. V2 IC = 1 - 3/19 = 0.842105.

## SR (specificity_ratio)

Used the operational formula at protocol line 72: `SR = concrete / (concrete + vague)`.
- Concrete statement: has a digit, a backticked name, a quoted phrase of 3+ characters, a file name (`.md .py .json .yaml`) or a PASS/FAIL/MAJOR/MINOR token.
- Vague statement: has one of `appropriate, as needed, properly, adequate, should consider, might, various, best practices, industry standard, etc.` (the protocol's list).
- V1: 37 concrete, 0 vague. V2: 6 concrete, 0 vague. Both SR = 1.0, so this metric does not separate the cards.
- The table row (protocol line 17) reads "concrete / total substantive statements". Under it SR is V1 0.840909 (37/44) and V2 0.315789 (6/19), and the quant scores would be V1 0.956136, V2 0.857895 (stored as `alt_quant_if_SR_table_variant` in `detail.json`). Not used in `quant.json`.

## DC (dependency_completeness)

Internal references only (references to the plan, the spec, the coverage file or another card are external and excluded, per the protocol's edge case). Patterns scanned: a bare `F<n>` in prose (not the definition, not "the T1 card's F1", which names another card), and "named/listed/stated/described above|below". A reference resolves when an `F<n>` id exists in the findings block or as an `F<n>.` item, or (for "above") a backticked path appears earlier in the card.
- V1: 0 internal references (its only `F1` mention is another card's), so DC is vacuously 1.0 (nothing dangling).
- V2: 1 ("the nested file named above"), resolved by the backticked coverage-file path in F1. DC = 1/1.
- Sensitivity: if the `refs` REQ ids in the findings block were counted as internal, they have no definition in either card, and DC would fall (V1 0/3, V2 1/3). They name requirements in another document, so they are excluded.

## SC (section_coverage)

H2 headings outside code fences, in the de-indented card body: V1 2 ("Deviations and gaps", "Findings block"), V2 2 (same names). Max is 2, so SC = 1.0 for both.

## Limits

- IC claim counting and the contradiction attribution are the judgement parts. RC (b) is strict on item 3 of V1. SR and DC do not separate the cards. The only separation comes from RC(b) (V1 lower) and IC (V2 lower).
- The X-row attribution comes from the diff-analysis prose, which was not re-verified here.
