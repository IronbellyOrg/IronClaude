# Base Selection: issue 950 worker Stop hook spec

Inputs read: blind variants A, B, C; debate-transcript.md (Scoring Matrix); diff-analysis.md; seed-brief.md (Success Criteria and Open Questions). Repo facts checked in `src/` and `tests/` (results are cited in the tables).

Repo facts checked (used by Correctness rows):

- `src/superclaude/cli/install_hooks.py:42` is `_FRESHNESS_SCRIPTS`; no list named `_SCRIPTS` exists (only `_FRESHNESS_SCRIPTS`, `_LEGACY_SCRIPTS`).
- `tests/cli/test_install_hooks.py:999` asserts `settings["hooks"]["Stop"] == [user_stop]`; `:1184` asserts `hooks["Stop"][0] == user_stop`; `:188` is `test_case_3_unrelated_events_preserved`; `:830` is `test_real_hooks_json_registers_require_orca_worktree_agent`.
- `src/superclaude/hooks/hooks.json:179-190` is `SubagentStop`; `:121` is the launch guard `timeout: 5`.
- `launch-level-guard.sh:32-34` is `ll_valid_sid`; `:8-9` is the "Ten-part layout" comment.
- Shared artifact in all three blind variants: the installed home directory is written `~/.model/...` and absolute repo paths are partly rewritten. It does not separate the variants. The merge must use `~/.claude/hooks/...`.

## Quantitative Scoring (50% weight)

### RC: requirement coverage (10 source bullets: 5 Success Criteria S1-S5, 5 Open Questions Q1-Q5)

| Bullet | A | B | C |
|---|---|---|---|
| S1 blocked once, short accurate reason | yes (block message) | yes | yes |
| S2 person/subagent/settled/fenced/handoff/ask allowed | yes (E2, E4-E8) | yes | yes |
| S3 `stop_hook_active`, one block per chain, persisted cap | yes (E1, counter) | yes | yes |
| S4 additive idempotent install, coexistence tests | yes | yes | yes |
| S5 log-only, enforce, kill switch, live verification | yes (P1-P3) | yes | yes |
| Q1 worker identity source | yes (S-env/S-preamble/S-orca) | yes (I1-I4) | yes (3 sources) |
| Q2 delivery state | yes | yes (D1-D3) | yes |
| Q3 S6 handoff detection | yes (E8) | yes | yes |
| Q4 where the switch lives, who flips | yes (env, file, default; open question 1) | yes | yes |
| Q5 contract edit in scope | yes (unchanged; marker later) | yes | yes |
| **RC** | **10/10 = 1.00** | **10/10 = 1.00** | **10/10 = 1.00** |

### IC: internal consistency (1 - contradictions / claims checked)

| Variant | Claims checked | Contradictions | IC | Contradiction found |
|---|---|---|---|---|
| A | 14 | 0 | 1.000 | none (E1-E9 table, cap 3, per-ask marker, mode order all agree) |
| B | 14 | 1 | 0.929 | Delivery D1 says "I4 is re-read once"; Risks says "one Orca call per stop" and the signal budget is a single `timeout 3` call |
| C | 12 | 0 | 1.000 | none (lifetime cap 1, silent allow on pending ask, log-only never spends allowance agree) |

### SR: specificity ratio (concrete = line refs + file/path tokens + numeric bounds + NEW names or constants; vague = hedge words such as conservative, bounded, ordinary, small, weak, cheap, ambiguous, unfamiliar; UNVERIFIED flags are excluded because they are honest markers)

| Variant | Line refs | Paths | Numeric bounds | NEW names | Concrete | Vague | SR |
|---|---|---|---|---|---|---|---|
| A | 33 | 31 | 8 | 13 | 85 | 12 | 0.876 |
| B | 18 | 41 | 11 | 11 | 81 | 12 | 0.871 |
| C | 0 | 16 | 4 (+ about 12 named state/log fields and bounds counted by hand) | 5 | 47 | 19 | 0.712 |

### DC: dependency completeness (internal references resolved / total)

| Variant | References | Unresolved | DC |
|---|---|---|---|
| A | 14 (E1-E9, P1-P3, owner question 1, brief items, "Loop control 1 and 2") | 0 | 1.000 |
| B | 16 (I1-I4, D1-D3, "see next section", owner questions, brief evidence, `_SCRIPTS`) | 1 (`_SCRIPTS` is not a symbol in `install_hooks.py`) | 0.938 |
| C | 12 (bracket tags [A],[B],[C],[E],[H],[I] all defined at the end; "NEW WC-18") | 0 | 1.000 |

