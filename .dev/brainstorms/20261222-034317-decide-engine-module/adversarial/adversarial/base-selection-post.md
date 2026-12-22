## Position-Bias Mitigation

Two independent qualitative passes were run over the same 30 criteria for each variant: pass 1 in input order (A, B, C) and pass 2 in reverse order (C, B, A). Both passes cover all 30 IDs for every variant, including INV-1 to INV-5.

| Variant | Pass 1 MET | Pass 2 MET | Disagreeing IDs | Final MET |
|---------|-----------|-----------|-----------------|-----------|
| variant-A | 28 | 26 | 2 | 27 |
| variant-B | 29 | 27 | 2 | 27 |
| variant-C | 28 | 29 | 1 | 29 |

Disagreements found: 5 (of 90 criterion verdicts). Final verdicts that differ from pass 1: 4 (A COMP-1, B STR-2, B CLR-4, C CORR-3). Final verdicts that differ from pass 2: 1 (A CLR-1). No disagreement touched an invariant criterion, so the floor check is unchanged by reconciliation.

### Disagreement log

| Variant | Criterion | Pass 1 | Pass 2 | Final | Why |
|---------|-----------|--------|--------|-------|-----|
| variant-A | COMP-1 | MET | NOT MET | NOT MET | `variant-A.md` has 0 hits for `make verify-sync`, `make lint` and `tests/cli/reflect`; it never lists the REQ-1041005 checks that the seed brief's last success criterion requires. Pass 1 cited sections 1 to 7 but none contains them. The UNVERIFIED handling of the 13 manifests is allowed by the seed brief and did not decide this. |
| variant-A | CLR-1 | MET | NOT MET | MET | The one soft phrase is section 7 "aims for under 150 changed lines", a numeric target and not an ambiguity word. The file has no "should consider", "might", "as appropriate" or "as needed". Pass 2 over-read it. |
| variant-B | STR-2 | MET | NOT MET | NOT MET | Section 1 has a lone "1a" sub-label with no 1b (no other section uses lettered sub-items), and a stray "T4 label note" line sits under the section 5 table. A one-item sub-label is an orphaned subsection. |
| variant-B | CLR-4 | MET | NOT MET | NOT MET | T4 uses "primary index 0" and `fp` with no gloss. A's identical `fp` use and undefined "G2" were scored NOT MET by both passes, so the same standard applies. B's definitions of `<pkg>` and CHAR do not cover these. |
| variant-C | CORR-3 | NOT MET | MET | MET | C's prose says "kind" throughout (10 lines); "lens" appears only in verbatim code text (the refusal message and a test name), and section 1 ties them with "LENSES, the accepted-kind constant". A and B mix both words in prose and were scored MET, so C gets the same. |

Direction of the bias: pass 1 (A first) gave A and B four MET verdicts that pass 2 (C first) withdrew, and pass 2 gave C one MET that pass 1 withheld. Each pass was more generous to the variants it read earlier, which fits a primacy effect. This is a pattern in five rows, not proof. Reconciliation settled each row against the variant text, not by averaging.

## Combined Scoring

| Variant | quant_score | quant x 0.5 | qual (MET/30) | qual x 0.5 | Final score | Eligible |
|---------|-------------|-------------|---------------|------------|-------------|----------|
| variant-A | 0.975000 | 0.487500 | 27/30 = 0.900000 | 0.450000 | 0.937500 | yes (invariant 5/5) |
| variant-B | 1.000000 | 0.500000 | 27/30 = 0.900000 | 0.450000 | 0.950000 | yes (invariant 5/5) |
| variant-C | 1.000000 | 0.500000 | 29/30 = 0.966667 | 0.483333 | 0.983333 | yes (invariant 5/5) |

### Margin analysis

- Highest score: variant-C at 0.983333. Second: variant-B at 0.950000. Margin 0.033333, which is under 0.05, so the tiebreaker protocol (A.4) applies. Variant-A is third at 0.937500 (0.045833 behind C, 0.012500 behind B) and is not part of the top-two tiebreak.
- The gap between C and B comes entirely from qualitative points: C holds STR-2 and CLR-4, which B lost (2 of 30 = 0.0333 after halving). Quant is equal at 1.0.

### Tiebreaker applied

- Level 1, debate performance: diff points won in the Scoring Matrix of `debate-transcript.md` (40 rows). A variant gets credit for every row whose Winner cell names it, including combined and "A = B" winners; 6 rows (A-001, A-002, A-005, A-006, A-007, A-009) are ACCEPT or QUALIFY rows with no named winner and give no credit. Counts: variant-B 30, variant-A 19, variant-C 18. Between the top two, B leads C by 12 points (30 percent of the 40 points), so debate performance is not tied.
- B's points include the high-severity ones: X-001 (all failures, one raise), X-003 (13 manifests found by the exit-script rule), X-004 (fixed 13 paths plus B's validation, skip only if `.dev/reflect` is absent), C-013, C-007, C-014, X-009, A-003 and A-004.
- Level 2 (Correctness count) and level 3 (input order) were not needed. For the record, all three variants have 5/5 Correctness.
- Result: variant-B is selected over the higher-scoring variant-C. This is a tiebreak result, not a score win; C remains the strongest variant on the written criteria and is the main source for incorporation below.

