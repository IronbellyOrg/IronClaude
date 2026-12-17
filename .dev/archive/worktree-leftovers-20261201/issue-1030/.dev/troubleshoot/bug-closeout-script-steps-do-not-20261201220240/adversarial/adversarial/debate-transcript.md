# Adversarial Debate Transcript

## Metadata
- Depth: quick
- Rounds completed: 1 (Round 2 skipped: depth=quick; Round 2.5 invariant probe skipped: depth=quick; Round 3 skipped: depth=quick)
- Convergence achieved: 85.7%
- Convergence threshold: 80%
- Focus areas: correctness, risk, test-coverage
- Advocate count: 3 (general-purpose agents, read-only; each verified X-001 to X-003 against the test file and settle.sh before claiming)

## Round 1: Advocate Statements

### Variant 1 Advocate (shared `require_merged` function)
- Position: the shared-gate idea is sound, but its placements break four pinned tests that Variant 3's placements keep; on test-coverage and risk Variant 3 is better calibrated, so most contradiction points are conceded.
- Steelman of V2: four different printers (`issue_out`, `task_out`, inline printf for EVIDENCE and ENTRY), so a per-step predicate is honest; `ev_fail` is safe before `EV_DIR` exists; widest doc anchors. Steelman of V3: every placement is chosen to keep an existing pin; reuses `tpr` at settle.sh:956-958; one `PRJ=$(gh pr view` line only (:4129-4136).
- Strengths claimed: one predicate in one place; explicit read-failure rule and `ISSUE_N=$OPT_ISSUE` before refusing (U-001); honest risk list (all four risks verified real).
- Weaknesses found: V2 evidence reorder swaps the first two pinned calls (`test_closeout_protocol.py:2549-2558`); V2 `entry --pr` at parse exits 2 before the differs check (`:2904-2907`, `:3134`); V2 task gate before `not_reached` breaks `:3013-3017`; V3's `entry --pr` stays optional at parse (looser contract).
- Concessions: its extra evidence read breaks `:2607`; its task gate before `:1194` breaks `:3013-3019`; a helper printing `not_merged` outside the four scanned bodies breaks the set-equality test at `:4106-4109`; its `entry --pr` wording is ambiguous and as written breaks `:2905` and `:3134`.
- Verdicts: S-001 tie 60; S-002 V3 55; C-001 V3 70; C-002 V3 90; C-003 V3 85; C-004 V3 85; C-005 tie 50; C-006 V2 55; X-001 V3 92; X-002 V3 92; X-003 V3 90.
- Shared assumptions: A-001 QUALIFY (needs every merged-PR fixture to carry a non-empty `mergedAt`; no run has proved it); A-002 QUALIFY (changes the entry and task contract and needs an explicit decision); A-003 QUALIFY (a required `entry --pr` is absorbable only if the differs check runs first).

### Variant 2 Advocate (inline predicate; evidence read moved up)
- Position: right on the shared design (one `(.mergedAt // "") != ""` test per step, inside `load_pr` for issue and audit, no new top-level function), but it loses X-001, X-002 and X-003; adopt V3's placements and keep V2's documentation anchors.
- Steelman of V1: one reviewable helper, sets `ISSUE_N=$OPT_ISSUE` before refusing, clean entry contract at parse. Critique: a new top-level function is invisible to the `:4097-4109` scan; a second `gh pr view` read shifts the pinned call list. Steelman of V3: designs placements around pinned tests, adds the audit scan constraints (:4129-4136) and the `--dispatch` and `--issue-open` cases. Critique: still one extra read-only gh call on an unmerged PR; entry and task failure tokens are only in the test plan; omits `docs/designs/sc-closeout.md:180`, `:359`, `SKILL.md:89`.
- Strengths claimed: inline gate keeps the single `PRJ=$(gh pr view` line and `cmd_audit` clear of `gh `, `orca`, `git `; names the entry and task failure tokens; widest documentation list incl. whole-directory plugin copy; honest risk list.
- Concessions: evidence reorder swaps the first two pinned calls so `:2607` fails; the task gate before `:1194` breaks `:3013-3019`; required `--pr` at parse breaks `:2905` and `:3134`; its `ev_fail` claim was not independently read.
- Verdicts: S-001 tie 55; S-002 V2 60 (the inline design V3 also uses); C-001 tie V2/V3 60; C-002 V3 85; C-003 V3 80; C-004 V3 90; C-005 V2 50; C-006 V2 65; X-001 V3 85; X-002 V3 85; X-003 V3 90.
- Shared assumptions: A-001 QUALIFY (only the fake gh exercises it; gating on `state == MERGED` as well would remove the doubt); A-002 QUALIFY (entry becomes network-dependent; `--issue-open` can no longer succeed on an open PR; document it); A-003 QUALIFY (absorbable only with `--pr` optional at parse).