### SC: section coverage (H2 count / max H2 count)

A 10/10, B 10/10, C 10/10: each has the same ten H2 sections. SC = 1.000 for all.

### Quant = 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC

| Variant | 0.30 RC | 0.25 IC | 0.15 SR | 0.15 DC | 0.15 SC | **Quant** |
|---|---|---|---|---|---|---|
| A | 0.3000 | 0.2500 | 0.1314 | 0.1500 | 0.1500 | **0.9814** |
| B | 0.3000 | 0.2323 | 0.1307 | 0.1406 | 0.1500 | **0.9536** |
| C | 0.3000 | 0.2500 | 0.1068 | 0.1500 | 0.1500 | **0.9568** |

## Qualitative Scoring (50% weight) - Additive Binary Rubric

Notation: P1 = pass 1 (order A,B,C), P2 = pass 2 (order C,B,A, judged from scratch), Final = after reconciling disagreements. M = MET, N = NOT MET. Evidence is a short quote or section reference.

### Dimension 1: Completeness

| # | Criterion | Var | P1 | P2 | Final | Claim / Evidence |
|---|---|---|---|---|---|---|
| 1.1 | All explicit requirements | A | M | M | M | "Acceptance-criteria mapping" table, 5 rows |
| | | B | M | M | M | "Acceptance-criteria mapping" 5 bullets |
| | | C | M | M | M | Numbered mapping 1-5 |
| 1.2 | Edge cases and failure scenarios | A | M | M | M | "With no jq it allows and logs"; `cap_reached` |
| | | B | M | M | M | "Counter write failure means allow" |
| | | C | M | M | M | "contention or stale lock allows, never steals" |
| 1.3 | Dependencies and prerequisites | A | M | M | M | "`dispatch-show` ... UNVERIFIED"; jq; `timeout 3` |
| | | B | M | M | M | "Evidence read" list; regex "copied from a live dispatch" |
| | | C | M | M | M | "UNVERIFIED ... fixture capture before enforcement" |
| 1.4 | Success/completion criteria | A | M | M | M | P1 "live Orca run ... P3 owner switches" |
| | | B | M | M | M | "zero would-block lines on person, coordinator or settled" |
| | | C | M | N | M | "Promotion requires owner approval after live normal completion..." (named gates, no numeric threshold; accepted as explicit) |
| 1.5 | Explicit out-of-scope | A | M | M | M | "Not used: `check`; `task-list`; launch-level store" |
| | | B | M | M | M | "contract stays unchanged for v1"; bound record "not read and not written" |
| | | C | M | M | M | "No contract edit initially"; "no new Orca verb is required" |

### Dimension 2: Correctness

| # | Criterion | Var | P1 | P2 | Final | Claim / Evidence |
|---|---|---|---|---|---|---|
| 2.1 | No factual errors or hallucinated repo claims | A | M | M | M | `:42`, `:999`, `:1184`, `hooks.json:179-190`, `ll_valid_sid` `:32-34` all verified |
| | | B | N | N | N | "add `worker-stop-guard.sh` to `_SCRIPTS`": no such list; real name `_FRESHNESS_SCRIPTS` |
| | | C | M | M | M | `_FRESHNESS_SCRIPTS`; absolute paths exist |
| 2.2 | Feasible approaches | A | M | N | N | "only the first entry": a re-engaged worker's current preamble is not first (diff-analysis A-002, CONTRADICTED) so the guard never covers it |
| | | B | M | N | N | "First user turn of `transcript_path`": same premise |
| | | C | M | M | M | "Multiple candidate dispatches mean unknown identity"; real user-message events only |
| 2.3 | Consistent terminology | A | M | M | M | "E1 to E9", `done_sent`, `ask_state` used the same throughout |
| | | B | M | M | M | I1-I4, D1-D3 used consistently |
| | | C | M | M | M | `ask_resume_pending`, "log-only" consistent |
| 2.4 | No internal contradictions | A | M | M | M | none found in 14 claims |
| | | B | N | N | N | "re-read once" vs "one Orca call per stop" |
| | | C | M | M | M | none found in 12 claims |
| 2.5 | Claims supported by evidence | A | M | M | M | inline `file:line`, e.g. "`:999` asserts `settings[\"hooks\"][\"Stop\"] == [user_stop]`" |
| | | B | M | M | M | inline cites plus "Evidence read" list |
| | | C | M | N | N | file-level tags [A]-[I] only, no line locators (diff S-002) |

