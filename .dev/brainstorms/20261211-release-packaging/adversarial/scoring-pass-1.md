# Scoring pass 1 (order A, B, C; independent evaluator)

A = variant-1-opus-architect, B = variant-2-sonnet-analyzer, C = variant-3-haiku-backend. Read only; nothing was changed except this file.

## 1. Quantitative layer
| metric (weight) | A | B | C |
|---|---|---|---|
| RC (0.30) | 7/7 = 1.000 | 7/7 = 1.000 | 7/7 = 1.000 |
| IC (0.25) | 1 - 0/90 = 1.000 | 1 - 1/80 = 0.9875 | 1 - 2/100 = 0.980 |
| SR (0.15) | 46/50 = 0.920 | 43/48 = 0.896 | 50/53 = 0.943 |
| DC (0.15) | 15/16 = 0.9375 | 16/17 = 0.941 | 14/17 = 0.824 |
| SC (0.15) | 12/12 = 1.000 | 12/12 = 1.000 | 12/12 = 1.000 |
| quant_score | 0.9786 | 0.9724 | 0.9601 |

Computation detail.
- RC: all three answer R1 (Decision, "Why the other candidates lost"), R2 ("One whole release, command by command"), R3 ("Phase table"), R4 ("Edits to the four designs and three issues"), R5 ("Reuse"), R6 ("Deliberately left out"), R7 ("Assumed answers", recommendation then flip). All three also follow the shared rules (role words, UNVERIFIED section). No variant misses a requirement.
- IC: claims counted as numbered or bulleted statements plus table cells that assert a fact (rough: A 90, B 80, C 100).
  - A: none found. Soft tension only: the "any Breaking = MAJOR" proposal rule (Prep) sits beside the worked 6.2.0 example, and A's UNVERIFIED says it never checked that a Breaking heading exists (CHANGELOG lines 79 and 88 hold two). Counted as a weakness under K1, not a contradiction.
  - B: 1. Prep says "the fixed six-path `git add`", but walk step 4 lists five paths.
  - C: 2. (a) Assumed answer 8 says "no one else chains" but prep and release both print `next:` (Phase table, walk steps 1, 5, 14). (b) The operator rule "never replay a `next:` line without a 40-hex sha" conflicts with the chain, whose `next: /sc:release X.Y.Z` and `next: /sc:post-release vX.Y.Z` carry no sha.
- SR: Decision, Prep and Edits sentences only. Vague examples: A "Optional: one Related line naming the chain", "Nothing else"; B "judgment or an existing tool", "(if the template has no next key, add it: UNVERIFIED)"; C "The model proposes; the script only counts", "All are one or two lines". Counts are rough (+/- 3).
- DC: references I opened. All three resolve "section N", "see Prep", "Deliberately left out", RT/RL/PR4 section numbers (RL 9, 14, 17, 18; RT 1, 2, 9, D5.9 exist), DF F1-F11 and C1-C4, CC sections 2 to 5. Misses: the post-release "SKILL line 347" cite (A, B, C: line 347 is generic branch discipline; the real support is page Step 6 line 192) and, for C only, `Commands-Skills-Agents.md:982` (the never-as-worker list is at line 991) and `test_worker_contract.py:978` (tuple starts at 979).
- SC: each variant has 12 H2 headings (A lines 6 to 111, B 3 to 114, C 3 to 128), so SC = 1.0 for all.
- Spot-checks that held: closeout SKILL 125 lines and command 98 (A); post-release SKILL 354 lines (A); `NEVER_AS_WORKER` at line 979, `_OTHER_COMMANDS` at 27, `_POST_REFRESH_ADDITIONS` at 37 (A); `/sc:issue` command 135 lines, `scripts/merged_pr_log.py` and `tests/merged_pr_log/` exist, CHANGELOG Breaking at 79, 88 and in 6.1.0 at 150, template 351 lines (B); RL "exactly 9 H2 and 8 anchors" and cut 13 (A, C); WORKER-CONTRACT lines 22 to 25 (A, B, C).

## 2. Qualitative layer: 30 criteria
M = met, N = not met. Evidence is a heading or a short quote.

