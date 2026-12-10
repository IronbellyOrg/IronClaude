# Quantitative scoring of the three `/sc:release` variants

Layer: quantitative (50% of the base selection). Script: `adversarial/scoring/quant.py` (run with `uv run python`, twice, byte-identical output; the raw JSON counts are printed by the script). Formula: `quant = RC*0.30 + IC*0.25 + SR*0.15 + DC*0.15 + SC*0.15`.

Variants: V1 = `variant-1-opus-architect.md` (417 lines), V2 = `variant-2-sonnet-refactorer.md` (405 lines), V3 = `variant-3-haiku-qa.md` (391 lines). Source requirements: the nine numbered items of section 2 of `briefs/03-release.md` plus the success criteria of `seed-brief.md`.

## Result

| Metric | Weight | V1 architect | V2 refactorer | V3 QA |
|---|---|---|---|---|
| RC requirement coverage | 0.30 | 0.9831 (58/59) | 1.0000 (59/59) | 0.9661 (57/59) |
| IC internal consistency | 0.25 | 0.9777 (4 in 179 claims) | 0.9778 (3 in 135 claims) | 0.9704 (5 in 169 claims) |
| SR specificity | 0.15 | 1.0000 (633 concrete, 0 vague) | 1.0000 (768 concrete, 0 vague) | 1.0000 (492 concrete, 0 vague) |
| DC dependency completeness | 0.15 | 1.0000 (182/182) | 1.0000 (133/133) | 1.0000 (98/98) |
| SC section coverage | 0.15 | 1.0000 (13/13 H2) | 1.0000 (13/13 H2) | 1.0000 (13/13 H2) |
| **quant_score** | | **0.9893** | **0.9944** | **0.9824** |

**Ranking:** 1. V2 (0.9944), 2. V1 (0.9893), 3. V3 (0.9824).

The whole spread is 0.012. SR, DC and SC saturate at 1.0 for all three, so only RC and IC separate the variants. Read the ranking as "V2 slightly ahead, V1 and V3 close behind", not as a wide gap.

## Computation details

**RC (requirement coverage).** The brief has no requirement IDs, so the script uses section-level topic matching: item N of the brief is looked for in the variant's own H2 section numbered N (all three variants number their sections 1 to 9 in the order of the brief). There are 59 sub-asks: item 1 (3: record, exact-commit check, refuses before any write), item 2 (16: version choice, release-prep, merge pinned to the head, one verdict row for each of G1 to G9, tag and release, merge-back, hand to post-release, cut what staging makes redundant), item 3 (8: squash and rebase, `--admin`, auto-merge, force push, tag move or delete, upstream parent, `--repo` on every `gh`, a named enforcement mechanism), item 4 (4), item 5 (5), item 6 (5), item 7 (4), item 8 (4), item 9 (5), plus 5 seed-brief criteria matched over the whole document (Deliberately-left-out list, closeout as model, registration list, 127-line cap, open questions with recommendations). A sub-ask matches when every regex of its fixed set is found, case-insensitively, in that section (for example `match-head-commit`, `DECISION NEEDED`, `bump PR`, `test_release_procedure\.py`). A G verdict matches only when the gate id and a verdict word (stays, moves, covered, dropped, folded, retarget, obsolete) sit on the same line. The full regex table is `SUBASKS` in the script.
- V1 misses 5c (merge parents) in its evidence section: the word "parent" is only in section 2 (found elsewhere).
- V3 misses 2a (version choice, found only in the page table of section 9a) and 2g (G4): its G4 row says "same" (as G3), which is not in the verdict-word list. A lenient reading that counts "same" would give V3 RC 58/59 and quant 0.9875, which does not change the ranking.
- Counting a match anywhere in the document instead gives V1 59/59, V2 59/59, V3 58/59.
- Limit: regexes test for vocabulary, not for a correct answer. A variant that names `--admin` only to ban it matches as well as one that explains how the ban is enforced.

**IC (internal consistency).** Claims are non-heading, non-code lines that contain must, shall, never, refus-, stop, stops or stopped, or an `R-N.N` id, plus every data row of a table inside the numbered sections 1 to 9. Fenced code and table headers are excluded. Contradictions are the conflicts inside one variant that I found by reading all three variants in full; each is pinned in the script by a line number and a text anchor for BOTH conflicting texts, and the script exits with an error if an anchor does not match its line. Only conflicts inside one variant count. The `X-NNN` rows of `diff-analysis.md` are differences between variants, so they do not count, except X-003, which the analysis itself marks as an inconsistency inside V1; it is counted below as V1 item 1 and I checked it in the text myself.

V1 (4):
1. Line 109 (step C7 runs `git tag -a ... && git push origin vX.Y.Z` in one command, proof after the push) against line 158 (R-3.2: `act.sh` checks `git rev-parse vX.Y.Z^{commit}` equals the merge sha "BEFORE the push"). This is X-003.
2. Line 65 (R-1.4 item 5: `E-OPEN-PR` means an open PR with base STAGING) against line 219 (path A: a stale release PR "is `E-OPEN-PR`"; that PR has base RELEASE, so predicate 5 cannot see it).
3. Line 43 (R-1.1: a refusal at preflight means "no `act.sh` verb runs" and the log has no write line) against line 195 (R-5.2: "On a stop the evidence is still written"; only `act.sh evidence` posts the comment, and `E-NO-RECORD` is a STOP in the table at lines 176-178).
4. Line 241 (R-7.2 heading: "keep one and a half parts") against line 250 (the written rule has two parts, (a) and (b); R-9.1 row 10 at line 294 also says "two-part rule"). A count mismatch, the weakest of the four.

