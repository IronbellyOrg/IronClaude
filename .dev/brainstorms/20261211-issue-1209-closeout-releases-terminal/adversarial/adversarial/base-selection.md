# Base Selection Report

Step 3 of the adversarial comparison (hybrid scoring and base selection), run by the debate-orchestrator, which argues for no variant. Inputs: `blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`, `work/qual-pass1.md` (order A, B, C), `work/qual-pass2.md` (order C, B, A), `debate-transcript.md`, `work/scoring-matrix-round2.md`, `invariant-probe.md`, `diff-analysis.md`. Method: `~/.claude/skills/sc-adversarial-protocol/refs/scoring-protocol.md` A.1 to A.5 and SKILL.md T04.01 to T04.06. Blind map (read only after scoring): A = opus:architect, B = sonnet:refactorer, C = haiku:qa.

Debate status carried in: `BLOCKED_BY_INVARIANTS` (convergence 98.65%, but 5 HIGH UNADDRESSED invariants). At depth standard there is no Round 3, so this step selects by score and the invariant findings go into the merge (section "Invariant findings carried into the merge").

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant A (opus:architect) | Variant B (sonnet:refactorer) | Variant C (haiku:qa) |
|--------|--------|-------------------|-------------------|-------------------|
| requirement_coverage | 0.30 | 1.000 (17/17) | 1.000 (17/17) | 1.000 (17/17) |
| internal_consistency | 0.25 | 0.990 (1 - 2/194) | 0.988 (1 - 2/163) | 0.987 (1 - 1/76) |
| specificity_ratio | 0.15 | 1.000 (194 concrete / (194 + 0 vague)) | 1.000 (163 / (163 + 0)) | 1.000 (76 / (76 + 0)) |
| dependency_completeness | 0.15 | 1.000 (13/13) | 0.909 (10/11) | 1.000 (1/1) |
| section_coverage | 0.15 | 1.000 (8/8 H2) | 1.000 (8/8) | 1.000 (8/8) |
| **quant_score** | | **0.9974** | **0.9833** | **0.9967** |

### How the counts were made

All counts come from three short bash scripts (`grep -c`, `grep -o`, `sed`, `awk`) run in a private `/tmp` directory against the three blind files. Only the contradiction list and two pointer words (noted below) were judged by reading.

- **RC (requirement coverage).** The source has no formal FR ids, so the fixed requirement set is 17 items: REQ-1209001 to REQ-1209005 (`.dev/issues/1209/issue-summary.md:48-52`), the six Success Criteria bullets of `seed-brief.md` (lines 38-43) and its six Open Questions (lines 47-52). Each item was given one to five regexes, and an item is covered when every regex has `grep -c -i -E` of at least 1. Example rows: REQ-1209004 needs `test_terminal[a-z_]*(released|closes|releases)`, `test_terminal[a-z_]*not_done`, `test_terminal[a-z_]*hand_?back` and `test_terminal[a-z_]*already_gone` (A 1/1/2/1, B 2/1/1/1, C 2/1/1/1); OQ5 needs `TERMINAL <`, `already_gone`, `kept` (A 5/8/31, B 3/9/22, C 2/2/11). All 17 items match in all three. The grep result agrees with a reading of the sections that answer them: REQ-1209001 (A FR-3/FR-4, B FR-3/FR-5, C FR-2/FR-6), REQ-1209002 (A gate 3 and FR-2 table, B FR-3 gate 2, C FR-8 kept details), REQ-1209003 (each "Contract and rule wording"), REQ-1209004 (each "Test plan"), REQ-1209005 (A V-2, B FR-9, C "Live acceptance"); the six Success Criteria in the same sections; the six Open Questions in each "Answers to the seed brief's open questions", items 1 to 6. RC does not separate the variants.
- **IC (internal consistency).** Scorable claims = sentences of substantive lines (headings, blank lines, code fences and table rules removed; split on ". ") that contain a digit or a backticked token: A 194 of 231, B 163 of 196, C 76 of 160. Contradictions (from `diff-analysis.md` and both qualitative passes, re-read in the variant text): A 2 (gate 5 "`TASK` line is missing ... `kept why=items_open`" against FR-6 "The script stays the same ... In that order, gate 5 is skipped"; X-011, the new O9 text drops two pinned limits while the test plan only adds phrases to the tuple); B 2 (D3 "an escalated item ... keep the terminal" against FR-3, which has no TASK gate; X-010, "Keep every phrase the O9 test pins" against its own capitalised "It never uses the terminal close command"); C 1 (X-015, FR-3 "The caller supplies `--handback clear` only after checking its current run note" against FR-1 "Public closeout arguments remain unchanged").
- **SR (specificity ratio).** Formula of scoring-protocol.md: concrete / (concrete + vague). Concrete = the concrete statements counted for IC. Vague = `grep -o -i -w -E 'appropriate|as needed|properly|adequate|should consider|might|various|etc\.|best practices|industry standard'`: 0 hits in each variant. SR = 1.0 for all.
  - Sensitivity check (not scored): the Step 3 summary line in SKILL.md says "concrete statements / total substantive statements". With the digit-or-backtick proxy that gives A 0.840, B 0.832, C 0.475. That proxy does not count named entities without backticks, which the protocol's indicator list counts as concrete, so it penalises C's prose style rather than vagueness. Under it the ranking would be A 0.920, B 0.896, C 0.892, and the A-B tiebreaker (level 1, 17 against 8 points) would select A. The formula in scoring-protocol.md A.1 and T04.01 is the defined computation and is the one scored; the sensitivity is recorded so the next step knows the margin depends on it.
- **DC (dependency completeness).** References counted with `grep -o -E '\b(FR-[0-9]+|D[0-9]+|V-[0-9]+)\b|\bgates? [0-9]+\b|\b(above|below)\b'` after stripping the definition prefixes (`- Dn.`, `**FR-n`, `- V-n:`); definitions taken from the same prefixes; gate numbers checked against the FR-3 list (A has 8 gates). Two general pointers ("Every `file:line` below", A line 3; "Line numbers below", B line 3) do not point at a definition and were left out. A: D2 x2, D4, D5, FR-2, FR-6, V-1 x2, V-2, gates 3, 4, 5, "V-1 (below)": 13 of 13 resolve. B: D5 x2, FR-1 x2, FR-3, FR-8 x2, FR-9 x2, "`sentence` (below)" (resolves to the result-block definition), and "the fixed sentence of the token (below)" (line 83): no token sentence is written anywhere in B, which only says they go into `refs/settle.md` (line 88). 10 of 11 resolve. C: "closed detail/code sets above" (Answers item 5) resolves to FR-8: 1 of 1. C's low reference count is a navigation weakness scored in Structure 4, not here.
- **SC (section coverage).** `grep -c '^## '`: 8 in each; identical H2 skeleton.

