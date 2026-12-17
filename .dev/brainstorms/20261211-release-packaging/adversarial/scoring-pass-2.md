# Scoring pass 2 (reverse order: C, then B, then A)

Evaluator: pass 2, position-bias check. Variants scored as written, in the order C (variant-3-haiku-backend), B (variant-2-sonnet-analyzer), A (variant-1-opus-architect). Each was judged on its own text. Read only; nothing committed or posted.

Spot-checks I ran against the repo (for K1 and the computations):
- OK: `sc-closeout-protocol` SKILL is 125 lines and `closeout.md` 98 (A states this exactly); `commands/issue.md` is 135 lines (B); `scripts/merged_pr_log.py` with `tests/merged_pr_log/` exists (B).
- OK: `.github/branch-roles.conf` has the three role keys; the notes template is 351 lines; `SOURCE_TAGS` is at `install_retired_data.py:11`; the release design (line 64) says release.sh "never writes a file in the checkout" (C).
- OK: `CHANGELOG.md` `[Unreleased]` has 2 `### Breaking` headings (lines 79, 88) and the 6.1.0 section has one (line 150), so B's counter-example to "any Breaking means major" holds.
- Wrong in C: the never-as-worker tuple starts at `tests/skills/test_worker_contract.py:979`, not 978 (line 978 is blank; A says 979, correct). The developer-guide mirror list is at line 991 of that guide, not 982.
- Loose in all three: they cite `sc-post-release-protocol` SKILL line 347 for "run from a branch cut from development"; that line is the "Branch discipline" guardrail ("feature branch off the default branch"), so the wording is the variants' reading.

## Table 1: quantitative metrics

| Metric | C | B | A | Computation detail |
|---|---|---|---|---|
| RC (0.30) | 1.000 | 1.000 | 1.000 | 7 of 7 each: R1 "Why the other candidates lost"; R2 "One whole release, command by command"; R3 "Phase table"; R4 "Edits to the four designs and three issues"; R5 "Reuse"; R6 "Deliberately left out"; R7 "Assumed answers". |
| IC (0.25) | 0.978 | 0.988 | 1.000 | Claims counted as steps, table cells, bullets and sentences carrying a fact: C about 90, B about 85, A about 100. C: 1 - 2/90. B: 1 - 1/85. A: 1 - 0/100. Contradictions listed below. |
| SR (0.15) | 0.921 | 0.925 | 0.907 | Substantive sentences in Decision, Prep, Edits. C 35 concrete of 38; B 37 of 40; A 39 of 43. Vague ones: "choosing the class of change from the headings", "All are one or two lines", "judgment", "this is advice", "one edit expected". |
| DC (0.15) | 0.900 | 0.850 | 0.940 | Resolved / total internal references. C 18 of 20: "F11" and the bare "section 12" are undefined or ambiguous in the file, and the RT, RL, PR4 keys are defined only later in the Edits headings. B 17 of 20: "F9", "F11", "prep-facts" have no legend, and RT, RL, PR4 are defined late. A 15 of 16: keys DF, CC, PF, WC, RT, RL, PR4, PAGE are defined in the opening line; "section 2, 5, 6" resolve by H2 count; one cite ("WC lines 56 to 64") has no gloss. |
| SC (0.15) | 1.000 | 1.000 | 1.000 | 12 H2 headings in each (grep count); max is 12. |
| quant_score | 0.968 | 0.963 | 0.977 | C = 0.3000+0.2445+0.1382+0.1350+0.1500. B = 0.3000+0.2470+0.1388+0.1275+0.1500. A = 0.3000+0.2500+0.1361+0.1410+0.1500. |

Internal contradictions found:
- C-1: the phase table says the release-testing design is "unchanged except `next:`", but Edits lists three changes to it (refusal text of `version_not_ready`, the `next:` key, HANDOFF item 5).
- C-2 (softer): Risks says lines without a 40-hex sha "are never replayed", yet steps 7 to 14 rely on `next: /sc:release X.Y.Z` lines that carry no sha.
- B-1: Prep and UNVERIFIED say "the fixed six-path `git add`", but step 4 lists five paths (`pyproject.toml`, `__init__.py`, `CHANGELOG.md`, the notes file, `install_retired_data.py`).
- A: none firm. Step 1 starts the session with a prompt that runs `/sc:release-prep` and step 2 types it again; I count that as redundancy, not a contradiction.

## Table 2: 30 criteria (M = met, N = not met; evidence at most 15 words)

