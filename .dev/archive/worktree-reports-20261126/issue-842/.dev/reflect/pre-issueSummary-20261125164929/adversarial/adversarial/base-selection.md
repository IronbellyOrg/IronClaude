# Base Selection: reviewer-card comparison

Variant 1 = analyzer card (PASS). Variant 2 = qa card (FAIL). Plan and source.md were read to check every cited line.

## Quantitative scoring (50%)

| Metric | V1 | V2 | Basis |
|---|---|---|---|
| RC (requirements) | 6/6 = 1.0000 | 4/6 = 0.6667 | V1 names all six (verdict, plan:15,:29,:41,:45,:21,:46,:20,:19,:33). V2 covers file/content, feature-branch publication, single PR, one-file scope. It never mentions no-merge/no-default-push (INF-004) or the PR submission process (INF-006). |
| IC (consistency) | 1 - 1/10 = 0.9000 | 1 - 0/7 = 1.0000 | V1: F-3 ("executor must reorder") sits against "no unfollowable step found". V2: none found. |
| SR (specificity) | 12/14 = 0.8571 | 6/8 = 0.7500 | Vague items. V1: "covered in substance", "no invented requirement...". V2: "unrelated documentation or configuration changes", "checks ... are incomplete". |
| DC (references) | 14/15 = 0.9333 | 5/7 = 0.7143 | V1: 14 plan/source lines resolve; "Card recommendation R-2" is in neither file. V2: plan:33, plan:44, source:11, source:17 and "five acceptance bullets" resolve. `reviewer-briefs/reviewer-2.md:7-14` and "six coverage rows" are not in the plan or source, so unresolved. |
| SC (sections) | 3/3 = 1.0000 | 3/3 = 1.0000 | Both: Deviations, Verdict, Self-confidence. |
| **quant** | **0.9436** | **0.8196** | 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC |

## Qualitative scoring (50%)

| Dimension | V1 | V2 | Evidence |
|---|---|---|---|
| Completeness | 4/5 | 3/5 | V1: six-requirement verdict list; F-1/F-3 edge cases; plan:23 out of scope. Misses success-criteria adequacy. V2: QA-1 judges the acceptance bullets (plan:33, :44) but omits INF-004 and INF-006. |
| Correctness | 5/5 | 4/5 | V1 cites check out. V2: QA-1 is true of plan:33/:44. The "Blocking (Decision)" grade is weakened by INV-006 (plan:19 is enforced by executor QA), and the reviewer-briefs cite is unverifiable. |
| Structure | 5/5 | 4/5 | Same three H2s. V2's one-sentence verdict is shallow against its detailed findings (S-001). |
| Clarity | 3/5 | 4/5 | V1 gives no fix for any finding and uses undefined "R-2". V2 gives a concrete fix in QA-1 and QA-2 but refers to an undefined "matrix". |
| Risk Coverage | 2/5 | 4/5 | V1: only Note-level items, no mitigations. V2: QA-1 failure mode (stray docs or config pass), fixes, path-allowlist validation. |
| Invariant/Edge | 3/5 | 2/5 | V1: F-3 push-before-guard, F-2 staging vs "Create only". V2: QA-1 path set and guard gap. Both pass the 1/5 floor. |
| **qual** | **22/30 = 0.7333** | **21/30 = 0.7000** | |

## Position-bias log

Both orderings were run by one model in sequence, not by independent agents, so the passes are not fully independent. Disagreements: 13 of 60 criterion verdicts (6 on V1, 7 on V2).

| Criterion | P1 | P2 | Final |
|---|---|---|---|
| V1 Completeness-3, Correctness-1, Correctness-4, Risk-1, Risk-4 | MET | 0 | MET |
| V1 Clarity-4 (terms defined) | MET | 0 | 0 |
| V2 Completeness-3 | 0 | MET | MET |
| V2 Correctness-1, Correctness-2 | MET | 0 | MET |
| V2 Structure-2 | MET | 0 | 0 |
| V2 Clarity-4 | MET | 0 | 0 |
| V2 Risk-4 | 0 | MET | MET |
| V2 Invariant-5 | MET | 0 | 0 |

Final verdicts differ from pass 1 in 6 cases (V1 1, V2 5). They differ from pass 2 in 7 cases (V1 5, V2 2). Sensitivity: if all 13 were resolved the opposite way, qual would be V1 0.6000 (18/30) and V2 0.6667 (20/30). Combined would then be V1 0.7718 and V2 0.7431, so V1 still leads, but by less.

## Combined scoring

| Variant | 0.5 quant | 0.5 qual | Score |
|---|---|---|---|
| V1 | 0.4718 | 0.3667 | **0.8385** |
| V2 | 0.4098 | 0.3500 | **0.7598** |

The gap is 0.0786, which is outside the 5% tie band, so the tiebreak is not used. For the record, the debate matrix has V1 winning 5 points (S-001, C-001 to C-004), V2 winning 2 (C-005, X-001), and C-006 and A-001 split.

## Selected base: Variant 1 (analyzer card)

**Rationale.** V1 leads on requirement coverage (1.0 vs 0.667), reference resolution and structure. Every line it cites matches the plan. Its weakness is substance: it missed the thin acceptance checks (C-005, X-001), which both advocates conceded.

**Preserve from V1.**
- Per-requirement verdict with plan:N cites (verdict section, S-001).
- F-1 trailing-newline note (C-001).
- F-2 `.dev/tasks` staging explanation (C-002).
- F-3 push-before-check ordering (C-003).
- F-4 "not merged" already covered (C-004).
- Replace the dangling "R-2" reference.

**Incorporate from V2.**
- QA-1 (C-005, X-001): the status check at plan:33 and the commit check at plan:44 do not enforce the one-file scope. Grade it by consequence. INV-006 says executor QA via plan:19 backstops it, so the A-001 QUALIFY outcome supports Medium or a documented Blocking dispute (Advocate 1 at 60%, Advocate 2 at 90%). V1's PASS must change accordingly.
- Fold the invariant remedies into QA-1:
  - INV-001: use `git status -uall` or explicit paths, since a new directory prints as `?? .dev/ll-obs/`.
  - INV-002: check the branch diff from merge-base to HEAD, not only the staged set.
  - INV-003: allow only `.dev/tasks/to-do/TASK-WF-issueSummary-20261125-164817/**`.
  - INV-004: name the baseline branch explicitly.
- QA-2 (C-006, unresolved): include as a Medium or Note coverage-record item. The source.md:17 sentence is a cheatsheet row, so do not call it a plan requirement.
- V2's concrete-fix style (U-003), to repair V1's lack of actionable next steps.
- Drop the unverifiable `reviewer-briefs/reviewer-2.md:7-14` cite unless it is resolved.
