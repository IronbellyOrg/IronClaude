model: claude-opus-5-6 family: claude rung: T1 launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | Not missed: review 2 marks it met (PKG/artifacts/retries/T4/review-2.md:2). What failed is the task text's order to list every contradiction. The list again lacked one, about a reference row it already cited for something else (PKG/artifacts/retries/T4/review-2.md:8, src/superclaude/skills/sc-adversarial-protocol/refs/debate-protocol.md:150). | Reapply the two read instructions unchanged (PKG/artifacts/retries/T4/attempt-2.diff:29 and :38). Replace the comparison file as in step 3. |
| T4.AC2 | Not missed: met (PKG/artifacts/retries/T4/review-2.md:3). | Reapply the same deletion (PKG/artifacts/retries/T4/attempt-2.diff:46-75). |
| T4.AC3 | Not missed: met (PKG/artifacts/retries/T4/review-2.md:4). | Reapply the same three guide rows (PKG/artifacts/retries/T4/attempt-2.diff:10, :15 and :16). |
| T4.AC4 | Not missed: met, 315 passed (PKG/artifacts/retries/T4/review-2.md:5, PKG/artifacts/retries/T4/extras-2.log:1). | Rerun the same tests after reapplying and save a new log. |
| T4.AC5 | Not missed: met (PKG/artifacts/retries/T4/review-2.md:6). | None. Leave the command file untouched. |

differs-by: The comparison file is built from the reference side, with a verdict for every line range of both reference files, instead of adding only the differences a review named.

steps:
1. Reapply the `SKILL.md` and developer guide changes exactly as in PKG/artifacts/retries/T4/attempt-2.diff. All `SKILL.md` edits above line 2231 stay on their own lines, so the `SKILL.md` numbers below hold.

2. Use one test for every reference statement: does it say something `SKILL.md` denies, accept a result `SKILL.md` rejects, or reject a result `SKILL.md` accepts? If yes, it is a contradiction. If the reference is only silent, it goes under "Left out". Where one line makes two claims, judge each claim separately. Before saving, open both cited sides of each item.

