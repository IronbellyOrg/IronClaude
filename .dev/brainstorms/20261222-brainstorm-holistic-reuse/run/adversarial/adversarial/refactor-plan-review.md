# Independent review of the refactor plan

## In plain words

Background: An independent reader (someone who did not write the plan) checked `refactor-plan.md`, the 24-change plan that merges the final rules of three competing specifications into the base (variant 2) to produce the merged requirements for making `/sc:brainstorm` (the command that turns a topic into merged requirements through competing designs and a debate) look for existing systems before designing and prove with evals that this pays. The plan is at `.dev/brainstorms/20261222-brainstorm-holistic-reuse/run/adversarial/adversarial/refactor-plan.md`.
What each answer does: No answer needed. The verdict goes back to the pipeline: FAIL means the plan is corrected once for finding 1 and checked again; PASS would let the merge proceed.
Risks: One blocking defect: Change 5 re-adds a rule that round 2 withdrew ("extra required designs are listed as not debated"), which would leave a person's named alternative with nobody arguing for it and contradicts requirement R5. Ten medium findings and seven notes are recorded and do not block. Nobody ran anything; every check here was a file read, a git read or a small count.

## Review Status

- [x] Auto-approved (default; non-interactive run)
- [ ] User-approved (--interactive)
- Approved by: auto (independent review agent)
- Approval timestamp: 2026-12-22T19:17:47Z
- Scope of the approval: editorial review of the merge plan only. It is not product approval, and it does not close the six open medium findings or the five residual disagreements the plan carries into merged part (j). Verdict below is FAIL because of finding 1.

## Findings

Paths below are relative to the adversarial folder `.dev/brainstorms/20261222-brainstorm-holistic-reuse/run/adversarial/adversarial/` unless they start with `~/` or `src/`.

### 1. Blocking: Change 5 re-adds a rule that round 2 withdrew and that contradicts R5

- **Where:** `refactor-plan.md` line 71 (Change 5, integration point): "...with overflow sent to numbered extra passes. Designs beyond the proposal cap are listed as 'not debated', never dropped silently."
- **Evidence:** `round2-V1.md` line 16, response 6, "The cap of 7, and 'not debated'": "**Conceded.** ... Listing extras as not debated (V1) or as rows in the merge (V2) both leave a required design with no one arguing for it. **Change:** take V3's extra debate pass (U-012)." `round2-V2.md` response 2 withdraws the merge-row form for the same reason; `round3-V1.md` INV-009 says "overflow sent to the extra pass" and `round3-V3.md` says "overflow uses fresh numbered passes"; the S-004 row of `matrix.md` records "V3 adds that overflow needs fresh numbered passes". The requirement text `inputs/topic.md` R5: a named alternative "becomes a required design in the debate". The "not debated" sentence is the round-1 text of `variant-1-opus-architect.md` line 68, which round 2 conceded.
- **Consequence (blocking, Decision):** the plan's own sentence two clauses earlier says overflow goes to numbered extra passes, so the next sentence contradicts it. An implementer who follows the second sentence lists an extra required design as "not debated", which fails R5 and the synthetic R5 overflow fixture the same change names. Correcting the text (delete the "not debated" sentence; say a design beyond the proposal count gets a numbered extra debate pass) changes a required behaviour.
- **Affected action:** merged requirement (c) R5 and the `agent-spec-builder.md` slot rule, Change 5 and its Risk Summary row 5.

### 2. Medium: two different "slight" size bounds, and the winner of C-003 is not the one kept

