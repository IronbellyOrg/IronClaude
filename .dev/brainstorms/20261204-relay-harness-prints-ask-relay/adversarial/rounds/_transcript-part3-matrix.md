## Scoring Matrix

Winner = the approach the debate settled on after Round 3 (a letter with "+" means the base approach plus the named graft). Confidence is calibrated: no 100% because no point was conceded by all three in every round.

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|-----------------|
| S-001 | L2 | A (grouping by landable unit) with B's tables | 75% | All three round 1 tables name A as part of the winner; A's U1/U2/U3 grouping maps to PRs. |
| S-002 | L1 | B (compact, paths inline) | 70% | A and C both concede the key-lookup burden of C; B is shortest per fact. |
| S-003 | L2 | B+C (dead-code table and per-case table) | 85% | A's round 1 table lists A+B+C; B and C tables answer different implementer questions. |
| S-004 | L1 | A+B (numbered unverified claims) | 70% | Numbered, tied to requirements; C's bullets are harder to track. |
| C-001 | L2 | C's validation in A's single-reader shape | 90% | F-1 shows ids and shape exist; INV-004 and INV-005 add keepalive stripping and the command join. |
| C-002 | L3 | B+C | 90% | C's 0..600 s boundaries and body-plus-ledger rule, B's `duplicate_possible` and stable receipt; INV-009 limits the later-pass check to stand-in cases. |
| C-003 | L2 | A+C (no `[PUSH-SEEN]`, type-independent ack sentence) | 90% | B conceded in Round 2; INV-006 shows the ack rule must survive. |
| C-004 | L2 | B (dead-code inventory), C4 sleep kept with a new reason | 90% | B withdrew the sleep row in Round 2 (later duplicate window). |
| C-005 | L2 | A (Run-bound title) with C's fail-open fixtures | 70% | A and C favour it; B kept a plain prefix at 60% and accepted A's form as acceptable. The one dissent. |
| C-006 | L2 | B (flag in `asks`) with A's count line and C's reason field | 90% | A reversed in Round 2 after verifying that a split would starve C4 and C5 (`relay.py:108`, `store.py:135-145`). |
| C-007 | L2 | A (R10 capture in the U1 rerun) plus B's two sweep captures | 85% | B's live-leak gate was conceded unprovable; Round 3 added real-HOME sweep captures with and without `--run`. |
| C-008 | L3 | A+C (scan with EXEMPT plus per-branch mutation fixtures) | 85% | All three accepted both halves by Round 2. |
| C-009 | L2 | C (negative check plus free positive control) | 80% | Paid C3 adds no worker (INV-019). |
| C-010 | L2 | B (one paid rerun) with extra captures | 80% | C dropped its second rerun; the rerun also saves titles and sweeps. |
| C-011 | L1 | A+B (B's text, A's pin test, C's limit wording) | 80% | All three wording proposals are compatible. |
| X-001 | L2 | A (isolated HOME means only Orca rows can reach a real sweep) | 85% | C conceded; Round 3 refined which row type each sweep sees (INV-015). |
| X-002 | L2 | B (relay and store unchanged) | 90% | A verified the split breaks C4 and C5; no shape could remove C4's ask because it is a `transcript:` row. |
| X-003 | L3 | B+C (message ids from `result.messages[].id`, ledger stable) | 85% | F-1 gives ids; Round 3 fixed the id source and the ack diagnostic. |
| X-004 | L2 | B (no contract change) | 90% | C withdrew its S14 sentence. |
| A-001 | L3 | QUALIFY (arrival is evidence; failure notes separate missing, late, malformed) | 85% | F-2 shows arrival in 5 of 5 failing cases but None earlier. |
| A-002 | L1 | ACCEPT with limit (claim worded as coordinator's mailbox) | 90% | Issue Done-when allows harness or relay script. |
| A-003 | L2 | ACCEPT | 90% | `check` and `--ack` are tool actions; INV-006 added the ack rule. |
| A-004 | L3 | QUALIFY (capture the title twice before U3) | 85% | F-4 unverified; fail open. |
| A-005 | L2 | QUALIFY (leak route unproven; U3 gated on a person-visible Run row) | 85% | A U-3 and B V1 mark it unverified; C conceded. |

## Invariant Probe Resolution (Round 2.5, closed in Round 3)

| Finding | Severity after Round 3 | Resolution agreed by all three advocates |
|---------|------------------------|------------------------------------------|
| INV-004 keepalive lines before the envelope | HIGH | Drop leading `{"_keepalive":true,...}` lines, parse the rest; message ids only from `result.messages[].id`; corrupt remainder is counted and never a pass |
| INV-006 ack lost with `[PUSH-SEEN]` | HIGH | Brief keeps one type-independent ack sentence; diagnostic from `result.acknowledged` |
| INV-009 later-pass check cannot run in C5 | HIGH | Later pass only in stand-in cases (C1, C2, C4, C6); C5 records "not exercised" |
| INV-015 C4's ask sits on a `transcript:` row | HIGH | Relay unchanged; the flag acts on `orca:` rows in the classifier on capture-shown branches; U3 gated on real-HOME captures |
| INV-001 C0 sender uses the owner's real ledger | HIGH (raised in Round 3) | C0 sender runs `net_command("send")` (suite ledger); free isolation test; Run-ledger write named as a scope exclusion |
| INV-002, 017, 022 | LOW to MEDIUM | Accepted risks with a stated reopening condition |
| INV-005, 014, 016, 019, 020 | MEDIUM or LOW | Resolved by requirements (command join, string or text-block content, narrowed classifier flag, free positive control, per-gate reporting) |

## Convergence Assessment
- Points resolved: 23 of 24 with a unanimous final approach; 24 of 24 with a majority
- Alignment: 96%
- Threshold: 75%
- Status: CONVERGED (taxonomy gate passed; invariant gate passed after Round 3: 0 HIGH UNADDRESSED remain at the level of the agreed resolutions; the resolutions are specifications and are not yet proven in code)
- Unresolved points: C-005 (one advocate keeps a plain `paid-test:` prefix at 60%, and accepts the Run-bound form as acceptable)
- Position changes worth recording: C-006 moved from "A+C" (round 1 majority) to B's retained-row shape in Round 2; X-002 stayed B; C withdrew its non-Dispatch gate, inclusion token, second paid rerun and contract sentence; B conceded `[PUSH-SEEN]`, the substring needle and the live-leak gate; A conceded its text tail, the ledger fallback and R16/R17.