| ID | C | B | A |
|---|---|---|---|
| C1 all R1..R7 | M: seven headings answer R1-R7 | M: same seven headings | M: same seven headings |
| C2 edge cases, failures | M: "What breaks first", "Writes twice or tags the wrong commit" | M: Risks "Breaks first", "Duplicated rule" | M: Risks "What breaks first", resume after restart |
| C3 dependencies, prerequisites | M: Registration list; `release_not_merged_back` precondition | M: "PR D must land first" | M: Assumed answer 9, landing order |
| C4 completion criteria | M: step 14 state `DONE`; "end of the release" | M: hands-on column; `PREP_OK` | M: hands-on column; `already_final` on rerun |
| C5 out of scope | M: "Deliberately left out", 10 bullets | M: "Deliberately left out", 8 bullets | M: "Deliberately left out", 9 bullets |
| K1 no factual errors | N: tuple cited :978 (is 979); mirror cited :982 (is 991) | M: sizes, line counts, heading counts all matched | M: 125/98 lines, :979, 9 H2 all match |
| K2 feasible | M: closeout-modelled, idempotent `apply` | M: script plus page lines, `apply` writes 3 files | M: read-only script, model types edits |
| K3 terminology | M: "next:", role words, tokens consistent | M: propose/apply/check used consistently | M: stop codes and "next:" consistent |
| K4 no contradictions | N: two found (C-1, C-2) | N: five paths vs "six-path" | M: none firm |
| K5 claims supported | M: each refusal cites RT or RL | M: counts shown, 6.1.0 precedent worked | M: each cut and edit cites a section |
| T1 logical order | M: Decision through UNVERIFIED in brief order | M: same | M: same |
| T2 hierarchy | M: H2 sections, bold sub-heads | M: H2 sections, bullets | M: H2 sections, bold sub-heads |
| T3 separation of concerns | M: Prep, Edits, Registration apart | M: same | M: same |
| T4 navigation aids | M: numbered steps, "Owner acts:" line, "see Deliberately left out" | M: numbered steps, "(see Prep)", "(Risks)" | M: key legend line, numbered steps, section refs |
| T5 12-section format | M: 12 H2 in the demanded order | M: 12 H2 in the demanded order | M: 12 H2 in the demanded order |
| L1 unambiguous | M: "page Steps 1 to 2 item 6" is bounded | N: "page Steps 1-2" also covers release-PR items 7-9 | M: "Step 2 items 1 to 6" is bounded |
| L2 concrete | M: exact lines, tokens, paths | M: exact lines, tokens, counts | M: exact lines, tokens, paths |
| L3 section purpose | M: each H2 has one job | M: each H2 has one job | M: each H2 has one job |
| L4 terms defined at first use | N: RT, RL, PR4 cites used before defined | N: RT, RL, PR4, F9, F11 used before defined | M: "Citation keys" line defines them all |
| L5 actionable next steps | M: 15 numbered commands, owner acts listed | M: 14 numbered commands, assumed answers | M: 12 numbered commands, 9 assumed answers |
| Q1 3+ risks with impact | M: development moving, double write, wrong sha | M: skipped prep, duplicated rule, restart | M: dropped `next:`, check drift, restart |
| Q2 mitigations | M: "Cure: close the old prep PR... `apply` converges" | M: "one shared test case list", refusals | M: page test pins names; `--ref` rerun |
| Q3 failure modes, recovery | M: resume per phase, cure steps | M: resume by rerun, `already_final` | M: resume per phase, go asked again |
| Q4 external dependency failure | N: gh, ls-remote, uv failure not handled | N: gh, ls-remote failure not handled | N: Orca, remote tag sort only listed UNVERIFIED |
| Q5 detection or trigger | M: "Reverses if..." triggers; `version_not_ready` refusal | M: "Reverse: owner reports wrong phase twice" | M: "Reverses if: owner reports twice" |
| E1 empty, single, max | M: `nothing_to_cut`, `already_final`, newest OPEN else MERGED PR | M: `no_entries`, `already_final` | N: no empty-changelog case; only a "first 20 headings" cap |
| E2 state across restarts | M: "Resume after a restart"; argument holds version | M: "Resume after a restart"; `already_final` | M: "Resume after a restart"; `check --ref` |
| E3 guard-condition gaps | M: `bad_version`, `not_above`, `tag_exists`, `stale_base`, `dirty` | M: `not_greater`, `no_entries`, `release_pending`, `dirty` | N: no version-format check, no empty-entries refusal |
| E4 count and sort traps | N: "newest `v*` tag", no sort rule, no heading-count trap | M: 6.1.0 Breaking-heading counter-example | M: "newest `v*` tag by version sort", heading counts |
| E5 combined interactions | M: "Development keeps moving while the prep PR waits" | M: `apply` mid-release stops `release_pending`; two-copy drift | M: `--commit` if development moved; three-copy drift |

## Table 3: subtotals and qual_score

| Dimension (criteria) | C | B | A |
|---|---|---|---|
| Completeness (C1-C5) | 5 | 5 | 5 |
| Correctness (K1-K5) | 3 | 4 | 5 |
| Structure (T1-T5) | 5 | 5 | 5 |
| Clarity (L1-L5) | 4 | 3 | 5 |
| Risk coverage (Q1-Q5) | 4 | 4 | 4 |
| Invariant and edge cases (E1-E5) | 4 | 5 | 3 |
| Criteria met | 25 | 26 | 27 |
| qual_score (met / 30) | 0.833 | 0.867 | 0.900 |

## Table 4: combined score, ranking, floor check

| Variant | quant (x0.50) | qual (x0.50) | Combined | Rank | E1-E5 met | Eligible as base |
|---|---|---|---|---|---|---|
| A (variant-1-opus-architect) | 0.977 | 0.900 | 0.939 | 1 | 3 of 5 | yes |
| B (variant-2-sonnet-analyzer) | 0.963 | 0.867 | 0.915 | 2 | 5 of 5 | yes |
| C (variant-3-haiku-backend) | 0.968 | 0.833 | 0.901 | 3 | 4 of 5 | yes |

Margin between first (A) and second (B): 0.024. Between second and third: 0.014. All three clear the floor (each met at least 1 of 5 on E1 to E5).

Notes for the merge step (observations, not extra scoring):
- A leads on K1, K4 and L4 (no wrong cites, no contradiction, keys defined up front) but loses E1 and E3: no refusal for an empty `[Unreleased]` or a malformed version string. B and C both close those guards.
- B leads on edge cases (5 of 5), but its "page Steps 1-2" scope also covers the release-PR items 7-9 of Step 2, which would let an agent skip testing.
- C has the strongest "development moves while the prep PR waits" analysis and the most guards, but two stale citations (:978, :982) and no version-sort rule.
- All three miss Q4 (what happens when GitHub or the remote tag list is unreachable); the merged text can fix that for all.
- Scores sit close together (0.901 to 0.939), so the ranking is sensitive to how strict K1 and K4 are read; a lenient reader could tie B and C on K4.