| id | A | B | C |
|---|---|---|---|
| C1 all of R1-R7 | M: all 12 required headings present, R1-R7 each answered | M: same 12 headings, R7 flips stated | M: same 12 headings, R7 flips stated |
| C2 edge cases, failures | M: "Stop codes (6)", "Wrong-mode typo", restart paragraph | M: "Breaks first: an agent skips prep", `already_final` rerun | M: "What breaks first", "Writes twice or tags the wrong commit" |
| C3 dependencies, prerequisites | M: "Landing order" (answer 9), blocked only by identity file | M: "PR D must land first", identity file UNVERIFIED | M: Edits RL (c) "land in the order testing, release, prep" |
| C4 completion criteria | M: `already_final`, `RECORD ok`, new acceptance criteria for 1267 | M: `PREP_OK`, `already_final`, two acceptance lines for 1267 | M: `MERGED commit=<40hex>`, `already_final`, acceptance lines |
| C5 out of scope | M: "Deliberately left out", 9 cuts with reversal triggers | M: "Deliberately left out", 8 cuts with reversal triggers | M: "Deliberately left out", 10 cuts with reversal triggers |
| K1 no factual errors | M: 8 cites checked true; only the shared SKILL:347 cite is loose | M: 7 cites checked true; same loose SKILL:347 cite | N: dev guide `:982` wrong (list at 991), `:978` off by one, SKILL:347 |
| K2 feasible | M: 75-line skill, read-only `prep.sh`, owner-typed version | M: repo script under `scripts/`, tests folder, page-pinned lines | M: 80-line skill plus 140-line `prep.sh`; heavy for shell but within caps |
| K3 terms consistent | M: roles, `next:`, stop codes used the same way throughout | M: refusal tokens and `next:` stay consistent | M: `NEXT write_notes` beside `next:` is the only wobble |
| K4 no contradictions | M: none found (see IC) | N: "six-path `git add`" against five listed paths | N: "no one else chains"; "never replay without sha" |
| K5 claims supported | M: cites RT, RL, PF sections for each cut | M: 6.1.0 counter-example to the heading rule is verified | M: cites RL 3, RT D3.3 step 2, prep-facts |
| T1 logical order | M: follows the 12-section order asked | M: follows the order | M: follows the order |
| T2 consistent hierarchy | M: bold lead-ins, numbered lists, tables | M: same pattern | M: same pattern |
| T3 separation of concerns | M: Prep, Edits, Registration kept apart | M: Prep, Edits, Registration kept apart | M: Prep, Edits, Registration kept apart |
| T4 navigation aids | M: key legend at top (RT, RL, PR4, PF, DF, CC, WC, PAGE) | M: "(counted below)", "see Prep", "(Risks)" | M: "See Deliberately left out", "(Risks)" |
| T5 12-section format | M: 12 H2 in the asked order | M: 12 H2 in the asked order | M: 12 H2 in the asked order |
| L1 unambiguous | M: "Steps 1 and 2 items 1 to 6" names the prep stop line | N: "Steps 1 and 2 of the page" includes release items 7-9 (page line 75+) | M: "release-procedure.md:28-73" bounds prep exactly |
| L2 concrete | M: file names, line caps, token names | M: counts, file names, token counts | M: file names, line numbers, token names |
| L3 section purpose | M: each section opens with its job | M: each section opens with its job | M: each section opens with its job |
| L4 terms defined on first use | M: legend defines every key before first use | N: RT, RL, PR4, F9, F11 used in Decision before definition | N: RT, RL, F1, F5, WC-9 used before any definition |
| L5 actionable next steps | M: 12 numbered steps, OWNER marked, `next:` lines | M: 14 numbered steps, OWNER marked | M: 15 numbered steps plus an owner-acts list |
| Q1 3+ risks with impact | M: "breaks first", "second", typo, context size, resume | M: skip prep, duplicated rule, restart, typo | M: moving development, double write, wrong sha, restart |
| Q2 mitigation each | M: page test pins four names; template tests pin keys | M: refusals, "one shared test case list" | M: "Cure: close the old prep PR, start fresh" |
| Q3 failure modes, recovery | M: "Resume after a restart" per phase | M: "`apply` prints `already_final`; no new state file" | M: "rerun the command of the last numbered step" |
| Q4 external deps and failure | M: `NO_ROLE` stop, `origin_ok` fork check, Orca naming UNVERIFIED | N: ls-remote or identity-file failure never described | N: gh title lookup and identity file named, no failure behaviour |
| Q5 detection | M: "Reverses if" triggers; page test; stop codes | M: "Reverse:" triggers; refusals name next step | M: "Reverses if" triggers; `stale_base` refusal |
| E1 empty, single, max | N: caps of 20 only; no empty-changelog or two-prep-PR case | M: `no_entries` refusal for empty `[Unreleased]` | M: `nothing_to_cut`; "newest OPEN, else newest MERGED" for two PRs |
| E2 state across restarts | M: "Prep holding state in a file" cut; branch, PR, `check --ref` | M: "no new state file"; reruns read GitHub | M: `state` word from git and GitHub only |
| E3 guard gaps | M: `TAG_EXISTS`, `VERSION_LOW`, `DIRTY_OR_OFF_DEVELOPMENT` | M: `tag_exists`, `not_greater`, `release_pending` | M: `bad_version`, `not_above`, `stale_base`, `dirty` (format check too) |
| E4 count and sort traps | M: "newest `v*` tag by version sort" (rule itself trap-prone) | M: 6.1.0 shows heading counts mislead (2 Breaking, shipped minor) | N: no version sort; "two Breaking headings: MAJOR" falls in the trap |
| E5 combined parts | M: `--commit <prep merge sha>` if development moved | M: `release_pending` blocks prep mid-release | M: "Development keeps moving"; `--commit <40hex>` pinned |

