---
round: 2
role: advocate (rebuttal)
variant: 2 (opus analyzer)
date: 2026-12-01
---

# Round 2: Variant 2 rebuttal

## 1. Rebuttals

**Steelman of advocate 1's move.** `REQ-<N><ddd>` IDs are read by the existing `ID_REGEX` (`coverage-mapping.md:211`). The criteria become ordinary parsed rows with no new matching rule, and `coverage_pct` stops being null. Exact ID matching is the only reliable path; containment is weak word-overlap evidence. This is right on the mechanism. Below I test what it does to the numbers.

**Recompute.** Assumptions: the block's lines are parsed spans, so Pass 2 infers nothing from them (`coverage-mapping.md:38-42`), and the summary prose is unchanged, so the inferred rows stay at 22 and 47 (Pass 2 is run by a model, so a drift of a few rows is UNVERIFIED). Parsed rows match only on the exact ID; containment applies only to inferred rows (`coverage-mapping.md:89-91`, `:104-108`). Density is the base ratio with the FR-1 term at 0 (`coverage-mapping.md:162`). #915's recorded 0.75 cannot be rebuilt from 7 matched of 22, which gives 0.6818; the cause is UNVERIFIED.

| Case | #915 (5 criteria; 22 inferred, 7 matched) | #926 (2 criteria; 47 inferred, 20 matched) |
|---|---|---|
| Today (no block) | `coverage_pct` null; density 15/22 = 0.6818; flag 22 > 0 | `coverage_pct` null; density 27/47 = 0.5745; flag 47 > 0 |
| Parsed, plan does NOT cite | `coverage_pct` 0.0; density (15+5)/27 = **0.7407**; flag 22 > 5 | `coverage_pct` 0.0; density (27+2)/49 = **0.5918**; flag 47 > 2 |
| Parsed, plan cites every ID | `coverage_pct` 1.0; density 15/27 = **0.5556**; flag 22 > 5 | `coverage_pct` 1.0; density 27/49 = **0.5510**; flag 47 > 2 |
| For comparison: V2 inferred tag, containment | 3 of 5 match; density 17/27 = 0.6296; flag fires | 1 of 2 match; density 28/49 = 0.5714; flag fires |

Rows (`SKILL.md:420-426`), in all four cases:
- **Row 1 fails.** Citing flips only its `coverage_pct >= 0.90` conjunct; `S_domains == 1`, `C >= 0.90`, density `<= 0.05` and "not flagged" still fail.
- **Row 2 fails:** `S_domains` is 3, above 2.
- **Row 4** (`S_domains: 3`) is the first match, because rows 3 and 3a apply only to post-execution audits.
- **Row 5 would also fire:** the lowest density is 0.5510, far above 0.20.
- **Row 6 would also fire:** with Coverage at 1.00, C is still only 0.67 and 0.77 (V2 §2.2).

So yes: the flag and density behave exactly as I computed in V2 §2.2, whose uncited figures already treated the labels as parsed. The new facts: citing lowers density by 0.13 and 0.02 against today. Not citing raises density and turns a null `coverage_pct` into 0.0. A plan that restates a criterion in words but omits the ID now gets no credit, where containment would have matched 3 of 5 and 1 of 2. **With `REQ-` IDs the citation rule carries weight. It must ship in this change, with an eval of the citation rate.**

**Advocate 1 is half right on refusing the append (Q-a).** Refusing whenever `REQ-<N>ddd` appears outside the block breaks the good case on the medium and complex path. Brainstorm and design read the summary, which holds the block, so they will copy its IDs, and the append would then refuse exactly when the IDs were carried forward. A repeated ID is harmless: `R_spec` is an ordered set (`coverage-mapping.md:43-45`), so it counts as one row. Instead: WARN on an outside token, and refuse only on an ID whose ordinal the block does not define.

**Advocate 1 is wrong on the reflect `verify` call (Q-b).** It makes reflect run the issue skill's script. That is the dependency direction advocate 1 faulted in V3 (round1-advocate-1.md:24), and it would be the repo's first cross-skill script call (round1-advocate-1.md:46). Reflect can read the marker's presence and `items` count from one comment line in its spec, with no script. The hash check runs in `append` and in the offline re-measure.

**Advocate 3 is right on two points.** V2's exact `AC-n` matching for inferred rows contradicts `coverage-mapping.md:104-105` ("the exact and fuzzy passes cannot apply"). V2's Pass 1 block skip also changes Pass 1.

**Advocate 3 is wrong on three points.** Carry on every route now: workflow Wave 0 and Wave 2 sit in the file issue 898 is changing, and nobody has verified which file troubleshoot hands to workflow (`chains.md:15-16`), so 88% on C-010 overstates the evidence. Quote-only fallback: Pass 2 already reads the full spec (`SKILL.md:278`), and V3 §9 concedes the extra rows. A minor bump for a receipt: existing fields already carry criteria coverage (3b).

## 2. Concessions

- I take `REQ-<N><ddd>` IDs. I drop `AC-n`, the Pass 1 block skip, and exact matching for inferred rows. V2 left `coverage_pct` null for issue plans (`coverage-mapping.md:68-69`).
- One script lives in the issue skill (one grammar implementation); reflect parses no criteria.
- No contract fields and no 1.10.0 bump. The hash is kept as a cheap check; matching does not use it.
- The pinned matcher moves out of this change.
- My "3 of 123" uses recorded rule numbers, which U-011 shows can be wrong, and it covers a subset, not the 193-run cohort.
- An ID-shaped token inside an item's text becomes an extra parsed row and raises density (round2-advocate-1.md:45). The renderer WARNs.

