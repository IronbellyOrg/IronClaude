# Base selection: `/sc:release` spec variants

Inputs: the three variants (`variant-1-opus-architect.md`, `variant-2-sonnet-refactorer.md`, `variant-3-haiku-qa.md`; model names are labels only, no agent had a model set), `debate/scoring-matrix.md`, and the scoring files under `scoring/` (`quant.py`, `quant.md`, `qual-pass1.md`, `qual-pass2.md`, `disagreements.py`, `disagreements.txt`). Formula: `variant_score = 0.50 x quant_score + 0.50 x qual_score`.

## Quantitative scoring (50% weight)

Computed by `scoring/quant.py` (run with `uv run python`, twice, identical output). Details and the intra-variant contradictions with line numbers are in `scoring/quant.md`.

| Metric | Weight | V1 architect | V2 refactorer | V3 QA |
|---|---|---|---|---|
| RC requirement coverage | 0.30 | 0.9831 (58/59) | 1.0000 (59/59) | 0.9661 (57/59) |
| IC internal consistency | 0.25 | 0.9777 (4 in 179 claims) | 0.9778 (3 in 135) | 0.9704 (5 in 169) |
| SR specificity | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| DC dependency completeness | 0.15 | 1.0000 (182/182) | 1.0000 (133/133) | 1.0000 (98/98) |
| SC section coverage | 0.15 | 1.0000 (13 H2) | 1.0000 (13 H2) | 1.0000 (13 H2) |
| **quant_score** | | **0.9893** | **0.9944** | **0.9824** |

The whole spread is 0.012. SR, DC and SC saturate for all three, so only RC and IC separate them; `scoring/quant.md` says the IC layer rests on one reader's judgement and moves about 0.005 per item.

## Qualitative scoring (50% weight): additive binary rubric, 30 criteria

Two independent passes with Claim-Evidence-Verdict rows (`scoring/qual-pass1.md` in order V1, V2, V3; `scoring/qual-pass2.md` in order V3, V2, V1). Neither evaluator read the debate files or the other pass.

| Dimension (max 5) | V1 | V2 | V3 |
|---|---|---|---|
| Completeness | 5 | 5 | 5 |
| Correctness | 2 | 4 | 2 |
| Structure | 5 | 5 | 5 |
| Clarity | 5 | 4 | 4 |
| Risk coverage | 4 | 4 | 4 |
| Invariant and edge-case coverage | 5 | 5 | 5 |
| **Total of 30** | **26** | **27** | **25** |
| **qual_score** | **0.8667** | **0.9000** | **0.8333** |

Not-met items after resolution: V1 K1 (30 vs 29 pinned commands), K3 (labels C1 to C9 reused for rehearsal cases), K4 (tag check "before the push" against the push-then-prove step), R1. V2 K4 (two PRs against three PRs), L1 (nothing says the PR head must equal the record commit before the merge), R1. V3 K2 (its own recovery path P1 is refused by its own `PRE_ANCESTOR`), K3 (step and Step numbering collide), K4 (script scope sentence differs between two places), L1 (release-prep location left as "preferably ... otherwise"), R1. R1 (a probability and impact for at least three risks) is met by none of the three.

### Edge-case floor check

All three variants score 5 of 5 on Invariant and edge-case coverage in both passes, so the floor (at least 1 of 5) is met and no variant is ineligible.

## Position-bias mitigation

The passes agreed on 83 of 90 criterion-variant pairs; `scoring/disagreements.py` lists the 7 that differ (`scoring/disagreements.txt`). Each was re-evaluated by the orchestrator against the variant text with both pieces of evidence in view; that verdict is final.

| Criterion | Variant | Pass 1 | Pass 2 | Final | Reason (evidence checked) |
|---|---|---|---|---|---|
| K2 | V3 | MET | NOT MET | NOT MET | V3 P1 row (line 226: "a new release PR merges on top") against R-1.7 `PRE_ANCESTOR` (line 68: refuse when the previous release was not merged back). After a bad untagged merge the new run is refused. Advocate 3 conceded the same resume hole (round1-advocate-3 concession 2). |
| K4 | V1 | NOT MET | MET | NOT MET | Tag check "before the push" (R-3.2, line 158) against the one-line create and push (C7, line 109); `quant.md` V1 item 1 pins both lines; X-003 in the diff analysis. |
| K4 | V2 | MET | NOT MET | NOT MET | "Land it in two PRs" (line 18) against "three small PRs" (line 302); `quant.md` V2 item 3 pins both lines. |
| K4 | V3 | MET | NOT MET | NOT MET | `quant.md` finds 5 intra-V3 conflicts independently, among them line 17 against line 263 and line 68 against line 226. |
| L1 | V2 | MET | NOT MET | NOT MET | The merge line pins a head read from the PR, and no sentence says it must equal the record commit before the merge (advocates 1 and 3 found this independently in Round 1). |
| L1 | V3 | NOT MET | MET | NOT MET | Release-prep location left open ("preferably into DAILY ... otherwise ... Brief 2 owns which"); same standard as V2's L1 miss. |
| S2 | V3 | NOT MET | MET | MET | Heading depth has no gaps or orphans (H2 sections, H3 only inside section 9); V1 passed the same test in both passes with a similar mix. |