## 3. Subtotals
| dimension (criteria) | A | B | C |
|---|---|---|---|
| Completeness (C1-C5) | 5/5 | 5/5 | 5/5 |
| Correctness (K1-K5) | 5/5 | 4/5 | 3/5 |
| Structure (T1-T5) | 5/5 | 5/5 | 5/5 |
| Clarity (L1-L5) | 5/5 | 3/5 | 4/5 |
| Risk coverage (Q1-Q5) | 5/5 | 4/5 | 4/5 |
| Invariant and edge cases (E1-E5) | 4/5 | 5/5 | 4/5 |
| criteria met | 29/30 | 26/30 | 25/30 |
| qual_score | 0.9667 | 0.8667 | 0.8333 |

## 4. Combined score and ranking
| | A | B | C |
|---|---|---|---|
| quant_score (x 0.50) | 0.9786 | 0.9724 | 0.9601 |
| qual_score (x 0.50) | 0.9667 | 0.8667 | 0.8333 |
| combined | 0.9727 | 0.9196 | 0.8967 |
| rank | 1 | 2 | 3 |
| E1-E5 floor (needs at least 1 of 5) | 4/5 pass | 5/5 pass | 4/5 pass |

- Margin between first (A) and second (B): 0.0531. Margin B to C: 0.0229.
- All three are eligible as base; none falls under the edge-case floor.
- Why the gap is small on the quantitative side: every variant covers R1-R7 and the 12 headings, so RC and SC are tied at 1.0 and the quant spread comes only from DC, SR and IC.
- What separates them is the qualitative layer. A wins on defined keys (L4), no contradiction (K4) and a named external failure (Q4). B wins on edge cases (E1): its `no_entries` refusal and its 6.1.0 counter-example to the heading rule. C has the most cite errors (K1) and two contradictions.
- Weaknesses a later merge should not copy: A's "any Breaking = MAJOR" proposal rule (CHANGELOG 6.1.0 holds a Breaking heading and shipped as a minor; A's own UNVERIFIED admits it did not check). A has no empty-changelog guard (E1). B's prep scope "Steps 1 and 2" is ambiguous and it lacks external-failure handling. C picks MAJOR from two Breaking headings and has no version-sort rule.
- Not checked: WORKER-CONTRACT lines 56 to 64 (cited by all through RL 8), `docs/releases/v6.1.0.md` having 0 placeholder tokens (B), the page-test "3 files" cap (C). Counts for IC and SR are rough, as the brief allows.