## 3. Firm positions

**(a) Pinned matcher: a separate linked issue, filed with this one and buildable now; it does not wait for 923 (about 75%).**
- With `REQ-` IDs, the criteria never use containment, so this change does not need the pin.
- The pin moves a gate input for every spec: #926's density goes from 0.5745 to 0.4681 on the same inputs (V2 RC4), and row 5 reads density (`SKILL.md:425`).
- Bundling the two would confound the re-measure, since a density shift could come from either.
- The tests here pin exact-ID results only; the separate issue brings its own before-and-after fixtures and version review.

**(b) No new contract field and no bump; audit keys only (about 75%).**
- For a summary-sourced spec the parsed rows are the criteria, so the existing `coverage_pct` and `unmapped_requirements` already report criteria coverage.
- No §9.3 consumer gates on coverage. The planning-review row is advisory (`SKILL.md:982`), and a bump is needed only when a field joins a consumer's load-bearing row (`SKILL.md:976`). The precedent for audit-only keys is `SKILL.md:458`.
- Keep `criteria_block: present|absent|empty` and `criteria_items` in `tier_decision.yaml`, plus one REPORT header line, read from the marker with no script. Making no reflect change at all is also acceptable.

**(c) The success measurement: a read-only script, keyed by the sha256 of the spec plus the tasklist (V2 §7).**
- **Which runs count.** A run is issue-derived when `# Summary: #<N> ` appears in the first five lines (`claim.md:89`). Eval-workspace and test paths are excluded.
- **Per-run reads:** the spec snapshot (marker, `items`, an offline `issue_criteria.py verify`); the coverage matrix (the `REQ-<N>ddd` rows and their `match_method`, `coverage-mapping.md:60`); the existing contract fields `coverage_pct`, `unmapped_requirements`, `coverage_degraded` and `tier_reached`; and `fired_rule_number`.
- **Targets:** (1) every issue-derived run whose issue has a known heading carries a verified block, and each failure is named; (2) the citation rate (share of `REQ-` rows matched exactly), with its target set from the first 10 runs; (3) the rate of absent blocks on design-doc specs; (4) the number of phantom IDs; (5) tier by depth word, credited to issues 898 and 923, not to this change.
- **Caveat:** 180 of 193 runs had no resolvable source (`measurements.md`), so the script must read each run's own input snapshot. Whether every run writes one is UNVERIFIED. Never compare density across a matcher change.

## 4. Pieces of the merged design

| Piece | Keep/Drop | Reason |
|---|---|---|
| `sc-issue-protocol/scripts/issue_criteria.py` (`extract`, `append`, `verify`) | Keep | One grammar implementation, in the skill that writes the block. |
| V1 heading list: "acceptance*", "done when", "definition of done", "expected behavior", bold lines | Keep | It covers the 2 bare `Acceptance` headings that V2 missed. |
| `REQ-<N><ddd>` IDs; WARN on an outside token, refuse only on an undefined ordinal | Keep | No parser change; a carried ID counts once (`coverage-mapping.md:43-45`). |
| Marker with `items` and `items_sha256` | Keep | Cheap; catches a same-count rewording. |
| `AC-n`, Pass 1b, Pass 1 block skip, exact match for inferred rows, fuzzy dedupe | Drop | Each changes an existing rule (`coverage-mapping.md:104-105`). |
| `Covers: REQ-...` rule in the workflow plan template, plus its plugin mirror | Keep, mandatory | Uncited, density rises (0.7407, 0.5918) and `coverage_pct` is 0.0. |
| Reflect reads the marker into audit keys and a header line (no script) | Keep (smallest; "no change" also acceptable) | Loud when the block is absent; no cross-skill call. |
| Contract fields and the 1.10.0 bump | Drop | Existing parsed fields carry the coverage (`SKILL.md:976`, `:982`). |
| Pinned matcher | Separate linked issue | It moves row 5's input for every spec (V2 RC4). |
| `--output` plus one append after `/sc:design` on the medium and complex rows | Keep | `design.md:26`; one hop from the canonical file. |
| Brainstorm, design, workflow Wave 0 and Wave 2 edits; troubleshoot carry now | Drop / follow-up | Issue 898's file; the troubleshoot handoff is unverified. |
| Quote-only fallback, whole-body JSON, revision stop | Drop | They add Pass 2 rows; snapshots already freeze plans (`input-parse.md:43`). |
| Bugs: extract `Expected Behavior` | Keep | Simple bugs never reach reflect (`chains.md:14`). |
| Tests (pin the `ID_REGEX` line and the guard text; the four-case table as fixtures) and evals (citation rate, uncited plan, carried IDs, no-block invariance) | Keep | They prove the tier is unchanged and that citing is what moves density. |
| One linked follow-up to issue 923 (depth word including `worker-brief.txt:28`, row 4, `S_scope` and `composite_score`, a scripted `tier_decision`) | Keep | One evaluator, no second rule. |

Overall confidence is about 70%. The weakest positions are the refusal rule (about 65%) and reflect versus no reflect change (about 60%).