- **Evidence:** Change 2 (plan line 50) says "The adopted bound was at most 3 production files and 100 lines with new files counted (`round2-V1.md`, response 3)"; `round2-V1.md` line 13 and `invariant-probe.md` INV-015 confirm 100 lines. Change 21 (plan line 189) keeps V2's "at most 3 files of the target system and about 150 changed lines" and "more than 25 direct dependents", says "V2's own limits stay the base", yet its rationale says C-003 "went to V3 (96%)". V3's bound is 100 lines (`variant-3-haiku-refactorer.md` line 88); V1's was 200 lines and 20 dependents (`variant-1-opus-architect.md` lines 163-164).
- **Consequence:** the merged part (g) and part (b) would quote 150 and 100 for the same limit. The change is "substantial" under either number (about 250 lines, 4 files), so no decision flips and no listed test uses the line limit (the fixtures use 26 dependents and a no-go area). It would become blocking if a scorer tests changed lines. Fix: state one number and say which round fixed it, or say plainly that 150 is V2's proposal kept despite the C-003 ballot.

### 3. Medium: Change 7 leaves two wordings for what counts as an inherited rejection and sets no safe default

- **Evidence:** Change 7 (plan line 85) writes "both wordings side by side ... pending the owners' ruling". `invariant-recheck.md` INV-003 row says "the merge must take V3's narrower wording" (keep a real user prohibition binding), while its Summary lists the same point as a residual disagreement. The Risk Summary row 7 only falls back to V3 "until the owners rule".
- **Consequence:** a reader of Change 7 alone cannot tell which rule the shipped text implements. If the V1 wording is implemented first, a prohibition the person typed into the topic is moved out of `## Constraints`, which acts against their own instruction. Fix: make V3's wording the stated default in Change 7 and record V1's as the open alternative. Owner acceptance is required before any build, so this is not graded as a safety block.

### 4. Medium: the statistics rules are recorded wrongly or incompletely (Changes 14 and 18)

- **Evidence:** (a) Change 14 (plan line 137) writes V1's adoption rule as "6 wins and 0 losses". `round3-V1.md` INV-016 gives V1's rule as topic-level `stats.bootstrap` lower bound above 0 and `stats.sign_test` over topics with p below 0.05; 6 and 0 is only the smallest passing count (8 and 1 gives 0.039 and also passes). (b) V3's rule is written with a "95 percent case-resampled interval" while its final text says "paired topic resampling" (`round3-V3.md` INV-016); the third element of V3's rule, "at least 80 percent of candidate-present topics pass all 3 repeats" (`diff-analysis.md` C-007), is missing, yet Change 18's risk row talks about topics that "pass consistency" and "up to 20 percent unstable", a line the plan never states. (c) Change 14 promises the three simplification bounds side by side, but Change 18 states only V2's bound with additions; V3's "3-point interval bound and zero safety regressions" (`round3-V3.md` INV-017 row) and its 10 percent saving rule (`diff-analysis.md` C-009) appear nowhere.
- **Consequence:** open item (j) 4 would record two of the three positions inaccurately and give the owners an incomplete menu. No pass line is executed from these texts yet, so this is Medium. Fix: restate V1 as p below 0.05 plus bootstrap bound, add V3's consistency line and its 3-point bound, and replace "case-resampled" with "topic".

### 5. Medium: Change 4 carries V1's candidate rule and drops V3's stricter form without listing the difference

- **Evidence:** Change 4 (plan line 64) adopts "at least 2 of the 4 behaviour facets ... ranked by facets matched, then by fewer dependents". `round3-V3.md` INV-005 requires "live evidence for purpose plus at least one of input, output or trigger", generic shared verbs not counting, ties broken by "stable path order". The three C-001 ballot reasons all say "2-of-4", so 2-of-4 is the common core, but V3's purpose-required condition changes which hits qualify. It is not among the five residual disagreements of part (j).
- **Consequence:** the frozen pass lines (at least 10 of 12 candidate topics trigger, at most 1 of 12 no-candidate topics) are measured against whichever rule is implemented, and the plan does not say V3's condition was considered. Fix: add V3's form as a recorded variant or state why it is dropped.

### 6. Medium: Change 19 omits three checks V1 put on the light path in round 2