### Dimension 3: Structure

| # | Criterion | Var | P1 | P2 | Final | Claim / Evidence |
|---|---|---|---|---|---|---|
| 3.1 | Logical order | A | M | M | M | decision, identity, delivery, exceptions, block, rollout, installer, risks |
| | | B | M | M | M | same order |
| | | C | M | M | M | same order |
| 3.2 | Consistent hierarchy | A | M | M | M | ten H2, tables and lists below |
| | | B | M | M | M | same |
| | | C | M | M | M | same |
| 3.3 | Separation of concerns | A | M | M | M | "Resolvers / Exception table / Decision core" |
| | | B | M | M | M | identity table separate from delivery table |
| | | C | M | M | M | I/O, state, log and rollout in separate sections |
| 3.4 | Navigation aids | A | M | M | M | E1-E9 ids; acceptance table |
| | | B | M | M | M | I/D ids; "Evidence read" |
| | | C | M | M | M | resolved bracket tags; numbered mapping |
| 3.5 | Artifact-type conventions | A | M | M | M | required ten H2 names present |
| | | B | M | M | M | same |
| | | C | M | M | M | same |

### Dimension 4: Clarity

| # | Criterion | Var | P1 | P2 | Final | Claim / Evidence |
|---|---|---|---|---|---|---|
| 4.1 | Unambiguous | A | M | M | M | "`unknown` anywhere means allow; any allow rule wins" |
| | | B | M | M | M | "I1 AND I2 AND I3 AND I4"; allow at first failure |
| | | C | M | N | N | "a correlated successful resume/result and application acknowledge it": "correlated" and "application acknowledge" undefined; "record message ID once for coordinator inspection" has no reader |
| 4.2 | Concrete | A | M | M | M | exact JSON log path and `SC_WORKER_STOP_GUARD` values |
| | | B | M | M | M | exact paths, reason text, `timeout 3` |
| | | C | M | M | M | state field list, exact block JSON |
| 4.3 | Each section has a purpose | A | M | M | M | every H2 maps to a seed-brief item |
| | | B | M | M | M | same |
| | | C | M | M | M | same |
| 4.4 | Terms defined | A | M | N | M | P2: "NEW" not defined; reconciled: each NEW item is introduced with its role in context |
| | | B | M | M | M | "Names marked NEW are proposed here, not seen in the repo" |
| | | C | M | M | M | "All mechanisms below are proposals ... UNVERIFIED" |
| 4.5 | Actionable next steps | A | M | M | M | file-by-file installer list; P1-P3 |
| | | B | M | M | M | file-by-file list; promotion rule |
| | | C | M | M | M | file-by-file with absolute paths |

### Dimension 5: Risk Coverage

| # | Criterion | Var | P1 | P2 | Final | Claim / Evidence |
|---|---|---|---|---|---|---|
| 5.1 | At least 3 risks with likelihood and impact | A | M | N | N | five risks listed; no likelihood or impact rating |
| | | B | M | N | N | six risks plus FP/FN columns; no likelihood rating |
| | | C | N | N | N | one risk paragraph, no ratings |
| 5.2 | Mitigation for each risk | A | M | N | N | "Worker self-disable ... nothing mechanical prevents it" has none |
| | | B | M | M | M | each bullet has a mitigation or backstop ("D1 is the backstop") |
| | | C | N | N | N | "CLI completion lag threatens duplicate reporting": no mitigation |
| 5.3 | Failure modes and recovery | A | M | M | M | "`cap_reached`"; kill switch via mode file |
| | | B | M | M | M | "Allow on any non-zero exit, timeout, bad JSON" |
| | | C | M | M | M | "crash after reservation may lose the reminder, but cannot duplicate" |
| 5.4 | External dependencies | A | M | M | M | Orca CLI, jq, parallel Orca Stop hook |
| | | B | M | M | M | Orca CLI, preamble drift, parallel hook |
| | | C | M | M | M | Orca CLI, transcript schema, parallel Stop hooks |
| 5.5 | Monitoring | A | M | M | M | `decisions.jsonl`, `identity_unknown:preamble` |
| | | B | M | M | M | "log `i3=unknown` rate" |
| | | C | M | M | M | log fields incl. `orca_exit`, `elapsed_ms` |

### Dimension 6: Invariant and Edge Case Coverage