### Variant 3 Advocate (gates placed to keep pinned test order)
- Position: the only proposal whose placements could be checked against the pinned tests; weak spots are the entry `--pr` churn and gaps in its own risk list, both smaller than the order-breaking changes in V1 and V2.
- Strengths claimed (verified): evidence order preserved (`test:2548-2559` pins `issue view` first then the seven-field `pr view`; `settle.sh:953-958` already reads in that order); task `not_reached` preserved (`:3013-3019` has no PR in the world; `--dispatch` skips `not_reached` so it still reaches the gate); entry `--match differs` preserved (`:2904-2907`, `:3134`); audit scan honoured (gate in `load_pr`, one `PRJ` line).
- Concessions: does not list `test_closeout_protocol.py:2894` (`entry --key acme__widgets__12`, no `--pr`, no `--match`, no `--issue-open`, expects `surface_absent` exit 1), which becomes a usage failure (exit 2), so its caller churn is larger than "about ten"; does not set `ISSUE_N=$OPT_ISSUE`, so its refusal line omits `n=` (`issue_out` :223 appends it only when set); omits V2's extra doc anchors and the whole-directory plugin copy; an unmerged PR still costs the issue read at :953 before refusal; claims rest on reading, not execution.
- Verdicts: S-001 tie 55; S-002 V3 60; C-001 V3 70; C-002 V3 85; C-003 V3 85; C-004 V3 80; C-005 tie 55; C-006 V2 60; X-001 V3 90; X-002 V3 90; X-003 V3 90.
- Shared assumptions: A-001 QUALIFY (matches the fake gh; run one live check on a real merged PR); A-002 QUALIFY (acceptable only if entry stays network-free on the `--match differs` path); A-003 QUALIFY (churn includes at least `:2894` and `:2901`; full caller list not counted).

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | unresolved (tie) | 50% | Layouts equivalent; cosmetic |
| S-002 | Variant 3 | 62% | Inline predicate keeps the `:4097-4109` scan and the single-PRJ line intact; V2 voted for the same inline design |
| C-001 | Variant 3 | 70% | Same placement as V2 plus the scan constraints (:4129-4136) |
| C-002 | Variant 3 | 88% | Only variant that keeps `calls[:5] == EXPECTED_EVIDENCE_CALLS` (`:2607`); V1 and V2 conceded |
| C-003 | Variant 3 | 85% | Only variant that keeps `:3013-3019`; V1 and V2 conceded |
| C-004 | Variant 3 | 85% | Only variant that keeps `:2905` and `:3134`; V1 and V2 conceded |
| C-005 | unresolved (split) | 50% | V1 tie, V2 for V2, V3 tie: all keep lookup tokens |
| C-006 | Variant 2 | 62% | Unanimous: widest documentation anchors |
| X-001 | Variant 3 | 91% | Verified by three advocates and by the parent at `:2548-2607` |
| X-002 | Variant 3 | 89% | Verified at `:3013-3019` and `settle.sh:1194` |
| X-003 | Variant 3 | 90% | Verified at `:2905` and `:3134` |
| A-001 | QUALIFY (unanimous) | n/a | Needs a live check of `mergedAt` on a real merged PR |
| A-002 | QUALIFY (unanimous) | n/a | Entry and task become gh-dependent; document the contract change |
| A-003 | QUALIFY (unanimous) | n/a | Absorbable only with the differs check before the `--pr` requirement |

## Convergence Assessment
- Points resolved: 12 of 14 (S-002, C-001, C-002, C-003, C-004, C-006, X-001, X-002, X-003, A-001, A-002, A-003)
- Alignment: 85.7%
- Threshold: 80%
- Status: CONVERGED (taxonomy coverage: L1 S-001 addressed, L2 S-002/C-001/C-002 addressed, L3 C-003 to C-006, X-001 to X-003, A-001 to A-003 addressed; invariant probe gate not applied at depth quick)
- Unresolved points: S-001 (cosmetic), C-005 (all keep lookup tokens)
- Taxonomy and shared-assumption responses: no omissions flagged (all three advocates answered A-001 to A-003).