V2 (3):
1. Line 53 (R-1.6: the scan of SKILL.md, the command and `verify.sh` finds no `git push` "other than the tag push form") against line 155 (R-3.2: the scan finds no `git push`, `git tag -a` or `gh release` in SKILL.md or the command; R-3.6 at line 172 bans `git push` outright). The weakest of the three.
2. Line 223 (R-6.2: "right shape, but no tag wanted" is an allowed owner outcome, and line 218 calls an untagged merge "a normal state") against line 365 (Q7: "Rec: yes, no untagged mode").
3. Line 18 (section 0: "Land it in two PRs", A and B) against line 302 (R-9.8: "three small PRs", A, B and C).

V3 (5):
1. Line 76 (R-2.4: every check runs "on a detached checkout of `candidate_sha`") against line 137 (`gh release create ... --notes-file docs/releases/vX.Y.Z.md`, a working-tree path, not read from the merge commit). This is the V3 half of X-008.
2. Line 180 ("The owner decides only: the two goes ... and anything outside the rules") against line 185 (stop table: for `NO_CHECKS` and `CHECK_FAIL` the owner decides "wait longer, or no-go").
3. Line 17 ("The repo is always `origin`, which must be the fork"; no repo switch is offered) against line 263 (`RELEASE_SCRATCH_REPO` changes the repo and the tag prefix).
4. Line 68 (R-1.7 `PRE_ANCESTOR`: refuse when RELEASE holds a commit STAGING lacks) against line 226 (P1: after a bad untagged merge, "a new release PR merges on top"; no merge-back or promotion step puts the bad merge into STAGING, so the next run would hit `PRE_ANCESTOR`).
5. Line 55 (R-1.1: a refusal "writes nothing anywhere") against line 274 (R-8.1: "Cycles A to D each end with the evidence block posted", and cycle A, line 269, is refusals only).

Candidates I saw but did not count, because each can be read as consistent: V1 R-2.1 "or a descendant" (line 75) against the empty `[Unreleased]` rule (line 83); V1 R-2.12 (line 128, the go sentence lists only the acts not yet done) against the five-act go test (line 318); V1 `prep` edits files and opens a PR (line 87) against "`act.sh` is the only writer" (line 11); V3 line 49 (scorecard "stands in for" G6) against line 102 (G6 dropped). Counting all four would give V1 7 and V3 6 contradictions and leave V2 at 3, so V2 would still lead on IC.
- Limit: the claim count is a regex proxy and the contradiction count is one reader's judgement; a second reader may find or reject one or two items per variant, which moves IC by about 0.005 per item.

**SR (specificity).** Concrete = stop codes (`E-...` and `UPPER_CASE_WITH_UNDERSCORES`), file paths and script names, command names (`git`, `gh`, `uv run`, `make` targets with a fixed subcommand list, `/sc:` commands), PR and issue numbers, and every other number (after ids such as `R-1.4`, `G3`, `Q-4` are removed so they are not counted as quantities). Vague = appropriate, as needed, properly, adequate, should consider, might, various, etc., best practices, industry standard. Headings, blank lines, table separators, frontmatter and fenced code blocks are excluded. A separate `grep` for the vague list over the three files finds zero hits, which confirms the script. Result: concrete 633 / 768 / 492, vague 0 / 0 / 0.
- Limit: SR saturates at 1.0 because none of the variants use the vague words, so it does not separate them; a judgement layer is needed for vagueness that avoids those exact words.

**DC (dependency completeness).** Internal references: `R-N.N` ids, `Q-N` and `QN` ids, `open question N`, `C-N` step and case ids (`C1`), `M-NAME` and `M1` mechanism ids, `N-N` never-item ids, and `section N` or `(see N)`. A reference resolves when its defining bullet, table row, bold name or heading exists in the same variant; the defining token itself is not counted as a reference. External references are excluded: a `section N` within 60 characters of "history", "enrichment", "codebase-context", "brief" or a `.md` name, and all URLs and file paths. Result: V1 182 of 182 (R 60, C 75, M 34, Q 9, section 4), V2 133 of 133 (R 60, C 35, M 25, Q 3, section 10), V3 98 of 98 (R 47, M 35, N 10, Q 6).
- Limit: every id is defined by its own author, so unresolved ids are rare; the metric cannot see a reference that resolves to the wrong thing (V1 `C5` is both a step and a rehearsal case), and it does not follow `item N` references, which V3 uses and which are ambiguous.

**SC (section coverage).** H2 headings outside code fences: 13, 13 and 13 (max 13), so 1.0 each. V1 and V2 use `0.` to `12.`; V3 uses "Shape of the skill", `1.` to `9.`, "Edge cases the written procedure misses", "Open questions" and "Deliberately left out". Counting `#` lines inside fenced code (V2 and V3 have shell comments such as `# Step 4`) would be wrong, and the script does not.
- Limit: the count says nothing about section size or content; equal counts are partly an artefact of all three writers following the same brief outline.

## Honest limits, in one place

- RC, SR and DC are vocabulary and bookkeeping checks. They show that nothing is missing, not that anything is right.
- IC rests on my reading and is the only metric with real spread; treat a one-item change as noise.
- The differences between the quant scores (at most 0.012) are smaller than the likely error of the IC layer, so this layer should be combined with the qualitative layer, not used alone.

<!-- END -->
