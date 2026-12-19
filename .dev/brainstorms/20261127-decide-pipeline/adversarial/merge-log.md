# Merge log: Decide merged-requirements.md

Output: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/merged-requirements.md`. Plan: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/refactor-plan.md`. Base: V2 (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/adversarial/variant-2-haiku-analyzer.md`). Other sources: V1 scribe, V3 architect, V4 qa (same folder). Run on 2026-11-27. No gh, orca or superclaude command was run.

## Applied changes
| # | Source (variant, section) | Target section | Status |
|---|---|---|---|
| 1 | V1 glossary idea; V2 status wording | 0 status, scope, glossary, contents | APPLIED; contents list with anchors added; nothing-is-built statement and R-019 to R-023 proposals stated |
| 2 | V2 s1 (base) | 1 | APPLIED |
| 3 | V4 s1 (tool-free reader, nine questions) | 1 | APPLIED; reader launched with no Read tool because finding-grader is blind by instruction only (R-009) |
| 4 | V1 s11 (manual replay gate) | 1 limits | APPLIED |
| 5 | V2 s2 (seven answers, field groups) | 2 | APPLIED |
| 6 | V3 `templates/card.json` | 2 | APPLIED as the single JSON source with JSON keys |
| 7 | V4 s2 (partial and empty rules) | 2 | APPLIED as READY, PARTIAL, EMPTY states |
| 8 | New: boundary rules 0, 1, 40 | 2 | APPLIED |
| 9 | Conflict 2 (BLOCKED plus dependents, PARTIAL, replaces V2 whole-pack FAIL) | 2, 10 | APPLIED |
| 10 | V2 s3 (base); V1 label table; V3 legend cache | 3 | APPLIED; cache keyed by record digest |
| 11 | Conflict 1 (OWNER routes a, b, c) | 3 | APPLIED exactly |
| 12 | Probe INV-008, INV-021 | 3 | APPLIED (caller text Unverified; login alone never counts) |
| 13 | V3 owner approval of legend before pack | 3 | SKIPPED per plan: replaced by verifier check, legend shown with first card |
| 14 | V2 s4 (base); V1 searched sources and quote re-fetch; V4 untrusted evidence | 4 | APPLIED |
| 15 | V2 s5 (base); V4 aliases, one disposition | 5 | APPLIED |
| 16 | Amendment 1 (edges.json) | 5, 8, 10 | APPLIED; edge direction from dependent to depended-on |
| 17 | V2 s6 (named defender per feasible option); V4 anonymized objections; V3 role table | 6 | APPLIED |
| 18 | V3 three evidence-cited claims per option | 6 | APPLIED as a warning flag only, per plan |
| 19 | Conflict 6 (independence unknown) | 6, 11 | APPLIED |
| 20 | V2 s7 (base); V1 quote re-fetch; V4 digest invalidation | 7 | APPLIED |
| 21 | Conflict 3 (repairs per card) | 7, 10 | APPLIED |
| 22 | Invariant probe INV-013 (BLOCKED cards) | 2, 7 | APPLIED |
| 23 | V2 s8 (base); V4 interacting conditions | 8 | APPLIED |
| 24 | Conflict 4 (re-entry order) | 8 | APPLIED |
| 25 | V2 and V4 s9 | 9 | APPLIED; conflict 9 (disclose race, read back) APPLIED |
| 26 | V2 s10; V4 s10 tables; six probe HIGH rows | 10 | APPLIED as 13 rows with enforcer and failing assertion |
| 27 | V3 s11 layout; amendments 7 and 8; reuse audit | 11 | APPLIED; conflicts 7, 8, 10, 11 included |
| 28 | V3 ten-agent list | 11 | SKIPPED per plan: five agent files plus briefs |
| 29 | V4 s11 plan and mutations; V2 and V3 tests | 12 | APPLIED as ten assertion groups |
| 30 | V2 and V4 budgets; INV-025; amendment 9 (conflict 5) | 13 | APPLIED with arithmetic |
| 31 | New risk table | 14 | APPLIED; includes V2 main weakness and cheapest control |
| 32 | Repo-claims verification; probe | 15 | APPLIED |
| 33 | All files | 16 | APPLIED, absolute paths |
| 34 | V3 ban on "all" or "both" | 2 | SKIPPED per plan: replaced by one-subject-one-action check |
| 35 | V1 confidence as owner-choice probability | 2, 6 | SKIPPED per plan: qualitative confidence naming the rival |
| 36 | V2 whole-pack FAIL | 2 | SKIPPED per plan (see 9) |
| 37 | Shared `decide` lens now | 11 | SKIPPED per plan: deferred until a second consumer exists |

## Judgement calls (not in the plan; flagged for the orchestrator)
- Section 15 lists "whether an owner-answer regeneration resets the two-repair count" as an owner decision; the plan and sources leave it open (probe INV-010).
- Section 13 proposes a per-run cap default of 1.5 times the batched total (about 45 and 350); this is the merger's judgement, labelled as such. The batched table (30 and 233 calls) is the merger's arithmetic from the plan's duties.
- The 150-word rebuttal limit comes from V1 and V3; the plan did not state one.
- Section 3 repeats V4's rule that a missing legend maps everything to Unverified.

## Post-merge validation
- Heading levels: one H1, then H2 sections numbered 0 to 16 in order; no H3 used. PASS (grep of `^## `).
- Internal cross-references: every "section N" reference points to N from 0 to 16 and the contents list anchors match the heading text. PASS (grep).
- Opus mentions: 2 lines, both "the opus alias is never used" statements (sections 6 and 11). PASS.
- Em or en dashes: 0 (grep for the two characters). PASS.
- Codes explained on first use: Q9, Q11, Q17, Q18, Q19, D11, INV-nnn, R-nnn, V1 to V4, BLOCKED, PARTIAL, `edges.json`, `E-TIER-UNAVAILABLE`, `panel resolve`, stoprule, finding-grader are explained in the section 0 glossary or inline. R-nnn first appears in section 0 status with an inline pointer to the glossary. PASS.
- Absolute paths: every file named has a full absolute path, with two exceptions that are stated in the text: the issue 409 record is a path read from the branch `origin/integration` (the matching checkout path is given and marked UNVERIFIED as present), and `src/superclaude` appears once as a maintainers' directory name (section 11) with its absolute prefix given in the same sentence.
- Word count: 9,252 by `wc -w` (about 8,550 words excluding table punctuation). This is above the plan's 5,500 to 7,500 target; the excess is the absolute paths, the five tables (fields, agents, reuse, failure modes, cost) and the required 11 sections plus risks. Not trimmed, to keep every concrete answer.
