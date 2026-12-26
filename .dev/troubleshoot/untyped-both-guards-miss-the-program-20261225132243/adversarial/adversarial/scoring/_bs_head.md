# Base Selection Report

Candidates, in input order: variant-1 (fix-1.md), variant-2 (fix-2.md), variant-3 (fix-3.md). The list was saved to `candidate-inputs.json` before any evaluation.

## Quantitative Scoring (50% weight)

Computed from the text of each variant, without judgement. The weighted results are in the validated block below.

| Metric | Weight | variant-1 | variant-2 | variant-3 |
|--------|--------|-----------|-----------|-----------|
| requirement_coverage | 0.30 | 8 of 8 source requirements referenced | 8 of 8 | 8 of 8 |
| internal_consistency | 0.25 | 1 contradiction in 20 scorable claims (the worktree edit against the owner's limit it states) | 0 contradictions in 30 scorable claims | 1 contradiction in 18 scorable claims ("stays byte for byte" against "a loop") |
| specificity_ratio | 0.15 | 87 concrete items, 0 vague words | 117 concrete items, 0 vague words | 72 concrete items, 0 vague words |
| dependency_completeness | 0.15 | no pointer to content defined elsewhere in the document (ratio taken as full) | none (ratio taken as full) | 3 pointers "as in fix 2" / "As fix 2"; 1 restates the content, 2 leave it undefined in the document |
| section_coverage | 0.15 | 6 of 6 top-level sections | 6 of 6 | 6 of 6 |

How the inputs were obtained:
- Source requirements (the shared Problem statement has no formal ids, so topic matching was used): the launch guard label recognises the second name; the raw send or ask pattern handles it; the worktree guard recognises it; nothing refused today becomes allowed; the quoted-message send stays refused; the plain send or ask under the second name stays allowed; the version line and its pins move together; a test plan with fail-first and stay rows. Each variant refers to all eight. This metric counts references, not whether the proposal satisfies the requirement; that is judged in the qualitative layer and in the debate.
- Concrete items and vague words: counted with `grep` over each `variant-N-original.md` (numbers and code spans against the vague-word list of the scoring reference).
- Sections: count of `## ` headings.