- **Evidence:** `round2-V1.md` line 11, response 1: after taking V2's routing rule, "three checks still run on the light path: the rejection table, the required-design rule, and a re-Read of every cited file and line". Nobody contests it later. Change 19 (plan line 175) lists the light path as one code query, a `codegraph_search`, a Grep of run titles, "no issue screen, no post-merge check" and does not mention them.
- **Consequence:** with the post-merge check removed from the light path and no re-Read step, a light-path output can cite reuse paths that nobody re-reads, which also breaks the protected-step list of Change 18 ("source re-Reads" and "required designs" may not be removed). Question 2 of the brief asked what a light path runs: the plan's answer is incomplete.

### 7. Medium: V2's second strongest dissent is missing from the plan and from part (j)

- **Evidence:** `round3-V2.md` "Concessions and strongest dissent": "the historical replays other than case 1 should not be on the critical path of adoption until a frozen number-to-date list exists; until then they report only." `grep` of the plan for "critical path" finds nothing. Change 11 keeps only the narrower sentence that without the list "issue-side scorers are dropped for that case".
- **Consequence:** if the dissent is right, the corpus-level adoption statistic (12 candidate topics, all replays) cannot gate until the list exists, which changes what Change 14's statistics may claim. The plan's rule "where the final texts disagree, both positions are written down" is not met for this point.

### 8. Medium: the positive-return gate in Change 17 is not measurable as written

- **Evidence:** Change 17 (plan line 161) counts "at least 3 of the 4 reuse ideas ... (rejection re-check H3, review engine as host H4, Decide machinery H6, multi-reviewer siblings H13) ... counted only through `chain_traced` passes". The chain defined in Change 9 is sibling row, then Required Design row, then variant section, then disposition row; H3 is a rejection re-check (a different object) and H13 points at sibling systems for a different component. Also, if the blinding check fails and the V2 route is taken (Change 13, part (j) 3), judges S1 and S4 become report-only, and "surfaced" has no deterministic scorer.
- **Consequence:** the gate that defines "positive return" (requirement R7) cannot be evaluated for two of its four ideas, and for all four on one branch of an open item. Fix: define one chain per idea (H3 through the rejection table row) and say what gates when the judges are demoted.

### 9. Medium: Change 16 leaves unclear whether the reuse auditor runs at all in the first version

- **Evidence:** Change 16 (plan line 151): "Until all four pass, the auditor stays advisory and on the full path only, and the post-merge use of the auditor waits". The first half says it runs on the full path; the second says its post-merge use waits, and Change 16 also says "The auditor is off discovery". `reuse-auditor.md:47` (verified) says its fingerprint needs real source.
- **Consequence:** R6 asks for an independent check that "nothing relevant that exists was ignored". With the auditor idle, only `evidence-validator` re-reads citations, which cannot find an ignored neighbour. The plan should say R6 is met in part until the four fixtures pass.

### 10. Medium: names that scorers and installed paths depend on are never fixed

- **Evidence:** (a) the new reference file is "the new reference" everywhere in the plan; the sources name three different files: `refs/reuse-scan.md` (round 3 V1 and V2), `refs/reuse-decisions.md` (round 3 V3), `refs/neighbourhood.md` (`variant-2-opus-qa.md` P0-1). The repository rule needs an installed path (`~/.claude/skills/sc-brainstorm-protocol/refs/<name>.md`) in `SKILL.md`. (b) Change 1 says to use V2's two seed section names (`## Existing Systems and Issues`, `## Named Alternatives`), but Changes 5, 6 and 9 rely on a seed section "Required Designs" that is neither. Gate g2 and `chain_traced` read that heading. (c) the added return-contract fields mix a nested block (`reuse_check.required_designs_dropped`, Change 6) with flat fields (`reuse_check_status`, Change 19; V2's `reuse_check_path`, `routing`).
- **Consequence:** `section_present` style assertions and the planted-drop test need exact names; two implementers would write different headings and field shapes. R6 and R10 ("record in the return contract", additive only) need one schema.

### 11. Medium: judge calibration uses the scored documents, and "24" names three different sets