| # | Criterion | Var | P1 | P2 | Final | Claim / Evidence |
|---|---|---|---|---|---|---|
| 6.1 | Empty/single/max collections | A | M | M | M | "256 KiB", "512 KiB", log rotation 1 MiB |
| | | B | M | M | M | "first 64 KiB and last 256 KiB"; huge-last-entry risk |
| | | C | M | M | M | "Multiple candidate dispatches mean unknown"; 4 MiB scan cap |
| 6.2 | State across components | A | M | M | M | "When the sources disagree, the more permissive answer wins" |
| | | B | M | M | M | D1 vs D2 fallback rules |
| | | C | M | M | M | generation consistency; event key |
| 6.3 | Guard-condition gaps | A | M | M | M | E8: "a handoff write alone would excuse the mid-chain stop" |
| | | B | M | M | M | "Both checks are weak; either true allows" (gap named) |
| | | C | M | M | M | "A file alone is insufficient" |
| 6.4 | Count / off-by-one | A | M | N | N | cap 3 and per-ask marker stated, but no rule on when the counter increments (log mode vs enforce) |
| | | B | M | M | M | "Counter increments only when a block is actually emitted" |
| | | C | M | M | M | "reserve `blocks=1` ... persist before emit" |
| 6.5 | Interaction effects | A | M | M | M | S3 idle sweep, `Autocompact`, parallel Orca hook |
| | | B | M | M | M | parallel Orca hook; subagent-heavy runs |
| | | C | M | M | M | parallel Stop hooks; concurrency fixtures |

### Qualitative Summary

| Dimension | A | B | C |
|---|---|---|---|
| Completeness | 5 | 5 | 5 |
| Correctness | 4 | 2 | 4 |
| Structure | 5 | 5 | 5 |
| Clarity | 5 | 5 | 4 |
| Risk Coverage | 3 | 4 | 3 |
| Invariant and Edge Case | 4 | 5 | 5 |
| **Total / 30** | **26** | **26** | **26** |
| **Qual** | **0.8667** | **0.8667** | **0.8667** |

All three tie on qualitative score. They differ in kind: A is strongest on verified repo facts and correctness; B on per-signal risk tables and edge counting; C on state and I/O robustness.

### Edge Case Floor Check

Dimension 6 final scores: A 4/5, B 5/5, C 5/5. All are at or above the 1/5 floor. No variant is ineligible and no warning is raised.

## Position-Bias Mitigation

Pass 1 ran in order A,B,C. Pass 2 ran in order C,B,A and re-judged every criterion from scratch.

| Totals | A | B | C |
|---|---|---|---|
| Pass 1 (A,B,C) | 30 | 28 | 28 |
| Pass 2 (C,B,A) | 25 | 26 | 23 |
| Final | 26 | 26 | 26 |

- Disagreements between passes: 10 of 90 variant-criterion judgments (A 2.2, A 4.4, A 5.1, A 5.2, A 6.4; B 2.2, B 5.1; C 1.4, C 2.5, C 4.1).
- Each was re-evaluated with both evidences. Verdict changes from pass 1: 8 (A 2.2, A 5.1, A 5.2, A 6.4, B 2.2, B 5.1, C 2.5, C 4.1). Pass 2 was overruled on 2 (A 4.4, C 1.4).
- Observed bias: pass 1 was lenient on whichever variant was read first and read the later ones against it. Pass 1 gave A 30/30. Pass 2 gave A 25 and C 23. Reconciling by evidence rather than order brings all three to 26.
- Decisive reconciliations: 2.2 for A and B (first-entry preamble contradicted by the dispatch preamble re-engage text, diff-analysis A-002); 5.1 for all (none states likelihood); 5.2 for A (self-disable is left unmitigated); 6.4 for A (increment rule not stated).

## Combined Scoring

Combined = 0.5 x Quant + 0.5 x Qual.

| Variant | Quant | Qual | Combined | Rank |
|---|---|---|---|---|
| A | 0.9814 | 0.8667 | **0.9240** | 1 |
| B | 0.9536 | 0.8667 | 0.9101 | 3 |
| C | 0.9568 | 0.8667 | 0.9117 | 2 |

Margin: A over C = 0.0123 (within the 0.05 tiebreak band); A over B = 0.0139.

Tiebreaker status: applied.

1. Debate performance (Scoring Matrix): A won S-002, X-001 approach, X-003, X-004 = 4 points; C won C-003, C-008 = 2; B won 0. A leads.
2. Correctness criteria count (final): A 4, C 4, B 2. A ties C on this step, so step 1 settles it.
3. Input order was not needed.

Result: Variant A.

## Selected Base: Variant A

### Selection rationale