## Selected Base: Variant B

### Selection rationale

Variant B scores 0.950000 against C's 0.983333, inside the 0.05 band, and wins the debate level of the tiebreak 30 points to 18. It also has the strongest code-verified content on the two disputes the diff analysis ranked highest: B located the 13 recorded manifests by the rule in `scripts/reflect_shadow_exit.py:209-222` (X-003, U-005; confirmed with `jq`: 31 manifests, 13 shadow-published, 1 shadow-clustered, 17 panel), and B's strict-mode design (all failures, one raise, cache filled before the raise; X-001, C-004, INV-001) was accepted by the other two advocates. Its lost criteria (STR-2, CLR-4, RISK-1) are cheap to repair in the merge. A loses COMP-1 and CLR-4 and never located the 13 manifests (X-003). C's strengths are mostly additions that fit on top of B.

### Strengths to preserve from B

1. Append-only `LENSES` and a refusal text built from the tuple, with an exact-text pin test (C-001, X-006; A and C accepted it).
2. `hard_fail` keyword-only on `check_finding_citations` only; `CitationCheckError(ValueError)` with `failures` rows `(n, citation, flag, reason)`; every row computed first, then one raise (C-003, C-004, X-001, X-002).
3. The 13 manifests derived from the exit-script rule, `>= 13` assertion, skip only when `.dev/reflect` is absent, never a silent pass on a partial folder (C-013, X-003, X-004).
4. Three commits with a guards-only first commit that is green on untouched code, no 150-line rule (C-014, X-008).
5. The allowed-file reconciliation: six paths plus `.dev/tasks/`, never `.dev/issues/` (C-007, X-009), recorded in the PR body together with the story's decided block (U-009, A-003).
6. The test table with a "Fails before because" column and CHAR labels (S-001), the six-bullet Out of scope list (S-005), the non-dict citation guard (U-006) and the literal 15-key manifest pin (U-007).

### Strengths to incorporate from the other variants (feeds the refactoring plan)

From variant-C:
1. Byte-level default-output pins for the report and console output of every existing `verify-citations` fixture, with the console path filled from the test's output folder (C-011, U-012, A-007); replaces B's key-set-only T9.
2. A requirement-to-section map for REQ-1041001..006 in section 7 (S-003, U-014); B maps only REQ-1041006.
3. The blocked path: if the provenance of the 13 records cannot be recovered, run only the stage and default-output checks, list searched locations, and never claim full acceptance (U-011); combine with B's rule per X-004 (fixed list of 13 paths, no digests).
4. A container-level strict rule: a present non-list or a list outside 1 to 8 entries fails with the parser's message, tested with `is None` and not truthiness (U-010, X-010; INV-005, INV-006, INV-011 name the open details and the row-0 sentinel).
5. A parsed-block cluster case: parse real decide blocks first, then cluster (C-009, X-005), kept next to B's direct pin T4.
6. Edge cases: empty file, last-line-exact, last-line-plus-one, multi-line whitespace quote (C-010), and the rule to record observed results only (C-015).
7. Owner authorization before edits for the allowed-file reconciliation (A-004; INV-024 is HIGH and still open).

From variant-A:
1. Repo-relative `src/superclaude/...` citations in place of the `<pkg>` placeholder (S-002).
2. Drift test that the refusal text names every `LENSES` member (U-001), written so it also covers the one-entry and registry cases of INV-017.
3. `sha256_json(fresh())` pin and sorted-key list beside B's literal 15 keys (C-012), and the `manifest.py` import-boundary test 6c (U-002).
4. PR body records the `mf.validate` pass count over the 31 tracked manifests on the base and on the branch tip (U-003).
5. Record the future `--strict` contract (write `precheck.json`, then exit 1 when flagged) as deferred, not built (C-006); note that the issue's "no primary citation" drawback is wrong (U-004).
6. A recorded base run of the full gate before constants are captured (A-008, raised by C).

Repairs to B itself:
1. Renumber or remove the lone "1a" label and move the "T4 label note" into the table (STR-2).
2. Define `fp`, "primary index" and Decide on first use (CLR-4).
3. Add probability and impact for each risk in section 8; all three variants fail RISK-1.
4. Add the unaddressed probe items that fit this scope: fresh cache per strict run (INV-002), re-run base pins after rebasing on `origin/integration` (INV-003), a resolved absolute root as a documented precondition (INV-004), and an `import` inside the test for `CitationCheckError` so a base run does not hit a collection error (INV-026).