- **Evidence:** Change 13 calibrates S1 and S4 on "the 24 labelled past documents" and allows "a new judge prompt and a new freeze" after a failed run. Change 12 says calibration cases are 6 held-out topics "never used for headline scoring", and Change 4 and `round3-V2.md` INV-005 insist nothing is tuned on the scored topics. "24" is also V3's 12 plus 12 topics (Change 12) and V2's 24 documents (2 anchors, the Decide brainstorm, 21 drawn; `variant-2-opus-qa.md` 5.1). The plan never says these are the same set.
- **Consequence:** a judge prompt revised on documents of scored topics breaks the same held-out principle the plan applies to the candidate threshold, and the anchor check ("original lacked, revised included") needs the pair to be two documents although Change 12 groups them as one topic.

### Notes (form only; no decision rests on them)

- **N1.** Change 20 and (k) cite `create.md:34` for "the merged file keeps only one quote". That line says the opposite ("only a Duplicate, Overlap, Blocked by or Blocks ruling ... keeps its two quotes"). The fact is true by the code: `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py:19-24,100-109` ("The quote of the existing issue is never kept"), and code outranks prose. Cite the script, and consider adding the stale `create.md:34` sentence to (k).
- **N2.** Change 10 and (j) say the per-case snapshot rule "fits only 52 of 110 run folders". Counted today: 106 top-level folders, 52 with a `YYYYMMDD-HHMMSS-` name. The 110 comes from `invariant-recheck.md`; Change 12 uses 106.
- **N3.** Change 12 calls A-004 and A-005 "STATED assumptions"; `diff-analysis.md` classes A-004 as UNSTATED.
- **N4.** Change 2 targets "Base section 3" but "about 39 lines" and "reuses five existing parts" sit in V2 section 4 (R9) and section 9.
- **N5.** "Changes NOT Being Made": the row "X-004, C-010" has the wrong second ID (the text is about X-002 and X-004; C-010 is routing); the S-004 row names an approach no variant proposed; two rejected non-base positions are not listed (X-001 V3 "partial until repaired", C-010 V3 start-light routing), though both were conceded.
- **N6.** The Review Status stamp (2026-12-22T19:03:29Z) is earlier than the file's last change (19:07:24Z by `stat`).
- **N7.** The Overview says "every change is traceable to a ballot or a finding", but Changes 23 and 24 say they are not ballot outcomes; "Risk level: Medium overall" sits beside one High change (10).

## Scope checked

**Read in full:** `refactor-plan.md` (288 lines); `run/seed-brief.md`; `inputs/topic.md` (R1 to R10, the seven questions, "Desired output"); `inputs/EVIDENCE.md` (sections 3, 5 to 9); `variant-2-opus-qa.md`; `round3-V1.md`, `round3-V2.md`, `round3-V3.md`; `round2-V1.md` (responses 1 to 7); `diff-analysis.md`; `invariant-probe.md`; `invariant-recheck.md`; `matrix.md`; `base-selection.md` (lines 168 to 216); the template `~/.claude/skills/sc-adversarial-protocol/refs/artifact-templates.md` Section 4. `variant-1` and `variant-3` were read only where the plan cites them (grep and line reads). `convergence-round3.json` was read through `jq` (all 28 winners and vote triples).

**Question 1 (traceability).** All 28 winners and percentages quoted in the plan (S-001 94, S-002 95, S-003 72, S-004 93, C-001 92, C-002 91, C-003 96, C-004 90, C-005 92, C-006 93, C-007 91, C-008 63, C-009 92, C-010 94, X-001 70, X-002 95, X-003 91, X-004 97, X-005 94, X-006 93, A-001 92, A-002 91, A-003 95, A-004 93, A-005 90, A-006 94, A-007 92, A-008 96) match `matrix.md`; the vote triples match the three round-3 ballots (V3 11 wins, V2 14, V1 3; three 2-to-1 points S-003, X-001, C-008). The INV statuses quoted (17 addressed, the six open mediums) match `invariant-recheck.md`. Attribution defects: finding 1 (a withdrawn round-1 rule), finding 2 (C-003 winner V3, numbers kept from V2), notes N3 and N5.