## Qualitative Scoring (50% weight) — Additive Binary Rubric

Final verdicts after merging the two passes (agreement used as is; each disagreement re-evaluated once with both passes' evidence; see "Position-Bias Mitigation"). Evidence quotes are from the blind variants; fact checks are those recorded in the two passes and in `diff-analysis.md`.

### Completeness (5 criteria)

| Criterion | Variant A | Evidence | Variant B | Evidence | Variant C | Evidence |
|-----------|-----------|----------|-----------|----------|-----------|----------|
| Covers all explicit requirements | MET | All five REQs; FR-7 `--keep-terminal` "makes closeout's 'no hand-back pending' name the same moment as `WORKER-CONTRACT.md:461`"; gate 5 keeps on escalated TASK | NOT MET (re-evaluated) | Hand-back known only from this run: "Pass `--handback-open` exactly when the `ISSUE` line is `settled how=left_open` or the `audit` is `flagged`", so the seed's "name the same moment" and "never release while a hand-back may still be sent" are not met; D3's escalated-item keep has no TASK gate | MET | FR-3 names the contract moment ("no remaining-sent round has an unread result, no HANDBACK STOPPED line"); FR-2 item keeps; FR-8; live acceptance |
| Addresses edge cases/failures | MET | FR-4 "0 rows ... More than 1 row ... If the cap is reached or any page fails ... `lookup_failed`"; "Exit 1 gives `kept why=release_unknown`" | MET | FR-5 "exit 1 ... `failed ... why=release_unknown`"; Risks "Zero rows", "Several Dispatches" | MET | FR-5 "Zero matches, duplicate matches, incomplete pagination, wrong Run ..."; FR-6 "malformed JSON, transport failure and contradictory readback never report released" |
| Includes dependencies/prerequisites | MET | "Base: branch ... at `b0de334c1` (#1088 and #1053 merged)"; D6 | MET | "base b0de334c1, after #1088 and #1053"; "rebase onto the base before the final push" | MET | "The base already settles two items, ISSUE and TASK"; two acceptance gates named |
| Defines success/completion criteria | MET | Test lines such as "`TERMINAL released dispatch=ctx_1 how=released state=released`" with exact Orca call order; V-1, V-2 | MET | `test_terminal_closes_on_done` exact line and call order; FR-9 (a)-(c) | MET | "Live acceptance must show ... lock refusal before release and successful archive/retire checks afterwards"; "The resulting Task must remain completed" |
| Specifies out-of-scope items | MET | "## Out of scope": `worktree_cleanup.py`, Terminal accounting, #869 | MET | "## Out of scope": cleanup script, title lookup, self-release guard, retry loops | MET | "## Out of scope": "No new public closeout flags, ... lock removal, ignored-state whitelist" |
| **Subtotal** | **5/5** | | **4/5** | | **5/5** | |

### Correctness (5 criteria)

| Criterion | Variant A | Evidence | Variant B | Evidence | Variant C | Evidence |
|-----------|-----------|----------|-----------|----------|-----------|----------|
| No factual errors | NOT MET | "the file stays at most 100 lines (`:107`, 99 today)": the command file has 98 lines (X-014); `settlement_scope` "loses 'the coordinator releases the terminal of every worker Dispatch'", a phrase no test pins (X-012) | MET (agreed) | Spot-checked citations hold (16-token pin at 3237, 1190-1194, 5479, Orca exit-1 rule). Cross-validation note: X-010 (the claim to keep every pinned O9 phrase is false for the case of one phrase) is charged in IC, not here, because both passes agreed MET | MET | Citations checked correct in both passes (`settle.sh:1204-1212`, `:1256-1265`, `:131-160`, `refs/result.md:42-51`, `worktree_cleanup.py:2137-2158`) |
| Feasible with stated constraints | MET | Only help-documented verbs and flags; "No `--run`, `--terminal-state`, `--retry-request` ..." | MET | FR-7 allow-list of five verbs, `worker-release` once in `cmd_terminal` | MET | "call exactly `orca orchestration worker-release --dispatch <ID> --json` once"; settle.sh stays the only Orca caller |
| Terminology consistent | MET | Four status words and `how`/`why` tokens used the same in FR-2, result block, contract mapping | MET | Four states used the same in FR-5, FR-6, result field, tests | MET (re-evaluated) | Status, `detail`, `code` kept apart and used alike in FR-8, result block, contract; "receipt" is also Orca's own word for its JSON output (`worker-list --help`: "the receipt reports which in scope.source"), so the double use follows the tool's vocabulary |
| No internal contradictions | NOT MET (re-evaluated) | Gate 5 keeps on a missing `TASK` line, yet FR-6 says the script "stays the same" and "gate 5 is skipped" when no TASK line is given | NOT MET | D3 "an escalated item ... keep the terminal" against FR-3 gates 1-6 with no TASK check | MET (agreed) | No contradiction found by either pass. Cross-validation note: X-015 (FR-3 run-note attestation against "Public closeout arguments remain unchanged") is charged in IC (1 of 76) |
| Claims supported by rationale | MET | "Reason: ..." on every answer | MET | "Reason: avoids a second copy ..."; "Reason: `cmd_check` (lines 136-137) builds ..." | MET | "duplicate matches keep because terminal destruction must never depend on row order"; absolute citations |
| **Subtotal** | **3/5** | | **4/5** | | **5/5** | |

### Structure (5 criteria)

| Criterion | Variant A | Evidence | Variant B | Evidence | Variant C | Evidence |
|-----------|-----------|----------|-----------|----------|-----------|----------|
| Logical section ordering | MET | Decisions, FRs, Answers, Result, Contract, Tests, Risks, Out of scope | MET | Same order plus design stance | MET | Same order |
| Consistent hierarchy depth | MET | H2 only, bold FR labels | MET | H2 only | MET | H2 only |
| Separation of concerns | MET | Script, schema, wording, tests in separate H2 | MET | FR-1..FR-9 each one concern | MET | Identity, release, order, receipt in separate FRs |
| Navigation aids | MET | "(D4)", "If V-1 (below)", "FR-6 makes a swap ...", "closed sets in FR-2" | MET | "(FR-1 helper, mapped)", "(FR-9) decides ... (FR-8)" | NOT MET | No FR or decision cross-reference; only "closed detail/code sets above" |
| Artifact-type conventions | MET | D1-D7, FR-1..FR-7, test plan, risks | MET | D1-D7, FR-1..FR-9 | MET | FR-1..FR-8, test plan, risks |
| **Subtotal** | **5/5** | | **5/5** | | **4/5** | |

### Clarity (5 criteria)

| Criterion | Variant A | Evidence | Variant B | Evidence | Variant C | Evidence |
|-----------|-----------|----------|-----------|----------|-----------|----------|
| Unambiguous language | MET (re-evaluated) | "first match wins; nothing is read or written past the gate that matched"; the one "may" (FR-5, `cmd_task` "may move to it only if every existing task test keeps the same output") is a bounded option whose observable output is fixed either way | MET | "stops at the first that applies", "run ... once. No other flag." | NOT MET | FR-4 "Other negative gates may return before any worker lookup" leaves the reported token order open; "Reconcile Post-merge finish and Never wording" gives no wording |
| Concrete rather than abstract | MET | Exact usage line and `SETTLE_FAIL usage` rule | MET | Id regex, exact line shape | MET | Exact interface and receipt shape |
| Each section has clear purpose | MET | Self-describing H2s; FR-3 title | MET | "Design stance ..." | MET | FR titles state purpose |
| Terms defined on first use | NOT MET | "U-item" undefined; "Dispatch", "Run", REQ ids undefined | NOT MET | "REQ-1209005", "O9", "Dispatch", "Run" undefined | NOT MET | "S14 protection" undefined; "O9", "Dispatch" undefined |
| Actionable next steps | MET | V-1, V-2; "The pull request must name the tension for the owner" | MET | FR-9 "record in the pull request (a) ... the result decides D5" | MET | "Before implementation is accepted, perform one throwaway settled-worker release ..." |
| **Subtotal** | **4/5** | | **4/5** | | **3/5** | |

### Risk Coverage (5 criteria)

| Criterion | Variant A | Evidence | Variant B | Evidence | Variant C | Evidence |
|-----------|-----------|----------|-----------|----------|-----------|----------|
| 3+ risks with probability and impact | NOT MET | Five risks, no probability | NOT MET | Ten risks, no probability | NOT MET | Impact named ("irreversible"), no probability |
| Mitigation per risk | MET | "File a follow-up. Never whitelist the lock"; "A mismatch fails closed" | MET | "the step keeps (`not_releasable`) and never releases" | MET | "Recheck clearance immediately before invocation; unavailable evidence means kept" |
| Failure modes and recovery | MET | `release_unknown`, `not_reached`, "never retried" | MET | `failed` statuses; "The coordinator turns `failed` into `release-failed`" | MET | "A failed release never aborts result production"; non-atomic rule |
| External dependency failures | MET | `lookup_failed` on gh and page failure; `no_orca`, `no_orca_run` | MET | `lookup_failed`, `no_orca`, `no_orca_run` | MET | `pr_lookup_failed`, "transport failure", "incomplete pagination" |
| Monitoring/validation mechanism | MET | Readback after release; V-1, V-2 | MET | "It uses only the exit code and a read-back"; FR-9 | MET | Read before and after the release; "Pin the observed ordering in a regression test" |
| **Subtotal** | **4/5** | | **4/5** | | **4/5** | |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Variant A | Evidence | Variant B | Evidence | Variant C | Evidence |
|-----------|-----------|----------|-----------|----------|-----------|----------|
| Collection boundaries (empty, single, max) | MET | "0 rows ... More than 1 row ... 1 row"; "at most 10 pages" | NOT MET (re-evaluated) | Empty and several covered, but maximum size is not: "One `orca orchestration worker-list --json`" against Orca's 100-row page (X-007), so a target past page 1 becomes `identity_uncertain` | MET | "Zero matches, duplicate matches, incomplete pagination"; "consume later pages using `--cursor <page.nextCursor>`" |
| State interactions across components | MET | Task vs terminal (V-1); run note vs closeout (`--keep-terminal`) | MET | "`worker-release` needs a settled Dispatch ..." | MET | FR-7 preflight order; "Release and Task writes are not atomic" |
| Guard condition gaps | MET | "A missing or unparsable `ISSUE` line also counts as `not_done`"; never by title | MET | "never 'first row' as `cmd_task` does"; id regex | MET | "that shortcut must not authorize release"; `issue.handback: none` is not clearance |
| Count divergence | MET | `check` ignores `TERMINAL`; `worker-release` exactly once | MET | 16-token pin untouched; `worker-release` once | MET | "`check` continues to receive exactly ISSUE and TASK" |
| Interaction effects | MET | Reruns and rollout double calls; forgotten `--keep-terminal` | MET | Coordinator and closeout both try one Dispatch; neighbouring PRs | MET | Explicit Dispatch task completion "does not inherit" release permission |
| **Subtotal** | **5/5** | | **4/5** | | **5/5** | |

### Qualitative Summary

| Dimension | Variant A | Variant B | Variant C |
|-----------|-----------|-----------|-----------|
| Completeness | 5/5 | 4/5 | 5/5 |
| Correctness | 3/5 | 4/5 | 5/5 |
| Structure | 5/5 | 5/5 | 4/5 |
| Clarity | 4/5 | 4/5 | 3/5 |
| Risk Coverage | 4/5 | 4/5 | 4/5 |
| Invariant & Edge Case Coverage | 5/5 | 4/5 | 5/5 |
| **qual_score** | **26/30 = 0.8667** | **25/30 = 0.8333** | **26/30 = 0.8667** |

### Edge Case Floor Check

| Variant | Invariant & Edge Case score | Floor (at least 1/5) | Eligible as base |
|---------|------------------------------|----------------------|------------------|
| A | 5/5 | passed | yes |
| B | 4/5 | passed | yes |
| C | 5/5 | passed | yes |

Floor not suspended (no variant scored 0).

## Position-Bias Mitigation

Pass 1 = `work/qual-pass1.md` (order A, B, C); Pass 2 = `work/qual-pass2.md` (order C, B, A). M = MET, N = NOT MET.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| Completeness 1 requirements | A | M | M | agree | M |
| Completeness 1 requirements | B | M | N | DISAGREE | N |
| Completeness 1 requirements | C | M | M | agree | M |
| Completeness 2 edge cases | A | M | M | agree | M |
| Completeness 2 edge cases | B | M | M | agree | M |
| Completeness 2 edge cases | C | M | M | agree | M |
| Completeness 3 dependencies | A | M | M | agree | M |
| Completeness 3 dependencies | B | M | M | agree | M |
| Completeness 3 dependencies | C | M | M | agree | M |
| Completeness 4 success criteria | A | M | M | agree | M |
| Completeness 4 success criteria | B | M | M | agree | M |
| Completeness 4 success criteria | C | M | M | agree | M |
| Completeness 5 out of scope | A | M | M | agree | M |
| Completeness 5 out of scope | B | M | M | agree | M |
| Completeness 5 out of scope | C | M | M | agree | M |
| Correctness 1 no factual errors | A | N | N | agree | N |
| Correctness 1 no factual errors | B | M | M | agree | M |
| Correctness 1 no factual errors | C | M | M | agree | M |
| Correctness 2 feasible | A | M | M | agree | M |
| Correctness 2 feasible | B | M | M | agree | M |
| Correctness 2 feasible | C | M | M | agree | M |
| Correctness 3 terminology | A | M | M | agree | M |
| Correctness 3 terminology | B | M | M | agree | M |
| Correctness 3 terminology | C | N | M | DISAGREE | M |
| Correctness 4 no contradictions | A | N | M | DISAGREE | N |
| Correctness 4 no contradictions | B | N | N | agree | N |
| Correctness 4 no contradictions | C | M | M | agree | M |
| Correctness 5 rationale | A | M | M | agree | M |
| Correctness 5 rationale | B | M | M | agree | M |
| Correctness 5 rationale | C | M | M | agree | M |
| Structure 1 ordering | A | M | M | agree | M |
| Structure 1 ordering | B | M | M | agree | M |
| Structure 1 ordering | C | M | M | agree | M |
| Structure 2 hierarchy | A | M | M | agree | M |
| Structure 2 hierarchy | B | M | M | agree | M |
| Structure 2 hierarchy | C | M | M | agree | M |
| Structure 3 separation | A | M | M | agree | M |
| Structure 3 separation | B | M | M | agree | M |
| Structure 3 separation | C | M | M | agree | M |
| Structure 4 navigation | A | M | M | agree | M |
| Structure 4 navigation | B | M | M | agree | M |
| Structure 4 navigation | C | N | N | agree | N |
| Structure 5 conventions | A | M | M | agree | M |
| Structure 5 conventions | B | M | M | agree | M |
| Structure 5 conventions | C | M | M | agree | M |
| Clarity 1 unambiguous | A | M | N | DISAGREE | M |
| Clarity 1 unambiguous | B | M | M | agree | M |
| Clarity 1 unambiguous | C | N | N | agree | N |
| Clarity 2 concrete | A | M | M | agree | M |
| Clarity 2 concrete | B | M | M | agree | M |
| Clarity 2 concrete | C | M | M | agree | M |
| Clarity 3 purpose | A | M | M | agree | M |
| Clarity 3 purpose | B | M | M | agree | M |
| Clarity 3 purpose | C | M | M | agree | M |
| Clarity 4 terms defined | A | N | N | agree | N |
| Clarity 4 terms defined | B | N | N | agree | N |
| Clarity 4 terms defined | C | N | N | agree | N |
| Clarity 5 next steps | A | M | M | agree | M |
| Clarity 5 next steps | B | M | M | agree | M |
| Clarity 5 next steps | C | M | M | agree | M |
| Risk 1 probability and impact | A | N | N | agree | N |
| Risk 1 probability and impact | B | N | N | agree | N |
| Risk 1 probability and impact | C | N | N | agree | N |
| Risk 2 mitigation | A | M | M | agree | M |
| Risk 2 mitigation | B | M | M | agree | M |
| Risk 2 mitigation | C | M | M | agree | M |
| Risk 3 failure and recovery | A | M | M | agree | M |
| Risk 3 failure and recovery | B | M | M | agree | M |
| Risk 3 failure and recovery | C | M | M | agree | M |
| Risk 4 external dependencies | A | M | M | agree | M |
| Risk 4 external dependencies | B | M | M | agree | M |
| Risk 4 external dependencies | C | M | M | agree | M |
| Risk 5 monitoring | A | M | M | agree | M |
| Risk 5 monitoring | B | M | M | agree | M |
| Risk 5 monitoring | C | M | M | agree | M |
| Invariant 1 collection boundaries | A | M | M | agree | M |
| Invariant 1 collection boundaries | B | M | N | DISAGREE | N |
| Invariant 1 collection boundaries | C | M | M | agree | M |
| Invariant 2 state interactions | A | M | M | agree | M |
| Invariant 2 state interactions | B | M | M | agree | M |
| Invariant 2 state interactions | C | M | M | agree | M |
| Invariant 3 guard gaps | A | M | M | agree | M |
| Invariant 3 guard gaps | B | M | M | agree | M |
| Invariant 3 guard gaps | C | M | M | agree | M |
| Invariant 4 count divergence | A | M | M | agree | M |
| Invariant 4 count divergence | B | M | M | agree | M |
| Invariant 4 count divergence | C | M | M | agree | M |
| Invariant 5 interaction effects | A | M | M | agree | M |
| Invariant 5 interaction effects | B | M | M | agree | M |
| Invariant 5 interaction effects | C | M | M | agree | M |

Disagreements re-evaluated: 5 (of 90 pairs)
Final verdicts changed: 3 relative to Pass 1 (B Completeness 1, B Invariant 1, C Correctness 3); 2 relative to Pass 2 (A Correctness 4, A Clarity 1). Pass totals before merging: Pass 1 A 26, B 27, C 25; Pass 2 A 26, B 25, C 26; final A 26, B 25, C 26.

### Re-evaluation log (both passes' evidence side by side; verdict final)

1. **Completeness 1, Variant B.** Pass 1 MET: all five REQs have a matching FR or test. Pass 2 NOT MET: the seed brief requires closeout's "no hand-back pending" to "name the same moment" as the contract, and B derives it only from this run's `ISSUE` and audit lines. Re-evaluation: the seed's Known Context ("must name the same moment") and Constraints ("never release while a hand-back may still be sent") are explicit source requirements, not reviewer preferences. B's FR-8 passes `--handback-open` only on `left_open` or a flagged audit, so an unread remaining-sent round or a waiting `HANDBACK STOPPED` line ends in a release. Also D3 promises an escalated-item keep that FR-3 does not implement. **NOT MET.**
2. **Invariant 1, Variant B.** Pass 1 MET: "zero or several give `kept why=identity_uncertain`". Pass 2 NOT MET: no maximum-size handling. Re-evaluation: the criterion names three boundaries; B handles two. The third is the one with a verified defect: `worker-list --help` returns at most 100 rows per page (checked in `diff-analysis.md` X-007), and B makes one unpaged read, so on a large Run the target can be missed and the terminal kept for the wrong reason. **NOT MET.**
3. **Correctness 3, Variant C.** Pass 1 NOT MET: "Terminal accounting is not a third item" reuses a contract duty name, and "receipt" names both the script's line and Orca's reply. Pass 2 MET: status, detail and code used consistently. Re-evaluation: Orca's own help calls its JSON output a receipt (quoted in `round2-A.md` new evidence 2), so C applies one word to one kind of thing, a command's structured output. "Terminal accounting" opens a sentence about the item count and is not used as a term anywhere else in C. The defined terms (the four statuses, `detail`, `code`) are consistent across FR-8, the result block and the contract text. **MET.**
4. **Correctness 4, Variant A.** Pass 1 NOT MET: gate 5 against FR-6. Pass 2 MET: exit rules and `not_reached` agree. Re-evaluation: both passes' evidence is accurate, but Pass 1 found a contradiction Pass 2 did not examine. Gate 5 keeps on a missing `TASK` line; FR-6 says that in the flipped order "The script stays the same because it reads the `TASK` line only when one is given. In that order, gate 5 is skipped." An unchanged script with gate 5 as written keeps on the missing line, so both sentences cannot hold. X-011 (O9 text against the test plan) is a second instance. **NOT MET.**
5. **Clarity 1, Variant A.** Pass 1 MET: fixed rules throughout. Pass 2 NOT MET: FR-5 "`cmd_task` ... may move to it only if every existing task test keeps the same output". Re-evaluation: the criterion targets language that leaves behaviour undecided ("should consider", "might", "as appropriate"). A's "may" is a bounded implementation option whose observable output is fixed (identical task output), unlike C's FR-4 "may return", which leaves the reported token order open. **MET.**

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| A (opus:architect) | 0.4987 | 0.4333 | **0.9320** | 17 of 74 points won = 23.0% |
| B (sonnet:refactorer) | 0.4916 | 0.4167 | **0.9083** | 8 of 74 = 10.8% (not needed) |
| C (haiku:qa) | 0.4984 | 0.4333 | **0.9317** | 18 of 74 = 24.3% |

Ranking by score: A 0.9320, C 0.9317, B 0.9083.

**Margin**: 0.04 percentage points between A and C (0.0004 on the 0-1 scale), below the 5% threshold.
**Tiebreaker applied**: Yes (level 2).

- **Level 1, debate performance** (`work/scoring-matrix-round2.md`; `grep -c "| Variant X |"`): A 17, B 8, C 18 points won; 30 "no preference", 1 unresolved (S-004), 74 scored points. As win shares on the same 0-1 scale as the score rule, A 0.230 and C 0.243 differ by 0.014, within 5%, so level 1 is tied. (Read as a relative difference, 1/18 = 5.6% would select C at level 1; the outcome is the same.)
- **Level 2, correctness criteria MET**: A 3, C 5. **C wins.**
- Level 3 (input order) not reached.

## Selected Base: Variant C (haiku:qa)

### Selection Rationale

- C and A tie on the combined score (0.9317 against 0.9320); C wins the tiebreaker: tied or ahead on debate points under either reading, and ahead on correctness (5 of 5 against 3 of 5).
- C is the only variant with no verified factual error (both passes checked its citations; A has X-012 and X-014, B has X-010), and the only one with every release guard the contract requires. Its row predicate (X-006, C-008), audit and Task keeps (X-018, X-019, C-005, C-006), mark split (X-009, C-018) and three-state hand-back (C-003) won every vote, all 3 of 3 with mean confidence above 75%.
- C's losses are in form, not in the release rule: no cross-references (Structure 4), an open gate order (Clarity 1, S-009), undefined terms (Clarity 4), and an interface the debate replaced (C-001). Each is a bounded edit in the merge. A's losses (X-006 predicate, X-009 mapping, gate 5) are in the safety rule of an irreversible action. Merging A's structure into C's rules carries less risk than merging C's rules into A's structure.
- Caveat for the next step: the margin is 0.0004. Under the alternative SR reading (see "How the counts were made"), A would be selected. All three Round 2 rebuttals reached the same synthesis ("A's structure, C's safety predicates and live acceptance, B's distinct failure status and minimal contract-edit method", `round2-C.md` final synthesis; `round2-A.md` and `round2-B.md` "merged shape"), so the merged result should be close to the same document whichever base is used. The refactor plan must import A's structure fully (items 1 to 10 below), not cherry-pick it.

### Strengths to Preserve from Base

1. Full release predicate: settled Dispatch, bound Run, `terminalState=reclaimable`, `projection.nextAction.kind=release`, no shared active or newer handle; the first-row lookup never authorizes release (C FR-5; X-006, C-008, A-012).
2. Three-state hand-back (`clear`, `pending`, `unknown`; unknown keeps) and the warning that `issue.handback: none` is also printed on unclear outcomes (C FR-3; C-003, U-016). The transport changes (incorporate item 3); the rule stays.
3. Done-only eligibility from validated receipts; a bare closed issue is insufficient; escalated or `none_found` TASK, an already-failed Task, and a flagged, escalated or missing required audit all keep (C FR-2; C-005, C-006, X-018, X-019).
4. Reread right before the mutation, one release, reread after; only a `released` readback reports released; no retry loop (C FR-6; C-009).
5. Conditional preflight order if V-1 shows a Task flip, plus the non-atomicity rule "a failure after release must be reported accurately, not rewritten as a kept terminal"; observed order pinned by a regression test (C FR-7; C-019, X-008, A-013, U-018).
6. Terminal handle in the receipt and the result block (C FR-8; C-014, the handle part of C-016).
7. `left_open` and not-done map to `handback-open`, `unclear` separately to `not-releasable` (C FR-8; C-018, X-009).
8. Live acceptance: lock refusal shown before the release, archive and retire pass after, other archive guards separated from the lock criterion, Task and Dispatch state before and after kept as evidence (C test plan and risks; C-027, A-010, S-003, U-019).
9. Zero rows keep (`identity_uncertain`); "An absent row alone does not prove already gone" (C FR-5, FR-6; C-010, X-003, agreed in Round 2).
10. `--match differs` before any external call; `no_dispatch` is `not_applicable` (C FR-4, FR-5; X-016, C-011, X-002).
11. Capture real `worker-list` JSON before shape-dependent code (C FR-6; A-008).
12. `check` unchanged, and "complete means both items settled, not that cleanup is safe" stated in `refs/result.md` (C result section; A-011).

### Strengths to Incorporate from Non-Base Variants

Every consensus winner of `work/scoring-matrix-round2.md` that C does not hold (A 17 points, B 8 points), grouped where one change covers several points; then the repairs agreed in the Round 2 texts that have no recorded winner; then the repairs for the known factual errors.

**From Variant A (17 winning points: A-006, C-001, C-002, C-004, C-007, C-017, C-020, C-023, C-026, C-029, S-005, S-007, S-010, X-001, X-007, X-013, X-015)**

1. **Stdin input and one script-owned decision helper** (C-001, C-002; A FR-1, FR-3 gate 3). Replace C's receipt-valued flags (`--issue-result LINE --task-result LINE --audit-result LINE`) with A's `settle.sh terminal <PR> [--dispatch ID] [--match M] [attestation flag]` reading the `ISSUE`, `TASK` and `AUDIT` lines on stdin; the header line "no stdin read except in check" becomes "except in check and terminal". Keep C's receipt validation inside the helper, and add a mechanical rule for which `ISSUE` line is final (INV-015).
2. **One ordered gate table** (A FR-3 and the S-005 table form; C conceded "no single ordered gate table", `round2-C.md` response 5). Order agreed in Round 2: usage validation; `--match differs`; no Dispatch; receipt validation; hand-back attestation; item and audit eligibility; merged check; Run and list identity; releasability; mutation and readback. Replaces C FR-4 "Other negative gates may return before any worker lookup".
3. **Public hand-back transport, reversed to a default-off attestation** (C-004, X-001, X-015; A FR-7 as repaired in `round2-A.md` response 4). One command flag (for example `--handback-clear`) that the coordinator passes only after reading its run note; absent means `handback_unknown` and keeps. It may also attest that no person's keep order and no S14 ask is open (`round2-B.md` assessment of C, `round2-C.md` response 2), which removes C's `--retain-code` and the unsupplied `person_kept`, `person_declined`, `terminal_ask_open` inputs. Fixes C's X-015.
4. **Bounded pagination** (C-007, X-007; A FR-4 step 2). Follow `page.nextCursor` for at most 10 pages; the cap, a failed page or a cursor cycle keeps with `lookup_failed`. Replaces C's unbounded "complete list". See INV-007 for the total check.
5. **STOP and unreached step** (C-017; A result block). On a skill STOP all terminal fields are `null`; a `SETTLE_FAIL` of the terminal step prints `kept`/`not_reached`. Replaces C's "status `kept`, detail `stopped`" (C conceded, `round2-C.md` response 6).
6. **`cmd_task` unchanged** (C-020; A FR-5). No shared-gate extraction; the merged and Orca-run checks are copied into `cmd_terminal` with a comment; C's preflight split happens only if V-1 shows a flip.
7. **Leave `WORKER-CONTRACT.md:456` and `:471` as they are** (C-023, X-013; A "Contract and rule wording", last paragraph). Replaces C's "Reconcile Post-merge finish and Never wording"; their pins (`_NEVER_SETTLEMENT`, `_L446_EXCEPTION`, per `diff-analysis.md` X-013 and `round2-B.md` response 3) stay valid.
8. **Name the D2 versus Not-done-result tension for the owner** (C-026, A-006; A Risks, second bullet). The PR raises it and does not resolve it. Replace C's "Align Not-done result so it never sends into the released old terminal" with an acceptance requirement only: no send targets a released terminal (`round2-C.md` response 13).
9. **Split the forbidden-verb list** (C-029; A test plan). `worker-release` stays forbidden in `branch-landed.sh`, is allowed only in `settle.sh`, and appears exactly once, inside `cmd_terminal`. Replaces C's "Narrow both the static forbidden-command set".
10. **Status-to-token table** (S-005; A FR-2), **concrete existing-test inventory with line numbers** (S-007; A test plan, carrying the X-012 and X-014 corrections below) and **YAML snippet for `templates/result.md`** (S-010; A result block, with the merged keys).

**From Variant B (8 winning points: A-001, C-022, C-024, C-025, C-031, X-004, X-011, X-012)**

11. **`failed` status** (X-004; B FR-5, FR-6). `failed` with exit 1 for `release_unknown`, `release_failed`, `readback_failed`; with `not_applicable` this gives five outcome words (C-012, agreed by all three in Round 2). A `failed` terminal never changes `closeout.status`.
12. **O9 written by keeping every pinned phrase** (C-022, X-011; B "Contract and rule wording"). Replaces C's wholesale O9 replacement; carry the lowercase repair of X-010 and the consistency repair of INV-023.
13. **Terminal settlement exact edits** (C-024; B "Terminal settlement (line 461), exact edits"): insert the closeout-owns sentence at the start; keep the pinned "without asking, and tells the owner afterwards in one line per pull request"; add the token-to-mark mapping; replace the never-as-worker clause. Do not take B's 456 and 471 edits (item 7).
14. **Coordinator keeps a role for uncovered Dispatches** (A-001, C-025; B "Terminal settlement", second bullet): other recorded Dispatches of the issue (retries), done closeouts that ran without `--dispatch`, and kept rows that later become releasable. This is wider than D2's "only a kept terminal before a hand-back round"; the PR must put the difference to the owner (INV-012, INV-020).
15. **Dispatch-id validation at the trust boundary** (C-031; B FR-2), corrected: B's `^[A-Za-z0-9_.-]+$` accepts `--run` (`round2-C.md` new evidence 1, INV-024). Use a grammar that rejects a leading `-` (for example `^[A-Za-z0-9_][A-Za-z0-9_.-]*$`) and test `--run`, `--json`, empty, whitespace and a valid id. Replaces C's "unsafe or unrepresentable identities are refused".
16. **Correct `settlement_scope` pin** (X-012; B Terminal settlement, second bullet): see repair X-012 below.

**Agreed in the Round 2 texts, no recorded winner (must not drop out of the merge)**

17. **Done proof on the `already_closed` path** (A-005, "no preference" at 89.5% mean confidence; `round2-A.md` new evidence 1, `round2-B.md` response 12, `round2-C.md` response 16). Done = `closed_now`, or `already_closed` plus a matching `AUDIT clear how=done` for the same issue. Bare closure keeps. See INV-003.
18. **`scope.source == bound` on every `worker-list` page** (A-002; `round2-A.md` new evidence 2, `round2-B.md` new evidence 6). See INV-008.
19. **No parser of the release answer** (C-030, X-017; C conceded, `round2-C.md` response 8). Drop C's "An `already_released` receipt with released readback" and the release-answer parser; a prior `released` row gives `already_gone`, an attempted release with a `released` readback gives `released`.
20. **Six-code mapping out of the script** (C-015, the code part of C-016; `round2-C.md` response 4). The receipt carries observable reasons and the handle; the coordinator maps reasons to marks in one tested table in Terminal settlement. Drop the `code=` field and shrink the 23 kept details to the gates that remain after item 3. See INV-018.

**Repairs for the known factual errors (`diff-analysis.md` X-007, X-010, X-011, X-012, X-013, X-014)**

None of these errors is in C as written; each is either a gap in C that the merge must close or an error in A or B that must not be imported with their strengths.

- **X-007 (pagination).** C pages without a bound; add the cap of item 4. Do not import B's single unpaged read.
- **X-010 (lowercase pin).** When O9 is written by B's keep-the-pins method (item 12), the phrase must read "it never uses the terminal close command" in lower case inside a sentence; the O9 test matches case-sensitively (`test_worker_contract.py:4619-4620`, per X-010).
- **X-011 (O9 against its test).** C's wholesale O9 would drop the pinned limits "it never uses the terminal close command" and "any other closeout result leaves the terminal as it is". Keep them (item 12), or list each removal as an intended edit of the O9 tuple (`test_worker_contract.py:4585-4596`). Every pin change is listed in the test plan; C's "revise wording pins" is replaced by that list.
- **X-012 (`settlement_scope`).** The real pin is `test_worker_contract.py:5477-5481`, "without asking, and tells the owner afterwards in one line per pull request", in the first sentence of Terminal settlement; keep it (item 13). No test pins "the coordinator releases the terminal of every worker Dispatch"; do not import A's claim.
- **X-013 (471 and 456).** No edit to either line (item 7).
- **X-014 (command file length).** `commands/closeout.md` has 98 lines and the test caps it at 100 (`tests/commands/test_closeout_command.py:106-107`, per X-014 and INV-014). The attestation option row and the mirrored Will bullet bring it to exactly 100; nothing else is added to the command file, and longer text goes in `SKILL.md`.

**Other repairs to the base's own scoring defects**

- Add cross-references (FR and decision ids) and number C's decisions D1 to Dn (Structure 4, S-001).
- Define S14, O9, Dispatch, Run and the REQ ids on first use, or point to the contract section (Clarity 4).
- Give each risk a likelihood and impact (Risk 1; NOT MET in all three variants).

## Invariant findings carried into the merge

From `invariant-probe.md`: 32 findings, 26 UNADDRESSED (5 HIGH, 15 MEDIUM, 6 LOW). Each HIGH and MEDIUM UNADDRESSED finding gets a spec-level resolution, a live check, or an owner question. "V-1" is the throwaway release on a test Run; "V-2" is the archive and retire check after a real release; both are recorded in the pull request.

### HIGH (the debate is blocked on these)

| ID | Finding | Recommended resolution |
|----|---------|------------------------|
| INV-001 | The release may leave `.claude/scheduled_tasks.lock` on disk, so REQ-1209005 is not reached by design alone. | Live check V-2: show the lock refusal before the release, then after `TERMINAL released` record whether the agent process and the lock file are gone and whether archive and retire pass. If the lock survives, the PR reports REQ-1209005 as not met and a follow-up is filed; the spec forbids whitelisting (#881) and deleting the lock. Owner question if it survives: may the session be ended some other way. |
| INV-003 | Most done closeouts print `ISSUE already_final how=already_closed note=none` (the merge closed the issue), which fails every variant's done rule. | Spec: done = `closed_now`, or `already_closed` with `note=posted`/`already_there`, or `already_closed` plus `AUDIT clear how=done` whose `n=` matches the issue (incorporate item 17); also require `reason=` other than `NOT_PLANNED` (INV-025). Bare closure keeps. Tests: merge-closed issue with done audit releases; manual closure without audit keeps; flagged audit keeps; audit for another issue keeps; rerun. The PR states that `WORKER-CONTRACT.md:461` is looser (any `already_closed`) and asks the owner which rule stands. |
| INV-010 | A settled, `reclaimable` Dispatch does not prove the worker stopped writing; closeout's own `task-update` may be what settles it. | Spec: keep (`kept why=not_releasable`, handed to the coordinator's idle-probe path) unless the Dispatch was settled before closeout's own Task write, read from the row before step (c) writes (field UNVERIFIED). Live check V-1: record the row state before and after closeout's Task write and whether the worker session was idle. If only closeout's write settles it, the coordinator's existing idle-prompt probe (`WORKER-CONTRACT.md:457`, `:459`) runs before any release, and the point goes to the owner. |
| INV-012 | A person-run closeout (`WORKER-CONTRACT.md:457`) has no `--dispatch` and no attestation, ends `not_applicable` or `handback_unknown`, and nobody releases the terminal. | Spec: the coordinator's remaining duty (incorporate item 14) covers a done, merged issue whose terminal is still open after closeout, through the existing Terminal settlement safeguards; edit `:457` so the person's notice says the coordinator releases it. Owner question in the PR, because this is wider than D2's "only a terminal that closeout kept, before a hand-back round". Test: a person-run closeout without `--dispatch` prints `not_applicable`, and the contract text assigns the terminal. |
| INV-032 | The consensus alone does not show a release on the main coordinator done path: four gates are unproven. | Spec: list the gate walk for the coordinator path and tie each unproven gate to a check (task lookup page, INV-006; attestation transport, INV-013; Run scope, INV-008; what settles a Dispatch, INV-010 and INV-011; readback and lock, INV-001 and INV-009). Acceptance: one end-to-end done closeout on a test Run that prints `TERMINAL released` and passes archive and retire. Until that run exists, the PR does not claim REQ-1209001 or REQ-1209005 as met. |

### MEDIUM (UNADDRESSED)

| ID | Finding | Recommended resolution |
|----|---------|------------------------|
| INV-002 | After the release, a child process left in the worktree can make archive rule 6 refuse ("in use: process"). | Live check V-2 records the rule-6 result separately from the lock result; a leftover process is reported as its own refusal with a follow-up, never counted as the lock criterion. |
| INV-004 | A rerun cannot rebuild the done proof (`already_closed note=none`, no audit on `links=refs`), so an earlier unreached release is never finished. | Spec: the coordinator's remaining duty (INV-012) covers a done issue whose closeout kept because of a done-proof gap; optional later step: accept the run's own done marker (`DONE_MARK`) as proof. A test pins that such a rerun keeps and says why. |
| INV-005 | A rerun that keeps before the row read reports `kept` for a row that is already `released`. | Spec in Terminal settlement: the coordinator reads the row before writing a retained mark; a `released` row is recorded `terminal-released`. Optional in the script: when an eligibility gate keeps and Orca is available, one read-only lookup reports `already_gone`. |
| INV-006 | `cmd_task` reads one unpaged page and takes the first row, so on a large Run `TASK none_found` blocks the paged terminal lookup. | Spec: `TASK none_found` keeps only when the paged terminal lookup also finds no single row for the given Dispatch; with exactly one row the terminal step proceeds. Test: target on page 2. `cmd_task` stays unchanged (C-020). |
| INV-007 | The contract's complete-read rule ("rows collected equal the page total and nothing changed while reading") has no documented total field. | Spec: cap, cursor chain to the end, no cursor cycle, `scope.source == bound` on every page. Live check V-1 captures a real `worker-list` JSON; if a total or change field exists, the spec requires the equality, else the PR records the limit and the owner decides whether the contract sentence changes. |
| INV-008 | The `runId` check has no documented field in `run-current`. | Spec: use `scope.source == bound` from each `worker-list` receipt (incorporate item 18); compare `runId` only if V-1's captured JSON shows both fields. A missing field keeps. |
| INV-011 | If a release flips the Task and settling comes from closeout's Task write, the flipped order never finds a `reclaimable` row. | Live check V-1 records both facts. If both hold, no order is shipped and the owner decides. The spec states that no order may both lose the completed Task and skip the release silently. |
| INV-013 | The coordinator's invocation text (`WORKER-CONTRACT.md:451`, `:458`) does not pass the new attestation flag, so every run keeps. | Spec: edit `:451` and `:458` so the coordinator passes the attestation with `--dispatch` after reading its run note; add a pin test for that wording and a command-to-skill-to-script transport test. |
| INV-015 | A done run prints two `ISSUE` lines (`escalated why=no_verdict`, then the final line); a first-match read takes the wrong one. | Spec: the last `ISSUE` line on stdin is the final one (or the skill pipes only the final line); an earlier `no_verdict` line followed by a final line is not a duplicate. Tests for both orders. |
| INV-016 | Stale or copied stdin receipts drive an irreversible release; only `mergedAt` is re-read. | Spec: the script also re-reads the issue's `state` and `stateReason` (the `gh` read `settle.sh` already makes) and checks that the `ISSUE` and `AUDIT` `n=` values equal that issue. A mismatch keeps. Tests: audit for another issue; stale closed receipt for an open issue. |
| INV-018 | `other_run`, `shared_handle` and an open S14 ask are waiting reasons, not retained codes; sending them to `not-releasable` makes temporary waits permanent. | Spec: the script reports reasons only (incorporate item 20); the coordinator's table maps them to `terminal-pending` / `waiting-on-person` or `waiting` as `WORKER-CONTRACT.md:461` defines, and back when the condition clears. Test the mapping table. |
| INV-019 | D2 (the coordinator releases a kept terminal before a hand-back round) conflicts with the hand-back being sent to the agent in that terminal. | Owner question named in the PR (incorporate item 8). Acceptance requirement on that branch: no send targets a released terminal. `not_done` and `handback_*` keep (already in the base). |
| INV-020 | One `--dispatch` does not cover an issue with several recorded Dispatches; passing the old failed one keeps everything. | Spec: closeout releases only the Dispatch given; the coordinator duty covers the others (incorporate item 14), subject to the owner's D2 ruling. Test: old failed Dispatch passed keeps with `already_failed`. |
| INV-021 | The direct-script route (`refs/result.md:55-69`) lists no terminal step and no attestation. | Spec: add the terminal step and the attestation to that route; test that both supported routes give the same eligibility, at most one release and the same final terminal field. |
| INV-023 | Keeping the pinned "any other closeout result leaves the terminal as it is" next to the coordinator's kept-terminal release makes O9 contradict itself. | Spec: reword so both rules hold (for example "any other closeout result leaves the terminal to the coordinator's rules below") and list the pin edit, or remove the pin and list its test edit (X-011). |

ADDRESSED MEDIUM findings need no new work: INV-009 (field names captured before shape-dependent code, base strength 11) and INV-027 (`failed` status plus the non-atomicity rule, incorporate item 11 and base strength 5). LOW findings are carried where the items above touch them (INV-014 in repair X-014, INV-024 in item 15, INV-025 in INV-003); INV-017, 022, 026, 028, 029, 030 and 031 are left to the refactor plan.