Disagreements found: 7 of 90 pairs. The final verdict equals pass 1 in 2 cases (K4 V1, L1 V3) and pass 2 in 5 cases (K2 V3, K4 V2, K4 V3, L1 V2, S2 V3), so each pass was overruled at least once and neither position-order dominated. In 6 of the 7 the final verdict is NOT MET, so the resolved totals sit at or below the more generous pass for every variant (V2 29 and 27 became 27; V1 26 and 27 became 26; V3 26 and 26 became 25).

## Combined scoring

| Variant | quant (x0.50) | qual (x0.50) | Combined |
|---|---|---|---|
| V1 opus:architect | 0.4947 | 0.4333 | 0.9280 |
| V2 sonnet:refactorer | 0.4972 | 0.4500 | **0.9472** |
| V3 haiku:qa | 0.4912 | 0.4167 | 0.9079 |

Ranking: V2, V1, V3. Margin between the top two: 0.0192 (1.9 percent).

### Tiebreaker

The top two are within 5 percent, so the tiebreaker protocol applies. Level 1 (debate performance, points won in the per-point scoring matrix `debate/scoring-matrix.md`): V2 18, V1 1, V3 8, hybrid 6, equal 2. V2 wins at level 1; levels 2 and 3 are not reached. Tiebreaker applied: yes (level 1), and it agrees with the combined-score order.

## Selected base: Variant 2 (sonnet:refactorer)

**Why.** Highest combined score, the only variant with perfect requirement coverage, the leanest shape (one command mode, four files, nine H2 headings kept, page structure test untouched), the only one whose Round 1 position already matched the shared rule "smallest design" and size ceilings, and it won the most debated points (18 of 36).

**Strengths to preserve from V2.** One command mode with one read-only `--check`; the page remains the home of the pinned write lines; nine H2 headings and eight anchors unchanged (`test_release_procedure.py:189-210`); `git show <commit>:<path>` reads with no checkout; version in two places because `superclaude --version` prints `__version__` (`main.py:19`); promote the prep PR's merge commit, not a later DAILY tip; three small PRs; honest "what would bring it back" for each cut; one fixed Coder sentence plus the owner's Coder-text edit; the six untagged promotions fact and the owner question (Q7).

**Strengths to incorporate from the non-base variants (these feed the refactor plan).**

| From | Strength | Debate evidence |
|---|---|---|
| V3 | One script that is the only place the merge and the tag are typed, narrowed to two writers; each takes no sha or option | all three advocates, Round 2 (C-005, S-002, X-001) |
| V3 | Pin from the record, never from the PR; fresh `git ls-remote` before each outward step | R-1.3; A-005; round1-advocate-2 concession 2 |
| V3 | Tag: create, compare the peel, then push (two independent sources) | C-007, X-003 unanimous; R2-A2 row 2 |
| V3 | Merge-back rule that survives fixes already flowed back (subset, not equal); full shas in `fixes` | C-008, X-010 |
| V3 | Evidence on the record issue; also posted on every stop | S-004 unanimous |
| V3 | Fix forward by default; a revert only as the owner's separate decision with the warning | C-011, X-004 |
| V3 | The 15-row edge-case table, the named stop codes (kept to 12, one failing case each), the cross-brief handoff list, `NO_CHECKS` rule | U-016, U-017, U-020; R2-A3 section 6 |
| V1 | Approval read before the owner is asked; one go | C-006, V1 R-4.3, R-4.5 |
| V1 | The reason not to open the release PR with `/sc:pr-submit` (its fix loop pushes to the PR head, now STAGING) | U-006 |
| V1 | Idempotent writers that print `already_final`; resume text | C-014 |
| V1 | Gate-verdict table naming the evidence and the catch history (G2 moves before the merge plus tree equality) | C-003, C-004 |
| V1 | `last_good_pin` in the Coder report (RELEASE tip before the merge) | U-007 |
| Debate (new) | Repository settings `squash`, `rebase`, `auto` off, read by `before`; owner switches them off | C-009 (A2, A3) |
| Debate (new) | G5 and G7 result lines in the record, shown at the go prompt | X-007 |
| Debate (new) | Retire check: newest `v*` tag must be in `SOURCE_TAGS`; hash equality is the prep PR's job; optional `fetch-tags` try | C-016 |

**Not taken.** V1: the `prep` mode, `type` field, `ghr` wrapper, `banned-options.txt`, `facts.env`, `--dry-run`, `--scratch`, 12 headings, 11 files. V3: two goes, `scorecard` and `blocking_open` refusals, a generator run in the preflight, `RELEASE_SCRATCH_REPO`, 45-key evidence block, 14 start codes.