**Question 2 (contradictions).** Checked thresholds, counts, files changed, statistics unit, gating scorers, light path. Defects: findings 2, 4 and 6; notes N2. Sign-test values quoted in Change 14 (6 and 0 = 0.031, 6 and 1 = 0.125, 8 and 1 = 0.039, 8 and 2 = 0.109) re-computed by hand from the exact two-sided rule and correct; the 0.52 (A 2 of 5, B 4 of 5) re-computed as a Fisher exact two-sided value and correct. Production inventory (4 files, about 250 lines at the top of the range, fetcher fifth at P1) is consistent with Changes 3, 5, 6, 8, 19, 20, 22 (no change edits a file outside it).

**Question 3 (missing or extra).** Round-3 rules of V1, V2 and V3 were walked row by row against the plan. Missing: V1's light-path checks (finding 6), V2's second dissent (7), V3's candidate-rule form (5), V3's consistency line and 3-point bound (4). Extra: the "not debated" sentence (1). R7 is covered by Changes 9 to 17 (labelled corpus including the original and revised complexity pair, old and new arms, frozen scorers, replay without human hints, positive return, `/ponytail`) with the gap in finding 8. R8 is covered by Changes 17 and 18 (measures, pilot margin, trigger, acceptance rule, protected steps, fresh-seed confirmation), with finding 4(c) for the bound. Changes 23 and 24 are carried from `base-selection.md` and the fault checks, which the plan says openly.

**Question 4 (layout and honesty).** Target layout (a) to (k) covers every item of "Desired output" (prioritised list, where the step lives, eval design with corpus, arms, scorers, replay, ROI, cost, `/ponytail`, routing, risks, what would change the recommendation) and the seven questions (part (i)) and the found-on-the-way list (k). The plan says plainly that nothing was run, that the change is "substantial" by the adopted bound and needs owner acceptance, and carries the six open medium findings and five residual disagreements by ID (Change 24, part (j)). Gaps: findings 7 and 9, and the layout names in finding 10.

**Question 5 (consistency of tail sections).** Risk Summary has 24 rows with the same risk levels as the changes. Review Status says editorial approval only, which agrees with the In plain words block. "Changes NOT Being Made" is consistent with the changes except note N5; the Overview claim is overstated (N7).