3. Replace `./artifacts/t4-ref-compare.md` with the four parts below. DP is `refs/debate-protocol.md`, AS is `refs/agent-specs.md`, and SK is `SKILL.md`. Write the full names in the file.

   **Part 1. Statements in a reference that contradict SKILL.md**

   Direct conflicts:
   1. DP:163-164 has two outcomes, and `CONVERGED` needs only agreement at the threshold. SK:1418 and SK:1497 also need every topic level covered and no unaddressed HIGH invariant. SK:1499-1500 add two blocked outcomes.
   2. DP:150-152 fixes the rounds at 1, 2 and up to 3. SK:1419-1425 adds a forced round when a topic level has no coverage, including at `quick`. SK:1104 does so after Round 2. (SK:333 also says 1/2/3.)
   3. DP:150 says `quick` has no convergence check. SK:1482-1485 still applies the agreement and topic-level gates at `quick`, and SK:1411 checks topic levels after each round.
   4. DP:152 says `deep` stops after any round that meets the threshold. SK:188 and SK:1085 always run Round 2 at `deep`. SK:1445 stops on a majority only after 2 consecutive rounds with all levels covered. (SK:1367 does skip Round 3 on the threshold alone.)
   5. DP:67 defines opposing claims as within one variant, and DP:75 categorizes cross-variant contradictions separately. SK:772 puts both in one category, and SK:790-791 gives them one ID sequence and one table. SK:792 requires text from both variants.
   6. DP:302-309 tells the executor to halt a planned change that drops an anchor, then re-plan it or return it to Step 4. SK:1953 applies each planned change in order, and SK:482 says the executor makes no strategic decisions and does not override the plan.
   7. AS:124-125 lets a weakness rest on "absence of evidence" and allows speculative claims if labeled. SK:983 wants cited evidence for every claim, and SK:1066 wants citations from the other variants.
   8. AS:40 gives the `frontend` persona a performance focus. SK:1020 gives only user experience and accessibility. AS:44 also defines `scribe`, which the list at SK:1015-1023 lacks.
   9. AS:46 says an agent with no persona uses the model's default behavior. SK:2191 tells it to act as "a general-purpose analyst" when generating a variant.
   10. AS:58 and AS:134 put the instruction in the system prompt. SK:972-977 and SK:1028 put it in the Task prompt.

   The reference rejects what SKILL.md accepts:
   11. DP:293-301 and DP:347 call section-level source tags insufficient for content with requirements. SK:321 and SK:1989 ask for a tag per section or significant block. SK:81 sends readers to the reference for this rule and also says SKILL.md wins. Follow-up: decide which holds.
   12. DP:350-359 requires source ID, target ID, change number and disposition in each requirement tag, and DP:353 extends the base tag. SK:1984-1986 and SK:1990-1993 define shorter tags, with "Base (original, modified)" plus a reason for changed base text. Conversely, the incorporated-section example at DP:342 has no change number, which SK:1986 and SK:1993 include.
   13. DP:224-236 requires each plan entry to list anchors and thresholds, and returns a plan without them to Step 4. The plan fields at SK:284-289 and SK:1851-1857 have neither, and SK:1874 continues immediately.
   14. DP:259-265 requires every omitted anchor of every non-base variant to be listed. SK:299 and SK:1866-1871 list only rejected differences.
   15. DP:312-319 calls an unlogged dropped anchor a merge-execution failure, and DP:324-334 adds two checks that can fail the merge. SK:322 and SK:2001-2025 have three checks and neither of these, so SK:2091 could report `success`.

   The reference gives a shorter list or wider rule than SKILL.md requires:
   16. DP:92 organizes `diff-analysis.md` into four categories. SK:121 and SK:941 require five, with Shared Assumptions.
   17. DP:122-126 lists four advocate outputs. SK:1062-1067 also requires concessions. (AS:180 has them.)
   18. DP:83 counts anything present in exactly one variant as unique. SK:806-810 works at section level and excludes boilerplate, style and restated requirements.

   Wording conflicts:
   19. AS:213-214 words both count errors with "variants". SK:593-594 says "agents" and SK:568-569 says "files", each with the count given. SK:1045-1046 matches the reference.
   20. AS:72 puts quotes around the persona name in the warning. SK:591 does not. AS:68 says the persona "must" match; SK:586 says "should". Both only warn.
   21. DP:377 logs "substantially identical" and selects either variant. SK:409 and SK:2144 log "variants substantially identical", and SK:2146 selects the first in input order. (SK:408 and SK:950 also say either.)
   22. AS:165 heads a statement `## Advocate: [Variant Name] ([agent-spec])`. SK:1561 uses `### Variant N Advocate (<agent-spec>)` in the transcript.

   **Part 2. The reference matches one SKILL.md text but not another**
   - DP:151 and DP:159 apply the threshold at `standard`, as SK:1100 does. SK:334 calls it the threshold "for deep mode".
   - DP:169 scores each diff point, as SK:1589 does. SK:1510 names only S, C and X points, not A points.
   - DP:270 requires user approval in interactive mode, as SK:304 does. SK:365 and SK:1931 give "Auto-approve and execute" as that checkpoint's default.
   - AS:191 allows `--agents` in compare mode, as SK:1035 does. The error text at SK:558 says `--compare` cannot be used with it.

   **Part 3. Left out of a reference (not contradictions)**
   - Round 2.5 and `invariant-probe.md` (SK:1109-1358), and shared-assumption extraction (SK:828-880).
   - Rule 6 of the advocate prompt (SK:985) and the shared-assumption replies (SK:987-998), missing from AS:141-146.
   - Which points count in the convergence total (SK:1391), missing from DP:160.
   - The unresolved result for a split point (SK:1519), missing from DP:171.
   - New evidence as a Round 2 output (SK:1097), missing from DP:133-136.
   - `base-selection.md` as a Step 4 input (SK:1846), missing from DP:211-213.
   - The document header tags (SK:1977-1981), missing from DP:337-354.
   - The flag for user review on non-convergence (SK:414), missing from DP:378.
   - In the other direction, SK has no concrete-over-generic planning rule (DP:238-248). SK:81 points to it and nothing in SK denies it.

   **Part 4. Coverage: every line range checked**

   | Reference lines | SKILL.md lines | Result |
   |---|---|---|
   | DP:8-61 | 81-97, 661-747 | agrees |
   | DP:63-96 | 86, 99-121, 749-826, 882-945 | items 5, 16, 18 |
   | DP:100-144 | 124-194, 1049-1107, 1360-1382 | item 17 |
   | DP:146-181 | 127, 196-206, 1384-1538 | items 1-4, Part 2 |
   | DP:185-199 | 209-272, 1595-1832 | agrees |
   | DP:203-274 | 274-308, 1838-1878 | items 13, 14, Part 2 |
   | DP:278-368 | 310-327, 1938-2056 | items 6, 11, 12, 15 |
   | DP:372-380 | 392-423, 947-950, 2128-2173 | item 21 |
   | AS:7-90 | 70-76, 580-595, 960-969, 1015-1023, 2189-2193 | items 8, 9, 10, 20 |
   | AS:94-182 | 484-488, 971-1032, 1061-1067, 1561 | items 7, 10, 22 |
   | AS:186-215 | 561-594, 1034-1046 | item 19, Part 2 |
   | AS:219-233 | 1054-1090, 1368, 2132-2139 | agrees |

4. Do not edit either reference file or reword SK:81 to resolve these differences. The task asks only for the list. Carry item 11 as the follow-up.

5. Run `uv run pytest tests/adversarial/ tests/unit/test_cli_install.py tests/docs/test_post_release_docs.py` and save the output to `./artifacts/t4-test.log`. Then recheck the guide's `SKILL.md` line numbers against the reapplied file.

6. Limits of this advice: I read both reference files and SK:1-2239 in full, but not Pipeline Mode after that. I ran no tests. Items 9, 10 and 22 are the weakest, because each compares texts about slightly different moments. Keep them, since a missing item has failed this task twice.