A has the highest combined score and wins the tiebreaker on debate points. Its repo facts are the most accurate: the correct installer list name (`_FRESHNESS_SCRIPTS`, `install_hooks.py:42`) and the finding that `tests/cli/test_install_hooks.py:999` breaks once `Stop` is registered. Its three-layer design (resolvers, ordered exception table, decision core) lets the merged spec add identity sources or exceptions without touching the core, so the other variants' contributions fit as rows or resolvers.

### Strengths to preserve

- Three-layer structure and the E1-E9 ordered exception table (Decision summary; Exceptions and allow-list).
- Inline `file:line` citations (debate S-002 winner).
- The installer and test section: `_FRESHNESS_SCRIPTS`, the `:999` break and the `:1184` recheck, a hook test that never touches the launch-level store.
- E8: typed interrupt AND a handoff write, with the reason a file alone is not enough.
- Mode order: env, file, default `log`; invalid value counts as `log` (debate X-003 winner).
- One block per timed-out ask ID (debate X-001 approach).
- Risks naming the S3 idle sweep and `Autocompact` loops.

### Strengths to incorporate from non-base variants

1. Source C, "Worker identity" item 2: identity comes from structured, real user-message events, quotes and tool output ignored, several candidates mean unknown. Replace A's first-entry rule in "Worker identity" (S-preamble), per debate A-002 and C-013: latest eligible preamble, matched to Orca's current handle-bound dispatch.
2. Source C, "Block message and loop/spam control" (state layout, lock, reserve-before-emit): lock directory, atomic replace with fsync, event-key idempotency, crash behavior, no auto-reset. Replace A's plain `<sid>.count` file; adopt the debate X-005 outcome of 2 reservations per dispatch with a fresh allowance for a new verified dispatch.
3. Source C, "Block message" (I/O contract): read only named stdin fields, ignore `last_assistant_message`, empty stdout on allow, block as JSON with exit 0, never JSON plus exit 2 or `additionalContext`. Add to A's "Block message and loop/spam control".
4. Source C, "Log-only rollout" (log contents): fixed log field list that excludes transcript text, tokens and report contents; rotate keeping one prior file. Merge into A's decisions.jsonl description.
5. Source C, "Delivery state": count a `worker_done` as sent only when a matching tool result shows a receipt; a failed or ambiguous send is unknown and allows. Add to A's transcript-tail rule beside `done_sent`.
6. Source B, "Worker identity" table: per-signal false-positive, false-negative and action-on-doubt columns. Add them to A's three identity sources and exception table (debate S-001 merge).
7. Source B, I2: require `CLAUDE_CODE_SESSION_ID` to equal the payload `session_id`; and the rule that the preamble regex must be copied from a live dispatch before implementation. Add both to A's identity section.
8. Source B, "Log-only rollout and kill switch": a `disabled` file forces off, and promotion requires zero would-block lines on person, coordinator and settled sessions over an owner-set window plus a live check. Combine with A's P1-P3 phases (debate C-010). Resolve the precedence of file `off` versus env (debate C-004, 78% confidence) in the merge.
9. Source B, "Block message" and A's own timed-out variant: reconcile to two sentences with the conditional handoff hint only for a current S6 (debate C-007).
10. Source B, "Risks": rate-of-unknown monitoring ("log `i3=unknown` rate") and the huge-last-entry false-block risk. Add to A's Risks with a mitigation for the worker self-disable row (A's gap) and likelihood/impact labels for every risk (no variant has them).
11. Source A, own gaps to close in the merge: state when the counter increments (only on an emitted block in enforce mode, as B's loop control rule 3 says); add the explicit A-001/A-003 qualifications (verify hook-shell Orca access and latency live; transcript lag means unknown) from the debate shared-assumption results.
12. Source C, "Exceptions and allow-list" and debate C-012: the hook never flips the mode, and forbid worker writes by text; log mode changes without claiming mtime proves authorship. Replace A's open question 1 with that rule plus the remaining owner question.
13. Source C, "Installer, hooks.json and tests" (coexistence and test fixtures): add malformed-settings, duplicate-install, concurrency, crash-reservation and corruption fixtures to A's test list; keep the hook timeout at 5 s with a 4 s internal deadline and Orca at most 3 s (debate C-005).
14. Normalization for the merge planner: write installed paths as `~/.claude/hooks/worker-stop-guard.sh` (the blind variants carry a rewritten home-directory name) and state the repo-side path `src/superclaude/hooks/scripts/worker-stop-guard.sh` only in the installer section.