**Question 6 (load-bearing facts re-verified against files and git, all true unless a finding says otherwise).** 1) `agent-spec-builder.md:101` drops instructions at `--proposals == 2`, `:77` allows only `{domain}` and `{strategy}`, `:146,152-153` give 35K, 250K, 350K. 2) brainstorm `SKILL.md:158-159` (Constraints), `:184-185` (codebase row and `--codebase`), `:201`, `:203`, `:229`, `:231-236`, `:239-243` (350K, downgrade above 500K, STOP above 650K), `:252-257` (dry-run gate), `:313` (F1 retry), `:339-343` (stable status), `:440` (spec "684 lines"); `SPEC.md` is 722 lines, section 17 at line 703. 3) `refs/handoff-routing.md:18,20-21,26-30,77`. 4) `create.md` STOP codes: `E-NO-ORIGIN` 13, `E-GH-AUTH` 14, `E-RELATED-CHECK-FAILED` 22, `E-WORKER-NO-OUTPUT` 24, 30, 45, `E-SCREEN-INVALID` 30, `E-RELATED-INVALID` 34. 5) `stats.py`: `wilson` 24, `sign_test` 40 with "Exact two-sided" at 41, `bootstrap` 119. 6) `fetch_candidates.py:108` skips pull requests, `:115-124` fields (no creation date), `:180-192` writes the files before returning 1. 7) `grader.py:215-223` `dir_count` is minimum-only. 8) `reuse-auditor.md:39,40,47,78,125-127`. 9) git: `891f61d77` is a commit, `10195211f` is its ancestor, it holds 20 Decide eval `.py` files and no path containing "complexity", `67e024ea9f` is dated 2026-12-22T15:50:58Z. 10) `CLAUDE.md:149,152` (no raw `git worktree add`; four exceptions). 11) `freeze.py:59` `ARM_KINDS`, `:340` enforcement, `:63-65` scorer modules; `leak.py:9-13`. 12) adversarial `SKILL.md:220-222` (`requirement_coverage` 0.30), `:298-300` (rejected approaches go to `changes_not_being_made`), `:583` and `:592` (instructions in double quotes) against brainstorm `SKILL.md:231-236` and `agent-spec-builder.md:79,103-134` (single quotes): the contradiction in (k)(e) is real. 13) `sc-reflect-protocol/SKILL.md:525` (`stage=post`) and `:645` ("both"). 14) counts: 106 top-level run folders, 81 with `merged-requirements.md`, 77 with `seed-brief.md`, 52 with a full timestamp name; `skill-snapshot/` holds only `brainstorm-v1.md`; `evals.json` holds 12 cases; `.github/CODEOWNERS` is 3 lines; `SKILL.md` 440, `handoff-routing.md` 173, `agent-spec-builder.md` 170 lines. 15) Not re-run: a `git archive` extract (the recheck did it; I confirmed only the tree contents with `git ls-tree`), the token facts from the two past return contracts (F-11), the issue count and anything needing network.

**Limits of this review:** nothing was executed, no pipeline run exists to test, the percentages are the debate's, and a few round-1 and round-2 files (`round1-V*.md`, `round2-V2.md`, `round2-V3.md`) were read only through targeted searches.

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 5 | High (finding 1) | A named alternative beyond the proposal count is listed "not debated" and nobody argues for it; R5 fails | Delete the "not debated" sentence; keep numbered extra passes for overflow |
| 2, 21 | Medium (finding 2) | Two size bounds (100 and 150 lines) appear in the merged text | State one bound and its source; keep the other as a recorded proposal |
| 7 | Medium (finding 3) | A person's own prohibition is moved out of Constraints if V1's wording is built | Make V3's narrower wording the default until the owners rule |
| 14, 18 | Medium (finding 4) | Open item (j) 4 records V1 and V3 rules wrongly; the 3-point bound and consistency line are lost | Restate V1 (p below 0.05 plus bootstrap), V3 (consistency line, 3-point bound, topic resampling) |
| 4 | Medium (finding 5) | Candidate rule differs from V3's stricter form without a record; pass lines measure a different rule | Record V3's form as a variant in (j) or state why it is dropped |
| 19 | Medium (finding 6) | Light-path outputs cite reuse paths nobody re-reads | Add rejection table, required-design rule and re-Read of cited paths to the light path |
| 11, 14, 24 | Medium (finding 7) | The corpus statistic is allowed to gate adoption before the number-to-date list exists | Add V2's dissent to (j) and to Change 14 |
| 17, 13 | Medium (finding 8) | The positive-return gate cannot be evaluated for H3 and H13, or when judges are demoted | Define one chain per idea; name the gating scorer when S1 and S4 are report-only |
| 16 | Medium (finding 9) | R6 "nothing ignored" has no active check in the first version | State that R6 is met in part until the four fixtures pass |
| 1, 5, 6, 9, 19 | Medium (finding 10) | Headings, file name and field shapes differ between implementers; scorers fail on names | Fix the reference file name, the seed section names and one return-contract schema in Change 1 |
| 12, 13 | Medium (finding 11) | Judges are tuned on scored-topic documents; "24" is ambiguous | Calibrate on the 6 held-out cases or state that the 24 are distinct from the scored topics |
| 10, 12, 20, 24 | Low (notes N1 to N7) | Wrong citation, denominator and labels on true statements | Edit the text; no behaviour changes |

Verdict: FAIL
